# Solstrel-Labs/solstrel-mcp-guard-nano

## Resumen

Solstrel-mcp-guard-nano es un clasificador de texto de 10,97 millones de parámetros desarrollado por Solstrel-Labs, diseñado específicamente para la detección de prompt injection, jailbreaks e inyecciones indirectas en entornos de agentes y servidores MCP (Model Context Protocol). Se deriva del modelo base jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe, y se distribuye bajo licencia Apache 2.0 sin restricciones de acceso. Su propuesta de valor es la eficiencia extrema: con solo 11 MB en formato ONNX cuantizado a INT8, ofrece inferencia en CPU en torno a 3,45 ms para secuencias de 64 tokens, lo que lo hace apto para despliegues en el borde, navegadores mediante WASM y pipelines de CI/CD.

El modelo aborda un problema creciente en la seguridad de sistemas basados en LLM: la manipulación de instrucciones que llegan al modelo a través de datos no confiables. Cubre 12 idiomas (inglés, alemán, francés, español, chino, japonés, coreano, árabe, ruso, portugués, italiano y neerlandés) y se alinea con la categoría OWASP ASI01 de riesgos para agentes. Su relevancia actual radica en que ofrece una primera capa de filtrado de muy baja latencia que puede ejecutarse antes de un modelo generativo grande, reduciendo coste y superficie de ataque.

La versión documentada es la v1.1.0, publicada en diciembre de 2026, con 20 descargas y sin likes en el momento de la consulta. El repositorio ocupa 0,1 GB e incluye pesos safetensors, un export ONNX cuantizado y un tokenizador multilingüe con ventana nativa de 8k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, 4 capas) |
| Parametros totales | 10.965.506 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k tokens en tokenizador; evaluacion con chunking de ventana deslizante de 256 tokens |
| Tipos de cuantizacion | QUInt8 (ONNX cuantizado, 11,0 MB); pesos safetensors en precision original |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 4 capas y 10,97 M de parámetros, derivado mediante ajuste fino de jhu-clsp/mmBERT-small. La arquitectura ModernBERT incorpora atención con rotación posicional (RoPE) y alternancia entre atención global y local, lo que permite manejar contextos largos con menor coste computacional que un transformer clásico. La cabeza de clasificación produce dos etiquetas: BENIGN e INJECTION.

El entrenamiento parte del dataset OpenAssistant/oasst2 como fuente declarada, complementado con datos de prompt injection, jailbreaks e inyecciones indirectas. La model card indica que los ocho benchmarks públicos de evaluación son estrictamente zero-shot, es decir, ninguna fila de esos conjuntos se utilizó en entrenamiento. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado sobre etiquetas binarias. La innovación técnica principal es el export ONNX cuantizado a QUInt8 que elimina la dependencia de PyTorch en inferencia y permite ejecución en CPU y WASM.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: BENIGN e INJECTION, con puntuación de probabilidad asociada.
- Detección de prompt injection directa en entradas de usuario.
- Detección de jailbreaks y intentos de elusión de políticas del modelo.
- Detección de inyección indirecta en contenido recuperado (correo, documentos, resultados de herramientas), evaluada sobre BIPIA.
- Detección de inyección en payloads estructurados tipo JSON de llamadas a herramientas MCP.
- Soporte multilingüe nativo en 12 idiomas, incluyendo escrituras no latinas (árabe, chino, japonés, coreano, ruso).
- Ejecución en CPU sin PyTorch mediante ONNX Runtime, y en navegador mediante WASM.
- Integración directa con transformers.pipeline("text-classification", ...).
- Compatible con text-embeddings-inference y endpoints de Hugging Face según los tags del repositorio.
- No soporta tool calling, agentes autónomos ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en gateways de agentes: el modelo se sitúa como etapa 1 antes de un LLM grande, clasificando cada mensaje de usuario en 3,45 ms en CPU y descartando o marcando entradas sospechosas antes de que consuman tokens del modelo generativo.
- Protección de servidores MCP: se aplica sobre los payloads JSON que llegan a herramientas expuestas por MCP, detectando instrucciones embebidas en campos como el cuerpo de un correo o el resultado de una lectura de fichero, tal como muestra el ejemplo de la model card con read_email.
- Detección de inyección indirecta en pipelines RAG: al recuperar documentos, el clasificador examina cada fragmento antes de insertarlo en el contexto del LLM, mitigando ataques que llegan a través de contenido indexado.
- Moderación en aplicaciones de atención al cliente: criba en tiempo real de mensajes de usuario en 12 idiomas para bloquear intentos de manipulación del asistente, con coste de cómputo despreciable frente al modelo conversacional.
- Seguridad en CI/CD y revisión de código: integrado como paso de validación que inspecciona descripciones de pull requests, issues y comentarios en busca de instrucciones dirigidas a agentes de código automatizados.
- Despliegue en el borde y navegador: al ejecutarse como ONNX de 11 MB en WASM, permite filtrar entradas en el propio cliente sin enviar datos a un servidor, útil en aplicaciones con requisitos de privacidad.
- Evaluación por lotes de registros históricos: la ventana deslizante de 256 tokens y el bajo coste por inferencia permiten reescanear grandes volúmenes de logs o conversaciones archivadas en busca de patrones de ataque.

