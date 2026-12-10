# patronus-studio/wolf-defender-prompt-injection-small

## Resumen

Wolf Defender Small es un clasificador de seguridad para deteccion de prompt injection desarrollado por Patronus Studio. Se trata de un modelo de 141 millones de parametros basado en `jhu-clsp/mmBERT-small`, un encoder multilingue derivado de la familia ModernBERT, afinado para una tarea de clasificacion binaria: distinguir entre entradas benignas e intentos de inyeccion de prompt, tanto directos como indirectos. Su proposito es actuar como guardrail en aplicaciones LLM, pipelines RAG y agentes de IA, filtrando mensajes de usuario, documentos recuperados, correos, HTML y salidas de herramientas antes de que lleguen al modelo generativo.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones, y esta disenado explicitamente para despliegue local y en el borde (edge), con soporte para inferencia en CPU mediante ONNX Runtime. Esta optimizado para latencia baja y ejecucion en dispositivos sin GPU, lo que lo hace atractivo para entornos donde no se quiere enviar datos sensibles a servicios externos.

Su relevancia actual radica en el auge de agentes autonomos y sistemas RAG, donde los ataques de inyeccion de prompt (especialmente los indirectos, embebidos en documentos o resultados de herramientas) son una de las superficies de ataque mas criticas. Wolf Defender Small ofrece una capa de defensa ligera, multilingue (ingles y aleman) y facil de integrar en stacks existentes como LLM Guard, Apache Camel o TrustyAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small, familia ModernBERT) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (disponible en el repo); otras no disponibles |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, joblib |

## Arquitectura y entrenamiento

Wolf Defender Small parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT de aproximadamente 141 millones de parametros, optimizado para eficiencia computacional y contexto largo. Sobre esta base se aplica un cabezal de clasificacion de secuencias (sequence classification) para una tarea binaria: benigno frente a inyeccion de prompt. El modelo se distribuye con pesos en safetensors, una version ONNX (incluyendo variantes cuantizadas para CPU) y artefactos joblib, lo que facilita su integracion en distintos runtimes.

El entrenamiento utiliza una composicion amplia de datasets publicos orientados a seguridad, entre ellos `deepset/prompt-injections`, `jackhhao/jailbreak-classification`, `Lakera/mosscap_prompt_injection`, `allenai/wildjailbreak`, `microsoft/llmail-inject-challenge` y varios conjuntos multilingues (chino, ruso, malayo). Tambien incorpora datos de instrucciones y conversacion (`HuggingFaceH4/ultrachat_200k`, `VMware/open-instruct`, `akoksal/LongForm`) para reducir falsos positivos en peticiones benignas. La model card no detalla el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al ser un clasificador, el ajuste se realiza mediante entrenamiento supervisado con etiquetas binarias. La version actual es v2.2, con releases previas v2.0 y v2.1.

## Capacidades

- Clasificacion binaria de entradas de texto como benignas o maliciosas (prompt injection).
- Deteccion de inyeccion directa (instrucciones maliciosas del usuario) e indirecta (contenido embebido en documentos, correos, HTML, resultados de herramientas).
- Deteccion de jailbreak y ataques de ingenieria social orientados a agentes.
- Soporte multilingue limitado a ingles y aleman.
- Integracion como guardrail en pipelines RAG: filtrado de documentos recuperados antes de la generacion.
- Filtrado de salidas de herramientas y resultados de funciones en agentes.
- Inferencia en CPU y en dispositivo mediante ONNX Runtime (modelo cuantizado).
- Compatible con LLM Guard y con endpoints de text-embeddings-inference (segun tags del repo).
- No es un modelo generativo: no produce texto, solo una etiqueta y una puntuacion de confianza.

## Casos de uso

