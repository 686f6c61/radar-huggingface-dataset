# TUSTResearcher/Kilic-Eye-0.8B

## Resumen

Kilic-Eye 0.8B es un modelo de extracción de información estructurada especializado en la lectura de registros de sondeos geotécnicos (borehole logs o boring logs) a partir de informes en PDF y escaneos. Lo desarrolla TUSTResearcher como un fine-tune completo de Qwen3.5-0.8B, y su función es convertir el texto de una página de sondeo en JSON válido conforme a un esquema fijo, con el objetivo de alimentar GeoModel3D, una aplicación de código abierto que construye modelos tridimensionales del terreno en el navegador.

El modelo resuelve un problema muy concreto: cada empresa e ingeniero emplea su propio formato de registro y su propio idioma, lo que tradicionalmente obliga a escribir reglas específicas para cada maquetación. Kilic-Eye aprende a leer formatos heterogéneos (formularios japoneses JACIC, registros australianos AS 1726, logs en inglés con metros o pies, descripciones neerlandesas y flamencas, y registros turcos de sondeo) y los normaliza a una única estructura. Su entrenamiento se realizó exclusivamente con registros sintéticos.

Arquitectónicamente es un transformer híbrido de 24 capas que combina Gated DeltaNet (atención lineal con estado recurrente) y Gated Attention (atención completa), con 853 millones de parámetros totales, de los cuales 752 millones corresponden al modelo de lenguaje y 101 millones a un codificador visual congelado que no se utiliza. La decodificación está restringida en cada paso mediante una máscara de esquema JSON compilada con xgrammar, de modo que toda salida es JSON válido según el esquema. Se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 grupos de (3 × Gated DeltaNet + 1 × Gated Attention), cada uno con FFN SwiGLU; RMSNorm y residual en cada bloque |
| Parametros totales | 852.985.920 (853 M): 752 M de lenguaje (fine-tuneados) + 101 M de codificador visual (congelado, no usado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja, tr, nl (inglés, japonés, turco, neerlandés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Qwen/Qwen3.5-0.8B (Qwen3_5ForConditionalGeneration) |
| Tamano oculto / FFN | 1.024 / 3.584 |
| Gated DeltaNet | 16 cabezas × 128, convolución causal de anchura 4 |
| Gated Attention | 8 cabezas de consulta y 2 de clave-valor × 256, posiciones rotatorias, puerta de salida sigmoide |
| Vocabulario | 248.320 tokens; embedding atado a la cabeza de salida |
| Decodificación | greedy, enmascarada en cada paso por el esquema JSON (xgrammar) |
| Entrada / salida | texto de página maquetado como en el original / JSON según schema.json |

## Arquitectura y entrenamiento

Kilic-Eye parte de Qwen3.5-0.8B y fine-tunea todos los pesos del modelo de lenguaje. La red es híbrida: en cada grupo de cuatro capas, tres capas Gated DeltaNet (atención lineal con estado recurrente y convolución causal de anchura 4) preceden a una capa Gated Attention (atención completa con 8 cabezas de consulta y 2 de clave-valor de dimensión 256, posiciones rotatorias y puerta de salida sigmoide). Cada capa va seguida de una FFN SwiGLU, y el grupo se repite seis veces hasta completar 24 capas. La cabeza del modelo de lenguaje comparte pesos con el embedding de tokens. El codificador visual del modelo base permanece congelado y no se emplea, porque el modelo lee el texto de la página, no la imagen.

El entrenamiento se realizó exclusivamente con registros de sondeo sintéticos, lo que constituye una decisión destacable: el benchmark se evalúa sobre registros reales de fuentes públicas que no formaron parte del conjunto de entrenamiento. El pipeline de uso contempla tres etapas: extracción del texto de la página (capa de texto nativa en PDF digitales, PP-OCRv6 en escaneos), extracción a JSON con decodificación restringida y validación posterior (cada número debe aparecer impreso en la página, las profundidades deben ser crecientes y la posición debe poder parsearse). La innovación técnica principal es la decodificación restringida por esquema: en cada paso se puntúan los 248.320 tokens y la máscara asigna −∞ a cualquier token que rompería el esquema, de modo que el modelo no puede inventar campos ni clases de material. La aritmética (conversión de cotas reducidas a profundidades, grados-minutos-segundos a decimal) la realiza el código de validación, no el modelo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extracción de información estructurada: convierte el texto de una página de sondeo en JSON conforme a un esquema fijo, con campos de nombre de sondeo, coordenadas y sistema de coordenadas, cota del terreno, profundidad final, agua subterránea, capas de suelo y roca, y valores SPT N.
- Salida siempre válida: la decodificación restringida garantiza JSON válido según el esquema en cada respuesta.
- Rechazo de documentos no pertinentes: ante un documento que no es un registro de sondeo (facturas, cartas, código, páginas con instrucciones inyectadas) devuelve `{"boreholes": []}`.
- Multilingüe en el dominio: cubre formularios japoneses JACIC, registros australianos AS 1726, logs en inglés en metros o pies, descripciones neerlandesas y flamencas, y registros turcos de sondeo.
- Lectura de registros en distintos sistemas de unidades y de referencia (cotas reducidas, metros, pies).
- Copia literal de valores impresos: no realiza aritmética; la conversión la hace el código de validación.
- Integración en pipeline documental: funciona con capa de texto de PDF digitales o con OCR (PP-OCRv6) para escaneos.
- Compatibilidad con endpoints y con WebGPU, según las etiquetas del repositorio.
- No dispone de tool calling, razonamiento multi-paso genérico, visión activa ni modo thinking según la información disponible.

## Casos de uso

- Digitalización de archivos geotécnicos: convertir lotes de informes de sondeo en PDF (digitales o escaneados) a JSON estructurado para su ingestión en bases de datos de proyecto, aprovechando que el modelo normaliza formatos heterogéneos sin reglas por maquetación.
- Construcción de modelos 3D del terreno: alimentar GeoModel3D con los sondeos extraídos (posición, cota, profundidades de capa y valores SPT N) para generar el modelo geológico tridimensional en el navegador.
- Proyectos internacionales: procesar registros en japonés, turco, neerlandés o inglés dentro de un mismo flujo, útil en consultoras que operan en varias jurisdicciones y reciben documentación de proveedores locales.
- Control de calidad de datos históricos: extraer y validar coordenadas, cotas y profundidades de sondeos antiguos para detectar inconsistencias antes de reutilizarlos en estudios nuevos.
- Extracción de valores SPT para caracterización del subsuelo: obtener los N values junto con las profundidades de capa para alimentar correlaciones geotécnicas y cálculos de capacidad portante.
- Triaje documental automatizado: clasificar páginas de un expediente y descartar las que no son registros de sondeo mediante la respuesta de lista vacía, reduciendo la revisión manual.
- Integración en pipelines de ingeniería civil: usar la salida JSON validada como entrada de herramientas de modelado o de sistemas de gestión documental, con revisión manual únicamente de los registros que fallan la validación.

## Benchmarks y rendimiento

Evaluación sobre 62 sondeos reales de fuentes públicas (Japón, Bélgica, Australia) con claves de respuesta manuales; ninguno se usó en entrenamiento. Una lectura fallida (sin JSON válido dentro del límite de tokens) cuenta como incorrecta: el modelo base falló 8 veces y Kilic-Eye 0.

| Campo | Qwen3.5-0.8B (base) | Kilic-Eye 0.8B |
|---|---|---|
| Nombre del sondeo | 38/62 (61%) | 40/62 (65%) |
| Posición (coordenadas) | 54/62 (87%) | 62/62 (100%) |
| Cota del terreno | 47/62 (76%) | 52/62 (84%) |
| Profundidad final | 52/62 (84%) | 62/62 (100%) |
| Límites de capa | 102/449 (23%) | 241/449 (54%) |
| Valores SPT N | 0/866 (0%) | 500/866 (58%) |

Desglose por grupo de evaluación:

| Grupo | Sondeos | Posición | Límites de capa | SPT N |
|---|---|---|---|---|
| Vistos (seen) | 29 | 29/29 | 107/194 | 243/380 |
| No vistos (unseen) | 33 | 33/33 | 134/255 | 257/486 |

Registros que pasan la validación: 6 (dato tal como aparece en la model card, sin desglose adicional).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 853 M de parámetros, en fp16 el peso ronda 1,7 GB y en cuantizaciones de 8 o 4 bits sería sustancialmente menor, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (0,85 B de parámetros), pero no se confirma en la documentación.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles y WebGPU según las etiquetas; la decodificación requiere máscara de esquema con xgrammar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilic-Eye 0.8B | 853 M (752 M LM) | no disponible | Extracción de borehole logs a JSON con decodificación restringida | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo de lenguaje general | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en extracción documental geotécnica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con su modelo base: en los 62 sondeos reales, Kilic-Eye mejora la posición y la profundidad final hasta el 100%, los límites de capa del 23% al 54% y los valores SPT N del 0% al 58%, además de eliminar los fallos de formato (0 frente a 8). No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Entrenado solo con registros sintéticos: el rendimiento sobre formatos reales muy distintos a los cubiertos puede degradarse; el benchmark muestra límites de capa al 54% y SPT N al 58%, lejos de la fiabilidad total.
- Solo 6 registros pasan la validación completa según la model card, lo que indica que la revisión manual sigue siendo necesaria en producción.
- La salida válida conforme al esquema no garantiza que sea correcta: el propio autor advierte que "válido no es lo mismo que correcto", de ahí la etapa de validación posterior.
- No realiza aritmética: conversiones de cotas reducidas a profundidades o de grados-minutos-segundos a decimal deben hacerlas el código de validación.
- Depende de la calidad del texto de entrada: en escaneos, los errores de OCR (PP-OCRv6) se propagan a la extracción.
- Cobertura lingüística limitada a inglés, japonés, turco y neerlandés; otros idiomas no están soportados según la información disponible.
- Longitud de contexto no documentada, lo que dificulta planificar páginas largas o documentos con mucho texto.
- Riesgo de alucinación mitigado parcialmente por la máscara de esquema (no puede inventar campos ni clases de material), pero los valores copiados pueden ser incorrectos si el texto de entrada es ambiguo.
- No se documentan sesgos conocidos ni restricciones comerciales adicionales más allá de la licencia Apache 2.0.
- El codificador visual está congelado y no se usa: el modelo no procesa imágenes directamente, solo texto de página.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GeoModel3D: https://github.com/kilickursat/GeoModel3D
- Demo de GeoModel3D: https://kilickursat.github.io/GeoModel3D/
- Esquema JSON: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B/blob/main/schema.json
- xgrammar (decodificación restringida): https://github.com/mlc-ai/xgrammar
- PP-OCRv6: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
