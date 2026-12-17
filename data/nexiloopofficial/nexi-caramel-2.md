# nexiloopofficial/NEXI-Caramel-2

## Resumen

NEXI-Caramel-2 es un runtime portable en PyTorch del modelo de síntesis de voz Caramel-2 desarrollado por Cloudy (publicado originalmente por naklecha en Hugging Face). No es un modelo nuevo: es un port que reproduce fielmente los pesos acústicos originales en BF16, el acondicionamiento de voz y el vocoder FP32, con el objetivo de hacer Caramel-2 ejecutable en Windows, Linux y macOS sin depender del runtime original MLX de Apple Silicon.

El modelo resuelve la síntesis de voz en inglés con dos voces predefinidas (`caramel-2-female` y `caramel-2-male`), seis tonos (`normal`, `thinking`, `happy`, `excited`, `serious`, `shout`) y tokens de pausa (`<p:200>`, `<p:500>`, `<p:900>`). Su relevancia radica en que ofrece un modo exacto sin pérdida (BF16) con gestión agresiva de memoria (memory-mapping de proyecciones y KV cache dimensionada al prompt) y un modo opcional `--lite` con cuantización int8 para reducir el uso de RAM.

El repositorio ocupa 3,5 GB e incluye los pesos originales (2.390.171.130 bytes) más un checkpoint int8 opcional de 1.135.703.400 bytes. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz basado en flujo, con vocoder FP32 separado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (síntesis por utterance completa; KV cache dimensionada al prompt y al límite de generación) |
| Tipos de cuantización | BF16 (modo exacto, por defecto) e int8 (modo `--lite`, opcional y con pérdida) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`; `lite/model-int8.safetensors` como opcional) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Caramel-2 más allá de que se trata de un sistema de text-to-speech con pesos acústicos en BF16, un módulo de acondicionamiento de voz y un vocoder en FP32 que decodifica la utterance completa para preservar la numerica de referencia. El runtime emplea 16 pasos de flujo por defecto y permite selección best-of-N (por defecto best-of-one; `--best-of 4` reproduce el comportamiento del CLI original).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable de este repositorio es de ingeniería de inferencia: memory-mapping de las proyecciones fuente BF16 con fusión bajo demanda (sin mantener una copia fusionada del tamaño del modelo), KV cache dimensionada al prompt, offload opcional en CPU Linux que expulsa páginas mapeadas tras cada proyección, y un modo int8 opcional que comparte configuración, voces, vocoder y tokenizador con los pesos raíz. El puerto usa un RNG con semilla distinta al runtime MLX original, por lo que la salida no es bit-a-bit idéntica entre plataformas.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con dos voces: `caramel-2-female` y `caramel-2-male`.
- Control de tono mediante `--tone`: `normal`, `thinking`, `happy`, `excited`, `serious` y `shout`.
- Inserción de pausas mediante tokens `<p:200>`, `<p:500>` y `<p:900>` (son sugerencias, no duraciones exactas).
- Generación de WAV reproducible en local sin conexión a internet tras la instalación.
- Ejecución en CPU (modo exacto de referencia), CUDA con GPU Ampere o superior compatible con BF16, y MPS en Apple Silicon con macOS 14 o superior.
- Modo `--lite` con pesos int8 para reducir el uso de RAM (con pérdida de calidad, no se activa automáticamente).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del inglés.

## Casos de uso

- Audiolibros y narración automatizada: el modelo sintetiza utterances completas en inglés con control de tono y pausas, adecuado para generar capítulos narrados con una voz consistente (`caramel-2-female` o `caramel-2-male`) y ajustar la expresividad por sección con `--tone`.
- Generación de avisos y locuciones para aplicaciones de escritorio en Windows: el script `setup_windows.ps1` instala el runtime con Python 3.12 x64 y permite invocar `caramel_lite.py` desde PowerShell para producir WAV locales sin dependencias en la nube.
- Prototipado de asistentes de voz en entornos sin GPU: el modo exacto en CPU funciona con un pico de RSS de generación de aproximadamente 3,1 GiB para prompts de 5 palabras (3,2 GiB para 32 palabras), lo que permite desarrollar en portátiles o servidores sin acelerador.
- Integración en pipelines de producción con GPU NVIDIA: en GPUs Ampere o superiores con soporte BF16 se puede usar `--device cuda` para acelerar la síntesis manteniendo el modo exacto, útil para generar lotes de locuciones en servicios de contenido.
- Despliegue con restricciones de memoria: el modo `--lite` con pesos int8 (1,1 GB adicionales) y el `--offload` en CPU Linux (que reduce el pico de generación a aproximadamente 1,4 GiB para prompts de 5 palabras) permiten ejecutar el modelo en máquinas con RAM limitada.
- Evaluación comparativa de runtimes TTS: el repositorio incluye un smoke test de 4 pasos de flujo que verifica instalación y formato WAV, útil para validar entornos antes de desplegar el modo exacto de 16 pasos.
- Generación de contenido accesible: la combinación de dos voces y seis tonos permite producir material de audio para personas con discapacidad visual o para sistemas de lectura en pantalla con control de énfasis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible. Sí se publican mediciones de memoria y tiempo de inferencia en modo exacto frente a una referencia BF16 en PyTorch, sobre Linux CPU (Xeon Platinum 8259CL, PyTorch 2.16.0+cpu, un hilo, semilla 697, 16 pasos de flujo, best-of-one):

| Runtime | Prompt | Pico RSS carga | Pico RSS generación | Tiempo de generación |
|---|---|---:|---:|---:|
| Referencia BF16 simple | 5 palabras | 2.936,6 MiB | 3.870,0 MiB | 81,68 s |
| Exacto | 5 palabras | 696,5 MiB | 3.111,0 MiB | 97,98 s |
| Exacto, offload Linux | 5 palabras | 697,5 MiB | 1.412,2 MiB | 99,69 s |
| Referencia BF16 simple | 32 palabras | 2.917,8 MiB | 4.210,8 MiB | 486,02 s |
| Exacto | 32 palabras | 696,5 MiB | 3.247,8 MiB | 456,52 s |

## Requisitos de hardware

- VRAM/RAM estimada: el modo exacto en CPU requiere aproximadamente 696 MiB de pico en carga y entre 3,1 y 3,2 GiB de pico durante la generación (prompts de 5 a 32 palabras). Con `--offload` en CPU Linux el pico de generación baja a aproximadamente 1,4 GiB para 5 palabras.
- GPU recomendadas: NVIDIA Ampere o superior con soporte BF16 para `--device cuda`; Apple Silicon con macOS 14 o superior para `--device mps`. En GPUs NVIDIA T4/Turing o anteriores a BF16 se recomienda usar CPU en modo exacto.
- Cabe en GPU de consumo: no se especifican requisitos de VRAM para CUDA en la información disponible; el tamaño del repositorio (3,5 GB) sugiere que una GPU con al menos 4-6 GB de VRAM podría alojar los pesos BF16, pero no hay confirmación.
- Opciones de despliegue: runtime propio en PyTorch (`caramel_lite.py`, `smoke_test.py`, `setup_windows.ps1`), con soporte para CPU, CUDA y MPS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU Xeon Platinum 8259CL con un hilo, 81,68 s (referencia) o 97,98 s (exacto) para un prompt de 5 palabras; 486,02 s (referencia) o 456,52 s (exacto) para 32 palabras. No hay datos de latencia en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base es `naklecha/caramel-2` (revisión `c9d3330b16626cbbf49339387c67386326aed792`), del que este repositorio es un port de inferencia; no se incluyen datos de otros sistemas TTS para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El modo exacto no garantiza WAV idénticos entre dispositivos: los kernels del backend redondean de forma distinta, el RNG con semilla difiere del runtime MLX original y el backend de audio de escritorio puede variar.
- El modo `--lite` (int8) es con pérdida y no se selecciona automáticamente; hay que activarlo explícitamente con `--lite`.
- Los tokens de pausa (`<p:200>`, `<p:500>`, `<p:900>`) son sugerencias, no duraciones exactas.
- El smoke test de 4 pasos de flujo solo verifica instalación y formato WAV, no la calidad del habla; para calidad real se usan los 16 pasos por defecto.
- El script de instalación de Windows no instala Python ni los drivers de GPU; requiere Python 3.12 x64 y el lanzador `py`.
- El `--offload` en CPU Linux no elimina la caché de ficheros del sistema operativo, solo expulsa páginas mapeadas del proceso.
- Solo se ha probado Linux CPU en el repositorio; Windows y macOS se documentan pero no se confirma su validación completa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `naklecha/caramel-2` y del proyecto original de Cloudy.
- No hay datos publicados sobre sesgos, tasa de alucinación (en TTS, errores de pronunciación) ni evaluación de calidad subjetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexiloopofficial/NEXI-Caramel-2
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Proyecto original de Cloudy: https://cloudy.so/caramel
- Descarga de PyTorch: https://pytorch.org/get-started/locally/
- Descarga de Python para Windows: https://www.python.org/downloads/windows/
