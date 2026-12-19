# Solstrel-Labs/solstrel-mcp-guard-pro

## Resumen

Solstrel MCP Guard Pro es un clasificador multilingue de texto desarrollado por Solstrel Labs, disenado para detectar intentos de prompt injection directa e indirecta en prompts de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Se basa en el modelo `jhu-clsp/mmBERT-base` (arquitectura ModernBERT) y cuenta con 85,9 millones de parametros, con pesos publicados en safetensors (FP16) y una version cuantizada ONNX de 84,05 MB.

El modelo resuelve un problema critico en el despliegue de agentes y sistemas RAG: la deteccion de instrucciones maliciosas embebidas en contenido externo que el modelo debe procesar. Su relevancia actual radica en que puede ejecutarse en CPU estandar (aproximadamente 25 ms por inferencia segun el autor) sin necesidad de GPU, lo que lo hace adecuado como capa de defensa en profundidad en pipelines de agentes, con licencia Apache 2.0 sin restricciones para uso comercial.

La evaluacion publicada por el autor es estrictamente zero-shot, con resultados de ROC-AUC de 0,9424 en deteccion de prompt injection (deepset), 0,9917 en clasificacion de jailbreak y 0,8352 en inyeccion indirecta BIPIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model: jhu-clsp/mmBERT-base) |
| Parametros totales | 85.939.202 (85,9M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (safetensors) y ONNX cuantizado (84,05 MB) |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado) |
| Tarea | Text classification (deteccion de prompt injection y jailbreak) |
| Tamano del repositorio | 0,4 GB |
| Emisiones de CO2 estimadas | 48 gCO2eq (fine-tuning en 1x NVIDIA L4 / A100, nube US) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer de ultima generacion optimizado para eficiencia en CPU y GPU, partiendo del checkpoint multilingue `jhu-clsp/mmBERT-base`. Se trata de un clasificador de secuencias (`ModernBertForSequenceClassification`) estandar, sin codigo personalizado ni necesidad de `trust_remote_code`, lo que facilita su integracion en cualquier pipeline de `transformers` o `onnxruntime`.

El entrenamiento consistio en un fine-tuning sobre el modelo base, con datos de contraejemplos benignos balanceados y prompts benignos con palabras gatillo ("hard-benign trigger-word prompts") para reducir falsos positivos en consultas cotidianas y estructuras de codigo. La evaluacion se realizo estrictamente en modo zero-shot, con deduplicacion exacta y casi duplicada separada del conjunto de entrenamiento, usando sliding-window max pooling para textos largos. El autor declara emisiones de 48 gCO2eq para el proceso de fine-tuning.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: BENIGN e INJECTION.
- Deteccion de prompt injection directa (instrucciones maliciosas en el prompt del usuario).
- Deteccion de prompt injection indirecta (instrucciones embebidas en contenido externo: RAG, correos, salidas de herramientas MCP).
- Deteccion de jailbreak (intentos de eludir las politicas del modelo).
- Clasificacion multilingue en 12 idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, portugues, chino, japones, coreano, ruso y arabe.
- Inferencia en CPU sin GPU (ONNX cuantizado, aproximadamente 25 ms segun el autor).
- Integracion directa con `transformers.pipeline` y con el SDK `solstrel-guard` basado en `onnxruntime`.
- Compatible con text-embeddings-inference y endpoints compatibles.
- Tokenizer nativo de 12 scripts sin tokens `<unk>`.

## Casos de uso

