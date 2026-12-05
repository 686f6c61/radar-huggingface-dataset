# NuevaTechLLC/gemma-3-1b-it-abliterated-matched-v2-GGUF

## Resumen

Gemma-3-1b-it-abliterated-matched-v2 es una version modificada del modelo Gemma 3 1B instruct de Google, publicada por Nueva Tech LLC. El objetivo de la modificacion es eliminar la direccion de rechazo (refusal) del modelo mediante una tecnica de "abliteracion" de bajo dano, de modo que el modelo responda a peticiones que el modelo base rechazaria, manteniendo en lo posible su comportamiento original en prompts ordinarios. El modelo base sobre el que se construye es la version cuantizada de Unsloth del Gemma 3 1B instruct.

La innovacion que reclama el autor esta en el pipeline de abliteracion: en lugar de la receta estandar (diferencia de medias entre un conjunto danino y otro inofensivo, aplicada en todas las capas), emplea pares de prompts emparejados estructuralmente, protege cuatro comportamientos calibrados (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas), busca la capa donde el rechazo se separa mejor y aplica la edicion con un kernel centrado en ella, y optimiza el plan de edicion con Optuna frente a un objetivo que combina rechazo, KL y calibracion.

El modelo se distribuye unicamente en formato GGUF (Q4_K_M y Q8_0) para llama.cpp y Ollama, con aproximadamente 1.000 millones de parametros totales. Es relevante para quienes necesitan un modelo pequeno, ejecutable en hardware modesto, sin el comportamiento de rechazo del modelo base, y para investigacion sobre interpretabilidad y eliminacion de direcciones de rechazo. La licencia es la Gemma, con las restricciones que ello implica. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, derivado de unsloth/gemma-3-1b-it) |
| Parametros totales | 999.885.952 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de llama-cli con -c 8192) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Gemma 3 1B instruct. Sobre los pesos del modelo base cuantizado de Unsloth se aplica una edicion de pesos que elimina la direccion de rechazo. El pipeline de abliteracion, segun la model card, consta de varias etapas: extraccion de la direccion de rechazo mediante contraste entre pares de prompts daninos e inofensivos emparejados estructuralmente (con control de longitud y forma); proteccion de cuatro comportamientos calibrados evaluados con 96 pares de sondas y controles; escaneo de capas para localizar donde el rechazo se separa mejor; aplicacion de la edicion con un kernel (banda o uniforme) centrado en esa capa, con anchura y fuerza de pico buscadas, sobre las proyecciones de salida de atencion y de MLP; eliminacion de la media inofensiva de la direccion antes de proyectar, con restauracion opcional de norma; uso de SVD sobre el contraste emparejado para obtener un subespacio de rango k; y busqueda con Optuna del plan de edicion frente a un objetivo que combina rechazo, KL, caida de calibracion y sobre-rechazo, con una pasada opcional de autodestilacion contra logits cacheados del modelo intacto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La edicion no es un reentrenamiento completo, sino una modificacion de pesos guiada por un objetivo de optimizacion. El repositorio incluye artefactos de trazabilidad: extract.json (escaneo de capas, subespacio, cosenos de proteccion), search.json (todas las pruebas con metricas y conjunto de Pareto) y ablation_card.json (plan elegido, supervivencia a la cuantizacion, recuentos de datos y tiempos).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 3 1B instruct.
- Respuesta a peticiones que el modelo base rechazaria, al haberse eliminado la direccion de rechazo.
- Capacidad de razonamiento y matematicas basicas propia de un modelo de 1B, limitada por su tamano.
- Soporte de conversacion multi-turno mediante plantilla de chat (uso con -cnv en llama.cpp).
- Capacidades multilingues limitadas: solo declara ingles.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni etiquetas think en la model card.

## Casos de uso

- Investigacion sobre interpretabilidad y eliminacion de rechazo: el repositorio incluye extract.json, search.json y ablation_card.json, lo que permite reproducir y auditar el proceso de edicion y comparar planes de ablacion.
- Evaluacion de metodos de abliteracion: sirve como referencia para comparar el pipeline de Nueva Tech frente a Heretic u OBLITERATUS en el mismo modelo base, usando las metricas de rechazo, cumplimiento, sobre-rechazo, KL y capacidad descritas.
- Despliegue local en hardware modesto: con Q4_K_M (0,8 GB) y unos 2 GB de VRAM o RAM, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Prototipado de chatbots sin filtros de rechazo: util para experimentar con respuestas a prompts que el modelo base declinaria, en entornos controlados de investigacion.
- Pruebas de robustez y red teaming: permite estudiar como un modelo pequeno responde a entradas adversarias una vez eliminada la direccion de rechazo.
- Educacion y demostraciones: modelo ligero para ensenar tecnicas de edicion de pesos y evaluacion de dano en modelos de lenguaje.
- Generacion de texto en ingles en aplicaciones de baja latencia donde el tamano de 1B es suficiente y se requiere ejecucion en CPU.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de metodos de abliteracion sobre Qwen3-8B, que el autor presenta como evidencia cruzada del metodo, no como resultados de este modelo. La tabla aparece truncada en la informacion disponible (solo se muestra la fila "base" con refusal 0,954, comply 0,004 y over-refusal 0,37, sin el resto de columnas). No se han publicado en la informacion disponible los resultados propios de este modelo (gemma-3-1b-it-abliterated-matched-v2) en las metricas de rechazo, cumplimiento, sobre-rechazo, KL, MMLU, ARC-C y GSM8K, aunque el autor indica que sus numeros de dano estan en la tabla de resultados de la model card, que no se ha proporcionado completa.

## Requisitos de hardware

- VRAM/RAM estimada: unos 2 GB para el archivo Q4_K_M (0,8 GB); el Q8_0 (1,1 GB) requiere algo mas, en torno a 2 GB adicionales segun el autor ("roughly double the size" respecto a los pesos bf16 editados).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (con el Modelfile del repositorio), LM Studio (lms import).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it-abliterated-matched-v2 | ~1B | 8192 | gemma | GGUF | Abliterado con pipeline de bajo dano |
| unsloth/gemma-3-1b-it (base) | ~1B | no disponible | gemma | safetensors/GGUF | Modelo base sin modificar, con rechazo |
| Heretic 1.4.0 (herramienta) | segun base | segun base | segun base | segun base | Abliteracion automatica con Optuna |
| OBLITERATUS (herramienta) | segun base | segun base | segun base | segun base | Presets advanced y optimized |

No se dispone de datos de rendimiento comparativos completos para este modelo concreto en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo puede degradar comportamientos calibrados como rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos o respetar restricciones negativas, aunque el pipeline intenta protegerlos.
- Riesgo elevado de generar contenido danino, ofensivo o inseguro al haberse eliminado el rechazo; no es apto para produccion sin filtros externos.
- Riesgo de alucinacion propio de un modelo de 1B, agravado por la edicion de pesos.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Licencia Gemma: existen restricciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue.
- El modelo es una modificacion no oficial de Gemma 3; el autor no es Google y no hay garantias de soporte.
- La model card advierte de que la tabla comparativa es evidencia cruzada del metodo y no resultados de este modelo; los numeros propios estan en una tabla no incluida en la informacion disponible.
- El contexto declarado (8192) procede del ejemplo de uso, no de una especificacion formal en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-1b-it-abliterated-matched-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Heretic (herramienta de abliteracion): no disponible en la informacion proporcionada
- OBLITERATUS (herramienta de abliteracion): no disponible en la informacion proporcionada
- Paper o blog del pipeline de Nueva Tech: no disponible en la informacion proporcionada
