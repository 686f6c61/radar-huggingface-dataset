# rick00767/mimi-audio-triton

## Resumen

`mimi-audio-triton` es un paquete de kernels de Triton y un decodificador en streaming con CUDA Graphs para el códec neuronal de audio `kyutai/mimi`, un códec que opera a 24 kHz con una tasa de frames de 12,5 Hz y 32 libros de códigos RVQ. Lo desarrolla el usuario rick00767 y se publica bajo licencia Apache 2.0 con la librería `kernels`. El problema que resuelve es doble: por un lado, acelera la decodificación RVQ de 32 libros de códigos fusionando los bucles de Python y las convoluciones `output_proj` en un único lanzamiento de kernel; por otro, corrige la ausencia de estado de streaming en el `MimiDecoder` de `transformers`, que provoca clics audibles en cada frontera de frame de 80 ms.

El paquete no es un modelo de pesos, sino infraestructura de inferencia: requiere descargar `kyutai/mimi` por separado y sustituir su decodificador por `StreamingMimiDecoder`. Es relevante porque Mimi alimenta sistemas de audio en tiempo real como Moshi, CSM-1B, VoXtream y VoxServe, y estas optimizaciones llevan la decodificación por debajo del milisegundo en GPUs de consumo modestas (RTX 3050 Laptop de 4 GB, `sm_86`), lo que habilita despliegues de voz interactiva en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton (`torch-universal`) y decodificador CUDA Graph sobre el códec neuronal Mimi (RVQ de 32 libros de codigos) |
| Parametros totales | No disponible (el paquete no contiene pesos; los pesos son los de `kyutai/mimi`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa en streaming con ventana circular `W+2`; tasa de frames de 12,5 Hz, frames de 80 ms) |
| Tipos de cuantizacion | FP32, FP16 y W8A16 INT8 para el transformer (`quantize_int8=True`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (kernels y codigo Python; los pesos se cargan desde `kyutai/mimi`) |

## Arquitectura y entrenamiento

El componente principal es un kernel Triton de decodificacion RVQ preproyectado para 32 libros de codigos, que colapsa 32 iteraciones en Python y dos convoluciones `output_proj` en un solo lanzamiento, reduciendo la latencia de 6,26 ms a 0,055 ms (hasta 113,8 veces mas rapido en los datos del autor). El decodificador en streaming `StreamingMimiDecoder` (v5) implementa causalidad exacta mediante un `CausalConv1d` con ring buffer `NHWC` en su sitio, una `ConvTranspose1d` temprana resuelta como GEMM directo, overlap-add exacto y un FlashDecode de ventana deslizante circular de tamano `W+2`.

No existe entrenamiento propio: el paquete reutiliza los pesos del codec Mimi de Kyutai. Las cifras declaradas por el autor corresponden a una RTX 3050 Laptop de 4 GB (`sm_86`), PyTorch `2.16.0+cu132` y `transformers==5.27.1`. Frente al `MimiDecoder` estandar de `transformers`, que alcanza entre 3,76 y 9,15 dB de SI-SDR con clics en cada frontera de frame, el decodificador en streaming logra 115,46 dB de SI-SDR en FP32 y entre 52,40 y 58,87 dB en FP16 comparado con la decodificacion offline completa.

## Capacidades

- Decodificacion RVQ acelerada de 32 libros de codigos sobre `kyutai/mimi`.
- Decodificacion en streaming causal exacta con estado de convoluciones y overlap-add, sin clics en las fronteras de frame de 80 ms.
- Captura de CUDA Graph (`use_cudagraph=True`) para reducir el coste de lanzamiento por frame.
- Modo de precision FP16 sin perdida significativa (`use_gemm_conv_t=True`, 52,40 dB de SI-SDR).
- Cuantizacion W8A16 INT8 del transformer (`quantize_int8=True`) con 36,65 dB de SI-SDR.
- Ejecucion en GPUs de gama de entrada con 4 GB de VRAM (`sm_86`).
- No incluye generacion de texto, razonamiento, vision, tool calling ni capacidades de agente.

## Casos de uso

- Asistentes de voz en tiempo real: integrar `StreamingMimiDecoder` en un bucle de bucle de respuesta por turnos donde cada frame de 80 ms debe decodificarse en menos de 1 ms para mantener 95,6 veces tiempo real en FP16 o 108,1 veces en W8A16 INT8.
- Despliegue de Moshi o CSM-1B en portatiles: el paquete permite ejecutar el decodificador de audio en una RTX 3050 Laptop de 4 GB, hardware donde la latencia de Python y de las 32 iteraciones RVQ seria el cuello de botella.
- Sistemas de voz en streaming continuo (VoxServe, VoXtream): la causalidad exacta evita los artefactos en cada frontera de frame que introduce el `MimiDecoder` estandar, con 115,46 dB de SI-SDR en FP32.
- Reduccion de latencia en pipelines de TTS/audio-codec: sustituir la llamada a `model.decoder` de `transformers` por `streamer.decode_frame` reduce el coste por frame de 45,74 ms a 0,837 ms (FP16) o 0,740 ms (INT8).
- Evaluacion comparativa de calidad de audio: el paquete expone metricas de SI-SDR frente a decodificacion offline que sirven para validar regimenes de precision (FP32 frente a FP16 frente a INT8) antes de pasar a produccion.
- Prototipado de codecs neuronales en entornos de investigacion: los kernels Triton y el ring buffer circular pueden reutilizarse como referencia para implementar decodificacion causal exacta en otros codecs RVQ.

## Benchmarks y rendimiento

Datos declarados por el autor en una RTX 3050 Laptop de 4 GB (`sm_86`, PyTorch `2.16.0+cu132`, `transformers==5.27.1`):

| Prueba | Referencia | Resultado | Mejora |
|---|---|---|---|
| Decodificacion RVQ de 32 libros | 6,26 ms | 0,055 ms | hasta 113,8x |
| Streaming FP16 (`use_gemm_conv_t=True`), GPU | 45,74 ms | 0,837 ms | 54,6x (95,6x tiempo real) |
| Streaming FP16, sincrono | 45,74 ms | 1,078 ms | 74,2x tiempo real |
| Streaming W8A16 INT8 (`quantize_int8=True`), GPU | 45,74 ms | 0,740 ms | 61,8x (108,1x tiempo real) |
| Streaming W8A16 INT8, sincrono | 45,74 ms | 0,851 ms | 94,0x tiempo real |
| SI-SDR frente a decodificacion offline | 3,76-9,15 dB (`MimiDecoder` estandar) | 115,46 dB (FP32) | no aplica |
| SI-SDR en FP16 | no disponible | 52,40-58,87 dB | no aplica |
| SI-SDR en W8A16 INT8 | no disponible | 36,65 dB | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el paquete no es un modelo de lenguaje sino un conjunto de kernels de audio.

## Requisitos de hardware

- VRAM: alrededor de 4 GB en el hardware de referencia (RTX 3050 Laptop) ejecutando `kyutai/mimi` en FP16; no se han publicado cifras de VRAM mas alla de ese caso.
- GPU recomendadas: RTX 3050 Laptop 4 GB (`sm_86`) como minimo validado; por compatibilidad de kernels Triton se esperan GPUs NVIDIA Ampere o superiores (A100, H100, RTX 4090), aunque el autor no aporta mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, el caso validado es una GPU de portatil con 4 GB.
- Opciones de despliegue: uso directo desde Python con `transformers` (`MimiModel.from_pretrained("kyutai/mimi")`) y el objeto `StreamingMimiDecoder` con `use_cudagraph=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto.
- Latencia y throughput: 0,837 ms por frame en FP16 (95,6x tiempo real) y 0,740 ms en W8A16 INT8 (108,1x tiempo real) en GPU; 1,078 ms y 0,851 ms respectivamente en modo sincrono; decodificacion RVQ de 32 libros en 0,055 ms.

## Comparativa con modelos similares

| Alternativa | Tipo | Latencia por frame (datos del autor) | Causalidad de streaming | Licencia |
|---|---|---|---|---|
| `mimi-audio-triton` (FP16) | Kernels Triton + CUDA Graph | 0,837 ms | Exacta (115,46 dB FP32) | Apache 2.0 |
| `mimi-audio-triton` (W8A16 INT8) | Kernels Triton + CUDA Graph | 0,740 ms | Exacta, 36,65 dB SI-SDR | Apache 2.0 |
| `MimiDecoder` de `transformers` | Implementacion estandar | 45,74 ms | Solo offline; 3,76-9,15 dB SI-SDR en streaming | Apache 2.0 (transformers) |
| `kyutai/mimi` (codec base) | Codec neuronal RVQ de 32 libros | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de otras implementaciones alternativas de decodificacion en streaming de Mimi en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no participa en el entrenamiento ni en los sesgos del codec: cualquier sesgo de contenido depende de `kyutai/mimi` y del modelo generador que lo alimente.
- Riesgo de alucinacion: no aplica a texto, pero un decodificador de audio mal configurado puede generar artefactos audibles; el autor documenta clics en el `MimiDecoder` estandar y perdida de calidad en FP16 (52,40-58,87 dB) e INT8 (36,65 dB) frente a FP32 (115,46 dB).
- Hardware restringido: las cifras estan medidas en una RTX 3050 Laptop de 4 GB con `sm_86`; no hay datos de comportamiento en GPUs de otra generacion ni de CPU.
- Dependencias de version muy especificas (`transformers==5.27.1`, PyTorch `2.16.0+cu132`) no confirmadas fuera del entorno del autor; posibles roturas con actualizaciones.
- Licencia Apache 2.0 permisiva para uso comercial, pero los pesos de `kyutai/mimi` tienen su propia licencia, no detallada en esta informacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa ni mantenimiento demostrado.
- No soporta GPU AMD ni Apple Silicon segun los requisitos declarados (kernels Triton CUDA).
- No se documentan idiomas ni cobertura de audio: el codec opera a 24 kHz y 12,5 Hz de frames, sin datos de rob u otras metricas.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/mimi-audio-triton
- Codec base Mimi: https://huggingface.co/kyutai/mimi
