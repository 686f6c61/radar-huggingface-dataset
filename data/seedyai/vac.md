# Seedyai/Vac

## Resumen
VAC es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Seedyai, con una arquitectura de aproximadamente 9,91 millones de parámetros que genera audio a 24 kHz con cuatro voces predefinidas (`af_heart`, `af_bella`, `am_echo` y `bm_george`). El modelo se entrenó desde inicialización aleatoria y se distribuye como un paquete final orientado exclusivamente a inferencia, con dos grafos ONNX, pesos PyTorch recortados y una demo local basada en FastAPI.

Su relevancia radica en el tamaño tan reducido y en el rendimiento en CPU: el grafo fp32 ocupa 44,2 MB y el grafo int8 con cuantización weight-only ocupa 10,8 MB, manteniendo métricas de calidad perceptuales cercanas a las de modelos mucho mayores como Kokoro-82M. La inferencia en ONNX Runtime con 2 hilos de CPU alcanza entre 4 y 5 veces tiempo real en fp32 y en int8 (con valores de EVA metric superiores a 3,8 en varias voces), mientras que en GPU T4 con PyTorch fp32 y batch 1 supera ampliamente el tiempo real (39-48x sobre tiempo real), lo que lo convierte en una opción viable para despliegues en dispositivos con recursos limitados.

La versión aquí descrita es VAC 1.0 (4 voces). El autor ha publicado además VAC-2.0 con 8 voces. El modelo está liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta para TTS (familia Kokoro-style), entrenada desde cero |
| Parametros totales | 9,91M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y int8 (weight-only) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos) y PyTorch (pesos recortados) |

## Arquitectura y entrenamiento
VAC es una red extremadamente compacta de 9,91 millones de parámetros entrenada completamente desde inicialización aleatoria. No se trata de un modelo Transformer generativo convencional sino de un sistema de TTS que mapea texto a una representación intermedia y de ahí a una forma de onda de audio a 24 kHz y un vocabulario/espacio de texto definido por el autor. La identidad de las voces se controla mediante una tabla de estilos (style table) de filas por voz, con entradas de estilo `voice_id` de 0 a 3, permitiendo que una única red soporte cuatro timbres distintos.

La inferencia se articula en dos grafos ONNX: un grafo de texto/fonemas y un decodificador de audio (VAC decoder). El sistema incluye un filtro de fase "locked33" integrado en el grafo ONNX, de modo que el grafo completo acepta tres entradas simples (`input_ids`, `speed`, `voice_id`) y produce una forma de onda de 24 kHz. El autor ha documentado el entrenamiento como "from scratch" y no se proporcionan detalles sobre el número exacto de tokens de audio, la composición del dataset, o si se utilizaron técnicas de RLHF/DPO. La cuantización int8 es weight-only y mantiene métricas perceptuales equivalentes a fp32, con la salvedad de que la duración de salida puede desviarse hasta ~100 ms en un subconjunto de entradas.

## Capacidades
- Síntesis de voz en inglés a partir de texto, con salida a 24 kHz.
- Cuatro voces predefinidas en un único modelo: `af_heart` (femenina EE. UU.), `af_bella` (femenina EE. UU.), `am_echo` (masculina EE. UU.) y `bm_george` (masculina británica).
- Control de velocidad de habla mediante el parámetro `speed`.
- Inferencia en CPU mediante ONNX Runtime con 2 hilos (4-5x tiempo real) y en GPU (T4) con PyTorch fp32 (39-48x tiempo real a batch 1).
- Dos precisiones disponibles: fp32 (44,2 MB) e int8 weight-only (10,8 MB), con métricas perceptuales equivalentes.
- Demo web autocontenida con FastAPI, UI HTML/CSS/JS, generación completa de clips y streaming fragmentado (chunked) en vivo.
- No soporta tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada, matemáticas ni generación de código.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Audiolibros y narración en inglés: el modelo puede generar clips de 11-13 segundos por pasaje con UTMOS medio de 3,971 y WER del 4,01-4,47%, lo que resulta adecuado para producción de audio narrado sin dependencia de servicios en la nube.
- Sistemas de accesibilidad: integración en lectores de pantalla o interfaces para personas con discapacidad visual, donde la inferencia en CPU a 4-5x tiempo real permite uso en tiempo real en portátiles y dispositivos de recursos modestos sin GPU.
- Asistentes de voz para dispositivos embebidos: el grafo int8 de 10,8 MB cabe en memoria de microcontroladores o SBCs (Raspberry Pi, etc.), lo que lo hace adecuado para altavoces inteligentes con respuestas en inglés y cuatro roles de voz diferenciados.
- Generación de locuciones para vídeos y contenidos en inglés: los cuatro timbres (dos femeninos, dos masculinos, con acentos EE. UU. y británico) permiten narrar contenidos con múltiples personajes o segmentos.
- Integración en pipelines de datos y agentes: al ser ONNX y tener una interfaz simple (`input_ids`, `speed`, `voice_id`), puede integrarse en flujos automatizados de generación de audio sin requerir GPU.
- Educación y e-learning: síntesis de lecciones en inglés con varias voces para actividades de escucha o generación de materiales didácticos bajo licencia Apache 2.0 sin restricciones comerciales.
- Investigación y evaluación de TTS: base ligera para experimentos de cuantización (fp32 vs int8), comparación de métricas (UTMOS, WER, speaker cosine) y experimentación con tablas de estilos de voz.

