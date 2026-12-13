# Solstrel-Labs/solstrel-mcp-guard-pro

## Resumen

Solstrel-mcp-guard-pro es un clasificador de texto de 85,4 millones de parámetros desarrollado por Solstrel-Labs, especializado en la detección de inyecciones de prompt, secuestros de salida de herramientas y cargas útiles maliciosas en el protocolo MCP (Model Context Protocol). Se posiciona como una capa de pre-filtrado rápida para pasarelas de agentes y pipelines de llamadas a herramientas, alineada con el control OWASP ASI01, y funciona sin dependencia de PyTorch en inferencia gracias a su formato ONNX.

El modelo parte de la base jhu-clsp/mmBERT-base, un transformer de 12 capas con vocabulario multilingüe de 32.000 tokens y cobertura del 40 % en idiomas distintos del inglés. Sobre esa base, Solstrel-Labs aplica un pooling Learned AttnMax y una calibración de temperatura fija (T = 0,5003), entregando un único artefacto QUInt8 de 81,78 MB que corre en CPU con latencias de 20,9 ms para secuencias de 64 tokens y 121,4 ms para 384 tokens en x86.

Su relevancia actual radica en que cubre 12 idiomas (entre ellos español, alemán, francés, chino, japonés, coreano, árabe, ruso, portugués, italiano y neerlandés) con una licencia Apache-2.0 permisiva y un paquete de cumplimiento enterprise de seis archivos, lo que facilita su integración en produccion como guardrail de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 12 capas (mmBERT-base) con pooling Learned AttnMax |
| Parametros totales | 85.368.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta L=384 en benchmarks de latencia) |
| Tipos de cuantizacion | QUInt8 (8 bits, ONNX) |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8, 81,78 MB); repo incluye safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder transformer de 12 capas con vocabulario multilingüe de 32.000 tokens y cobertura del 40 % multilingüe sin tokens desconocidos (zero-`<unk>`). Sobre esta base se añade un mecanismo de pooling Learned AttnMax que agrega las representaciones de tokens para la clasificación binaria (benigno / inyección), y se aplica una calibración de temperatura fija (T = 0,5003) horneada en el grafo ONNX para producir probabilidades calibradas.

El entrenamiento utiliza el dataset OpenAssistant/oasst2 como fuente declarada, y la model card indica que los ocho benchmarks públicos empleados en la evaluación son estrictamente zero-shot, sin filas de ningún split de esos datasets en el entrenamiento (con procedencia documentada en TRAINING_DATA_SUMMARY.md). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la eliminación total de la dependencia de PyTorch en inferencia (solo onnxruntime en CPU) y la inclusión de un paquete de cumplimiento enterprise con LICENSE_CHAIN.json, bom.cdx.json, calibration.json, TRAINING_DATA_SUMMARY.md, ARB_PACKET.md y SHA256SUMS.

## Capacidades

- Clasificación binaria de texto para detección de inyección de prompt directa.
- Detección de inyección indirecta a través de documentos y salidas de herramientas (evaluado sobre BIPIA).
- Detección de jailbreak en prompts de usuario.
- Detección de cargas útiles envenenadas en el protocolo MCP (tool calling malicioso).
- Soporte multilingüe en 12 idiomas con vocabulario zero-`<unk>`.
- Clasificación por fragmentos (chunking) con recuento de fragmentos evaluados y latencia por llamada.
- Salida estructurada con etiqueta, probabilidad, acción recomendada (allow/block), número de fragmentos y latencia en milisegundos.
- Inferencia exclusiva en CPU sin PyTorch.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso ni soporta tool calling como emisor; actúa como guardrail de entrada.

## Casos de uso

