# PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq4-xs

## Resumen

Inkling 2 Mini Thinkingless × Unbound v3.1 GSQ-RCO IQ4_XS es una cuantización GGUF experimental de un modelo derivado de Inkling 2 Mini de Thinking Machines. El checkpoint combina las ediciones Unbound v3.1 —que incluyen cambios "Prime" en atención y expertos— con la actualización Thinkingless de Ash Eriga, y se ha cuantizado mediante el esquema GSQ-RCO IQ4_XS publicado por abenzerps.

El archivo pesa 13.577.765.280 bytes (12,65 GiB), con un payload de tensores que promedia 4,163 bits por peso y un total de archivo de 4,166 bits por peso. Los metadatos del Hub registran 26.070.388.992 parámetros de pesos completos. Es un modelo conversacional, compatible con endpoints, distribuido bajo licencia Apache 2.0 y pensado para ejecutarse localmente con llama.cpp reciente.

Su relevancia es práctica: permite probar una combinación de ediciones comunitarias (Unbound v3.1, Thinkingless y un esquema de cuantización mixto con NVFP4 nativo) sin necesidad de infraestructura de gran escala. La propia model card advierte de que no existen benchmarks de calidad general, tasa de rechazo, bucles o velocidad para esta combinación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base emplea la arquitectura inkling2; la model card menciona `inkling2_loop`, atención y pilas de expertos) |
| Parametros totales | 26.070.388.992 (metadatos del Hub); modelo con pilas de expertos (48 stacks en v3.1) |
| Parametros activos | No disponible (51,7% en Unbound v3.1; no se cuantifica por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixto con Q6_K, Q8_0, NVFP4 nativo, IQ3_XXS, IQ3_S, IQ4_NL (etiqueta del editor IQ4_XS, sin tensores IQ4_XS individuales); payload 4,163 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 12,65 GiB) |

## Arquitectura y entrenamiento

La model card describe un modelo de tipo transformer con atención y pilas de expertos, derivado de Inkling 2 Mini de Thinking Machines. Sobre el checkpoint Unbound v3.1 (que incluye los cambios Prime en atención y expertos) se aplicó la actualización de rango uno Thinkingless de Ash Eriga en F32 a la salida de atención de las capas 0, 11, 12, 16 y 17 antes de la cuantización, verificando el escalado contra el modelo del autor y el Inkling original.

La cuantización parte del release GGUF GSQ-RCO IQ4_XS de abenzerps y reutiliza su asignación sin una nueva búsqueda GSQ-RCO. Las 144 matrices de atención se codificaron desde la fuente editada en Q6_K o Q8_0. De los 48 stacks de expertos de v3.1, 30 conservan códigos y escalas NVFP4 nativos; los otros 18 usan IQ3_XXS, IQ3_S o IQ4_NL con la importance matrix de ggml-org para Inkling. Los 542 tensores restantes incluyen 30 arrays de escala verificados. Se mantienen el tokenizador y la plantilla de chat originales.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat (la plantilla original se conserva).
- Razonamiento: la model card indica que Thinkingless sigue generando tokens de razonamiento; en las pruebas de humo se usó "thinking effort 0.1" con un límite de 200 tokens.
- Capacidad de seguir instrucciones aritméticas, geográficas y de diálogo breve, según las comprobaciones de humo del autor (no son benchmarks completos).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución local mediante llama.cpp con soporte de `inkling2_loop` y NVFP4.
- No se ha probado visión ni decodificación especulativa; el release contiene únicamente pesos de texto.
- No hay información disponible sobre tool calling, agentes, capacidades multilingües detalladas ni modos especiales adicionales.

## Casos de uso

