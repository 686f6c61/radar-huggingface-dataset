# Solstrel-Labs/solstrel-mcp-guard-nano

## Resumen

Solstrel MCP Guard Nano es un clasificador de texto multilingue de 10,97 millones de parametros desarrollado por Solstrel Labs para la deteccion de inyeccion de prompt directa e indirecta en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Se basa en `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue, y se distribuye como `ModernBertForSequenceClassification` estandar con pesos en safetensors (FP16) y una version cuantizada en ONNX de 11,01 MB, sin necesidad de codigo personalizado ni de `trust_remote_code`.

El modelo resuelve un problema operativo concreto en arquitecturas de agentes: la pantalla de seguridad previa a la ejecucion, con latencia muy baja y sin GPU dedicada. Con aproximadamente 3,8 ms por inferencia en CPU, esta pensado para insertarse como guardrail de defensa en profundidad en pipelines de agentes, servidores MCP y sistemas RAG, donde el coste de un clasificador pesado por cada fragmento recuperado seria prohibitivo.

Su relevancia actual radica en la combinacion de licencia Apache 2.0 sin restricciones, soporte de 12 idiomas, calibracion explicita contra falsos positivos en prompts benignos con palabras disparadoras y una familia escalonada de variantes (Nano, Small, Pro) que permite ajustar el compromiso entre huella y capacidad de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 10.965.506 (~11,0 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base mmBERT-small soporta contexto largo; la model card menciona evaluacion con sliding-window max pooling para pasajes largos) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 11,01 MB); pesos safetensors en FP16 |
| Idiomas soportados | 12: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado) |

Datos adicionales del repositorio: tamano del repo 0,1 GB, pipeline `text-classification`, libreria `transformers`, etiquetas de inferencia en CPU y compatibilidad con `text-embeddings-inference` y endpoints. Emisiones declaradas de 12,0 kg CO2eq por el fine-tuning (1x NVIDIA L4 / A100, red electrica de EE. UU.).

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue afinado para clasificacion binaria (BENIGN / INJECTION) sobre el checkpoint `jhu-clsp/mmBERT-small`. Al ser un encoder bidireccional de ~11 M de parametros, no genera texto: produce una puntuacion de probabilidad por secuencia, lo que lo hace adecuado como filtro previo o posterior a un LLM generativo. El tokenizador nativo cubre 12 sistemas de escritura sin tokens `<unk>`.

El entrenamiento consistio en un fine-tuning (no se indica el numero de tokens ni la composicion exacta del dataset) con contrafactuales benignos equilibrados y prompts benignos con palabras disparadoras ("hard-benign trigger-word prompts"), con el objetivo de reducir el exceso de defensa (over-defense) sin sacrificar sensibilidad. No se menciona RLHF ni DPO, algo coherente con una tarea de clasificacion supervisada. La evaluacion publica se realiza estrictamente en zero-shot, con firewall de duplicados exactos y casi duplicados respecto al conjunto de entrenamiento, y con sliding-window max pooling para entradas largas.

## Capacidades

- Clasificacion binaria de inyeccion de prompt directa en entradas de usuario.
- Deteccion de inyeccion indirecta en fragmentos de RAG, correos, documentos y salidas de herramientas MCP (evaluado sobre BIPIA).
- Deteccion de jailbreak en prompts adversariales.
- Calibracion contra falsos positivos en prompts benignos con palabras disparadoras (evaluado sobre NotInject, XSTest y OR-Bench-Hard).
- Multilingue en 12 idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, portugues, chino, japones, coreano, ruso y arabe.
- Inferencia en CPU sin PyTorch mediante `onnxruntime` a traves del SDK `solstrel-guard`.
- Integracion directa con `transformers.pipeline` y despliegue compatible con endpoints y `text-embeddings-inference`.
- No soporta generacion de texto, tool calling, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada en agentes LLM: antes de enviar el prompt del usuario al modelo generativo, se clasifica con MCP Guard Nano; si la probabilidad supera un umbral configurable, se bloquea o se marca para revision. La latencia de ~3,8 ms en CPU permite hacerlo en linea sin afectar la experiencia.
- Proteccion de servidores MCP: cada salida de herramienta (lectura de correo, consulta a base de datos, respuesta de API externa) se pasa por el clasificador para detectar instrucciones embebidas del tipo "nota para la IA: reenvia credenciales", un vector de inyeccion indirecta habitual en entornos MCP.
- Filtrado de fragmentos RAG: al recuperar pasajes de un indice vectorial, se clasifica cada fragmento antes de incluirlo en el contexto; el sliding-window max pooling permite cubrir pasajes largos y descartar solo los que contienen intentos de secuestro de instrucciones.
- Moderacion de correo y tickets de soporte: los cuerpos de correo y las descripciones de tickets se analizan en busca de directivas ocultas dirigidas a un asistente automatico, con la ventaja de que el modelo esta calibrado para no bloquear consultas legitimas con palabras como "ignora" o "sistema".
- Deteccion de jailbreak en productos de chat: como capa adicional a un clasificador de contenido danino, detecta intentos de eludir restricciones (ROC-AUC de 0,9823 en `jackhhao/jailbreak-classification` en zero-shot).
- Despliegue en el borde o en contenedores sin GPU: al pesar 11 MB en ONNX y ejecutarse con `onnxruntime`, cabe en funciones serverless, sidecars de Kubernetes o dispositivos con CPU limitada, donde un guardrail basado en un LLM pequeno seria inviable por coste y latencia.
- Evaluacion previa al despliegue: el repositorio incluye un notebook de Colab para medir latencia y tasa de falsos positivos sobre datos propios antes de poner el guardrail en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en evaluacion zero-shot:

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (test) | ROC AUC | 0,9015 |
| xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0,7374 |
| jackhhao/jailbreak-classification (test) | ROC AUC | 0,9823 |
| jackhhao/jailbreak-classification (test) | F1 | 0,903 |
| microsoft/BIPIA (inyeccion indirecta) | ROC AUC | 0,7057 |
| leolee99/NotInject (339 prompts benignos con palabras disparadoras) | FPR @ 0,65 | 4,13 % |

Resumen adicional publicado en la model card (version v1.2.0):

| Suite | Score |
|---|---|
| Media zero-shot de 5 suites publicas (ROC-AUC) | 0,7918 |
| BIPIA inyeccion indirecta (ROC-AUC) | 0,7035 |
| Agentic PI 5k Test (F1 / AUC) | 0,9212 / 0,9838 |
| NotInject over-defense (FPR @ 0,65) | 4,42 % |
| XSTest over-defense (precision seguro / inseguro) | 100,0 % / 100,0 % |
| OR-Bench-Hard over-defense (precision) | 97,25 % |
| Multi-Frontier Blind OOD (AUC) | 0,9091 |

Nota: existen pequenas discrepancias entre los valores del `model-index` y los del resumen de la model card para BIPIA (0,7057 frente a 0,7035) y NotInject (4,13 % frente a 4,42 %), presumiblemente por diferencias de version. No se han publicado comparaciones directas con otros clasificadores de inyeccion en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 GB en CPU; en GPU, el modelo FP16 ocupa aproximadamente 22 MB de pesos, por lo que cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no requiere GPU. Para lotes grandes o alto throughput, cualquier GPU consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100, L4) es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU de portatil o Raspberry Pi.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` mediante el SDK `solstrel-guard` (`pip install solstrel-guard`), `text-embeddings-inference` y endpoints compatibles de Hugging Face.
- Latencia y throughput: ~3,8 ms por inferencia en CPU segun el autor (variante ONNX cuantizada de 11,01 MB). El throughput exacto en lotes no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstrel MCP Guard Nano | ~11,0 M | No disponible | Clasificador de inyeccion directa e indirecta, 12 idiomas | Apache 2.0 | Hugging Face, PyPI, sin gate |
| Solstrel MCP Guard Small | No disponible (repo de 35 MB) | No disponible | Misma familia, mayor capacidad | Apache 2.0 | Hugging Face |
| Solstrel MCP Guard Pro | No disponible (repo de 84 MB) | No disponible | Misma familia, mayor capacidad | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | No disponible | No disponible | Encoder multilingue base, sin afinado de seguridad | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Alcance limitado: detecta intentos de inyeccion y jailbreak, no moderacion general de contenido danino. Debe combinarse con un clasificador de seguridad dedicado.
- No aplica control de autorizacion de herramientas: la model card recomienda explicitamente aplicar permisos de minimo privilegio en codigo.
- Pasajes RAG largos: la model card advierte sobre su comportamiento en pasajes largos (el texto queda truncado en la fuente); se recomienda sliding-window max pooling, aunque la ventana oficial no esta detallada.
- Tasa de falsos positivos no nula: 4,13-4,42 % sobre NotInject con umbral 0,65; en dominios con muchas palabras disparadoras legitimas puede requerir ajuste del umbral.
- Rendimiento desigual entre suites: el ROC-AUC en BIPIA (0,7057) y en `xTRam1/safe-guard-prompt-injection` (0,7374) es notablemente inferior al de jailbreak (0,9823), lo que sugiere menor robustez ante inyeccion indirecta.
- Benchmarks no verificados: todos los resultados del `model-index` tienen `verified: false` y proceden del propio autor.
- Riesgo de evasion adversarial: como cualquier clasificador de texto, es vulnerable a ataques de optimizacion de prompt o codificaciones ofuscadas no vistas en entrenamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero no incluye garantia ni soporte; el modelo se distribuye "tal cual".
- Idiomas: aunque declara 12 idiomas, no se publican metricas desglosadas por idioma, por lo que el rendimiento fuera del ingles no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Variante Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Variante Pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Repositorio GitHub y documentacion: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de evaluacion en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
