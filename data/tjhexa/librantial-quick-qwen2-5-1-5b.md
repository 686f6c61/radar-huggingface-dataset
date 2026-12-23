# tjhexa/librantial-quick-qwen2.5-1.5b

## Resumen

Librantial Quick (Qwen2.5-1.5B) es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen2.5-1.5B-Instruct por el estudio Coddit64 (tjhexa en Hugging Face) para el producto Librantial. Su tarea es concreta: dado un enunciado o afirmacion, devuelve exactamente 3 argumentos a favor y 3 en contra en un unico objeto JSON compacto, sin veredicto ni puntuacion agregada, con un tono equilibrado y caritativo (steelman).

El adaptador representa el 1,18 % de los parametros entrenables del modelo base y se distribuye en dos formatos: safetensors para la ruta PEFT/transformers y un GGUF Q4_K_M para llama.cpp. El modelo base Qwen2.5-1.5B-Instruct aporta una ventana de contexto de 32 768 tokens y soporte multilingue, aunque el adaptador esta entrenado y evaluado unicamente en ingles.

Es relevante como artefacto de investigacion sobre hasta donde puede llegar un fine-tune pequeno para imponer un formato y una postura editorial estrictos (JSON valido, conteos fijos, ausencia de citas inventadas), y donde falla un modelo de 1.5B en tareas de analisis argumentativo. El autor lo declara explicitamente como pieza educativa, no como el analista en produccion de librantial.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA r=16 sobre atencion y proyecciones |
| Parametros totales | 1,5 B en el modelo base; adaptador LoRA de 74 MB (1,18 % entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; el resto de cuantizaciones de llama.cpp no estan verificadas |
| Idiomas soportados | Ingles (el adaptador solo se entrena y evalua en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y QLoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion completa, RoPE y ventana de 32 768 tokens. El adaptador se aplica sobre las proyecciones de atencion y las capas lineales del bloque, con un 1,18 % de parametros entrenables respecto al base. El repo ocupa 2,1 GB e incluye tokenizer, plantilla ChatML en `chat_template.jinja` y configuracion de generacion.

El entrenamiento usa datos sinteticos generados para la tarea de argumentacion equilibrada (tags `argumentation` y `synthetic-data`), con un system prompt fijo que exige JSON sin markdown, 3 pros y 3 cons con identificadores `p1`-`p3` y `c1`-`c3`, titulos de 8 palabras o menos y descripciones de 2 a 4 frases y 80 palabras o menos. El autor menciona una rubrica de juez que premia la caridad argumentativa y penaliza la longitud y la confianza excesiva, aunque no se publican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo DPO o RLHF. Tampoco se detalla la configuracion de decodificacion especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto en ingles con formato JSON estricto: un objeto con `pros` y `cons`, sin texto previo ni bloques de codigo.
- Analisis argumentativo estructurado: exactamente 3 argumentos a favor y 3 en contra, con titulo y descripcion, sin veredicto ni puntuacion.
- Postura steelman: el prompt pide argumentar cada lado en su version mas fuerte y evitar caricaturas.
- Restriccion de evidencia: el prompt prohibe inventar estadisticas, estudios, fechas, citas o URL, con un flag mecanico por regex como salvaguarda parcial.
- Conversacion multi-turno heredada del base Qwen2.5-Instruct mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Analisis de afirmaciones en productos editoriales: el modelo recibe una afirmacion y devuelve el JSON de 3 pros y 3 cons para renderizarlo en una tabla de dos columnas, aprovechando el formato fijo y la ausencia de veredicto.
- Generacion de fichas de debate para educacion: en un aula o plataforma de argumentacion, se usa para producir material inicial equilibrado que los estudiantes deben criticar, con la ventaja de que el formato JSON se integra directamente en la interfaz.
- Prototipado de interfaces de "lectura tranquila": el JSON compacto sin markdown permite alimentar componentes de UI sin parseo fragil, util para validar el diseno de producto antes de invertir en un modelo mayor.
- Filtrado y moderacion de claims: en un pipeline de revision de contenido, el modelo puede etiquetar afirmaciones con sus contraargumentos principales para que un revisor humano priorice, aunque la calidad de un 1.5B limita el uso a triaje.
- Evaluacion comparativa de fine-tunes pequenos: como referencia reproducible para medir cuanto formato y postura puede absorber un LoRA de rango 16 sobre un base de 1.5B, util en investigacion sobre alineacion de estilo.
- Inferencia local en hardware modesto: el GGUF Q4_K_M permite ejecutar el analisis en un portatil o en un servidor sin GPU para demos y pruebas de concepto, con latencias bajas gracias al tamano del modelo.
- Generacion de datos sinteticos de argumentacion: el JSON resultante puede servir como semilla para entrenar o evaluar otros modelos en tareas de debate estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas propias de la tarea (por ejemplo, tasa de JSON valido o adherencia al conteo de 3+3) en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 74 MB y el base Qwen2.5-1.5B-Instruct en bf16 requiere aproximadamente 3,1 GB de VRAM; en GGUF Q4_K_M el conjunto ronda 1,0-1,2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 funcionan sin problema, aunque estas ultimas estan sobredimensionadas para un modelo de 1.5B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q4_K_M; transformers con PEFT para cargar el adaptador sobre el base; vLLM y TGI son posibles con el base mas el adaptador, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera una generacion de decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Librantial Quick (Qwen2.5-1.5B) | 1,5 B + LoRA r=16 | 32 768 | Analisis argumentativo 3+3 en JSON | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Chat e instrucciones generales | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | 128 000 | Chat e instrucciones generales | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 | Chat e instrucciones generales | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos base de tamano similar porque no se han identificado fine-tunes publicos equivalentes para la tarea concreta de pros y contras en JSON. Frente a ellos, Librantial Quick sacrifica generalidad a cambio de un formato y una postura muy especificos, y hereda la licencia Apache 2.0 del base.

## Limitaciones y advertencias

- El autor lo declara explicitamente como artefacto educativo y de investigacion, no como el analista en produccion de librantial.com.
- Modelo de 1.5B: la calidad del razonamiento argumentativo y la profundidad de los puntos generados son limitadas en comparacion con modelos de mayor tamano.
- Solo ingles: el adaptador no se entrena ni evalua en castellano ni en otros idiomas, aunque el base sea multilingue.
- Riesgo de alucinacion: la prohibicion de inventar estadisticas, estudios o citas se aplica a nivel de prompt y con un flag por regex, no es una garantia semantica.
- Riesgo de deriva del formato: no se publican metricas de tasa de JSON valido ni de adherencia exacta a 3 pros y 3 cons, por lo que en produccion convendria validar y reintentar.
- Sesgos: no se documenta analisis de sesgos del adaptador ni del dataset sintetico utilizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct mantiene su propia licencia Apache 2.0, compatible.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjhexa/librantial-quick-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Producto Librantial: https://librantial.com
- Estudio Coddit64: https://coddit64.com
- Blog de lanzamiento: https://coddit64.com/blog/librantial-fair-fight
