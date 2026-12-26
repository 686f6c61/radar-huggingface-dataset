# tahamajs/bert-block-transformer-hiba-sst2

## Resumen

`tahamajs/bert-block-transformer-hiba-sst2` es un checkpoint experimental de clasificación binaria de sentimiento (tarea SST-2 de GLUE) derivado de `bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `block_transformer_hiba` de la librería NeuralOps. Lo publica el autor individual tahamajs (Mohammad Taha Majlesi, vinculado a Hoosha AI) sobre una arquitectura BERT-Base de 110 millones de parámetros, con una ventana de contexto heredada de BERT (512 tokens) y licencia MIT.

Su interés es fundamentalmente metodológico: demuestra un protocolo de destilación de representaciones en caché (sin asignar VRAM al modelo profesor) y una serialización modular que solo almacena los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo el resto del modelo base desde `bert-base-uncased`. El resultado empírico publicado es, sin embargo, muy limitado: 50,92 % de exactitud en SST-2 frente al 91,63 % del profesor, es decir, un comportamiento cercano al azar en una tarea binaria, lo que lo hace inadecuado para uso en producción y relevante solo como artefacto de investigación sobre atención subcuadrática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `block_transformer_hiba` (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (modelo base `bert-base-uncased`); el repo solo almacena los parámetros de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se especifica ampliación en la model card) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + código remoto (`modeling_neuralops_bert.py`) que inicializa los pesos congelados del base desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza la atención multi-cabeza softmax cuadrática por el mecanismo `block_transformer_hiba`, cuya complejidad operativa efectiva se declara como O(N) u O(N log N). Los pesos base permanecen congelados y el repositorio solo distribuye los tensores de atención entrenados más la cabeza de clasificación, que el código remoto aplica en tiempo de carga.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation en dos fases: alineación de subespacios ocultos (fase 1) y destilación por divergencia KL sobre logits más entropía cruzada de la tarea (fase 2), con las representaciones del profesor precalculadas fuera de línea para no ocupar VRAM. Según la model card, se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) durante 47,3 s, con 235 pasos de optimización, 40 738,1 tokens/s de rendimiento efectivo y un pico de 8 487 MB de VRAM. El dataset de evaluación y ajuste es la partición de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Ejecución como `TextClassificationPipeline` de Hugging Face con `trust_remote_code=True`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- Sin soporte documentado de tool calling, function calling ni flujos de agentes.
- Monolingüe: únicamente inglés.
- No se documentan modos especiales (thinking, audio u otros).

## Casos de uso

- Evaluación de mecanismos de atención subcuadrática: el checkpoint sirve para reproducir y comparar el comportamiento de `block_transformer_hiba` frente a la atención softmax estándar en una tarea controlada de GLUE.
- Investigación en destilación de representaciones: el protocolo con caché offline permite estudiar alineación de subespacios y destilación KL sin necesidad de un profesor residente en memoria.
- Análisis de eficiencia de serialización modular: útil para medir el coste de distribuir únicamente pesos de atención (~55 MB) frente a re-publicar el modelo completo (~450 MB).
- Docencia y reproducción de experimentos: el ajuste completo se ejecuta en 47,3 s en una RTX 3090, lo que lo hace apto como ejemplo didáctico de sustitución de bloques de atención.
- Pruebas de integración de librerías: sirve como caso de prueba para el código remoto en `AutoModelForSequenceClassification` y para la API del hub de NeuralOps.
- No es adecuado para análisis de sentimiento real en producción: con un 50,92 % de exactitud en SST-2 (prácticamente aleatoria en una tarea binaria), cualquier aplicación práctica de clasificación debería usar el profesor `bert-base-uncased` con 91,63 %.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de SST-2 (872 muestras binarias), tal como la publica la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion | Modelo destilado |
|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 50,92 % | 50,92 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7219 |
| Delta de exactitud | — | — | +0,00 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: el repo descarga ~55 MB, pero el modelo completo requiere cargar `bert-base-uncased` congelado; se puede ejecutar holgadamente en cualquier GPU con 2-4 GB de VRAM disponible.
- GPU recomendadas: cualquiera desde una GPU consumer modesta; no hay requisitos específicos más allá del soporte de FP16.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM (por ejemplo, GTX 1650 en adelante, RTX 3050, RTX 4090).
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` (vía estándar documentada) y la librería propietaria `neuralops`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y probablemente la mayoría no funcione sin adaptar el código remoto.
- Latencia y throughput: no se publican mediciones de inferencia; sí datos de entrenamiento (40 738,1 tokens/s en una RTX 3090, 47,3 s de ajuste).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-block-transformer-hiba-sst2` | 110 M (11 M redistribuidos) | 512 | 50,92 % | MIT | Hugging Face, 38 descargas, 0 likes |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (en esta evaluación) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, referencia estándar para SST-2 |

El modelo es comparable en tamaño al BERT-Base original, pero con una exactitud muy inferior; las alternativas producidas están ampliamente adoptadas y documentadas.

## Limitaciones y advertencias

- El rendimiento publicado (50,92 % de exactitud en una tarea binaria) equivale estadísticamente a una predicción aleatoria: el checkpoint no está funcionalmente entrenado para la tarea.
- La entropía cruzada post-destilación (0,7219) es superior a la del profesor (0,2428), lo que confirma que la destilación no convergió a una solución útil.
- La model card describe el estado como "Subquadratic Probe" y reconoce que el estudiante pre-KD no estaba calibrado; la transparencia de los números es baja.
- Requiere `trust_remote_code=True`, es decir, ejecución de código Python remoto de un autor individual: riesgo de seguridad y de mantenimiento en entornos de producción.
- La carga depende de descargar `bert-base-uncased` desde Hugging Face, por lo que no es autónomo.
- Licencia MIT en el repo, pero el modelo base está sujeto a su propia licencia Apache 2.0; conviene revisar ambas condiciones antes de un uso comercial.
- Solo inglés y contexto de 512 tokens; sin variantes cuantizadas.
- Autoría y procedencia parcialmente inconsistentes: la model card cita tanto el repositorio `tahamajs/NeuralOps` como la organización Hoosha AI, con citas solapadas.
- No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-block-transformer-hiba-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Licencia MIT referenciada: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
