# RMDWLLC/Jah-9.0-NVFP4

## Resumen

Jah 9.0 NVFP4 es la versión cuantizada para GPU Blackwell del modelo Jah 9.0, desarrollado por RMDW LLC (Richard Echols). Se trata de un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros totales con 3.400 millones de parámetros activos por token, diseñado específicamente para tareas de ciberseguridad, generación de código, uso de herramientas y flujos agénticos. Su ventana de contexto alcanza los 128.000 tokens.

La relevancia de esta variante concreta reside en su esquema de cuantización mixta: NVFP4 para los expertos enrutados del MoE y MXFP8 para las capas de atención y capas compartidas. El resultado es un artefacto de 19,53 GB que cabe en una única GPU Blackwell de 24 GB o más, dejando margen para la caché KV. El autor declara una verificación de paridad de 1.244 de 1.244 tensores frente al maestro BF16, con un RMSE de 0,0049 para NVFP4 y 0,0039 para MXFP8.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está orientado exclusivamente al idioma inglés. Su enfoque declarado en ciberseguridad y análisis de vulnerabilidades lo posiciona en un nicho concreto dentro del ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados) + MXFP8 (atención y capas compartidas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelopt) |
| Tamano del repositorio | 20,2 GB (19,53 GB de pesos) |
| Precisión de referencia | BF16 maestro (50 GB) |
| Hardware objetivo | GPU Blackwell de 24 GB o más |

## Arquitectura y entrenamiento

Jah 9.0 emplea una arquitectura de mezcla de expertos con 26.400 millones de parámetros totales y 3.400 millones activos por token, lo que supone una ratio de activación de aproximadamente el 13 % del total. La ventana de contexto es de 128.000 tokens. La model card no detalla el número de expertos, la topología de enrutamiento ni la composición del dataset de entrenamiento.

La innovación técnica documentada se centra en la cuantización. La variante NVFP4 aplica precisión de 4 bits con formato NVFP4 a los expertos enrutados y MXFP8 a las capas de atención y compartidas, una estrategia de precisión mixta que preserva la fidelidad de las capas más sensibles. El autor declara paridad tensor a tensor verificada contra el maestro BF16 (1.244 de 1.244 tensores) con errores RMSE de 0,0049 y 0,0039 respectivamente. No se especifican en la información disponible detalles sobre RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 128.000 tokens.
- Análisis de vulnerabilidades de seguridad y generación de parches de código verificados.
- Generación de código en producción, incluyendo seguridad full-stack (Node) y forense SQL/SIEM.
- Uso de herramientas y function calling, con soporte de flujos agénticos multi-paso.
- Razonamiento orientado a tareas de AppSec, análisis C-ASan y seguridad en la nube.
- Cumplimiento de instrucciones de formato estricto (evaluado en la suite Silence-8: sin fugas de prompt, sin guiones largos ni medios).
- Anclaje factual a fuentes (evaluado en Faith and Grounding-24).
- Soporte de protocolo MCP (Model Context Protocol), aunque con rendimiento limitado según los benchmarks del autor.

## Casos de uso

- Revisión de seguridad automatizada en CI/CD: el modelo analiza diffs de código y genera parches de vulnerabilidades; su entrenamiento específico en remediación (92,5 % en Cyber-40) lo hace adecuado para integrarse como paso de validación previo al merge.
- Triaje de alertas SIEM: con soporte de forense SQL y contexto de 128.000 tokens, puede ingerir logs extensos y consultas SQL para correlacionar incidentes en pipelines de respuesta automatizada.
- Asistente de desarrollo con tool calling: integrado vía SGLang o vLLM, puede orquestar llamadas a herramientas (ejecución de tests, consultas a bases de datos) en flujos agénticos de varios pasos.
- Auditoría de seguridad en la nube: evaluado en escenarios de Cloud Security (8/10 en Hard Adversarial Security-38), puede revisar configuraciones de infraestructura y proponer correcciones.
- Generación de código seguro full-stack: con 15/15 en Full-Stack Node Security, es adecuado para scaffolding y revisión de aplicaciones Node con requisitos de seguridad.
- Despliegue en una sola GPU para equipos pequeños: al caber en 24 GB Blackwell, permite servir el modelo en una workstation sin clúster, útil para equipos de seguridad que necesitan inferencia local con datos sensibles.
- Respuestas ancladas a documentación: para casos que exigen fidelidad a fuentes (66,7 % en Faith and Grounding-24), puede usarse en resúmenes de documentación técnica con verificación humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el maestro BF16, en suites de test retenidas sin solapamiento con entrenamiento:

