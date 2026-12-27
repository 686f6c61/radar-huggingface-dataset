# rick00767/dac-snake-triton

## Resumen

`rick00767/dac-snake-triton` es un conjunto de kernels CUDA escritos en Triton puro para optimizar la inferencia de codecs y vocoders de audio neuronal, en particular `descript/dac_24khz` y las activaciones `Snake1d` / `SnakeBeta1d` empleadas en DAC, BigVGAN v2, Kokoro y HiFi-GAN. No es un modelo generativo en si: es una libreria de aceleracion (tag `kernels`, libreria `kernels`) publicada por el usuario rick00767 que reemplaza operaciones de PyTorch por kernels fusionados ejecutados en GPU.

Su relevancia practica esta en las cifras que reporta el autor sobre una RTX 3050 Laptop de 4 GB: la implementacion nativa NHWC de `Snake1d` alcanza 181,9 GB/s (94,7 % del pico HBM de 192 GB/s) y elimina 50 transposiciones de layout de cuDNN que representaban el 51 % del tiempo de GPU de DAC; la decodificacion RVQ con 32 codebooks factorizados cabe en 1 MB de cache L2 y pasa de 9,47 ms a 0,053 ms en FP32.

El caso de uso mas directo es la decodificacion de audio en streaming de baja latencia: el decodificador completo de `descript/dac_24khz` en FP16 reduce un chunk de 80 ms de 32,54 ms a 1,552 ms de GPU (51,6x tiempo real) manteniendo 63,55 dB de SI-SDR. El proyecto se publica bajo licencia Apache 2.0 y no incluye pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: conjunto de kernels CUDA en Triton para activaciones Snake1d/SnakeBeta1d y decodificacion RVQ |
| Parametros totales | No aplica (libreria de kernels); los pesos pertenecen a `descript/dac_24khz`, no incluidos |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (el autor reporta soporte FP32 y FP16 en los benchmarks) |
| Idiomas soportados | No disponible (procesa audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no distribuye pesos; codigo Python/Triton y kernels CUDA) |

## Arquitectura y entrenamiento

El paquete implementa tres componentes diferenciados. En primer lugar, un kernel nativo NHWC de `Snake1d` (version `v4`) que opera sobre tensores en formato canal-ultimo sin transponer, escribiendo el resultado tambien en NHWC; segun el autor esto elimina 7 lanzamientos de PyTorch, 6 idas y vueltas a HBM y las 50 transposiciones `nchwToNhwc` / `nhwcToNchw` de cuDNN que suponian el 51 % del tiempo de GPU de DAC. El segundo componente es una decodificacion RVQ de 32 codebooks factorizada: empaqueta los codebooks `(32, 1024, 8)` junto con sus proyecciones `(32, 1024, 8)` en 1 MB, lo que permite que residan integramente en cache L2 y colapsa 128 o mas lanzamientos de PyTorch en uno solo.

El tercer componente es un decodificador con CUDA Graphs (`CUDAGraphDacDecoder`) que captura el grafo de ejecucion para chunks pequenos, orientado a streaming, y una funcion `optimize_dac_model` que pliega el weight norm y activa el modo NHWC sobre modelos cargados con `transformers`. El codigo se describe como "pure-Triton (`torch-universal`)", por lo que aparentemente esta dirigido a portabilidad entre versiones de PyTorch.

No hay informacion sobre entrenamiento ni datos de entrenamiento: es una libreria de inferencia, no un modelo entrenado. Las mediciones publicadas se hicieron sobre RTX 3050 Laptop 4 GB (`sm_86`), PyTorch 2.16.0+cu132 y `transformers` 5.27.1.

## Capacidades

- Aceleracion de `Snake1d` y `SnakeBeta1d` mediante kernel Triton en NHWC sin transposiciones.
- Decodificacion de libros de codigos RVQ (32 codebooks de 1024 entradas y dimension 8) en un unico lanzamiento de kernel, con residencia en cache L2.
- Integracion con `descript/dac_24khz` y, segun el autor, con vocoders que usan Snake1d como DAC, BigVGAN v2, Kokoro y HiFi-GAN.
- Captura y reproduccion con CUDA Graphs para baja latencia en streaming (`CUDAGraphDacDecoder`).
- Plegado de weight norm (`fold_weight_norm=True`) para reducir operaciones en inferencia.
- Soporte de precision FP32 y FP16 (ambos con cifras reportadas).
- Orientado a decodificacion por chunks pequenos (por ejemplo 6 frames / 80 ms) y tambien a decodificacion por lotes (ventana de 5,12 s).
- No ofrece generacion de texto, razonamiento, tool calling, agentes ni capacidades de vision o texto.

## Casos de uso

- Streaming de audio de baja latencia: el decodificador capturado con CUDA Graphs procesa chunks de 80 ms en 1,552 ms de GPU, lo que permite reproducir audio TTS o de un codec DAC en tiempo real con margen amplio de tiempo real (51,6x RT) en una GPU de portatil.
- Servidores TTS con modelos vocoder tipo Kokoro o BigVGAN v2: sustituir la activacion Snake1d de PyTorch por el kernel Triton reduce el coste dominante de la red generadora y libera presupuesto de GPU por peticion en un servicio con alta concurrencia.
- Inferencia en hardware de gama baja: al eliminar las transposiciones cuDNN y fusionar lanzamientos, el modelo DAC 24 kHz puede servirse en GPU consumer de 4 GB como la RTX 3050, escenario donde las implementaciones de referencia quedan limitadas por ancho de banda de memoria.
- Procesamiento por lotes offline de audio: el autor reporta una decodificacion eager de 5,12 s en 45,86 ms (111,6x RT), adecuada para pipelines de re-codificacion, data augmentation o generacion masiva de datasets de audio sintetico.
- Investigacion en codecs neuronales: al ser kernels aislados y compatibles con `transformers`, permiten medir el coste real de cada submodulo del codec (RVQ, Snake, upsample) sin el ruido de lanzamientos de PyTorch.
- Prototipado de vocoders propios: cualquier vocoder que use Snake1d puede beneficiarse de los kernels sin reentrenar; basta con reemplazar la capa de activacion en el grafo de inferencia.
- Despliegue en entornos con GPU de arquitectura `sm_86` o similar: la libreria esta validada en esa configuracion y proporciona una referencia de optimizacion reproducible para equipos con PyTorch reciente.

