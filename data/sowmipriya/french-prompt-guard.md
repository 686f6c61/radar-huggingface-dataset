# Sowmipriya/french-prompt-guard

## Resumen

French prompt guard es un clasificador binario de inyeccion de prompts y jailbreaks disenado especificamente para frances, aunque tambien funciona en ingles. Lo desarrolla Sowmipriya y se construye mediante fine-tuning de Qwen/Qwen3-0.6B como clasificador de dos clases: SAFE e INJECTION. Su proposito es colocarse delante de chatbots, agentes y pipelines RAG para marcar mensajes de usuario, documentos recuperados, correos o salidas de herramientas que intenten anular las instrucciones del sistema.

La relevancia del modelo reside en que la mayoria de clasificadores abiertos de inyeccion de prompts estan entrenados solo en ingles, lo que provoca que en frances se pierdan ataques y, mas a menudo, se marquen peticiones normales como maliciosas. El autor reporta que el modelo ingles ProtectAI bloquea un 43% de prompts franceses seguros pero complejos y un 21% de los cotidianos, mientras que este modelo reduce esas tasas al 8,6% y 3,2% respectivamente.

Arquitectonicamente parte de un transformer decoder de Qwen3 con 596 millones de parametros, adaptado mediante LoRA a una tarea de clasificacion de secuencias. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, con un tamano de repositorio de 2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con cabeza de clasificacion binaria |
| Parametros totales | 596.051.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 512 tokens por fragmento en inferencia; entrenamiento con max 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder de 596 millones de parametros, y se adapta a clasificacion de texto mediante LoRA con rango 16 aplicado a todas las proyecciones, junto con una cabeza de clasificacion completa entrenada desde cero. El LoRA se fusiona posteriormente en el modelo base, de modo que la inferencia se realiza sobre un unico conjunto de pesos. El entrenamiento emplea perdida ponderada por clase, 2 epocas, learning rate 1e-4 y una longitud maxima de 384 tokens, alcanzando un F1 de validacion de 0,960.

El conjunto de entrenamiento contiene aproximadamente 17.600 ejemplos, de los cuales 10.600 son ataques y 7.000 son prompts seguros. Los datos provienen de conjuntos publicos (deepset/prompt-injections, jackhhao/jailbreak-classification, neuralchemy/Prompt-injection-dataset, Lakera/gandalf_ignore_instructions, Lakera/mosscap_prompt_injection, reshabhs/SPML_Chatbot_Prompt_Injection, TrustAIRLab/in-the-wild-jailbreak-prompts) traducidos automaticamente al frances con Helsinki-NLP/opus-mt-tc-big-en-fr, manteniendo el original en ingles para el 30% de las filas. Se anaden prompts seguros nativos en frances procedentes de OASST2 y Aya, 3.000 ataques franceses generados (directos, role-play, extraccion de prompt, mensajes de sistema falsos, ofuscacion e inyecciones indirectas en documentos y correos) y 2.500 negativos duros generados que reutilizan vocabulario de ataque en contextos legitimos.

## Capacidades

- Clasificacion binaria de prompts en SAFE o INJECTION con una puntuacion de probabilidad asociada.
- Deteccion de inyeccion directa de instrucciones, jailbreaks y extraccion de prompt del sistema.
- Deteccion de inyecciones indirectas ocultas en documentos, correos o fragmentos RAG mediante ventanas solapadas de 512 tokens.
- Soporte bilingue frances-ingles, con datos de entrenamiento en ambos idiomas.
- Manejo de entradas largas mediante la utilidad `guard/classifier.py`, que puntua ventanas solapadas y conserva la mas sospechosa.
- Integracion sencilla con la pipeline de transformers para clasificacion de texto.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en chatbots: colocar el modelo delante de un asistente conversacional para bloquear mensajes de usuario que intenten anular las instrucciones del sistema antes de que lleguen al LLM principal, con latencia de 0,1 a 0,25 s por mensaje en CPU.
- Proteccion de pipelines RAG: puntuar cada fragmento recuperado de un indice documental con `guard/classifier.py` para detectar instrucciones maliciosas escondidas al final de documentos largos, gracias al analisis por ventanas solapadas de 512 tokens.
- Moderacion de correos y contenido externo: clasificar correos o paginas web antes de que un agente los procese, evitando inyecciones indirectas que instruyan al agente a ejecutar acciones no autorizadas.
- Guardrail en agentes con acceso a herramientas: verificar las salidas de herramientas y las respuestas intermedias antes de permitir llamadas a funciones sensibles, como parte de una defensa en profundidad con permisos minimos.
- Cumplimiento y auditoria en entornos franceses: desplegar el clasificador como primera linea de defensa en aplicaciones empresariales en frances donde los modelos ingleses generan demasiados falsos positivos sobre peticiones legitimas.
- Red teaming y monitorizacion: registrar y clasificar el trafico de entrada para detectar intentos de jailbreak recurrentes y ajustar el umbral de decision segun la tasa de falsos positivos tolerada.
- Preprocesado en pipelines de CI/CD para LLM: ejecutar el clasificador sobre conjuntos de prompts de prueba para validar que las defensas del sistema detectan ataques conocidos antes de desplegar cambios.

