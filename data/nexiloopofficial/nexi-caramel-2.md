# nexiloopofficial/NEXI-Caramel-2

## Resumen

NEXI-Caramel-2 es un runtime portable en PyTorch del modelo de síntesis de voz Caramel-2, desarrollado originalmente por Cloudy (repositorio base `naklecha/caramel-2`). El autor de esta ficha, `nexiloopofficial`, empaqueta los pesos acústicos BF16 originales sin modificaciones, la condicionante de voz y el vocoder FP32, junto con scripts de instalación y ejecución para Windows, Linux y macOS. No se trata de un modelo nuevo ni de un fine-tuning: es una reimplementación de inferencia que preserva la matemática de síntesis de un solo candidato del modelo original.

El modelo resuelve la generación de audio hablado a partir de texto en inglés, con dos voces fijas (`caramel-2-female` y `caramel-2-male`), seis tonos (`normal`, `thinking`, `happy`, `excited`, `serious`, `shout`) y tokens de pausa (`<p:200>`, `<p:500>`, `<p:900>`). Su relevancia radica en que permite ejecutar Caramel-2 en equipos sin GPU Apple Silicon (el runtime original era MLX en Mac), incluyendo Windows x64 con CPU y GPUs NVIDIA Ampere o superiores con soporte BF16.

El repositorio ocupa 3,5 GB y los metadatos del Hub reportan 1.100.845.632 parámetros de pesos completos. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz (acústico + vocoder) en PyTorch; arquitectura interna detallada no disponible |
| Parametros totales | 1.100.845.632 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (modo exacto por defecto) e INT8 opcional (`--lite`, con pérdida) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y runtime PyTorch |
| Vocoder | FP32 |
| Pasos de flujo | 16 por defecto (4 en smoke test) |
| Voces | 2 (`caramel-2-female`, `caramel-2-male`) |
| Tonos | 6 (`normal`, `thinking`, `happy`, `excited`, `serious`, `shout`) |
| Tamano del repo | 3,5 GB |

## Arquitectura y entrenamiento

La ficha no proporciona detalles sobre la arquitectura interna de Caramel-2 (tipo de red acústica, diseño del vocoder, mecanismo de condicionamiento de voz o número de capas). Lo que sí se documenta es el pipeline de inferencia: un modelo acústico en BF16 que genera representaciones intermedias a partir de texto y condicionantes de voz/tono, seguido de un vocoder FP32 que decodifica la locución completa para preservar la numerica de referencia. El proceso de síntesis usa 16 pasos de flujo por defecto y selección best-of-one con semilla fija; el CLI original de MLX usaba best-of-four, replicable aquí con `--best-of 4`.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica del modelo base más allá de la del propio runtime: memory-mapping de las proyecciones fusionadas, dimensionado del KV cache al prompt y al límite de generación, y la opción `--offload` que expulsa páginas mapeadas en Linux o solicita recorte del working set en Windows. El modo exacto no aplica compresión ni fine-tuning; el checkpoint INT8 (`--lite`) es con pérdida y no se selecciona automáticamente.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida en WAV.
- Dos voces predefinidas: `caramel-2-female` y `caramel-2-male`.
- Seis estilos de entonación: `normal`, `thinking`, `happy`, `excited`, `serious` y `shout`.
- Control de pausas mediante tokens `<p:200>`, `<p:500>` y `<p:900>` (son sugerencias, no duraciones exactas).
- Selección best-of-N configurable (`--best-of 4` para replicar el comportamiento del CLI original).
- Ejecución en CPU (Linux y Windows), Apple Silicon vía MPS (macOS 14 o superior) y NVIDIA CUDA con BF16 (Ampere o superior).
- Modo `--offload` para reducir el working set en CPU a costa de mayor tiempo de generación.
- Checkpoint INT8 opcional con `--lite` para menor uso de RAM (con pérdida de calidad).
- Funcionamiento sin conexión a internet una vez instalado.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de texto a voz.

## Casos de uso

- **Locución de contenido en inglés para vídeo o pódcast**: el modelo permite generar narraciones con dos voces y seis tonos, ajustando pausas con tokens `<p:...>` para marcar respiraciones o cambios de sección. Es adecuado porque no requiere GPU dedicada en modo CPU con `--offload`.
- **Prototipado de asistentes de voz en Windows**: un desarrollador puede instalar el runtime con `setup_windows.ps1` y generar WAVs de prueba sin depender de servicios en la nube, útil para validar guiones y flujos antes de integrar un TTS en producción.
- **Accesibilidad y lectura de textos**: conversión de documentos o avisos en inglés a audio para usuarios con discapacidad visual, aprovechando la licencia Apache 2.0 que permite uso comercial y redistribución.
- **Generación de audios de prueba en CI/CD**: el smoke test de cuatro pasos (`smoke_test.py`) verifica instalación y formato WAV en pipelines, sin necesidad de evaluar calidad de voz, lo que permite detectar regresiones de entorno.
- **Evaluación comparativa de runtimes TTS**: investigadores pueden medir el impacto de BF16 frente a INT8 (`--lite`) y de `--offload` frente a modo por defecto en un mismo hardware, con la advertencia de que los WAV pueden diferir entre dispositivos por redondeo de kernels y RNG distinto.
- **Generación de voces para videojuegos o demos interactivas**: los seis tonos permiten variar la expresividad de un mismo personaje sin entrenar un modelo nuevo, siempre que el guion esté en inglés y las necesidades de latencia no sean estrictas (el modo CPU es 17-26 veces más lento que tiempo real en el hardware medido).
- **Investigación sobre cuantización de modelos TTS**: el checkpoint INT8 opcional sirve para estudiar la degradación de calidad frente a BF16 en un modelo acústico con vocoder FP32 fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible. Sí se documentan mediciones de rendimiento en CPU:

