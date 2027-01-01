# zenvex-hf/qwen4-vision-doc-grdpo

## Resumen

`qwen4-vision-doc-grdpo` es un adaptador ligero orientado a *grounding* documental y puntuación de preferencias, publicado por el usuario `zenvex-hf` sobre el modelo base multimodal `Qwen/Qwen4-35B-A3B`. El adaptador está etiquetado con los tags `vision`, `document-ai`, `grounding` y `grdpo`, lo que apunta a un flujo de trabajo de comprensión de documentos (localización de regiones, elemento gráfico o texto en una página) combinado con optimización de preferencias del tipo GRPO.

El interés inmediato del artefacto radica en que se ofrece como un módulo complementario alineado con Qwen4-35B-A3B, un modelo etiquetado como MoE por su nomenclatura A3B (aproximadamente 3 mil millones de parámetros activos sobre un total de 35 mil millones, según la convención habitual de Qwen). Sin embargo, la model card es extremadamente escueta y no publica arquitectura detallada, datos de entrenamiento, longitud de contexto ni resultados de evaluación.

El repositorio se creó el 29 de diciembre de 2026, tiene 0 descargas y 1 like en el momento de la consulta, y ocupa 0,0 GB según Hugging Face. Dado que el peso declarado es nulo, el artefacto debe tratarse como un adaptador o módulo auxiliar, no como un modelo completo autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal sobre `Qwen/Qwen4-35B-A3B` (base no disponible en detalle) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el adaptador no declara tamaño propio) |
| Parametros activos | No disponible (aprox. 3B en el modelo base, según la nomenclatura; no confirmado por el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (biblioteca declarada: `pytorch`); no se especifica safetensors, GGUF ni otros |

## Arquitectura y entrenamiento

La model card describe el artefacto como un «adaptador ligero de grounding documental y puntuación de preferencias alineado con los flujos de comprensión de documentos multimodales de `Qwen/Qwen4-35B-A3B`». No se detalla la arquitectura interna del adaptador (no se indica si es LoRA, un módulo de fusión, un cabezal de *grounding* o un modelo de recompensa independiente), ni el número de parámetros entrenables.

El tag `grdpo` sugiere el uso de GRPO (*Group Relative Policy Optimization*) o una variante de este método de optimización de políticas para alinear la localización de elementos documentales mediante preferencias. No obstante, la ficha del autor no confirma el algoritmo exacto, el volumen de datos, la composición del dataset ni si se aplicaron fases adicionales de supervisión o RLHF. Tampoco se documentan innovaciones técnicas concretas más allá del propio tag de grounding.

## Capacidades

- Comprensión documental multimodal heredada del modelo base `Qwen4-35B-A3B` (visión y lenguaje).
- *Grounding* documental: localización de elementos (texto, regiones, componentes de layout) según la orientación declarada en los tags.
- Puntuación de preferencias: la nomenclatura `grdpo` sugiere capacidad para emitir puntuaciones de calidad o preferencia sobre respuestas o grounding, aunque la model card no lo confirma explícitamente.
- Generación de texto y razonamiento: presumiblemente heredadas del modelo base; no documentadas en la ficha.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- **Digitalización y extracción estructurada de documentos**: el modelo, apoyado en el backbone multimodal, puede localizar y extraer campos clave (cabeceras, tablas, importes, firmas) de facturas, contratos y formularios, usando el adaptador para puntuar la calidad de los *bounding boxes* producidos.
- **Automatización de procesos de *accounts payable***: en entornos financieros, el *grounding* documental permite validar que el importe, la fecha y el proveedor están en las regiones esperadas antes de asentar el documento, reduciendo errores de extracción.
- **Procesamiento de expedientes administrativos**: identificación y etiquetado de secciones relevantes en PDFs largos (resoluciones, informes) para su posterior indexación en un motor de búsqueda o RAG documental.
- **Evaluación automática de sistemas OCR**: el adaptador puede utilizarse como puntuador de preferencias para comparar dos candidatos de grounding sobre la misma página y elegir el más coherente, útil en *pipelines* de QA de extracción.
- **Alineación de modelos OCR/VLM en investigación**: dado su carácter ligero y su licencia Apache 2.0, encaja como módulo reutilizable en experimentos de RL o DPO sobre tareas de *document grounding*, comparando recompensas entre generaciones.
- **Asistencia a revisión de contratos**: localización de cláusulas potencialmente problemáticas (penalizaciones, plazos, renovaciones) con trazabilidad a la región exacta del documento, facilitando la auditoría humana.
- **Etiquetado de datos para entrenamiento**: uso del componente de puntuación de preferencias para priorizar pares (respuesta A vs. B) en la construcción de datasets de instrucciones documentales, acelerando la curación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de *grounding* (por ejemplo, *mAP* o *IoU* medios), ni resultados de evaluación de modelos base o comparativas frente a alternativas.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible. Depende enteramente del modelo base `Qwen4-35B-A3B` (aprox. 35B totales, ~3B activos por token según la nomenclatura). Como referencia orientativa del backbone, una cuantización de 4 bits de un MoE de 35B suele requerir del orden de 20-25 GB de VRAM, pero este valor no está confirmado por el autor y debe verificarse antes de planificar el despliegue.
- **GPU recomendadas**: no disponibles. Por tamaño del backbone, encaje razonable en A100 40/80 GB, H100 80 GB o configuraciones multi-GPU para precisión completa. Validación pendiente.
- **Consumer GPU**: no disponible. Con cuantización agresiva podría plantearse en tarjetas de 24 GB (RTX 3090/4090) si el backbone se cuantiza, pero no hay confirmación del autor.
- **Opciones de despliegue**: la model card solo indica la biblioteca `pytorch` y el comando `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares. Al ser un adaptador, probablemente requiera cargar primero el modelo base con su framework nativo; no confirmado.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `zenvex-hf/qwen4-vision-doc-grdpo` | Adaptador sobre 35B-A3B | No disponible | Apache 2.0 | Hugging Face (repo 0,0 GB) | Ficha muy escueta, sin benchmarks |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / ~3B activos (según nomenclatura) | No disponible | Apache 2.0 (presumible por el adaptador) | Hugging Face | Modelo base multimodal; no se ha proporcionado ficha detallada |
| Otros adaptadores de *document grounding* con licencia permisiva | Variable | Variable | Apache 2.0 / MIT | Hubs públicos | No disponible comparativa directa con datos verificados |

No se dispone de información suficiente para establecer una comparativa numérica (paramétros efectivos, contexto, rendimiento en tareas de *grounding*, licencia exacta del base) frente a modelos alternativos. La falta de benchmarks publicados impide cualquier comparación rigurosa con otros adaptadores de la misma categoría.

## Limitaciones y advertencias

- **Información insuficiente**: la model card no documenta arquitectura interna, datos de entrenamiento, evaluación ni idiomas. Usar el artefacto en producción requiere validación previa propia.
- **Tamaño del repositorio 0,0 GB**: los pesos del adaptador no aparecen en el tamaño declarado por Hugging Face. Antes de integrar el modelo, conviene verificar que los ficheros se han subido correctamente y que el `hf download` descarga artefactos reales.
- **Riesgo de alucinación**: inherente a los modelos de visión-lenguaje y acentuado en tareas de *grounding* si el backbone no está bien alineado; sin benchmarks no puede acotarse el error.
- **Sesgos**: no documentados. Los sesgos del backbone (idioma, dominio, tipografía de los documentos de entrenamiento) se heredarán previsiblemente.
- **Idiomas**: no se declara lista de idiomas soportados; conviene asumir cobertura dominante de inglés y validar castellano antes de su uso en documentos administrativos españoles.
- **Restricciones de licencia**: el adaptador se libera bajo Apache 2.0, pero el uso comercial combinado depende también de la licencia del modelo base (`Qwen/Qwen4-35B-A3B`), que no se ha confirmado en la información proporcionada.
- **Reputación del autor**: el repositorio tiene 0 descargas y 1 like, publicado recientemente (diciembre de 2026). No existe todavía evidencia comunitaria de su funcionamiento.
- **Uso en entornos regulados**: para aplicaciones documentales con implicaciones legales o financieras, exige revisión humana y trazabilidad de las regiones detectadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenvex-hf/qwen4-vision-doc-grdpo
- Modelo base mencionado: `Qwen/Qwen4-35B-A3B` (referenciado en la model card a través del campo `base_model`, sin enlace directo proporcionado)
- Paper, blog, repositorio de código y demos: no disponibles en la información suministrada.
