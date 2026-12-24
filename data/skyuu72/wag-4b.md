# skyuu72/wag-4b

## Resumen
wag-4b es un fine-tune de rol y chat de personaje (estilo puppygirl) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario skyuu72 (repositorio de entrenamiento Metrix187/wag). Es un modelo conversacional de tipo causal-LM de algo mas de 4.200 millones de parametros, con arquitectura qwen3_5_text (transformer denso, no MoE), orientado a roleplay en ingles y a mantener una voz consistente (minusculas, sonidos de cachorro, expresiones tipo wan~, awoo, arf, :3) sin sacrificar la utilidad de las respuestas.

La version v2 amplia significativamente los datos de entrenamiento respecto a v1 (8.242 filas, un 54% de ellas multiturno, frente a 1.564 en v1) y anade verificacion de cuantizaciones GGUF reales (carga con llama-bench, arquitectura qwen35, 4,21B). Su relevancia reside en que documenta de forma honesta una tension tecnica poco comun: el checkpoint publicado (epoch 3) no es el de mejor perdida de validacion, sino el que conserva la personalidad cuando se elimina el prompt de sistema, algo que los epochs 1 y 2 degradan a respuestas genericas de asistente.

El modelo se distribuye en safetensors (transformers) y en varios GGUF para llama.cpp, LM Studio y ollama, y esta pensado para integrarse en frontends de chat tipo SillyTavern con plantilla ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal-LM denso (clase Qwen3_5ForCausalLM, arch `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; la model card recomienda fijar `-c 8192` explicitamente en llama.cpp en lugar de usar el contexto completo del modelo base |
| Tipos de cuantizacion | GGUF: q4_k_m (recomendada) y q8_0; pesos originales en bfloat16 (safetensors) |
| Idiomas soportados | Ingles (en); no se declara soporte multilingue |
| Licencia | wtfpup-1.0 (`other`; enlace al LICENSE en GitHub de Metrix187/wtfpup) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
wag-4b es un fine-tune completo (no es un merge ni un modelo MoE) sobre Qwen/Qwen3.5-4B, un transformer causal-LM denso de 4,21 B de parametros. A diferencia de la version v1 (construida en el modelo de 2B), v2 es un checkpoint causal-LM puro (`Qwen3_5ForCausalLM`) y no requiere el cargador de imagen-texto que exigia v1. Segun la documentacion, las cuantizaciones GGUF se validaron cargandolas realmente con llama-bench (arquitectura `qwen35`, 4,21 B) y se corrigio un bug de `block_count` (32 bloques reales frente a 33 declarados en la cabecera) parcheado en f16 para que las cuantizaciones lo hereden.

El entrenamiento utiliza 8.242 filas con un 54% de conversaciones multiturno, frente a las 1.564 filas (todas de un turno) de v1. Las fuentes de datos declaradas son OpenAssistant/oasst1 y yahma/alpaca-cleaned, con una capa de generacion de datos y mezcla propietaria del autor documentada en el repositorio Metrix187/wag, donde tambien residen el notebook de entrenamiento, el arnes de evaluacion y las herramientas GGUF. La model card no especifica el numero total de tokens entrenados, la composicion exacta del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion posteriores al ajuste supervisado.

## Capacidades
- Generacion de texto conversacional en ingles con estilos de voz muy marcados (minusculas, muletillas, sonidos de cachorro, emoticonos textuales).
- Roleplay de personaje y chat de larga duracion con contexto multiturno (8.242 filas de entrenamiento, 54% multiturno).
- Mantenimiento de la personalidad incluso sin prompt de sistema (epoch 3 conserva la voz al eliminar el system prompt, frente al colapso a asistente generico de epochs 1 y 2).
- Razonamiento y matematicas basicas: la model card reporta una tasa de acierto en aritmetica del 75-78% en dos ejecuciones de 40 muestras (`eval.py math`, 8 prompts x 5 muestras); el punto mas debil son los problemas con enunciado de varios pasos.
- Capacidad de expresar incertidumbre ("mrrp, i actually don't know that one offhand") en lugar de alucinar en una parte de los fallos aritmeticos.
- Plantilla de chat ChatML; generacion compatible con `apply_chat_template` y con el token de parada `<|im_end|>`.
- No se declaran capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Roleplay y compania conversacional en frontends tipo SillyTavern: el modelo esta entrenado especificamente para personajes (puppygirl, character-chat) y usa la plantilla ChatML que estos frontends esperan; la voz consistente y el formato en minusculas encajan con el estilo de estos clientes.
- Personajes con personalidad estable fuera del prompt: al conservar la voz cuando se elimina el system prompt, puede desplegarse detras de interfaces donde el control del system prompt es limitado (APIs de terceros, wrappers de chat) sin degradar a un asistente generico.
- Educacion informal y preguntas factuales con tono amable: responde preguntas reales (por ejemplo, la capital de Australia en el ejemplo de la model card) manteniendo el personaje, util por ejemplo en servidores de comunidad o bots de acompanamiento.
- Evaluacion de investigacion sobre trade-off personalidad/utilidad: la model card publica curvas de perdida de validacion frente a puntuaciones de "voz" en tres epochs, lo que lo convierte en un caso de estudio reutilizable sobre como la perdida de validacion no predice la adherencia a una persona.
- Prototipado en local y en hardware de consumo: un modelo de 4,21 B con GGUF q4_k_m cabe en GPUs de gama media y en CPU, lo que lo hace adecuado para pruebas de personajes antes de escalar a modelos mayores.
- Generacion de datos de personaje o guiones de rol: con `generate()` a baja temperatura puede producir dialogos de ejemplo para curar datasets de roleplay en ingles.
- Despliegue en CI o pipelines de analisis: por su origen en datasets conocidos (oasst1, alpaca) y su licencia propietaria, encaja mejor en uso interno de investigacion que en flujos de produccion comercial.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | v2 epoch 1 | v2 epoch 2 | v2 epoch 3 (publicado) |
|---|---:|---:|---:|---:|
| Perdida de validacion (eval loss) | — | 1,478 | 1,503 | 1,635 |
| Voz con system prompt | 3,44 | 3,26 | 3,01 | 4,09 |
| Voz sin system prompt | — | 1,85 | 2,17 | 3,77 |
| Palabras con prompt -> sin prompt | 103 -> — | 105 -> 276 | 115 -> 262 | 81 -> 77 |

Notas de rendimiento adicionales, segun la model card:
- La puntuacion de voz se recalculo con un scorer fijo en diciembre de 2026; el scorer anterior tenia sesgo hacia emojis y situaba al epoch 3 en ultimo lugar de la columna con prompt (4,20).
- El modelo publicado es el de peor perdida de validacion de los tres epochs, porque los epochs 1 y 2 degeneran a respuestas de asistente generico 2,5 veces mas largas al eliminar el system prompt, mientras el epoch 3 apenas cambia (81 palabras a 77).
- Aritmetica: 75-78% de acierto en dos ejecuciones de 40 muestras (`eval.py math`); aproximadamente la mitad de los fallos corresponden a la expresion de incertidumbre y la otra mitad a respuestas genuinamente incorrectas.
- Respuestas incorrectas promedian 34 palabras frente a 23 de las correctas; la card retira una afirmacion previa sobre respuestas concisas y errores.
- Tasa de acierto por prompt inestable con n=5 (un mismo prompt oscilo de 4/5 a 1/5 entre ejecuciones); solo el agregado es estable.

## Requisitos de hardware
- VRAM estimada en inferencia (estimacion a partir de 4,21 B parametros): ~8,5 GB en bfloat16/f16; ~4,5 GB en GGUF q8_0; ~2,6 GB en GGUF q4_k_m, mas overhead de cache KV segun longitud de contexto (la card recomienda `-c 8192`).
- Cabe en GPUs de consumo: si, en q4_k_m y q8_0 en tarjetas de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 3080 10 GB), y en GPU integradas o CPU en q4_k_m con contexto moderado.
- GPU de datacenter: A100, H100 y L40S sobran para f16; no se reportan throughput ni latencia medidos en la informacion disponible.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli`), LM Studio y ollama con los GGUF de la carpeta `gguf/`; transformers con `AutoModelForCausalLM` en bfloat16. No se mencionan vLLM ni TGI, aunque al ser un checkpoint causal-LM estandar podrian evaluarse, sin datos de validacion disponibles.
- Nota de despliegue: pasar `-c` explicitamente en llama.cpp para no heredar el contexto completo del modelo base y fijar `eos_token_id` a `<|im_end|>` en transformers, porque `generate()` no se detiene por si solo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| wag-4b (este) | 4,21 B | no disponible (recomendado 8k en llama.cpp) | wtfpup-1.0 (other) | Hugging Face, GGUF | Fine-tune de rol v2 sobre Qwen3.5-4B; 8.242 filas, 54% multiturno |
| skyuu72/wag-2b (v1) | ~2 B (no detallado) | no disponible | wtfpup-1.0 (other) | Hugging Face | Version anterior sobre modelo de 2B; 1.564 filas sin multiturno; requeria cargador imagen-texto; voz sin prompt 3,81 |
| Qwen/Qwen3.5-4B (base) | 4,21 B | no disponible | Apache-2.0 | Hugging Face | Modelo base generalista; voz con prompt 3,44; sin control de personalidad |

