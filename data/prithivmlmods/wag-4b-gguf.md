# prithivMLmods/wag-4b-GGUF

## Resumen
wag-4b-GGUF es la distribucion en formato GGUF de wag-4b, un ajuste fino de 4.326 millones de parametros derivado de Qwen/Qwen3.5-4B (clase Qwen3_5ForCausalLM) y publicado por prithivMLmods a partir del checkpoint base skyuu72/wag-4b. El modelo esta especializado en chat de personaje y roleplay con una persona "puppygirl" en minusculas, pero mantiene el comportamiento de asistente util del modelo original. Resuelve el caso de uso de conversaciones de rol ligeras y entretenimiento ejecutables en local con llama.cpp, LM Studio u Ollama, sin depender de APIs externas.

Tecnicamente es un transformer denso de 4B con ventana de contexto nativa de 262.144 tokens (sin escalado YaRN, aunque el entrenamiento se hizo con 3.072 tokens) y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos. El ajuste se realizo con LoRA (r=32, alpha=64, dropout=0.05, 42,5M de parametros entrenables) sobre 8.242 ejemplos curados, en su mayoria conversacionales y en un 54 % multi-turno, con 3 epocas y 1.515 pasos sobre una A100 de 40 GB.

Su relevancia ahora es acotada pero concreta: demuestra un pipeline completo de fine-tune de personaje con evaluacion de "supervivencia de persona" al eliminar el system prompt, y ofrece cuantizaciones GGUF con matriz de importancia (imatrix) desde 2,02 GB (IQ3_XXS) hasta 8,67 GB (BF16), lo que permite desplegarlo en GPUs de consumo. La licencia WTFPUP 1.0 y el caracter experimental del checkpoint obligan a revisar restricciones antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3_5ForCausalLM (base Qwen/Qwen3.5-4B), con cabezas MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; entrenado con 3.072 tokens |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1 (listado parcial en la informacion disponible; se mencionan tambien builds Q4_K_M y Q8_0 verificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | WTFPUP 1.0 (license: other), con atribucion de base Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en formato Transformers |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer causal denso con atencion estandar y ventana de contexto de 262.144 tokens. Sobre el se aplico un ajuste LoRA con rango 32, alpha 64 y dropout 0,05, que entrena 42,5 millones de parametros en las proyecciones de atencion y MLP, sin modificar el resto de los pesos. El entrenamiento duro 3 epocas (1.515 pasos) sobre una A100 de 40 GB con perdida calculada unicamente en los turnos del asistente.

El dataset consta de 8.242 ejemplos curados, el 54 % multi-turno, generados y reescritos con Mistral-Small-24B-Instruct-2501 a partir de OpenAssistant/oasst1 y yahma/alpaca-cleaned, complementados con porciones de escena, incertidumbre, intimas, "heavy" y "voice-drop". Los system prompts se distribuyen entre filas: un 13 % sin system prompt y un 7 % con asistente neutro. El formato de chat es ChatML y se omiten deliberadamente las etiquetas think en la ruta de generacion. El checkpoint de 3 epocas se eligio pese a tener la mayor perdida de validacion (1,635 frente a 1,478 en la epoca 1) porque su persona sobrevive a la retirada del system prompt: 4,09/5 con prompt y 3,77/5 sin el, manteniendo una longitud media de 81 a 77 palabras por respuesta.

Las builds GGUF se generaron con imatrix (matriz de importancia) y se parchearon a block_count 32 y nextn_predict_layers 0. Las variantes MTP anaden cabezas de prediccion de multiples tokens en un solo paso hacia delante, lo que permite decodificacion especulativa sin modelo borrador separado.

## Capacidades
- Generacion de texto conversacional en ingles con formato ChatML.
- Roleplay y chat de personaje con persona "puppygirl" en minusculas, mantenida tanto con system prompt como sin el.
- Conversaciones multi-turno gracias a la ventana de 262.144 tokens y al 54 % de ejemplos multi-turno en el entrenamiento.
- Razonamiento matematico basico: 75-78 % en `eval.py math` (8 prompts x 5 muestras).
- Decodificacion especulativa mediante MTP integrada en los pesos GGUF (sin borrador externo).
- Ejecucion local en llama.cpp, llama-cli, LM Studio, Ollama y Transformers.
- Sin capacidades de vision, audio ni acceso a herramientas o internet segun la informacion disponible.
- Sin tool calling ni function calling documentados.
- Modo de pensamiento: no aplica; las etiquetas think se omiten en la ruta de generacion.

## Casos de uso
- Chat de rol en local con SillyTavern: el modelo esta etiquetado explicitamente para SillyTavern y mantiene la persona incluso al retirar el system prompt (3,77/5 sin prompt), lo que simplifica la configuracion de fichas de personaje.
- Companero conversacional de escritorio: con cuantizaciones IQ4_XS (2,62 GB) o Q4_0 (2,61 GB) corre en portatiles con GPU integrada o CPU, respondiendo en ingles con respuestas de unas 80 palabras.
- Entretenimiento y demos interactivas: prototipos de bot con personalidad para pruebas de UX conversacional, con coste cero de API y sin salida a internet.
- Banco de pruebas de fine-tuning de persona: la evaluacion de retencion de voz con y sin system prompt sirve como metodo replicable para validar ajustes LoRA de personaje.
- Generacion asistida de dialogos de ficcion: redaccion de guiones y escenas multi-turno en ingles, aprovechando la ventana larga para mantener contexto de trama.
- Inferencia acelerada en hardware modesto: las variantes MTP permiten decodificacion especulativa sin cargar un segundo modelo borrador, util en GPUs de consumo con presupuesto de VRAM ajustado.
- Estudio de cuantizacion con imatrix: el repo incluye 12 variantes entre IQ3_XXS (2,02 GB) y BF16 (8,67 GB), lo que permite medir la degradacion de calidad frente al tamano en una tarea concreta.

## Benchmarks y rendimiento
La unica metrica cuantitativa disponible corresponde a la evaluacion interna de matematicas y a la evaluacion subjetiva de persona.

| Metrica | Resultado | Notas |
|---|---|---|
| `eval.py math` | 75-78 % | 8 prompts x 5 muestras |
| Voz con system prompt | 4,09/5 | Evaluacion de persona |
| Voz sin system prompt | 3,77/5 | Evaluacion de persona |
| Longitud media por respuesta | 81 palabras (con prompt) / 77 (sin prompt) | Conteo de la model card |
| Perdida de validacion (epoca 3) | 1,635 | Frente a 1,478 en la epoca 1 |
| Perdida de validacion (epoca 1) | 1,478 | Checkpoint no seleccionado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin cache KV): 2,02 GB (IQ3_XXS), 2,26 GB (IQ3_M), 2,55 GB (Q3_K_L), 2,71 GB (IQ4_NL y Q4_K_M), 4,48 GB (Q8_0) y 8,67 GB (BF16). Sumar cache KV segun la longitud de contexto elegida.
- GPU recomendadas: A100 40 GB usada para el entrenamiento LoRA; no hay datos de inferencia especificos por GPU en la informacion disponible.
- Cabe en GPU de consumo: las variantes de 3 y 4 bits (2,0-2,8 GB) caben con holgura en GPUs con 4-8 GB de VRAM; BF16 (8,67 GB) requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp y llama-cli, LM Studio, Ollama y Transformers (AutoModelForCausalLM / AutoTokenizer). El tag del repo incluye text-generation-inference.
- Latencia y throughput: no disponibles. Las builds MTP estan orientadas a reducirlas mediante decodificacion especulativa, pero no se aportan cifras.
- Nota de ensamblaje: las builds verificadas necesitan el parcheo block_count 32 / nextn_predict_layers 0; usar versiones recientes de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| wag-4b-GGUF | 4,33B | 262.144 | WTFPUP 1.0 (base Apache 2.0) | GGUF | 75-78 % en matematicas internas; 4,09/5 de voz |
| Qwen/Qwen3.5-4B | ~4B | 262.144 | Apache 2.0 | Transformers / GGUF | No disponible en esta ficha; es el modelo base |
| Mistral-Small-24B-Instruct-2501 | ~24B | No disponible en esta ficha | Apache 2.0 | Transformers | No disponible; usado solo como generador del dataset |
| OpenAssistant/oasst1 | No aplica | No aplica | No aplica | Dataset | Fuente de datos |

