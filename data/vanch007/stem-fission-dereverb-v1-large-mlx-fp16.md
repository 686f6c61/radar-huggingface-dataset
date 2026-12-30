# vanch007/stem-fission-dereverb-v1-Large-mlx-fp16

## Resumen

Stem Fission `dereverb-v1-Large` (MLX `float16`) es una conversion pura para Apple Silicon de la variante `dereverb-v1-Large` de `facebook/stem-fission`, desarrollada por Meta FAIR. El modelo resuelve un problema especifico de la cadena de produccion musical: separar vocales secas ("dry") de la cola de reverberacion residual en grabaciones de voz con reverb, devolviendo dos audios independientes (`vocals` y `reverb`) a partir de una mezcla de vivos.

La version publicada por `vanch007` esta convertida a MLX en formato `float16` con 908,617,092 parametros (909M) y un tamano de repo de 1,8 GB, eliminando cualquier dependencia de PyTorch o TorchCodec en el momento de la inferencia. Esta pensada para ejecutarse en Apple Silicon mediante `mlx-audio` y una implementacion especifica del modelo `stem_fission`.

Resulta relevante ahora porque ofrece una alternativa local, sin dependencias de framework pesado y con paridad numerica verificada frente a la referencia PyTorch `fp32` en CPU (65,36 dB SNR en `vocals` y 52,31 dB en `reverb`), lo que la hace viable para flujos de restauracion de audio en estaciones de trabajo Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de separacion de fuentes de audio (codificador de audio derivado de PupuM2D; arquitectura detallada no disponible) |
| Parametros totales | 908.617.092 (~909M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a nivel de pista, no hay ventana de contexto de texto) |
| Tipos de cuantizacion | float16 (MLX) |
| Idiomas soportados | no disponibles (modelo de audio, sin idiomas de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, float16) |

## Arquitectura y entrenamiento

Se trata de un modelo de separacion de fuentes de audio orientado a la tarea de dereverberacion de voces, derivado de `facebook/stem-fission` de Meta FAIR. El codificador de audio procede de PupuM2D (tambien bajo licencia MIT, segun la model card). El modelo opera a 44,1 kHz en estereo y produce dos flujos de salida: `vocals` (voz seca) y `reverb` (residual reverberante), calculado como `input - dry_vocals` con un error absoluto maximo de 0,0 en el residual.

