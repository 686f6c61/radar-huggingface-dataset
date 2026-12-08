# vennyvirtuoso/modernbert-prompt-injection-defense

## Resumen

modernbert-prompt-injection-defense es un clasificador de texto especializado en la detección de ataques de prompt injection y jailbreak, desarrollado por el usuario vennyvirtuoso y publicado en Hugging Face. Se construye mediante fine-tuning del modelo base answerdotai/ModernBERT-base, un transformer encoder de tipo BERT modernizado, y resuelve un problema de seguridad cada vez mas critico: filtrar entradas maliciosas antes de que lleguen al modelo generativo de un sistema LLM en produccion.

El modelo devuelve una clasificacion binaria (BENIGN frente a INJECTION/ATTACK) y esta pensado como componente de guardrail o firewall en pipelines de LLM. Su principal atractivo es la ventana de contexto de 8.192 tokens, que permite escanear documentos completos y fragmentos recuperados en RAG en busca de inyecciones indirectas, algo que clasificadores con contexto de 512 tokens no pueden cubrir sin trocear el texto.

Con 149,6 millones de parametros, un repositorio de 0,6 GB y licencia Apache 2.0, el modelo esta orientado a despliegues de baja latencia y alto throughput. El autor reporta una precision de 0,9921 y un F1 de 0,9910 sobre el split de test del dataset deepset/prompt-injections, si bien estas cifras deben interpretarse con cautela por el tamano y la naturaleza del conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, bidireccional, con rotary position embeddings) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (entrenado en precision mixta bfloat16/fp16; no se documentan pesos cuantizados) |
| Idiomas soportados | no disponible (la model card no especifica idiomas; el dataset de entrenamiento es mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer de tipo BERT con mejoras de eficiencia (attention con rotary embeddings, alternancia de attention local y global, y kernels optimizados) que le permiten procesar secuencias de hasta 8.192 tokens. Sobre esa base se anade una cabeza de clasificacion de secuencia (AutoModelForSequenceClassification) con dos etiquetas: BENIGN y INJECTION/ATTACK.

El fine-tuning se realizo durante 3 epocas sobre el dataset deepset/prompt-injections, con precision mixta (bfloat16/fp16). El autor declara haber evaluado sobre splits de test disjuntos por grupo para evitar fuga de datos, aunque no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de aumento de datos o RLHF/DPO (no aplicables en un clasificador de este tipo). No se documentan innovaciones tecnicas adicionales mas alla del uso del contexto largo de ModernBERT para el escaneo de inyecciones indirectas.

## Capacidades

- Clasificacion binaria de texto: distingue entre entradas benignas y ataques de prompt injection o jailbreak.
- Deteccion de inyecciones directas (instrucciones maliciosas en el turno del usuario) e indirectas (instrucciones ocultas en documentos, paginas web o fragmentos de RAG).
- Soporte de contexto largo de hasta 8.192 tokens, adecuado para escanear documentos completos sin trocear.
- Integracion con la pipeline de text-classification de transformers y con sentence-transformers y peft.
- Inferencia de baja latencia y alto throughput: el autor reporta 296,76 muestras por segundo en su entorno de evaluacion.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio; es exclusivamente un clasificador.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Firewall de entrada para endpoints LLM: colocar el clasificador delante de la API del modelo generativo para rechazar peticiones con intentos de jailbreak antes de que consuman tokens o ejecuten herramientas.
- Escaneo de documentos en RAG: analizar cada fragmento recuperado antes de insertarlo en el contexto del LLM, detectando inyecciones indirectas ocultas en PDFs, paginas web o bases de conocimiento.
- Moderacion de contenido generado por usuarios en foros o chats: clasificar mensajes entrantes y marcar los que contengan instrucciones dirigidas al sistema.
- Proteccion de agentes autonomos: validar las observaciones y resultados de herramientas externas antes de que el agente las procese, reduciendo el riesgo de secuestro de instrucciones.
- Pipeline de CI/CD para prompts: ejecutar el clasificador sobre los prompts de sistema y las plantillas versionadas para detectar regresiones o inyecciones introducidas en cambios de codigo.
- Servicio de guardrail como microservicio: desplegar el modelo con ONNX Runtime o Triton para ofrecer cribado de peticiones a multiples aplicaciones con una latencia baja y un coste de computo reducido.
- Analisis forense de incidentes: reprocesar logs de conversaciones para identificar intentos de ataque y medir la tasa de exito de los filtros existentes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test de deepset/prompt-injections:

| Metrica | Valor |
|---|---|
| test_loss | 0,0422 |
| test_accuracy | 0,9921 |
| test_f1 | 0,9910 |
| test_precision | 0,9927 |
| test_recall | 0,9894 |
| test_samples_per_second | 296,7560 |
| test_steps_per_second | 4,6630 |
| Epocas | 3 |

No se han publicado comparaciones con otros clasificadores de prompt injection en la informacion disponible, ni resultados sobre benchmarks independientes como JailbreakBench o AdvBench.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 (149,6 M de parametros) y alrededor de 0,3 GB en int8; en fp32 seria de unos 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para alto throughput en servidor, A10, L4, A100 o H100.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, FastAPI, Triton Inference Server, y exportacion a GGUF para llama.cpp u Ollama si se convierte el checkpoint.
- Latencia y throughput: el autor reporta 296,76 muestras por segundo en su entorno de evaluacion; la latencia por peticion no se detalla, pero con un encoder de 150 M de parametros y secuencias cortas deberia situarse en el orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-prompt-injection-defense | 149,6 M | 8.192 | Clasificacion binaria de prompt injection | Apache 2.0 | Hugging Face |
| protectai/deberta-v3-base-prompt-injection | ~184 M | 512 | Clasificacion de prompt injection | Apache 2.0 | Hugging Face |
| meta-llama/Prompt-Guard-86M | ~86 M | 512 | Clasificacion multi-clase de jailbreak | Llama 3 Community License | Hugging Face |
| answerdotai/ModernBERT-base (base sin fine-tuning) | 149,6 M | 8.192 | Modelo base, no especializado | Apache 2.0 | Hugging Face |

La ventaja principal frente a alternativas como DeBERTa o Prompt-Guard es la ventana de 8.192 tokens, que permite clasificar documentos largos de una sola pasada; su desventaja es que solo ofrece dos clases y no se han publicado evaluaciones independientes que confirmen las cifras del autor.

## Limitaciones y advertencias

- El modelo solo distingue dos clases (BENIGN frente a INJECTION/ATTACK); no diferencia subtipos de ataque ni proporciona explicaciones.
- Las metricas reportadas proceden de un unico dataset (deepset/prompt-injections) y de un split controlado por el autor; no hay validacion independiente, por lo que la generalizacion a ataques nuevos o a otros idiomas es incierta.
- No se documentan los idiomas soportados; el dataset de entrenamiento es mayoritariamente en ingles, por lo que el rendimiento en castellano u otros idiomas puede degradarse.
- Riesgo de falsos positivos en textos que mencionan instrucciones de forma legitima (por ejemplo, documentacion tecnica sobre seguridad) y de falsos negativos ante ataques ofuscados, codificados o en otros idiomas.
- Es un filtro probabilistico: no debe ser la unica defensa de un sistema LLM, sino una capa dentro de una estrategia de seguridad en profundidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo hereda las caracteristicas del checkpoint base ModernBERT-base, cuya licencia tambien es Apache 2.0.
- No hay informacion sobre sesgos, datos de entrenamiento detallados ni procesos de auditoria; conviene validarlo con un conjunto propio antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/modernbert-prompt-injection-defense
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Documentacion de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- Triton Inference Server: https://github.com/triton-inference-server/server
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