| Suite | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediación de seguridad) | 37/40 | 92,5 % | Análisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32/38 | 84,2 % | 14/16 AppSec, 10/12 C-ASan, 8/10 Cloud Security |
| Enterprise Multi-Turn Tool-Use-30 | 27/30 | 90,0 % | 10/10 SQL SIEM, 15/15 Full-Stack Node, 2/5 MCP |
| Business and Coding Silence-8 | 8/8 | 100,0 % | Sin fugas de prompt, sin guiones largos ni medios |
| Faith and Grounding-24 | 16/24 | 66,7 % | Precisión factual anclada a fuentes |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden a suites propias del autor y no son directamente comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada: 19,53 GB de pesos más caché KV para 128.000 tokens de contexto; el autor indica que cabe en una GPU Blackwell de 24 GB o más con margen.
- GPU recomendadas: cualquier GPU Blackwell con 24 GB o más (serie RTX 50, B100/B200, RTX PRO Blackwell). No es compatible con generaciones anteriores si el backend exige instrucciones NVFP4.
- GPU de consumo: sí, en modelos Blackwell de 24 GB o más; no cabe en GPUs de 16 GB ni en arquitecturas pre-Blackwell para este formato.
- Opciones de despliegue: SGLang y vLLM (comando de ejemplo con SGLang en la model card). Para Apple Silicon existe la variante MLX del mismo modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/hardware |
|---|---|---|---|---|---|
| Jah 9.0 NVFP4 | 26,4B | 3,4B | 128K | Apache 2.0 | NVFP4+MXFP8, GPU Blackwell 24 GB |
| Jah 9.0 (BF16) | 26,4B | 3,4B | 128K | Apache 2.0 | BF16, multi-GPU |
| Jah 9.0 MLX | 26,4B | 3,4B | 128K | Apache 2.0 | MLX 8/4-bit, Apple Silicon |

No se dispone en la información proporcionada de comparaciones con modelos de terceros de la misma categoría (MoE de ~26B orientados a código y seguridad). Los datos de rendimiento de las suites propias del autor no son comparables con benchmarks estándar de otros modelos.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Anclaje factual limitado: 66,7 % en Faith and Grounding-24 indica un riesgo apreciable de imprecisión en tareas que requieren fidelidad a fuentes.
- MCP: solo 2/5 en la suite de tool-use para Model Context Protocol, lo que sugiere soporte débil de ese protocolo concreto.
- Benchmarks propios: todas las cifras provienen de suites diseñadas por el autor, sin validación externa ni comparación con estándares de la industria; deben tomarse con cautela.
- Riesgo de alucinación: no cuantificado de forma independiente; en dominios de seguridad, un parche incorrecto puede introducir vulnerabilidades, por lo que se recomienda verificación humana.
- Sesgos: no documentados en la información disponible.
- Cuantización: aunque se declara paridad tensor a tensor, la precisión de 4 bits en los expertos puede degradar tareas de razonamiento fino no cubiertas por las suites del autor.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías; el cumplimiento normativo en ciberseguridad es responsabilidad del desplegador.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y validación comunitaria inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
- Maestro BF16: https://huggingface.co/RMDWLLC/Jah-9.0
- Variante MLX: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