Los detalles de entrenamiento (numero de tokens o horas de audio, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion ha sido realizada por `vanch007` desde el checkpoint oficial de Meta FAIR (prefijos SHA-256 `1b0c2502` / `c089cc9b`) y se apoya en la implementacion `StemFission` de `mlx-audio`, que admite un parametro `quality` (`medium`, `highest` con 4x solapamiento) que controla el procesamiento por bloques.

## Capacidades

- Separacion de voces en dos flujos: `vocals` (voz seca) y `reverb` (residual), a partir de una pista de voz con reverberacion.
- Procesamiento de audio en estereo a 44,1 kHz.
- Ejecucion en Apple Silicon via MLX, sin PyTorch ni TorchCodec en inferencia.
- Modos de calidad configurables: `medium` (rapido) y `highest` (con solapamiento 4x para mayor fidelidad).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada distinto al audio-to-audio ni capacidades multilingues.

## Casos de uso

- Restauracion de voz en postproduccion musical: obtener la pista vocal seca a partir de una mezcla con reverb de sala, con el residual `reverb` aprovechable como cola independiente para reintroducir en la mezcla o descartar.
- Limpieza de grabaciones de directo: separar la reverberacion de la sala en voces de conciertos grabadas en estereo para aplicar una reverb digitalmente controlada despues.
- Preprocesado para sistemas de reconocimiento de voz en entornos reverberantes: usar la salida `vocals` seca como entrada a pipelines ASR que degradan con colas de reverb.
- Reamplificacion y doblaje: generar una version seca para doblar o re-grabar sobre la misma pista sin contaminacion de la sala original, manteniendo el residual para reconstruir la mezcla.
- Herramientas de escritorio para Mac: integrar la conversion MLX en aplicaciones de audio que ya usan Apple Silicon y necesitan procesar pistas localmente sin levantar un entorno Python con PyTorch.
- Investigacion en separacion de fuentes: usar el modelo como linea base comparable frente a la referencia PyTorch, con la ventaja de que la inferencia se ejecuta en `float16` nativo sobre Metal.
- Prototipado de efectos creativos: manipular `reverb` de forma independiente (p. ej., para efectos de "reverb solo" o para redistribuir la cola entre canales).

## Benchmarks y rendimiento

Datos verificados por el autor en un M3 Max de 128 GB frente a la referencia PyTorch `fp32` en CPU de `facebookresearch/stem-fission`, sobre voces estereo a 44,1 kHz:

| Metrica | Valor |
|---|---|
| Paridad `vocals` (SNR vs PyTorch fp32 CPU, 8s, float16) | 65,36 dB |
| Paridad `reverb` (SNR vs PyTorch fp32 CPU, 8s, float16) | 52,31 dB |
| Error absoluto maximo | 2,74e-4 |
| Velocidad, 30s, `medium` | 32,70 s (0,92x RT) |
| Velocidad, 30s, `highest` (4x overlap) | 57,63 s (0,52x RT) |
| Tiempo de carga | 0,302 s |
| Pico de memoria Metal | 9,80 GB |
| Pico de RSS | 1,90 GB |
| Error residual `reverb = input - dry_vocals` | 0,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores son mediciones de paridad y velocidad del autor.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el autor reporta un pico de Metal de 9,80 GB durante la inferencia con `dereverb-v1-Large` en `float16`; recomienda Mac de 24 GB o mas.
- GPU recomendadas: Apple Silicon (se verifica en M3 Max de 128 GB). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y al menos 24 GB de memoria unificada; en Macs de 16 GB o 18 GB el autor advierte que hay que descargar `v1-Large` antes de cargar `dereverb-v1-Large`.
- Opciones de despliegue: `mlx-audio` (libreria declarada), con soporte `stem_fission` en `mlx_audio.sts`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,92x tiempo real en modo `medium` y 0,52x tiempo real en modo `highest` sobre M3 Max; carga en 0,302 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `vanch007/stem-fission-dereverb-v1-Large-mlx-fp16` | 909M | Dereverberacion de voz, audio-to-audio, 44,1 kHz estereo | MIT | Hugging Face (MLX) |
| `vanch007/stem-fission-v1-Large-mlx-fp16` (hermano) | 1.034B | Separacion de 4 stems, MLX fp16, 1,97 GB | MIT | Hugging Face (MLX) |
| `vanch007/stem-fission-v1-Small-mlx-fp16` (hermano) | 444M | Separacion de stems, MLX fp16, 846,1 MB | MIT | Hugging Face (MLX) |
| `facebook/stem-fission` (base) | 909M (variante dereverb) | Modelo base de Meta FAIR, referencia PyTorch | MIT | Hugging Face |

No hay modelos comparables de terceros con datos publicados en la informacion disponible. Los hermanos de la familia difieren en tamano (444M frente a 909M frente a 1.034B) y tarea (separacion de stems frente a dereverberacion).

## Limitaciones y advertencias

- Modelo especifico de Apple Silicon: la conversion MLX no es portable a otros entornos sin reconversion; la model card exige la implementacion `stem_fission` en `mlx-audio`.
- Requiere Macs de 24 GB o mas en la practica; en 16 GB o 18 GB hay que descargar `v1-Large` antes de cargar `dereverb-v1-Large` para evitar problemas de memoria.
- Los parametros de entrenamiento, composicion del dataset y sesgos conocidos no estan documentados en la informacion disponible.
- La reverberacion residual se calcula como diferencia (`input - dry_vocals`), por lo que cualquier artefacto o error en `vocals` se traslada directamente a `reverb`.
- No hay garantia de paridad numerica fuera de la configuracion de referencia del autor; la paridad reportada (65,36 dB / 52,31 dB SNR) corresponde a una prueba sintetica de 8 s y a `float16` frente a `fp32` en CPU.
- Licencia MIT, por lo que el uso comercial esta permitido, pero debe mantenerse la atribucion a Meta FAIR Stem Fission y a PupuM2D segun indica la model card.
- El repositorio no registra descargas ni "likes" en el momento de la consulta; se trata de un checkpoint recien publicado, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/stem-fission-dereverb-v1-Large-mlx-fp16
- Modelo base: https://huggingface.co/facebook/stem-fission
- Repositorio oficial Meta FAIR: https://github.com/facebookresearch/stem-fission
- Libreria `mlx-audio`: https://github.com/Neywa-Labs/mlx-audio
- Codificador PupuM2D: https://github.com/sizigi/PupuM2D
- Paper: arXiv:2612.27694
- Checkpoint hermano `dereverb-v1-Small`: https://huggingface.co/vanch007/stem-fission-v1-Small-mlx-fp16
- Checkpoint hermano `v1-Large`: https://huggingface.co/vanch007/stem-fission-v1-Large-mlx-fp16