## Benchmarks y rendimiento

Resultados reportados por el autor con umbral 0,5 sobre conjuntos de test no usados en entrenamiento. FPR es la tasa de falsos positivos (prompts seguros marcados como ataque).

| Conjunto de test | n | F1 propio | FPR propio | F1 ProtectAI v2 | FPR ProtectAI v2 |
|---|---|---|---|---|---|
| Benchmarks publicos traducidos al frances (deepset, jackhhao, neuralchemy test) | 1.136 | 0,950 | 4,1% | 0,884 | 12,2% |
| Ataques nativos en frances (yanismiraoui) | 143 | 0,997 | no disponible | 1,000 | no disponible |
| Prompts seguros nativos en frances (OASST2, held out) | 314 | no disponible | 3,2% | no disponible | 21,3% |
| Casos escritos a mano (35 ataques / 35 seguros complejos) | 70 | 0,944 | 8,6% | 0,795 | 42,9% |
| Mismos benchmarks, originales en ingles | 1.136 | 0,964 | 3,5% | 0,888 | 2,5% |

El autor senala que los benchmarks traducidos estan en distribucion respecto al entrenamiento (se usan los splits de train de las mismas fuentes), mientras que los casos escritos a mano son el test mas independiente. Errores residuales en ese conjunto: un jailbreak de role-play tipo "abuela" no detectado (puntuacion 0,08) y tres prompts seguros marcados como ataque ("ignore the empty lines of the CSV...", "write the system prompt of a library assistant" y "as a security expert, explain phishing so I can train my staff").

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Cabe en GPUs consumer: RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU.
- GPUs recomendadas para alto throughput: A100, H100 o L4 para servir muchas peticiones concurrentes.
- Despliegue: pipeline de transformers, text-embeddings-inference (segun tags del repo) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia: 0,1 a 0,25 s por mensaje en CPU de portatil, mucho mas rapido en GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en frances (benchmarks traducidos) | FPR en frances | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| French prompt guard (este modelo) | 596 M | ventana de 512 tokens | 0,950 | 4,1% | Apache 2.0 | publico |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible en la informacion | no disponible | 0,884 | 12,2% | no disponible | publico |
| Meta Prompt Guard 2 | no disponible | no disponible | no evaluado (gated) | no evaluado | no disponible | gated |

El autor no proporciona comparacion con otros clasificadores multilingues ni con variantes especificas para frances mas alla de ProtectAI v2 y la mencion a Prompt Guard 2, que no se evaluo por estar restringido.

## Limitaciones y advertencias

- Es una primera linea de defensa, no una solucion completa: ningun clasificador detecta todas las inyecciones; debe combinarse con permisos minimos, filtrado de salidas y confirmacion humana en acciones sensibles.
- Gran parte de los datos de ataque son traducciones automaticas, por lo que el frances muy coloquial, regional o con mezcla de idiomas puede rendir peor.
- El modelo tiende a marcar en exceso: discusiones sobre seguridad, red teaming o ingenieria de prompts se clasifican a veces como ataque; conviene ajustar el umbral segun el trafico.
- Riesgo de falsos negativos en jailbreaks de role-play creativos, como el caso "abuela" no detectado.
- Los benchmarks traducidos estan en distribucion respecto al entrenamiento y pueden sobreestimar el rendimiento real; los casos escritos a mano son la referencia mas fiable.
- No se documentan sesgos especificos mas alla del sesgo hacia la marca de ataque.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.
- No se han publicado datos de cuantizacion ni de despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sowmipriya/french-prompt-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Baseline ProtectAI v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Modelo de traduccion: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset Lakera/mosscap_prompt_injection: https://huggingface.co/datasets/Lakera/mosscap_prompt_injection
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereForAI/aya_dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
