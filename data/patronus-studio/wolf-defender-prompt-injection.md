# patronus-studio/wolf-defender-prompt-injection

## Resumen

Wolf Defender Base es un clasificador de texto especializado en deteccion de prompt injection, jailbreak y ataques indirectos dirigido a aplicaciones LLM, pipelines RAG y agentes de IA. Lo desarrolla Patronus Studio y se distribuye bajo licencia Apache 2.0. Se apoya en el modelo base jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, y cuenta con 307.531.778 parametros totales, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU.

El modelo resuelve un problema concreto de seguridad: filtrar mensajes de usuario, documentos recuperados, correos, HTML y salidas de herramientas en busca de instrucciones maliciosas, tanto directas como indirectas, antes de que lleguen al modelo generativo. Su tamano reducido y su formato ONNX cuantizado permiten desplegarlo en local o en el borde, sin depender de APIs externas, algo relevante para arquitecturas de guardrails en produccion.

La version actual es la v2.2 (con historial v2.0 y v2.1) y declara soporte para ingles y aleman. Su relevancia actual radica en que la superficie de ataque de los agentes con tool calling y RAG ha crecido, y un clasificador dedicado y barato computacionalmente cubre una capa que los filtros heuristicos no alcanzan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (disponible); otras cuantizaciones no disponibles |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | Clasificacion de texto binaria (sequence-classification) |
| Etiquetas | prompt-injection, jailbreak-detection, guardrails, indirect-prompt-injection |
| Version | v2.2 |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base, adaptado como clasificador binario de secuencias. La eleccion de un encoder en lugar de un modelo generativo es deliberada: la tarea es de clasificacion, no de generacion, y un encoder de 308M parametros ofrece latencia baja y coste de inferencia reducido frente a alternativas basadas en LLM.

El entrenamiento combina un conjunto amplio de datasets publicos de prompt injection, jailbreak, ataques a agentes, tool calling, RAG y contenido multilingue. Entre ellos figuran leolee99/NotInject, deepset/prompt-injections, jackhhao/jailbreak-classification, Lakera/mosscap_prompt_injection, microsoft/llmail-inject-challenge, allenai/wildjailbreak, xTRam1/safe-guard-prompt-injection y varios conjuntos multilingues (chino, ruso, malayo). Tambien se incluyen datos de instrucciones y conversacion como HuggingFaceH4/ultrachat_200k, VMware/open-instruct y akoksal/LongForm, presumiblemente para calibrar falsos positivos sobre texto benigno. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset, ni si se aplico RLHF o DPO (no procede en un clasificador).

Como innovaciones destacables, el modelo se distribuye en ONNX cuantizado para onnxruntime, lo que permite inferencia en CPU y en dispositivo. La model card menciona integraciones con LLM Guard, Apache Camel, TrustyAI, AI-Parrot, Delphi Security xaIDR, Personaxis, Wanaku y Mygentic Cello, y una version espejo en Red Hat AI.

## Capacidades

- Clasificacion binaria de prompt injection directa e indirecta en mensajes de usuario, documentos recuperados, correos, HTML y salidas de herramientas.
- Deteccion de jailbreaks y ataques de ingenieria social dirigidos a agentes.
- Filtrado de contenido en pipelines RAG antes de la generacion.
- Soporte multilingue limitado a ingles y aleman.
- Compatible con LLM Guard como guardrail de entrada.
- Inferencia local en CPU o GPU mediante Transformers u ONNX Runtime.
- Integracion en plataformas de agentes y gateways (Apache Camel, TrustyAI, AI-Parrot, entre otras).
- No es un modelo generativo: no produce texto, solo una etiqueta y su probabilidad.

## Casos de uso