- Pruebas de inferencia local en escritorio: el GGUF de 12,65 GiB puede ejecutarse con `llama-server` en una máquina con GPU de consumo y memoria suficiente, útil para validar la combinación Unbound + Thinkingless antes de invertir en infraestructura mayor.
- Experimentación con cuantizaciones híbridas: el archivo mezcla NVFP4 nativo, Q6_K/Q8_0 e IQ3/IQ4_NL, por lo que sirve para estudiar el impacto de distintos tipos de cuantización por bloque en un mismo modelo.
- Investigación de ediciones de atención: las actualizaciones de rango uno en cinco capas permiten analizar efectos de ediciones quirúrgicas sobre el comportamiento de atención en modelos de tipo transformer.
- Comparación de variantes Thinkingless frente a modelos base: útil para estudiar el efecto de las etiquetas think (tokens de razonamiento) en la salida sin modificar el tokenizador ni la plantilla de chat.
- Integración en pipelines experimentales de chat local: la compatibilidad con endpoints y la naturaleza conversacional permiten conectar el modelo a clientes tipo OpenAI en entornos de desarrollo.
- Evaluación de repacking numérico: el autor documenta comprobaciones de escalas NVFP4 y de bytes exactos para expertos 0, 63 y 127, lo que hace del archivo un caso de estudio para validar herramientas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta comprobaciones de humo (tres prompts de aritmética, geografía y diálogo corto con decodificación greedy, thinking effort 0.1 y límite de 200 tokens) y verificaciones tensoriales (734 checks superados; retención del 99,98% al 100,16% de la componente prevista en cada dirección de actualización de las cinco capas editadas). No hay datos de velocidad ni de calidad general para esta combinación.

## Requisitos de hardware

- VRAM estimada: ~12,65 GiB solo para los pesos GGUF; hay que añadir memoria para el contexto y los búferes de runtime según el tamaño de ventana elegido (no disponible el factor exacto).
- GPU recomendadas: no disponible un listado oficial; con 12,65 GiB de pesos más contexto y búferes se necesitan GPUs de 16-24 GB o superiores para una ejecución cómoda en GPU (por ejemplo RTX 4090/A5000 o superiores), o una combinación de descarga parcial a CPU.
- Cabe en GPU de consumo: sí, siempre que la GPU tenga al menos 16 GB de VRAM para el modelo más contexto; con 12 GB o menos se requiere descarga parcial o ejecución en CPU.
- Opciones de despliegue: llama.cpp (requiere una versión reciente con `inkling2_loop` y NVFP4), `llama-server` como servidor compatible con endpoints; no hay información disponible sobre vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles para esta combinación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Thinkingless × Unbound v3.1 IQ4_XS (este) | 26.070.388.992 (pesos completos); GGUF 12,65 GiB | No disponible | Sin benchmarks publicados; smoke tests aprobados | Apache 2.0 | Hugging Face, GGUF |
| Ash-Eriga/Inkling-2-Mini-Thinkingless | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Las alternativas listadas son los propios modelos base y predecesores citados por la model card; no se dispone de datos de otros modelos comparables de la misma categoría para esta combinación concreta.

## Limitaciones y advertencias

- No existen benchmarks de tasa de rechazo, bucles, calidad general ni velocidad para esta combinación; los únicos datos son smoke tests y comprobaciones tensoriales.
- La model card advierte expresamente de que las salidas pueden ser inseguras y recomienda mantener desactivada la ejecución automática de herramientas.
- Para los 18 stacks de expertos no NVFP4, las muestras de error comparan pesos decodificados con el checkpoint v3.1 publicado, pero no pueden establecer cuánto del comportamiento de Prime sobrevive.
- La etiqueta IQ4_XS es del editor; ningún tensor usa individualmente el tipo IQ4_XS. La asignación GSQ-RCO se reutilizó sin nueva búsqueda.
- Thinkingless sigue generando tokens de razonamiento; no debe reaplicarse el adaptador (ni Thinkingless ni Prime) sobre este modelo ya fusionado.
- Visión y decodificación especulativa no fueron probadas; el release contiene solo pesos de texto.
- La combinación fue realizada de forma independiente: los autores upstream no la produjeron ni la respaldan.
- El sesgo del modelo, el riesgo de alucinación y las limitaciones idiomáticas no están documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de salidas potencialmente inseguras y la falta de benchmarks de calidad son riesgos relevantes para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq4-xs
- Base Unbound v3.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/f523e1f2565057066aab4b9c3702e45588db1b40
- Thinkingless (Ash Eriga): https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Inkling 2 Mini original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release GSQ-RCO IQ4_XS de abenzerps: https://huggingface.co/abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF/tree/1521075ea92562d1f589b664cbea60720a1bf563
- Importance matrix de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/blob/0bdc580634ceac4c4d921f452777bf44228de9af/imatrix.gguf
- Licencia Apache 2.0: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq4-xs/blob/main/LICENSE
- Mediciones de build: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq4-xs/blob/main/build.json
- Hashes: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq4-xs/blob/main/SHA256SUMS