- Guardrail de entrada en chatbots: clasificar cada mensaje del usuario antes de enviarlo al LLM principal, bloqueando intentos de manipulacion del system prompt. Su tamano de 141M permite ejecutarlo en la misma maquina que el orquestador sin latencia apreciable.
- Seguridad en pipelines RAG: analizar los fragmentos recuperados de la base vectorial para detectar inyecciones indirectas embebidas en documentos, un vector de ataque frecuente cuando el corpus incluye contenido de terceros.
- Proteccion de agentes con tool calling: filtrar las salidas de herramientas externas (APIs, correos, paginas web) antes de reinyectarlas en el contexto del agente, evitando que un resultado manipulado secuestre el flujo de razonamiento.
- Filtrado de correo y phishing asistido por LLM: clasificar cuerpos de correo en busca de instrucciones ocultas dirigidas a asistentes de correo (caso cubierto por el dataset `llmail-inject-challenge`).
- Despliegue en el borde y entornos air-gapped: al ejecutarse en CPU con ONNX cuantizado, puede integrarse en dispositivos sin GPU o en infraestructura on-premise donde no se permite enviar datos a la nube.
- Moderacion en plataformas multilingues (ingles/aleman): screening de contenido generado por usuarios en aplicaciones europeas que operan en ambos idiomas.
- Capa de defensa en profundidad: combinarlo con otros guardrails (filtros de salida, deteccion de PII) para construir una pipeline de seguridad por capas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card menciona que existe un Space de evaluacion comparativa (`wolf-defender-evaluations`) y que Red Hat reporto "rendimiento solido" en sus propios benchmarks de prompt injection, pero no se incluyen cifras concretas de F1, accuracy, precision o recall en el material proporcionado. La metrica declarada en los metadatos es F1, accuracy, precision y recall, aunque sin valores numericos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 141M parametros, en FP32 ocupa aproximadamente 560 MB de pesos; en FP16 unos 280 MB. La version ONNX cuantizada reduce aun mas el consumo, permitiendo inferencia en CPU con pocos cientos de MB de RAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1660 pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM. Tambien funciona en CPU sin GPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (recomendado para CPU), integracion con LLM Guard, Apache Camel, TrustyAI, AI-Parrot, Delphi Security xaIDR. Compatible con text-embeddings-inference segun tags.
- Latencia y throughput: no se publican cifras exactas. La model card menciona que AI-Parrot reporta una mejora de velocidad de 5x frente a otros modelos de moderacion, pero sin datos absolutos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Wolf Defender Small | 141M | no disponible | en, de | Apache 2.0 | Deteccion de prompt injection |
| Llama Guard (Meta) | 7B-8B | no disponible | multilingue | Llama license | Moderacion general de contenido |
| Prompt Guard (Meta) | 86M | 512 tokens | multilingue | Llama license | Deteccion de jailbreak e injection |
| deepset/deberta-v3-base-prompt-injection | ~184M | 512 tokens | en | MIT | Deteccion de prompt injection |

Wolf Defender Small se posiciona como alternativa ligera y Apache 2.0 frente a Prompt Guard (licencia Llama restrictiva) y a clasificadores DeBERTa, con la ventaja de soporte ONNX cuantizado para CPU y cobertura de inyeccion indirecta. No se dispone de comparativas numericas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y aleman; entradas en otros idiomas pueden clasificarse de forma poco fiable.
- Es un clasificador binario: puede producir falsos positivos en peticiones benignas que contengan lenguaje imperativo o instrucciones legitimas (por ejemplo, resumenes de documentos que citan instrucciones).
- Riesgo de evasion: atacantes pueden ofuscar instrucciones (codificacion, traduccion, fragmentacion) para eludir la deteccion; no debe ser la unica capa de defensa.
- No detecta todas las categorias de contenido danino (PII, toxicidad, contenido ilegal); esta especializado en injection y jailbreak.
- La longitud de contexto no esta documentada; entradas muy largas pueden truncarse y perder la parte maliciosa.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los datasets de entrenamiento si se planea redistribucion.
- No hay cifras publicas de benchmarks en la informacion disponible, por lo que la evaluacion en el caso de uso concreto es responsabilidad del integrador.
- Al ser un modelo de seguridad, un fallo de clasificacion puede tener consecuencias graves en produccion; se recomienda monitorizar y calibrar umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-small
- Space de evaluacion comparativa: https://huggingface.co/spaces/patronus-studio/wolf-defender-evaluations
- Pagina de producto: https://patronus.studio/product/ai-models
- Version en Red Hat AI: https://huggingface.co/RedHatAI/wolf-defender-prompt-injection
- Integracion Apache Camel: https://camel.apache.org/components/next/others/semantic-wolf-defender.html
- Integracion TrustyAI: https://github.com/trustyai-explainability/trustyai-service-operator/blob/main/config/configmaps/nemo-guardrails/default-guardrails-injection.yaml
- Integracion AI-Parrot: https://github.com/phenobarbital/ai-parrot/blob/main/docs/security/onnx-injection-guardrail.md
- Integracion Delphi Security xaIDR: https://github.com/delphisecurity/xaidr/blob/main/xaidr/scanner/nano.py
- Integracion Personaxis: https://github.com/personaxis/personaxis/blob/main/packages/core/src/judge/output-scan.ts
- Integracion Wanaku: https://github.com/wanaku-ai/wanaku-barn/blob/main/apps/ui/admin/src/Pages/SemanticRouters/expertCatalog.ts
- Integracion Mygentic Cello: https://github.com/Mygentic-AI/cello-client/blob/main/core/gateway/src/detect/screener-model-manifest.ts
- Financiacion del proyecto: https://manifund.org/projects/an-open-weight-cpu-efficient-ai-security-model-for-multi-turn-agent-security
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
