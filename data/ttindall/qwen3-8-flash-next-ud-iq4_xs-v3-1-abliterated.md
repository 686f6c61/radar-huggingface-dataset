# ttindall/Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated

## Resumen

Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated es una cuantización GGUF del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario ttindall. Se trata de una versión "abliterated" (sin mecanismos de rechazo) construida a partir de la cuantización UD-IQ4_XS v3.1 de Unsloth, a la que se han sustituido 96 tensores por sus equivalentes abliterados de huihui-ai. El resultado es un modelo multimodal (texto e imagen) de arquitectura MoE con capacidades de razonamiento, tool calling y contexto largo.

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con aproximadamente 177.000 millones de parámetros totales (según los safetensors del modelo base), orientado a tareas conversacionales, agentes y visión. Esta ficha describe la variante cuantizada y abliterada, que mantiene el pipeline image-text-to-text y está pensada para despliegue local con llama.cpp o con el motor Halocline.

La relevancia de esta publicación es doble: por un lado, ofrece un GGUF de 93,7 GB (más 0,91 GB del proyector de visión) que cabe en configuraciones de una o varias GPU de consumo o profesional; por otro, aplica la abliteración sobre la receta v3.1 de Unsloth, de modo que el usuario no tiene que aplicar el parche manualmente. La licencia es la Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención y capas Gated DeltaNet/SSM; visión mediante proyector multimodal |
| Parametros totales | 176.943.899.520 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado por el autor con Halocline) |
| Tipos de cuantizacion | UD-IQ4_XS (v3.1 de Unsloth), con tensores Q8_0 y Q6_K en las capas parcheadas; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF (4 shards, 93,7 GB) + mmproj-BF16.gguf (0,91 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con capas de atención y capas Gated DeltaNet (un tipo de modelo de estado recurrente), según se deduce de los nombres de tensores del parche (`blk.N.ssm_out.weight` en 36 capas, `blk.N.attn_output.weight` en 12 capas y `blk.N.ffn_down_shexp.weight` en 48 capas de experto compartido). Esta combinación híbrida atención/SSM es característica de las arquitecturas recientes orientadas a contexto largo y eficiencia en inferencia.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card de esta variante se centra en el proceso de cuantización y abliteración: se partió de la revisión `814db05f` de Unsloth (receta "Better UD 3.1 quants"), se aplicó el parche de huihui-ai v2 con `--ablate-experts 2` sobre las tres familias de tensores (ssm_out, attn_output y ffn_down_shexp) y se verificó byte a byte que solo los 96 tensores parcheados diferían del original (466.727.155 bytes distintos, todos dentro de esos tensores). El proyector de visión se mantiene sin cambios en BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y resolución de tareas de múltiples pasos (multi-step reasoning).
- Tool calling / function calling: el autor reporta 24 de 24 casos correctos en su conjunto de pruebas.
- Capacidades de visión: procesamiento de image-text-to-text mediante el proyector mmproj-BF16; el autor reporta 3 de 3 imágenes de respuesta conocida (conteos, texto, gráfico).
- Recuperación de información en contexto largo (needle in a haystack): encontrado a 36.348 y 201.925 tokens.
- Decodificación especulativa mediante MTP drafter (aceptación de borradores del 68 % al 95 % en seis prompts).
- Capacidades multilingües: no disponible (no se detallan idiomas).
- Modo "uncensored": la abliteración elimina la mayoría de los rechazos del modelo original.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones o analizar documentos extensos (contratos, informes, bases de código) sin truncar, lo que lo hace adecuado para atención al cliente técnica o análisis documental.
- Análisis de imágenes en pipelines de documentación: gracias al proyector de visión, puede extraer texto de capturas, interpretar gráficos o describir diagramas en flujos de digitalización.
- Automatización de agentes con tool calling: los 24 de 24 casos de tool calling reportados permiten integrarlo en orquestadores de agentes que invocan APIs, bases de datos o funciones externas.
- Generación y revisión de código en local: el modelo base Qwen está orientado a tareas de código; esta variante permite ejecutarlo en hardware propio para pipelines de CI/CD o asistentes de programación sin depender de la nube.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, comparar respuestas frente al modelo original y analizar sesgos.
- Procesamiento de corpus largos con decodificación especulativa: el MTP drafter (68-95 % de aceptación) acelera la generación en tareas de resumen o extracción sobre documentos de cientos de miles de tokens.
- Despliegue en estación de trabajo con una RTX 4090: el autor lo probó con 24 GB de VRAM usando el motor Halocline y caché KV int8, lo que abre el uso local para prototipado e investigación.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento reportados son pruebas funcionales y de velocidad:

| Prueba | Resultado (abliterated) | Resultado (stock v3.1) |
|---|---|---|
| Tool calls (24 casos) | 24 de 24 | no reportado |
| Visión (3 imágenes) | 3 de 3 | no reportado |
| Needle a 36.348 tokens | encontrado | no reportado |
| Needle a 201.925 tokens | encontrado | no reportado |
| Aceptación MTP (6 prompts) | 68 % a 95 % | 67 % a 95 % |
| Decodificación (6 prompts) | 83 a 191 tok/s | 90 a 142 tok/s |
| Prefill a 36K / 202K (Halocline) | 6.238 / 3.961 tok/s | no reportado |

El autor advierte que no ejecutó ninguna puerta de KLD ni benchmark contra el modelo BF16, y que nadie ha medido el error de los 96 tensores abliterados frente a BF16.

## Requisitos de hardware

- VRAM estimada: el GGUF IQ4_XS ocupa 93,7 GB, más 0,91 GB del proyector de visión; se necesita al menos esa cantidad de memoria (o memoria unificada) para cargar los pesos, más espacio para caché KV.
- GPU probada: una RTX 4090 de 24 GB con el motor Halocline (sparse engine), caché KV int8 y contexto de 262.144 tokens. No se especifica si los pesos se descargan a RAM del sistema o se usa una configuración multi-GPU; el tamaño del archivo excede la VRAM de una sola 4090, por lo que el autor debe emplear offloading o un motor con gestión de memoria fuera de GPU.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se necesitan configuraciones multi-GPU (por ejemplo, 2× A100 80 GB, 2× H100, o varias RTX 4090/5090 con offloading).
- Cabe en GPU de consumo: solo con offloading o configuraciones multi-GPU; una sola RTX 4090 no puede alojar los 93,7 GB de pesos.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`), Halocline (solo sm_89), y MTP drafter de Unsloth (`mtp-Qwen3.8-Flash-Next-Q8_0.gguf`, 4,1 GB) para decodificación especulativa.
- Latencia y throughput: 83-191 tok/s de decodificación y 3.961-6.238 tok/s de prefill en la RTX 4090 con Halocline, según las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated (esta ficha) | ~177 B totales (MoE) | 262.144 | Sí | Qwen Community 1.0 | GGUF |
| Qwen3.8-Flash-Next (stock, Unsloth UD-IQ4_XS v3.1) | ~177 B totales (MoE) | 262.144 | Sí | Qwen Community 1.0 | GGUF |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | ~177 B totales (MoE) | no disponible | Sí | Qwen Community 1.0 | GGUF |

La comparación se limita a las variantes del mismo modelo base mencionadas en la información disponible; no se aportan datos de benchmarks comparativos frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina la mayoría de los rechazos: el modelo responderá a solicitudes que el modelo original declina (el autor cita ejemplos de lock picking, phishing y keyloggers). Es responsabilidad del usuario revisar las salidas y cumplir la legislación aplicable.
- No se ha medido la degradación de calidad de los 96 tensores abliterados frente a BF16 (sin puerta KLD ni benchmark); el impacto en precisión es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- La licencia Qwen Community License 1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo en `LICENSE`.
- El motor Halocline solo funciona en sm_89 (arquitectura Ada Lovelace); otras GPU requieren llama.cpp u otro runtime.
- El tamaño del GGUF (93,7 GB) exige hardware con memoria suficiente o estrategias de offloading; no es desplegable en una sola GPU de consumo sin más.
- El autor no reporta pruebas de estabilidad en producción ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttindall/Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Guía MTP de Unsloth: https://unsloth.ai/docs/models/qwen3.8-next#mtp-guide
- Motor Halocline: https://github.com/T-Crypt/halocline