## Benchmarks y rendimiento

Cifras reportadas por el autor en RTX 3050 Laptop 4 GB (`sm_86`), PyTorch 2.16.0+cu132, `transformers` 5.27.1:

| Componente | Baseline (PyTorch) | Kernel Triton | Mejora | Metrica extra |
|---|---|---|---|---|
| `Snake1d` NHWC nativo (v4) | No disponible en ms | 181,9 GB/s | 5,5-6,2x | 94,7 % del pico HBM (192 GB/s) |
| Decodificacion RVQ 32 codebooks (FP32) | 9,47 ms | 0,053 ms | 179,3x | Residencia completa en L2 (1 MB) |
| Decodificacion RVQ 32 codebooks (FP16) | 16,21 ms | 0,100 ms | 162,1x | Residencia completa en L2 (1 MB) |
| DAC 24 kHz FP16, chunk de 80 ms en streaming | 32,54 ms | 1,552 ms | 21,0x (51,6x tiempo real) | SI-SDR 63,55 dB |
| DAC 24 kHz FP16, lote de 5,12 s (eager) | 82,13 ms | 45,86 ms | 1,79x (111,6x tiempo real) | SI-SDR 64,40 dB |

No se han publicado resultados de benchmarks de calidad de audio estandar (MUSHRA, PESQ) ni comparaciones con otras implementaciones en la informacion disponible.

## Requisitos de hardware

- Entorno de validacion del autor: una GPU RTX 3050 Laptop con 4 GB de VRAM (`sm_86`), lo que indica que el stack funciona en GPU consumer de gama entrada.
- VRAM: no disponible de forma explicita. La decodificacion RVQ ocupa 1 MB de codebooks y proyecciones, lo que cabe holgadamente en cualquier GPU; el modelo `descript/dac_24khz` completo no se cuantifica en la documentacion, pero el propio autor lo ejecuta en 4 GB.
- GPU recomendadas: no hay recomendaciones publicadas; el requisito implicito es una GPU NVIDIA compatible con Triton y CUDA (arquitectura `sm_86` verificada).
- Caben en GPU consumer: si, verificado en RTX 3050 Laptop 4 GB; es previsible que funcione en cualquier RTX 20/30/40 con soporte CUDA, aunque no hay datos publicados.
- Opciones de despliegue: la libreria se usa como modulo Python (`from dac_snake_triton import optimize_dac_model, CUDAGraphDacDecoder`) sobre `transformers` y PyTorch con CUDA. No se menciona integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codec de audio.
- Latencia y throughput: 1,552 ms de GPU por chunk de 80 ms (51,6x tiempo real) y 45,86 ms para 5,12 s de audio en eager (111,6x tiempo real), ambos en FP16 sobre RTX 3050 Laptop.

## Comparativa con modelos similares

No hay comparativas publicadas con otras librerias de kernels de audio (por ejemplo, implementaciones de Snake1d en CUDA C++ o en PyTorch nativo). La unica referencia disponible es el propio baseline de PyTorch/cuDNN frente al que se mide.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyTorch + cuDNN (baseline) | No aplica | No aplica | 9,47 ms RVQ FP32; 32,54 ms chunk 80 ms | BSD-3 | Incluida en PyTorch |
| `rick00767/dac-snake-triton` | No aplica | No aplica | 0,053 ms RVQ FP32; 1,552 ms chunk 80 ms | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otras librerias de kernels de audio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-26; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Las cifras de rendimiento son autoinformadas por el autor sobre una unica configuracion (RTX 3050 Laptop 4 GB, `sm_86`, PyTorch 2.16.0+cu132, `transformers` 5.27.1); no se han replicado de forma independiente y pueden no trasladarse a otras GPU, versiones de PyTorch o controladores.
- Dependencia fuerte de versiones concretas de PyTorch y Triton: el tag `torch-universal` sugiere portabilidad, pero no se documenta la matriz de compatibilidad.
- Los kernels estan escritos en Triton para CUDA; no hay soporte documentado para ROCm, Metal ni CPU.
- No se publican datos de calidad perceptual (MUSHRA, PESQ) y los SI-SDR reportados (63,55 dB y 64,40 dB) proceden de los propios tests del autor, sin protocolo de evaluacion publico.
- No hay informacion sobre licencia de los modelos que se procesan (`descript/dac_24khz` tiene su propia licencia que debe verificarse por separado); la Apache 2.0 solo cubre estos kernels.
- La captura con CUDA Graphs implica restricciones en la forma de los tensores (chunks de tamano fijo) y requiere validacion cuidadosa en entornos de produccion con concurrencia.
- No se documentan sesgos ni riesgos de alucinacion porque no es un modelo generativo de texto, pero cualquier audio sintetizado con DAC puede heredar sesgos y artefactos del modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/dac-snake-triton
- Modelo de audio referenciado: https://huggingface.co/descript/dac_24khz
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de GitHub ni demos adicionales.