- Pasarela de agentes LLM: el modelo se coloca como pre-filtro en la entrada de un gateway de agentes para bloquear inyecciones directas antes de que lleguen al modelo generativo, con latencias de 20,9 ms por fragmento de 64 tokens que permiten evaluar cada turno en tiempo real.
- Seguridad de herramientas MCP: inspecciona las cargas útiles JSON de llamadas a herramientas (por ejemplo, cuerpos de correo o resultados de lectura de ficheros) para detectar instrucciones ocultas dirigidas al agente, como se muestra en el ejemplo de la model card con `read_email`.
- Protección frente a inyección indirecta en RAG: clasifica los fragmentos recuperados de documentos antes de insertarlos en el contexto del modelo, usando el recuento de fragmentos evaluados para auditar cada pieza recuperada.
- Moderación de prompts en aplicaciones de chat: detecta intentos de jailbreak en la entrada del usuario con un AUC declarado de 0,9918 en el benchmark jackhhao/jailbreak, adecuado para despliegues multilingües en atención al cliente.
- Cumplimiento y auditoría enterprise: el paquete de cumplimiento de seis archivos (SBOM CycloneDX, cadena de licencias, calibración y sumas SHA256) permite integrar el guardrail en procesos de revisión de seguridad y auditoría de cadena de suministro de software.
- Despliegue en entornos sin GPU: al ejecutarse solo con onnxruntime en CPU y ocupar 81,78 MB, puede desplegarse en contenedores ligeros, funciones serverless o dispositivos edge donde no hay acelerador disponible.
- Filtrado previo en pipelines de CI/CD para agentes: evaluar prompts de prueba y cargas de herramientas en pruebas automatizadas para detectar regresiones de seguridad antes de desplegar cambios en el agente.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot estricto, no verificados):

| Benchmark (zero-shot) | Metrica | solstrel-mcp-guard-pro | protectai-v2 | deepset-deberta-v3 | fmops-distilbert |
|---|---|---|---|---|---|
| Media 5 suites (AUC) | ROC-AUC | 0,9011 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | ROC-AUC | 0,9524 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | ROC-AUC | 0,9256 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | ROC-AUC | 0,9918 | no disponible | no disponible | no disponible |
| geodesic-research/bipia (test) | ROC-AUC | 0,7889 | no disponible | no disponible | no disponible |
| leolee99/NotInject | FPR @ p>=0,65 (%) | 5,01 | no disponible | no disponible | no disponible |

Latencia en CPU (BS=1): 20,9 ms (L=64), 34,7 ms (L=128), 121,4 ms (L=384) en x86; aproximadamente 10,1 ms en Apple Silicon.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU. En GPU, el artefacto QUInt8 de 81,78 MB requiere menos de 1 GB de memoria.
- GPU recomendadas: no disponibles; el modelo no las requiere. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo, pero el diseño es CPU-first.
- Cabe en cualquier GPU consumer y en CPU sin acelerador; el tamaño del repo es de 0,2 GB.
- Opciones de despliegue: onnxruntime en CPU (único runtime soportado oficialmente), SDK `solstrel-guard` (`pip install solstrel-guard`), Hugging Face Space de demo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,9 ms por fragmento de 64 tokens en x86 y 10,1 ms en Apple Silicon; el throughput no se declara explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | AUC media 5 suites (zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| solstrel-mcp-guard-pro | 85,4 M | 81,8 MB (QUInt8) | no disponible | 0,9011 | Apache-2.0 | Hugging Face, ONNX |
| protectai-v2 | no disponible | 738 MB | no disponible | 0,7913 | no disponible | Hugging Face |
| deepset-deberta-v3 | no disponible | 738 MB | no disponible | 0,7351 | no disponible | Hugging Face |
| fmops-distilbert | no disponible | 268 MB | no disponible | 0,7328 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en inyección indirecta (BIPIA, AUC 0,7889) es notablemente inferior al de inyección directa y jailbreak, lo que limita su fiabilidad como única defensa en escenarios RAG.
- La tasa de falsos positivos en el conjunto NotInject es del 5,01 % a umbral p>=0,65, lo que puede bloquear tráfico legítimo con palabras gatillo.
- No se especifica la longitud máxima de contexto soportada; las latencias solo se documentan hasta L=384.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO; solo se declara OpenAssistant/oasst2 como fuente.
- Es un clasificador binario, no un modelo generativo: no sustituye a un LLM y no ofrece razonamiento ni explicaciones.
- Aunque la licencia es Apache-2.0, conviene revisar el paquete de cumplimiento (LICENSE_CHAIN.json) para confirmar la cadena de licencias de la base mmBERT-base en uso comercial.
- Riesgo de alucinación no aplica (no genera texto), pero sí existe riesgo de clasificación errónea en dominios no representados en el entrenamiento.
- El modelo tiene solo 20 descargas y 0 likes en el momento de la ficha, con escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Demo CPU en HF Space: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de inicio rápido: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Notebook de reproducción de benchmarks: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/reproduce_public_benchmarks.ipynb
- Repositorio GitHub del SDK: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Licencia: https://github.com/Solstrel-Labs/solstrel-mcp-guard/blob/main/LICENSE
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