| Modo (Windows Server 2022, Xeon Platinum 8559C, 8 vCPU, 32 GB RAM, CPU only, prompt corto de 1,6 s de audio) | Working set pico | Commit privado pico | Tiempo de generación |
|---|---:|---:|---:|
| Exacto por defecto | 2,787 GB | 5,240 GB | 27,4 s |
| Exacto con `--offload` | 0,707 GB | 5,240 GB | 42,4 s |

Los WAV generados en ambos modos fueron idénticos byte a byte (SHA-256 `092e8187…3837`). Ninguno de los dos modos alcanzó tiempo real (17-26 veces más lento). Estas cifras corresponden a una VM y un prompt concretos y no deben interpretarse como límite de memoria para otras máquinas o pasajes más largos.

## Requisitos de hardware

- **VRAM/RAM estimada**: en modo exacto CPU, working set pico de 2,787 GB (por defecto) o 0,707 GB con `--offload`, con commit privado pico de 5,240 GB en ambos casos. Se recomienda mantener activa la página de intercambio de Windows.
- **GPU recomendadas**: NVIDIA Ampere o superior con soporte BF16 (por ejemplo A100, H100, RTX 30/40) usando el wheel CUDA 12.8 de PyTorch. En GPUs NVIDIA previas a BF16 (T4/Turing) debe usarse CPU para el modo exacto.
- **Apple Silicon**: modo exacto BF16 vía `--device mps` en macOS 14 o superior.
- **Consumer GPU**: no se documenta VRAM necesaria en GPU; el modelo cabe en CPU con 16 GB de RAM en Windows 11 (Core i7) usando `--device cpu --offload` y pasajes cortos.
- **Opciones de despliegue**: runtime propio `caramel_lite.py` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- **Latencia y throughput**: 27,4 s (por defecto) y 42,4 s (`--offload`) para 1,6 s de audio en el hardware medido; 17-26 veces más lento que tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para enfrentar NEXI-Caramel-2 con alternativas TTS como XTTS, Bark, Piper o Coqui TTS. Los únicos datos comparativos disponibles son internos al propio runtime (BF16 por defecto frente a `--offload` y frente al CLI original de MLX en Mac), ya recogidos en la sección de rendimiento.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-Caramel-2 | 1.100.845.632 | No disponible | Inglés | Apache 2.0 | Hugging Face (44 descargas, 0 likes) |
| Alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Solo inglés**: el modelo no soporta otros idiomas según los metadatos.
- **Dos voces fijas**: no hay clonación de voz ni voces adicionales; solo `caramel-2-female` y `caramel-2-male`.
- **Modo exacto no garantiza WAV idénticos entre dispositivos**: los kernels de backend redondean de forma distinta, el RNG con semilla del port PyTorch difiere del runtime MLX original y el backend de audio de escritorio puede cambiar la salida.
- **Modo INT8 con pérdida**: `--lite` degrada la calidad y no se activa automáticamente; debe solicitarse explícitamente.
- **Rendimiento lejos de tiempo real en CPU**: 17-26 veces más lento que tiempo real en el hardware medido, lo que limita su uso en aplicaciones interactivas sin GPU.
- **Pausas aproximadas**: los tokens `<p:200>`, `<p:500>` y `<p:900>` son sugerencias, no duraciones exactas.
- **Smoke test no evalúa calidad**: el test de cuatro pasos solo verifica instalación y formato WAV.
- **Dependencia de Python 3.12 x64 en Windows**: el script de instalación no instala Python ni drivers de GPU.
- **Riesgo de alucinación y sesgos**: no se documentan sesgos conocidos ni evaluaciones de fidelidad; al ser un TTS, el riesgo principal es de pronunciación incorrecta o entonación inadecuada, no de contenido inventado.
- **Licencia Apache 2.0**: permite uso comercial y redistribución, pero conviene verificar las condiciones del modelo base `naklecha/caramel-2` y del proyecto Cloudy.
- **Poca tracción**: 44 descargas y 0 likes en el Hub; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/NEXI-Caramel-2
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Proyecto original Caramel-2 (Cloudy): https://cloudy.so/caramel
- Descarga de Python para Windows: https://www.python.org/downloads/windows/
- Instalación de PyTorch: https://pytorch.org/get-started/locally/
