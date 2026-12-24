# NTRanch/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

Esta ficha describe un espejo GGUF de NVIDIA-Nemotron-3.5-Lightning-30B-A3B, un modelo de lenguaje de NVIDIA con 31.577.940.288 parámetros totales (más de 30 000 millones nominales). El repositorio concreto lo publica el usuario NTRanch y aloja una cuantización Q4_0 en formato GGUF generada a partir del checkpoint BF16 oficial `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Según la model card, el espejo existe porque NVIDIA no publica un repositorio GGUF propio y ningún GGUF público de Hugging Face comparte el digest SHA-256 del archivo alojado.

La relevancia práctica es doble: por un lado, ofrece acceso en formato GGUF (ejecutable con llama.cpp, Ollama y motores compatibles) a un modelo que NVIDIA solo distribuye en BF16; por otro lado, conviene tratarlo como distribución no oficial, ya que el autor del repositorio no es el desarrollador del modelo y no realiza afirmaciones sobre él. La cuantización Q4_0 reduce el peso del repositorio a 18,9 GB, lo que lo sitúa en el rango de GPU de consumo de gama alta o servidores con una sola GPU.

La nomenclatura "30B-A3B" sugiere un diseño de mezcla de expertos con unos 3000 millones de parámetros activos, pero esta información no se confirma en los datos disponibles de esta ficha y debe verificarse en la documentación oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A3B sugiere mezcla de expertos; no confirmado en la informacion disponible) |
| Parametros totales | 31 577 940 288 (31,58 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); el repositorio solo distribuye esta cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | other (la model card indica OpenMDW License Agreement v1.1 para el modelo original; el espejo no añade modificaciones) |
| Formato de pesos | GGUF (cuantizacion Q4_0); modelo base en BF16 |
| Repositorio | NTRanch/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF |
| Tamano del repositorio | 18,9 GB |
| SHA-256 del archivo | 61f87e75974e4b535dcdf9aad056541a9514f1dfa4538b463b081d19b7a00e3c |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna en la información proporcionada: el espejo no reproduce la model card técnica de NVIDIA ni incluye configuración de capas, número de expertos, mecanismo de atención o datos de entrenamiento. El nombre "30B-A3B" indica que el modelo base pertenece a la familia Nemotron 3.5 Lightning de NVIDIA y sugiere una arquitectura de mezcla de expertos con aproximadamente 3000 millones de parámetros activos, pero esta ficha no puede confirmarlo con los datos disponibles.

Tampoco hay información sobre el número de tokens de entrenamiento, composición del conjunto de datos, fases de ajuste (SFT, RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. Para obtener estos datos es necesario consultar el repositorio oficial `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` o la documentación técnica de NVIDIA.

La operación realizada por el autor del espejo se limita a generar una cuantización Q4_0 en formato GGUF y publicar los bytes verificados por su registro de modelos, sin modificaciones declaradas.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y "endpoints_compatible", lo que indica compatibilidad con plantillas de chat estándar y servidores de inferencia compatibles con endpoints tipo OpenAI.
- Razonamiento, código y matemáticas: capacidad esperada en modelos de esta familia, pero no confirmada por información específica del repositorio.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Despliegue local con llama.cpp: la cuantización Q4_0 en GGUF permite ejecutar el modelo en estaciones de trabajo o servidores sin GPUs de datacenter, usando el motor llama.cpp directamente. Es el caso de uso principal de este repositorio.
- Servicio compatible con la API de OpenAI: los metadatos "endpoints_compatible" permiten exponer el modelo mediante servidores como llama-server o vLLM con endpoints compatibles, integrándolo en aplicaciones existentes sin cambiar el cliente.
- Asistente conversacional de código en editor: un modelo de ~30 000 millones de parámetros con parámetros activos reducidos, si se confirma el diseño MoE, ofrece un equilibrio razonable entre calidad y latencia para autocompletado y chat en IDE con una sola GPU.
- Archivado y reproducibilidad: el repositorio existe como espejo con digest SHA-256 verificado, por lo que sirve para re-descargar los mismos bytes en pipelines de investigación que requieren reproducibilidad bit a bit.
- Evaluación comparativa de cuantizaciones: al disponer de una cuantización Q4_0 concreta, se puede medir la degradación frente al modelo BF16 oficial en tareas de razonamiento y generación.
- Prototipado de agentes con herramientas: si el modelo base soporta tool calling (no verificado), este GGUF permitiría prototipar flujos agénticos en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0 ocupa aproximadamente 18,9 GB; con la caché KV y el contexto se recomienda un mínimo de 24 GB de VRAM para contextos moderados.
- GPU de consumo: cabe en una RTX 4090 (24 GB) con margen ajustado, reduciendo la longitud de contexto si es necesario. En GPUs de 16 GB o menos no cabe completa en VRAM.
- GPU profesionales: se puede ejecutar en A100 40/80 GB, H100 o L40S con holgura; también en RTX A6000 (48 GB).
- Opciones de despliegue: llama.cpp, llama-server (endpoint compatible con OpenAI), Ollama (si se adapta el manifiesto) y motores con soporte GGUF; TGI y vLLM no consumen GGUF de forma nativa, por lo que requerirían convertir a otro formato.
- Latencia y throughput: no disponible; no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (este espejo, Q4_0) | 31,58 mil millones | no disponible | OpenMDW-1.1 (modelo base) | GGUF | Espejo no oficial; 18,9 GB |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58 mil millones | no disponible | OpenMDW-1.1 | BF16 | Fuente oficial; requiere más VRAM |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

La única comparación directa posible con la información disponible es frente al propio checkpoint BF16 de NVIDIA: mismo modelo, distinto formato y huella de memoria. Cualquier comparación con modelos de terceros (por ejemplo, otros MoE de ~30 000 millones de parámetros) requeriría datos de benchmarks que este repositorio no proporciona.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial mantenido por un tercero (NTRanch), no por NVIDIA; no hay garantía de actualizaciones, soporte ni corrección de errores.
- La cuantización Q4_0 introduce pérdida de calidad frente al BF16 original; no hay evaluación publicada del impacto.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- La licencia "other" remite a OpenMDW-1.1 según la model card; antes de usar en producción comercial hay que revisar los términos completos de OpenMDW-1.1 y cualquier restricción adicional de NVIDIA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial que permita valorar su estabilidad o mantenimiento.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no hay datos de evaluación que lo cuantifiquen.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/NTRanch/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW-1.1: no disponible en los datos proporcionados (referenciada por nombre en la model card)
