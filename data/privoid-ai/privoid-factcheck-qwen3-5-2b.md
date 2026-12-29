# Privoid-ai/Privoid-FactCheck-Qwen3.5-2B

## Resumen

Privoid-FactCheck-Qwen3.5-2B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Privoid-ai, disenado para la verificacion de afirmaciones ("grounded fact-checking"): recibe un documento de respaldo y una afirmacion (por ejemplo, una frase de la respuesta de un chatbot) y devuelve una puntuacion de soporte entre 0 y 1. Su proposito principal es detectar alucinaciones en sistemas RAG, resumenes e informes generados por IA antes de que lleguen al usuario final.

El modelo se enmarca en la pila de confianza de Privoid, junto con Privoid Guard (deteccion de inyeccion de prompts) y Privoid Redact (eliminacion de datos personales). Con 2.000 millones de parametros, esta pensado para desplegarse en entornos con recursos limitados, incluyendo portatiles, y se ofrecen versiones cuantizadas GGUF en un repositorio separado.

Su relevancia actual radica en que, con solo 2B de parametros, alcanza 74,7 de balanced accuracy media en el conjunto de test oficial LLM-AggreFact (29.320 afirmaciones en 11 datasets), superando a Llama-3.1-405B-Instruct (74,4) y quedando por debajo de modelos mucho mayores como Bespoke-MiniCheck-7B (77,4) o Claude-3.5 Sonnet (77,2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | 2B (modelo base) + adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | GGUF (repositorio separado Privoid-FactCheck-Qwen3.5-2B-GGUF); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Unsloth sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. La tarea se formula como clasificacion de texto: dado un documento de respaldo y una afirmacion, el modelo produce una puntuacion continua de soporte entre 0 y 1, con un umbral fijo de 0,5 para la decision binaria. Para documentos largos, el sistema divide el texto en fragmentos automaticamente y considera que una afirmacion esta respaldada si algun fragmento la soporta.

El entrenamiento utilizo el dataset lytang/C2D-and-D2C-MiniCheck, orientado a verificacion de afirmaciones y NLI. La evaluacion se realiza sobre LLM-AggreFact, que agrupa 11 datasets (CNN, XSum, MediaS, MeetB, WiCE, REVEAL, ClaimVerify, FactCheck, ExpertQA, LFQA y RAGTruth). El autor indica que Qwen3.5-2B sin ajuste, evaluado sobre una muestra de hasta 100 afirmaciones por dataset, obtiene una media de 70,8, frente a 74,7 del adaptador. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Verificacion de afirmaciones contra un documento fuente ("claim verification") devolviendo una puntuacion de soporte de 0 a 1.
- Deteccion de alucinaciones en respuestas generadas por LLM.
- Evaluacion de groundedness y faithfulness en sistemas RAG.
- Clasificacion binaria con umbral configurable (0,5 por defecto; umbrales ajustados por dataset alcanzan 75,5 de media).
- Procesamiento de documentos largos mediante fragmentacion automatica y agregacion por "cualquier fragmento soporta".
- Inferencia NLI (inferencia de lenguaje natural) orientada a la relacion documento-afirmacion.
- Uso como guardrail en pipelines de produccion para filtrar salidas antes de mostrarlas al usuario.
- Sin soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Guardrail en sistemas RAG: cada frase de la respuesta generada se envia junto con los fragmentos recuperados y el modelo devuelve una puntuacion de soporte; las frases con puntuacion inferior al umbral se marcan o se eliminan antes de mostrar la respuesta.
- Evaluacion offline de pipelines RAG: integrar el modelo en baterias de evaluacion automatica para medir la fidelidad de las respuestas frente a las fuentes a lo largo de versiones del sistema.
- Verificacion de resumenes generados: comprobar que cada afirmacion de un resumen esta respaldada por el documento original, especialmente en documentos largos divididos en fragmentos.
- Deteccion de alucinaciones en informes generados por IA: revisar afirmaciones de informes antes de su publicacion o envio a clientes, marcando las no soportadas por la documentacion de referencia.
- Moderacion de contenido asistida por LLM: comprobar la base factual de respuestas en atencion al cliente automatizada antes de que lleguen al usuario.
- Filtrado en tiempo real en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 2B, puede ejecutarse en portatiles y servidores modestos mediante las versiones GGUF.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test oficial LLM-AggreFact (29.320 afirmaciones, 11 datasets), con umbral fijo de 0,5. La metrica es balanced accuracy media.

| Modelo | Tamano (B) | Avg BAcc | Fuente |
|---|---|---|---|
| Bespoke-MiniCheck-7B | 7 | 77,4 | reportado |
| Claude-3.5 Sonnet | - | 77,2 | reportado |
| Granite Guardian 3.3 8B | 8 | 76,5 | reportado |
| GPT-4o (2024-05-13) | - | 75,9 | reportado |
| FactCG-DeBERTa-L | 0,4 | 75,6 | reportado |
| MiniCheck-Flan-T5-L | 0,8 | 75,0 | reportado |
| Privoid FactCheck 2B | 2 | 74,7 | autor |
| Llama-3.1-405B-Instruct | 405 | 74,4 | reportado |
| Vectara HHEM-2.1-open | - | 72,3 | medido |

Con umbral ajustado por dataset sobre el split de desarrollo, el autor reporta una media de 75,5. El modelo se situa en el puesto 7 de 8 en la comparativa del autor. Qwen3.5-2B sin ajuste obtuvo 70,8 sobre una muestra de hasta 100 afirmaciones por dataset.

Resultados por dataset (balanced accuracy):

| Dataset | Afirmaciones | HHEM-2.1-open (medido) | MiniCheck-Flan-T5-L 0.8B | Bespoke-MiniCheck-7B | Privoid FactCheck 2B |
|---|---|---|---|---|---|
| CNN | 558 | 62,0 | 69,9 | 65,5 | 57,5 |
| XSum | 558 | 70,6 | 74,3 | 77,8 | 70,1 |
| MediaS | 726 | 67,9 | 73,6 | 76,0 | 72,8 |
| MeetB | 772 | 72,1 | 77,3 | 78,3 | 74,9 |
| WiCE | 358 | 76,2 | 72,2 | 83,0 | 79,3 |
| REVEAL | 1.710 | 86,6 | 86,2 | 88,0 | 89,4 |
| ClaimVerify | 1.088 | 73,6 | 74,6 | 75,3 | 73,6 |
| FactCheck | 1.566 | 71,8 | 74,7 | 77,7 | 77,3 |
| ExpertQA | 3.702 | 58,0 | 59,0 | 59,2 | 59,4 |
| LFQA | 1.911 | 83,4 | 85,2 | 86,7 | 85,9 |
| RAGTruth | 16.371 | 73,3 | 78,0 | 84,0 | 81,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-6 GB en precision FP16/BF16 para el modelo base de 2B mas el adaptador; el adaptador en si ocupa 0,1 GB.
- Versiones GGUF disponibles en Privoid-ai/Privoid-FactCheck-Qwen3.5-2B-GGUF para portatiles y servidores; la cuantizacion reduce la VRAM a rangos de 2-4 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060/4070 o RTX 4090, asi como en A100/H100 para despliegue compartido.
- Opciones de despliegue: Transformers + PEFT (ejemplo en la model card con AutoModelForImageTextToText), y llama.cpp/Ollama u otros motores que acepten GGUF mediante el repositorio GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota sobre la carga: el ejemplo de la model card usa AutoModelForImageTextToText del paquete transformers junto con PeftModel.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | LLM-AggreFact BAcc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid FactCheck 2B | 2B | no disponible | 74,7 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| MiniCheck-Flan-T5-L | 0,8B | no disponible | 75,0 | no disponible | Hugging Face (modelo de referencia en el benchmark) |
| Bespoke-MiniCheck-7B | 7B | no disponible | 77,4 | no disponible | no disponible |
| Vectara HHEM-2.1-open | no disponible | no disponible | 72,3 | no disponible | Hugging Face (reportado como medido por el autor) |
| Llama-3.1-405B-Instruct | 405B | no disponible | 74,4 | no disponible | evaluado como referencia de modelo generalista |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Rendimiento desigual por dataset: en CNN obtiene 57,5 frente a 69,9 de MiniCheck-Flan-T5-L y 65,5 de Bespoke-MiniCheck-7B; en ExpertQA la accuracy es baja (59,4) para todos los modelos comparados.
- Los resultados de la tabla comparativa provienen en su mayoria del leaderboard oficial y no se re-ejecutaron localmente; el autor advierte que el leaderboard no especifica como cada entrada elige su umbral, por lo que la comparacion debe hacerse con cautela.
- El umbral por defecto es 0,5; para maximizar el rendimiento conviene ajustar umbrales por dominio o dataset (75,5 con umbral por dataset frente a 74,7 fijo).
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B y el adaptador mediante PEFT, no es un modelo autonomo.
- Riesgo de alucinacion en la propia puntuacion: los ejemplos de la model card muestran errores de clasificacion con puntuaciones cercanas al umbral.
- Licencia Apache 2.0 en el adaptador; los terminos del modelo base deben verificarse de forma independiente.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento detallados ni latencias en produccion.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Privoid-ai/Privoid-FactCheck-Qwen3.5-2B
- Versiones GGUF: https://huggingface.co/Privoid-ai/Privoid-FactCheck-Qwen3.5-2B-GGUF
- Privoid Guard: https://huggingface.co/Privoid-ai/Privoid-Guard-Qwen3.5-0.8B
- Privoid Redact: https://huggingface.co/Privoid-ai/Privoid-Redact-4B-GGUF
- Leaderboard LLM-AggreFact: https://llm-aggrefact.github.io/
- Dataset lytang/C2D-and-D2C-MiniCheck: https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
- Dataset lytang/LLM-AggreFact: https://huggingface.co/datasets/lytang/LLM-AggreFact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