## Benchmarks y rendimiento

Resultados declarados por el autor, todos en evaluación estrictamente zero-shot sobre el modelo ONNX QUInt8 de 11,01 MB con chunking de ventana deslizante de 256 tokens. La columna de comparación reproduce los valores que el autor incluye en su model card para otros modelos.

| Benchmark (zero-shot) | solstrel-mcp-guard-nano v1.1 (11 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC 5 suites | 0,8335 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9077 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,8903 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9868 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,6506 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirecto (test, sliding-window) | 0,7320 | 0,3611 | 0,6085 | 0,6635 |
| NotInject FPR duro (p >= 0,65) | 12,39 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (test, no visto) | 0,7975 | no disponible | no disponible | no disponible |
| JailbreakBench / JBB-200 (no visto) | 0,6888 | 0,5996 | no disponible | no disponible |

El dato de latencia declarado por el autor es de 3,45 ms en CPU para secuencias de 64 tokens sobre el modelo INT8 ONNX. No se han publicado métricas de throughput para lotes grandes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula en GPU; el modelo ONNX cuantizado ocupa 11,0 MB y puede ejecutarse íntegramente en CPU o en memoria compartida.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede alojarlo con consumo de memoria despreciable, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier GPU consumer y en dispositivos de borde; también en navegador mediante WASM.
- Opciones de despliegue: transformers.pipeline, ONNX Runtime (onnx/model_quantized.onnx), paquete solstrel-guard (pip install solstrel-guard), text-embeddings-inference y endpoints compatibles de Hugging Face. No se menciona soporte explícito de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia: 3,45 ms por inferencia en CPU con L=64 según el autor; el throughput no se especifica, pero por el tamaño y la latencia por llamada es adecuado para cribado de alta frecuencia.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Media AUC zero-shot | FPR NotInject | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| solstrel-mcp-guard-nano | 10,97 M / 11 MB ONNX | 8k tokenizador, chunking 256 | 0,8335 | 12,39 % | Apache 2.0 | Hugging Face, sin gate |
| protectai-v2 | no disponible / 738 MB | no disponible | 0,7913 | 41,00 % | no disponible | Hugging Face |
| deepset-deberta-v3 | no disponible / 738 MB | no disponible | 0,7351 | 69,91 % | no disponible | Hugging Face |
| fmops-distilbert | no disponible / 268 MB | no disponible | 0,7328 | 71,09 % | no disponible | Hugging Face |

La ventaja diferencial del modelo es la relación entre tamaño (unas 67 veces menor que los modelos de 738 MB) y rendimiento agregado, junto con la tasa de falsos positivos más baja en el conjunto NotInject. Su punto débil es deepset/prompt-injections, donde los modelos DeBERTa y DistilBERT alcanzan AUC superiores a 0,98 frente a 0,9077.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no razona, no sigue instrucciones ni produce texto; solo etiqueta entradas.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene replicarlos en el dominio propio antes de confiar en ellos.
- El AUC en jayavibhav/pi-safety (0,6506) y en JailbreakBench/JBB-200 (0,6888) es moderado, lo que indica menor robustez ante ataques no vistos de esas familias.
- La tasa de falsos positivos del 12,39 % sobre entradas benignas con palabras gatillo implica que bloquear automáticamente con umbral 0,65 generará rechazos incorrectos; se recomienda usar el modelo como señal de riesgo y no como bloqueo duro.
- La evaluación con ventana deslizante de 256 tokens implica que ataques distribuidos a lo largo de documentos muy largos pueden fragmentarse y perder contexto.
- No se documentan sesgos específicos ni auditorías de equidad; al entrenar sobre oasst2 y datasets de seguridad en inglés mayoritariamente, el rendimiento en idiomas no latinos puede ser inferior al reportado en inglés.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no exime de responsabilidad sobre los fallos de clasificación en producción.
- No se especifica la composición exacta del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar la cobertura de ataques.
- El modelo no sustituye a una defensa en profundidad: la propia model card lo presenta como una etapa de cribado dentro de una estrategia por capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Demo en CPU (HF Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Cuaderno de inicio rápido en Colab: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Licencia en GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard/blob/main/LICENSE
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset declarado: https://huggingface.co/datasets/OpenAssistant/oasst2