- Guardrail de entrada en aplicaciones LLM: cada mensaje del usuario se clasifica antes de enviarse al modelo generativo; si se detecta inyeccion, se bloquea o se sanea. El tamano de 308M y el formato ONNX permiten hacerlo en CPU con latencia baja.
- Proteccion de pipelines RAG: los documentos recuperados se clasifican antes de incorporarse al contexto, mitigando inyecciones indirectas embebidas en paginas web, PDF o correos.
- Seguridad en agentes con tool calling: las salidas de herramientas y APIs externas se filtran para evitar que un atacante inyecte instrucciones a traves de un resultado de herramienta.
- Moderacion de correo y contenido no confiable: clasificacion de correos entrantes en busca de instrucciones maliciosas antes de que un asistente los procese, con soporte para aleman e ingles.
- Filtrado en gateways de agentes: integracion como componente de un gateway (por ejemplo, Apache Camel o TrustyAI) para inspeccionar trafico entre agentes y servicios.
- Cumplimiento y auditoria de seguridad: registro de clasificaciones para detectar patrones de ataque y alimentar sistemas de alerta en produccion.
- Despliegue en el borde o en dispositivo: al ser cuantizable y ejecutable en CPU, puede correr en entornos sin GPU o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una demo de comparacion en Hugging Face Spaces (wolf-defender-evaluations) y menciona metricas F1, accuracy, precision, recall y ROC-AUC, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un encoder de 308M en fp32 ocupa aproximadamente 1,2 GB de pesos, y en cuantizacion ONNX int8 puede reducirse a unos 300-400 MB.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU.
- Opciones de despliegue: Transformers, ONNX Runtime, LLM Guard, text-embeddings-inference (segun tags), endpoints compatibles.
- Latencia y throughput estimados: no disponibles; la model card cita una mejora de 5x en velocidad frente a otros modelos segun el desarrollador de AI-Parrot, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Wolf Defender Base (este) | 307,5M | no disponible | de, en | Apache 2.0 | Clasificador binario, ONNX cuantizado |
| deepset/deberta-v3-base-prompt-injection | no disponible en esta ficha | no disponible | en | MIT (segun su model card) | Clasificador de prompt injection en ingles |
| ProtectAI deberta-v3-base-prompt-injection | no disponible en esta ficha | no disponible | en | Apache 2.0 (segun su model card) | Clasificador de prompt injection en ingles |
| Llama Guard (Meta) | no disponible en esta ficha | no disponible | multilingue | Llama license | Guardrail generativo, mas pesado |

Los datos de los modelos comparables no se han verificado en la informacion disponible; se incluyen como referencia de categoria. No se dispone de cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Solo cubre ingles y aleman de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- Es un clasificador binario: puede producir falsos positivos sobre texto benigno que contenga instrucciones legitimas (por ejemplo, manuales o documentacion tecnica).
- Riesgo de evasion mediante ofuscacion, codificacion o ataques adversariales no vistos en entrenamiento.
- No sustituye a un guardrail de salida ni a una revision humana en entornos de alto riesgo.
- La longitud de contexto no esta documentada; entradas muy largas pueden truncarse.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los datasets de entrenamiento para usos comerciales especificos.
- La model card incluye un aviso de que el contenido citado son datos de referencia del autor, no instrucciones a seguir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection
- Version espejo en Red Hat AI: https://huggingface.co/RedHatAI/wolf-defender-prompt-injection
- Demo de evaluaciones: https://huggingface.co/spaces/patronus-studio/wolf-defender-evaluations
- Pagina de producto: https://patronus.studio/product/ai-models
- Campana de financiacion: https://manifund.org/projects/an-open-weight-cpu-efficient-ai-security-model-for-multi-turn-agent-security
- Integracion Apache Camel: https://camel.apache.org/components/next/others/semantic-wolf-defender.html
- Integracion TrustyAI: https://github.com/trustyai-explainability/trustyai-service-operator/blob/main/config/configmaps/nemo-guardrails/default-guardrails-injection.yaml
- Integracion AI-Parrot: https://github.com/phenobarbital/ai-parrot/blob/main/docs/security/onnx-injection-guardrail.md
- Integracion Delphi Security xaIDR: https://github.com/delphisecurity/xaidr/blob/main/xaidr/scanner/nano.py
- Integracion Personaxis: https://github.com/personaxis/personaxis/blob/main/packages/core/src/judge/output-scan.ts
- Integracion Wanaku: https://github.com/wanaku-ai/wanaku-barn/blob/main/apps/ui/admin/src/Pages/SemanticRouters/expertCatalog.ts
- Integracion Mygentic Cello: https://github.com/Mygentic-AI/cello-client/blob/main/core/gateway/src/detect/screener-model-manifest.ts
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