## Benchmarks y rendimiento
Los resultados publicados por el autor están en la model card:

| Voz | UTMOS (n=100) | WER | Speaker cos |
|---|---:|---:|---:|
| `af_heart` | 4,350 | 4,01% | 0,9848 |
| `af_bella` | 3,928 | 4,13% | 0,9799 |
| `am_echo` | 3,965 | 4,07% | 0,9820 |
| `bm_george` | 3,641 | 4,47% | 0,9787 |
| Media | 3,971 | 4,17% | 0,981 |

Resultados en ONNX Runtime (CPU, 2 hilos, n=50 por voz):

| Voz | UTMOS fp32 | UTMOS int8 | WER fp32 | WER int8 | Velocidad fp32 | Velocidad int8 |
|---|---:|---:|---:|---:|---:|---:|
| `af_heart` | 4,329 | 4,330 | 3,6% | 3,7% | 4,0x | 4,9x |
| `af_bella` | 3,954 | 3,954 | 3,1% | 3,2% | 5,0x | 4,9x |
| `am_echo` | 3,804 | 3,808 | 3,6% | 4,2% | 5,1x | 4,8x |
| `bm_george` | 3,519 | 3,527 | 4,2% | 4,4% | 4,9x | 4,8x |

La comparación directa con Kokoro-82M indicada por el autor es: UTMOS medio 3,971 para VAC frente a 4,370 de Kokoro-82M (n=100 por voz). El WER se midió con Whisper-base y el speaker cosine con WavLM-base-plus-sv (x-vector) frente a Kokoro-82M. El checkpoint está separado en dos grafos ONNX (texto y decodificador) de 44,22 MB (fp32) y 10,81 MB (int8).

## Requisitos de hardware
- VRAM estimada: al ser un modelo de 9,91M parámetros (44,2 MB en fp32), en fp16 o fp32 requiere muy poca memoria; en la práctica es apto para ejecución en CPU sin GPU. En int8 (~10,8 MB), incluso modelos con menos de 1 GB de RAM pueden ejecutarlo.
- GPU recomendadas: no requiere GPU. Cualquier GPU (T4, RTX 4090, A100, H100) puede ejecutarlo con PyTorch fp32 para acelerar la síntesis (medido: 39-48x tiempo real en T4 con batch 1).
- En GPU de consumo (RTX 4090, RTX 3090, RTX 3060, etc.) el modelo cabe con holgura y con PyTorch fp32 obtiene latencia muy inferior al tiempo real.
- En CPU: ONNX Runtime con 2 hilos alcanza 4-5x tiempo real en fp32 y en int8.
- Opciones de despliegue: ONNX Runtime (fp32 e int8, CPU/GPU), PyTorch (fp32), FastAPI (demo incluida con el repo). No se documentan en la información disponible soportes específicos de vLLM, llama.cpp u Ollama (este último está orientado a LLM, no a TTS).
- Latencia y throughput: en ONNX Runtime CPU 2 hilos, 4-5x tiempo real; en T4 con PyTorch fp32, 39-48x tiempo real (batch 1). No se han publicado latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UTMOS medio (n=100) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| VAC (Seedyai) | 9,91M | No disponible | 3,971 | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| Kokoro-82M | 82M | No disponible | 4,370 | Apache 2.0 (según el autor, a confirmar) | Hugging Face |
| VAC-2.0 (Seedyai) | No disponible | No disponible | No disponible | No disponible | Hugging Face (8 voces) |

## Limitaciones y advertencias
- Solo soporta inglés; no hay datos de soporte multilingüe.
- La calidad de voz es inferior a Kokoro-82M según los propios datos del autor (UTMOS medio 3,971 frente a 4,370).
- Voice speaker cosine de 0,979-0,985 frente a Kokoro-82M implica que la similitud de timbre no es perfecta.
- Con la cuantización int8 la duración de salida puede variar hasta ~100 ms en un subconjunto de entradas; conviene validar en producción.
- El modelo puede alucinar o producir errores en la pronunciación de nombres propios o texto fuera de dominio; el WER medido via Whisper-base es del 3,1-4,4%, pero se trata de una métrica de reconocimiento y no de inteligibilidad real.
- Al estar entrenado desde cero con detalles de dataset no publicados, existe riesgo de sesgos desconocidos en el timbre, la prosodia y el acento.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del autor y las dependencias (por ejemplo, los checkpoints PyTorch y ONNX) antes de su integración en producción.
- No cuenta con capacidades de razonamiento, tool calling, agentes ni modalidades adicionales (visión/audio de entrada).
- No se dispone de información sobre número exacto de tokens de audio, composición del dataset ni técnicas de RLHF/DPO.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Seedyai/Vac
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Seedyai/Vac-TTS-Demo
- VAC-2.0 (8 voces): https://huggingface.co/Seedyai/Vac-2.0
- Modelo relacionado Kokoro-82M (referencia de comparación): no se ha incluido enlace directo en la información disponible.
