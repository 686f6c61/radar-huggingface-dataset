# peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF es una colección de cuantizaciones GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario peasantsmith para el proyecto Project Maya. El modelo base es un Mixture-of-Experts (MoE) multimodal de Mistral con 95.200 millones de parámetros totales y 6.700 millones activos, ventana de contexto de 1 millón de tokens y soporte de entrada de texto e imagen. Esta publicación ofrece tres tamaños cuantizados (Maya-L, Maya-M y Maya-S) más una torre de visión compartida en BF16, pensados para ejecutarse en equipos de 48-80 GB de memoria combinada entre VRAM y RAM.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo MoE de casi 100.000 millones de parámetros con contexto de 1M tokens y visión, algo inviable con los pesos originales en hardware de consumo o estaciones de trabajo con una sola GPU. El autor incluye además un fichero de "refusal direction" (dirección de rechazo) que, según la model card, reduce las negativas del modelo del 100% al 4% en prompts de prueba, y aprovecha el mecanismo MTP (multi-token prediction) integrado del modelo para decodificación especulativa.

La licencia es la Mistral 5 Ecosystem Open-Weight License, una versión modificada de MIT que exige licencia comercial separada a operadores de Model-as-a-Service o grupos con ingresos superiores a 1.000 millones de dólares en 12 meses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con MTP (multi-token prediction) integrado |
| Parametros totales | 95.200 millones (98.533.535.455 según metadatos del Hub) |
| Parametros activos | 6.700 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (Maya-L), IQ3_S (Maya-M), IQ2_M (Maya-S); torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (multipart; 2 ficheros en Maya-L y Maya-M, 1 en Maya-S) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95.200 millones de parámetros totales y 6.700 millones activos por token, lo que reduce el coste computacional de inferencia a una fracción del de un modelo denso equivalente. Integra un mecanismo de multi-token prediction (MTP) que actúa como borrador especulativo nativo, tal como se describe en la model card: "with the model's built-in MTP drafting". La arquitectura multimodal combina un tower de visión (empaquetado por separado en BF16, 3,34 GB) con el modelo de lenguaje, permitiendo entrada de imagen y texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla en la información proporcionada si el modelo emplea atención lineal, sliding window u otras optimizaciones de atención para alcanzar el contexto de 1M tokens.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.000.000 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento y generación de código (capacidades inferidas del modelo base de Mistral; la model card no las detalla explícitamente).
- Decodificación especulativa nativa mediante MTP, que acelera la generación sin necesidad de un modelo borrador externo.
- Servidor compatible con las APIs de OpenAI y Anthropic a través de Project Maya, con página de chat incluida.
- Mecanismo opcional de "refusal direction" (ablación de la dirección de rechazo) activable por petición con `"ablate": true` o desde la página de modelos.
- Multilingüismo: no disponible (los idiomas no están documentados en la información proporcionada).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales extensos, documentación de producto y políticas completas en el mismo prompt, sin truncamiento.
- Análisis de documentos extensos con imágenes: el pipeline image-text-to-text permite procesar informes con gráficos, capturas o diagramas junto con texto largo (contratos, expedientes) en una sola pasada.
- Asistentes de código en local: el modelo MoE con 6.700 millones de parámetros activos ofrece un coste de inferencia bajo por token, adecuado para autocompletado y revisión de código en estaciones de trabajo con 48-64 GB de memoria.
- Investigación sobre alineación y rechazo: el fichero de refusal direction (13 KB) permite estudiar el comportamiento de rechazo del modelo y su ablación controlada, útil en experimentos de safety y red-teaming.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: las cuantizaciones IQ3_S e IQ2_M (45,9 GB y 38,6 GB) caben en equipos con 48-56 GB de memoria combinada, habilitando inferencia local de un modelo de 95B.
- Procesamiento de grandes corpus con contexto largo: la ventana de 1M tokens permite resumir, clasificar o extraer información de libros completos o bases de código sin chunking agresivo.
- Servidor local compatible con OpenAI/Anthropic: Project Maya expone un endpoint compatible que permite sustituir llamadas a APIs comerciales en prototipos y pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo original, medidas sobre 80 textos retenidos (121.000 tokens):

| Variante | Divergencia KL | Coincidencia de token top-1 | Tamaño en memoria |
|---|---:|---:|---:|
| Maya-L (MXFP4) | 0 (pesos originales) | 100% | 60,0 GB |
| Maya-M (IQ3_S) | 0,0197 | 95,0% | 45,9 GB |
| Maya-S (IQ2_M) | 0,0444 | 92,7% | 38,6 GB |

## Requisitos de hardware

- VRAM/memoria total estimada (VRAM + RAM): Maya-L ≈ 72-80 GB; Maya-M ≈ 56-64 GB; Maya-S ≈ 48-56 GB. La torre de visión añade 3,34 GB.
- Tamaño de descarga completo: 63,3 GB (Maya-L), 49,3 GB (Maya-M), 42,0 GB (Maya-S).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de memoria, encajan configuraciones con A100 80 GB, H100, o combinaciones de dos GPU de 48 GB. En consumer GPU, una RTX 4090 (24 GB) no es suficiente por sí sola; sería necesario descargar parte de los pesos a RAM del sistema (offloading).
- Cabe en consumer GPU: no en una sola unidad; sí con offloading a RAM en equipos con 48-80 GB de memoria total.
- Opciones de despliegue: Project Maya (servidor compatible con OpenAI y Anthropic, con chat web), que incluye setup automático, verificación de ficheros y selección de modelo. Al ser GGUF, es compatible con el ecosistema llama.cpp, aunque la model card solo documenta Project Maya.
- Latencia y throughput: no disponibles. El uso de MTP integrado para decodificación especulativa debería reducir la latencia por token frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview sería la alternativa sin cuantizar (mismos 95,2B/6,7B activos y 1M de contexto, pero sin cuantización GGUF y con requisitos de memoria mayores). Otras alternativas MoE de tamaño similar (por ejemplo, familias como Mixtral o Qwen-MoE) no aparecen en la información proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo LLM, puede generar información incorrecta con apariencia de certeza.
- Sesgos: no disponibles; no hay información sobre sesgos conocidos del modelo base ni de las cuantizaciones.
- Idiomas: no documentados; no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada a operadores de Model-as-a-Service o grupos con ingresos superiores a 1.000 millones de dólares en 12 meses (sección 2). El aviso de atribución debe conservarse con cualquier copia de los ficheros.
- La cuantización introduce degradación: Maya-M y Maya-S no son idénticos al original (divergencia KL 0,0197 y 0,0444; coincidencia top-1 del 95,0% y 92,7%). Para tareas sensibles conviene validar frente al modelo base.
- El fichero de refusal direction está desactivado por defecto; activarlo modifica el comportamiento de rechazo del modelo (del 100% al 4% de negativas en las pruebas del autor), lo que puede ser inadecuado en entornos de producción con requisitos de seguridad.
- Los pesos están divididos en múltiples ficheros GGUF (hasta 2 partes) y requieren verificación de SHA256 con los ficheros `SHA256SUMS` incluidos.
- La model card no documenta soporte de tool calling ni function calling; no asumir su disponibilidad sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Project Maya (repositorio): https://github.com/mw00/project-maya
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