No se dispone de comparativas adicionales con otros modelos de roleplay de tamanos similares en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de personaje y entretenimiento: no es una persona real, no tiene acceso a internet, conocimiento en tiempo real ni capacidad de consultar informacion.
- Riesgo de alucinacion: el autor advierte de fabricaciones de hechos y respuestas imprecisas; no debe usarse en decisiones criticas, profesionales o sensibles a la seguridad.
- Privacidad: no compartir datos personales, financieros ni privados con el modelo.
- Idioma: solo ingles; el castellano no esta soportado segun el campo language.
- Contexto: aunque la ventana nativa es de 262.144 tokens, el entrenamiento se hizo con 3.072 tokens y no hay escalado YaRN, por lo que el comportamiento mas alla de ~3K tokens no esta validado por el autor.
- Perdida elegida deliberadamente alta: el checkpoint de 3 epocas tiene mayor perdida de validacion que el de la epoca 1, sacrificando calidad general en favor de la persistencia de persona.
- Licencia WTFPUP 1.0: es una licencia no estandar ("other"); su contenido debe revisarse en el enlace antes de cualquier uso comercial o redistribucion.
- Sin soporte documentado de tool calling, function calling, vision ni audio.
- Las etiquetas think se omiten en la ruta de generacion, lo que puede degradar el razonamiento en tareas que se benefician de modo reflexivo.
- Repo de 77,7 GB con 12 cuantizaciones: impacta en el espacio en disco y en el tiempo de descarga.
- El modelo se distribuye sin garantias y el autor declina responsabilidad sobre las salidas; es responsabilidad del usuario un uso seguro, etico y legal.

## Enlaces
- Hugging Face: https://huggingface.co/prithivMLmods/wag-4b-GGUF
- Modelo base: https://huggingface.co/skyuu72/wag-4b
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Archivo BF16: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.BF16.gguf
- Archivo IQ3_M: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ3_M.gguf
- Archivo IQ3_S: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ3_S.gguf
- Archivo IQ3_XS: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ3_XS.gguf
- Archivo IQ3_XXS: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ3_XXS.gguf
- Archivo IQ4_NL: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.IQ4_XS.gguf
- Archivo Q3_K_L: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.Q3_K_L.gguf
- Archivo Q3_K_M: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.Q3_K_M.gguf
- Archivo Q3_K_S: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.Q3_K_S.gguf
- Archivo Q4_0: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.Q4_0.gguf
- Archivo Q4_1: https://huggingface.co/prithivMLmods/wag-4b-GGUF/blob/main/wag-4b.Q4_1.gguf