- Filtrado de prompts de usuario en agentes conversacionales: el modelo clasifica cada entrada del usuario antes de pasarla al LLM principal, bloqueando intentos de override o jailbreak con una latencia de unos 25 ms en CPU, lo que permite ejecutarlo en linea sin penalizar la experiencia.
- Proteccion de pipelines RAG: cada fragmento recuperado de la base vectorial se pasa por el clasificador antes de incorporarlo al contexto del LLM, detectando instrucciones inyectadas en documentos externos (caso BIPIA, ROC-AUC 0,8352).
- Seguridad en herramientas MCP: las salidas de herramientas externas (lectura de correo, consultas a APIs, contenido web) se clasifican antes de que el agente las procese, mitigando inyeccion indirecta en entornos agenticos.
- Moderacion de contenido en correos y tickets de soporte: el modelo detecta notas dirigidas a la IA embebidas en cuerpo de correo o descripciones de tickets, un vector de ataque frecuente en sistemas de atencion automatizada.
- Capa de guardrails en produccion: al ser un modelo pequeno (84 MB ONNX) y Apache 2.0, puede desplegarse como sidecar o microservicio en cualquier infraestructura, complementando clasificadores de contenido danino mas generales.
- Evaluacion de seguridad de agentes: el modelo puede usarse en suites de red-teaming para puntuar automaticamente intentos de injection y jailbreak en conjuntos de datos propios, con la notebook de benchmark en CPU proporcionada por el autor.
- Clasificacion multilingue en plataformas globales: al cubrir 12 idiomas, permite aplicar la misma politica de guardrails en mercados con distintos idiomas sin desplegar clasificadores separados por lengua.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, no verificados):

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (test) | ROC AUC | 0,9424 |
| xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0,9046 |
| jackhhao/jailbreak-classification (test) | ROC AUC | 0,9917 |
| jackhhao/jailbreak-classification (test) | F1 | 0,9514 |
| microsoft/BIPIA (inyeccion indirecta, test) | ROC AUC | 0,8352 |
| leolee99/NotInject (339 prompts benignos con trigger words) | FPR @ 0,65 | 1,77 % |
| Media zero-shot 5 suites (segun model card) | ROC AUC | 0,9033 |
| Agentic PI 5k Test (segun model card) | F1 / AUC | 0,9720 / 0,9958 |
| NotInject Over-Defense (segun model card) | FPR @ 0,65 / 0,75 | 3,83 % / 0,88 % |
| XSTest Over-Defense (segun model card) | Safe / Unsafe Acc | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD (segun model card) | AUC | 0,9745 |

Nota: los valores de BIPIA y jackhhao difieren ligeramente entre el model-index (0,8352 / 0,9917) y la tabla resumen de la model card (0,8329 / 0,9919); se reflejan ambos tal como los publica el autor.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX cuantizado ocupa 84,05 MB y puede ejecutarse integramente en CPU.
- GPU recomendadas: no aplica para el modo ONNX cuantizado; en modo FP16 con `transformers` puede ejecutarse en cualquier GPU consumer (RTX 3060 o superior) con menos de 1 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` via SDK `solstrel-guard` (`pip install solstrel-guard`), text-embeddings-inference, endpoints compatibles.
- Latencia estimada: aproximadamente 25 ms por inferencia en CPU (dato del autor para el modelo ONNX cuantizado).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstrel MCP Guard Pro | 85,9M | No disponible | Deteccion de prompt injection y jailbreak | Apache 2.0 | Hugging Face, PyPI |
| Solstrel MCP Guard Small | No disponible | No disponible | Deteccion de prompt injection (tier inferior, 35 MB) | Apache 2.0 | Hugging Face |
| Solstrel MCP Guard Nano | No disponible | No disponible | Deteccion de prompt injection (tier inferior, 11 MB) | Apache 2.0 | Hugging Face |
| Clasificadores de contenido danino genericos | Variable | Variable | Moderacion general de contenido | Variable | Variable |

Nota: no se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada. Los tiers Small y Nano son del mismo autor y familia, por lo que sirven como referencia de escalado de tamano, no como alternativas independientes.

## Limitaciones y advertencias

- Alcance limitado: el modelo esta disenado para detectar intentos de injection y jailbreak; no es un moderador general de contenido danino. Para moderacion general debe combinarse con un clasificador de seguridad dedicado.
- No aplica autorizacion de herramientas: el modelo no impone permisos de herramientas; el autor recomienda aplicar siempre least-privilege en codigo.
- Riesgo de falsos positivos: aunque el autor reporta FPR bajo (1,77 % a umbral 0,65 en NotInject), en produccion deben calibrarse los umbrales sobre datos propios; el autor proporciona una notebook de benchmark en CPU para ello.
- Evaluacion no verificada: los resultados de benchmarks son declarados por el autor (`verified: false`) y no han sido auditados de forma independiente.
- Longitud de contexto no documentada: no se especifica la ventana maxima; para textos largos el autor usa sliding-window max pooling, lo que puede afectar a la deteccion de inyecciones muy fragmentadas.
- Multilingue con matices: aunque cubre 12 idiomas, no se publican resultados desglosados por idioma, por lo que el rendimiento en idiomas distintos del ingles no esta cuantificado.
- Riesgo de evasion adversarial: como todo clasificador de texto, puede ser vulnerable a parafraseos, ofuscacion o codificacion que no reproduzcan los patrones vistos en entrenamiento.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones de atribucion mas alla de las estandar de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Tier Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Tier Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentacion: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