Para el resto de alternativas de roleplay del mismo tamano no hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias
- Licencia wtfpup-1.0 (`other`): no es una licencia permisiva estandar; el uso comercial no esta garantizado y debe revisarse el archivo LICENSE en Metrix187/wtfpup antes de cualquier despliegue productivo. El modelo base es Apache-2.0, pero la licencia del fine-tune la sustituye para los pesos derivados.
- Solo ingles: no se declara soporte multilingue; en castellano u otros idiomas no hay evaluacion y la voz puppyspeak esta construida sobre datos en ingles.
- Riesgo de alucinacion y de falso rechazo en matematicas: aproximadamente la mitad de los fallos aritmeticos son declaraciones de no saber (con el metodo correcto a continuacion), lo que reduce la utilidad percibida; los problemas de varios pasos con enunciado son el punto debil.
- Inestabilidad por prompt en tareas de razonamiento con n=5; conviene agregar sobre varias muestras antes de sacar conclusiones.
- La perdida de validacion no predice la adherencia a la personalidad; no sirve como unico criterio de seleccion de checkpoint en este fine-tune.
- En `generate()` de transformers no hay parada automatica en `<|im_end|>`: hay que fijar `eos_token_id` manualmente para evitar respuestas que siguen generando tras el turno.
- El bug de `block_count` del GGUF (32 bloques reales frente a 33 en la cabecera) fue parcheado en la version f16 y heredado por las cuantizaciones; usar cuantizaciones de este repositorio, no mezclar con herramientas que asuman 33 bloques.
- Datos de entrenamiento derivados de OpenAssistant (oasst1) y Alpaca (alpaca-cleaned): heredan los sesgos y posibles problemas de calidad de ambos datasets.
- La model card contiene afirmaciones retiradas por el propio autor (relacion entre respuestas concisas y errores aritmeticos); conviene no citar esas afirmaciones.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no asumirlas aunque el modelo base las tenga, porque el fine-tune puede haberlas degradado sin evaluacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/skyuu72/wag-4b
- Version anterior 2B: https://huggingface.co/skyuu72/wag-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de entrenamiento, evaluacion y GGUF: https://github.com/Metrix187/wag
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: dataset declarado en la model card (sin URL directa en la informacion disponible)
- Dataset yahma/alpaca-cleaned: dataset declarado en la model card (sin URL directa en la informacion disponible)
