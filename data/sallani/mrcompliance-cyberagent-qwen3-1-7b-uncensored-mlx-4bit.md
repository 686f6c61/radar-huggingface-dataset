# sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-MLX-4bit

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-MLX-4bit es una conversión a 4 bits en formato MLX del modelo sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored, un ajuste fino orientado a ciberseguridad y modelado de amenazas construido sobre Qwen3-1.7B. Lo desarrolla Dr Sabri Allani (ENSI, Université de la Manouba) bajo el paraguas del proyecto MrCompliance, y su propósito es ejecutar tareas de razonamiento sobre rutas de ataque (attack-path modeling) y mapeo a MITRE ATT&CK de forma local en equipos Apple Silicon.

El modelo parte de un checkpoint "abliterated" de huihui-ai que elimina la dirección de rechazo del Qwen3 original, de modo que el modelo no se niega a responder ante consultas de seguridad ofensiva o defensiva. Sobre esa base se aplicó un ajuste fino específico de dominio con un system prompt y herramientas propias del proyecto.

Esta variante concreta pesa aproximadamente 1 GB en disco (1.720.574.976 parámetros reales en safetensors) y se distribuye con licencia Apache-2.0. Es relevante para quienes necesitan un SLM (small language model) de ciberseguridad ejecutable sin GPU dedicada, con contexto suficiente para análisis de arquitecturas y generación de informes, y con soporte de francés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

La base es Qwen3-1.7B, un transformer decoder-only de Alibaba Cloud con licencia Apache-2.0. Sobre ese modelo, huihui-ai aplicó una técnica de abliteration que elimina la dirección de rechazo en el espacio de activaciones, dando lugar a Huihui-Qwen3-1.7B-abliterated-v2. Posteriormente, sallani realizó un ajuste fino de dominio centrado en ciberseguridad, modelado de amenazas y mapeo a técnicas de MITRE ATT&CK, con un system prompt específico y soporte de herramientas.

La conversión a MLX 4-bit con group size 64 reduce el peso a ~1 GB y permite inferencia nativa en Apple Silicon mediante la librería mlx-lm. La plantilla de chat incluida desactiva el modo de razonamiento (thinking) por defecto, por lo que las respuestas se generan directamente sin etiquetas think. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el ajuste fino.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad, modelado de amenazas y rutas de ataque.
- Mapeo de hallazgos a técnicas y mitigaciones de MITRE ATT&CK.
- Soporte de tool calling y flujos agénticos (agentic) según la model card principal.
- Capacidades multilingües limitadas a francés e inglés.
- Modo thinking desactivado por defecto en la plantilla de chat incluida; puede activarse si la plantilla base lo permite.
- Ejecución local en Apple Silicon mediante mlx-lm, sin dependencia de servicios en la nube.
- Generación de informes y análisis de arquitecturas (por ejemplo, plataformas SaaS con SSO y APIs de pago).

## Casos de uso

- Modelado de rutas de ataque en auditorías: dado un diagrama de arquitectura (por ejemplo, una plataforma HR SaaS con SSO Okta y API de nóminas), el modelo enumera vectores de ataque plausibles y los prioriza, aprovechando su ajuste específico en threat modeling.
- Mapeo a MITRE ATT&CK: a partir de una descripción de incidente o de una configuración, el modelo identifica técnicas y mitigaciones relevantes y genera una tabla de correspondencias para el equipo SOC.
- Asistente local para analistas en Mac: al ejecutarse con mlx-lm en ~1 GB, permite consultas de seguridad sin enviar datos sensibles a terceros, útil en entornos con requisitos de confidencialidad.
- Generación de checklists de cumplimiento y hardening: el modelo puede redactar listas de verificación y recomendaciones de configuración alineadas con marcos de seguridad, en francés o inglés.
- Apoyo a la formación y red teaming ético: sirve para explicar técnicas ofensivas y defensivas en entornos controlados, gracias a la eliminación de la dirección de rechazo.
- Integración en pipelines agénticos: con soporte de tool calling, puede encadenarse con herramientas de escaneo o consulta de bases de datos de vulnerabilidades para razonamiento multi-paso.
- Redacción de informes técnicos de seguridad: genera borradores estructurados de hallazgos, impacto y remediación a partir de notas del analista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~1 GB para los pesos en 4 bits, más overhead de contexto y KV cache; en la práctica, 2-4 GB de memoria unificada son suficientes para contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para CUDA.
- Cabe en cualquier Mac con Apple Silicon; también podría ejecutarse en CPU con otras herramientas si se convierte a GGUF, aunque no se distribuye en ese formato.
- Despliegue: mlx-lm (generate y API Python), con posibilidad de servir mediante mlx_lm.server. No se proporcionan integraciones con vLLM, TGI o llama.cpp en esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-MLX-4bit | 1,72 B | no disponible | Apache-2.0 | MLX 4-bit | Especializado en ciberseguridad, abliterated, solo Apple Silicon |
| Qwen3-1.7B | 1,72 B | no disponible | Apache-2.0 | safetensors | Base generalista con alineamiento estándar |
| Huihui-Qwen3-1.7B-abliterated-v2 | 1,72 B | no disponible | Apache-2.0 | safetensors | Base abliterated sin ajuste de dominio |
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored (original) | 1,72 B | no disponible | Apache-2.0 | safetensors | Versión completa en precisión original, multiplataforma |

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, por lo que el modelo puede generar contenido ofensivo o peligroso; requiere uso responsable y control de acceso en producción.
- Riesgo de alucinación en identificadores de técnicas ATT&CK, CVE y recomendaciones de mitigación; conviene validar las salidas contra fuentes oficiales.
- Idiomas limitados a francés e inglés; el rendimiento en castellano no está garantizado.
- Modelo pequeño (1,7 B), con menor capacidad de razonamiento y conocimiento factual que modelos de mayor tamaño; adecuado para tareas acotadas de dominio.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al checkpoint original.
- Dependencia exclusiva de Apple Silicon y mlx-lm; no hay pesos GGUF ni soporte CUDA en esta variante.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; MITRE ATT&CK es marca registrada de The MITRE Corporation y el proyecto no está afiliado ni respaldado por MITRE.
- Sin descargas ni likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-MLX-4bit
- Modelo base (versión completa): https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Checkpoint abliterated de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- Qwen3-1.7B original: https://huggingface.co/Qwen/Qwen3-1.7B
- Perfil del autor: https://huggingface.co/sallani
- MITRE ATT&CK: https://attack.mitre.org/
