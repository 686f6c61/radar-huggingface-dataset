# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit es una cuantización a 5 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, empaquetada por netprojects en formato MLX para ejecutarse en Macs con Apple Silicon. El modelo base es un transformer denso de 30 000 millones de parámetros orientado a programación y flujos de agentes, con una ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build reduce el peso descargable a 20,9 GB mediante la receta propietaria LayerFit v3, que decide el rango de redondeo de cada grupo de pesos según la importancia de su entrada sobre texto de muestra.

La relevancia práctica está en que permite ejecutar íntegramente en local, sin GPU dedicada y sin runtime personalizado, un modelo de 30B con visión, tool calling y contexto de 1M. LayerFit v3 rebaja el KL-divergence en documentos de 0,057 a 0,042 respecto a un redondeo grupo a grupo convencional a igual tamaño, y mantiene un 97,1 % de coincidencia de siguiente token frente al modelo BF16 de Meta. Fue subida el 20 de diciembre de 2026 y el 25 de diciembre recibió su última actualización; acumula 265 descargas y ningún like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base); decodificador autoregresivo multimodal con codificador de visión |
| Parametros totales | 30B segun la model card; el recuento del repositorio no está verificado y no debe usarse para inferir tamaño |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantizacion | 5 bits (LayerFit v3); el codificador de visión conserva pesos de Meta en 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX (`library_name: mlx`) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 20,9 GB |
| Libreria | mlx / mlx-vlm |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con decodificador de lenguaje y torre de visión, entrenado para tareas de programación y agentes. La model card del cuantizador solo describe el proceso de cuantización, no la composición del dataset de entrenamiento, el número de tokens, ni si se aplicó RLHF o DPO. El contexto máximo declarado es de 1M tokens y el esfuerzo de razonamiento es configurable en inferencia.

La innovación técnica de esta build es LayerFit v3, una receta de NetProjects que, para cada grupo de pesos, busca el rango de redondeo óptimo ponderado por la importancia de cada entrada sobre texto de muestra y, a continuación, evalúa si asignar más bits a determinadas capas mejora el resultado. En Muse Glimmer 1.5 el reparto uniforme resultó óptimo en 3 y 4 bits, por lo que esta build emplea 5 bits en todas las capas (receta en `layerfit-recipe.json`). El encoder de visión usa los pesos cuantizados propietarios de Meta en 4 y 8 bits sin modificaciones. Es una build estándar de MLX, sin runtime personalizado ni `trust-remote-code`. El autor reporta que, a igual tamaño, esta receta reduce el KL en documentos de 0,057 a 0,042 frente al redondeo por grupo independiente.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Programación y asistencia de código, uso declarado principal del modelo base.
- Flujos de agentes y razonamiento de varios pasos.
- Tool calling / function calling.
- Comprensión de imágenes junto con texto (pipeline image-text-to-text): la entrada de imagen y las llamadas a herramientas funcionan en esta build.
- Ventana de contexto de hasta 1M tokens, útil para repositorios enteros y documentos extensos.
- Multilingüe: la model card no detalla qué idiomas cubre; en el conjunto de evaluación se citan «otras lenguas» dentro de los documentos de prueba, sin especificar cuáles.

## Casos de uso

- Asistente de código en local sobre MacBook: ejecutar un modelo de 30B con tool calling en Apple Silicon permite autocompletado y generación de funciones sin salida a la nube, consumiendo unos 22 GB de memoria pico según las pruebas del autor.
- Análisis de repositorios completos: la ventana de 1M tokens permite cargar varios ficheros de código en un único prompt y razonar sobre dependencias y refactorizaciones sin trocear el contexto.
- Automatización de agentes con funciones: el soporte de tool calling hace viable un bucle de agente que consulta APIs, ejecuta comandos y encadena pasos en una máquina local.
- Procesamiento de capturas y diagramas: la torre de visión permite pasar pantallazos de interfaces, diagramas de arquitectura o tablas escaneadas junto a una consigna de texto y obtener código o explicaciones.
- Trabajo con documentos extensos: resúmenes, extracción de datos y preguntas sobre PDFs largos o bases de conocimiento de varios cientos de miles de tokens, al encajar la ventana de 1M en memoria con esta cuantización.
- Evaluación y prototipado en investigación: probar razonamiento configurable (más o menos esfuerzo) en local antes de escalar a GPU, con la ventaja de no depender de servicios externos.
- Atención al cliente o chat multi-turno: la combinación de contexto largo, visión y tool calling permite conversaciones que retienen historial extenso y pueden invocar búsquedas o gestores de tickets.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo BF16 de Meta, medidas en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026. «Respuestas propias» son 5 142 tokens generados por el BF16 para 32 prompts de chat; «documentos» son 13 845 posiciones de token de prosa, código, matemáticas y otras lenguas ajenas a la construcción de la build. La coincidencia de siguiente token se calcula frente al BF16. GSM8K se evaluó con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamaño | Coincidencia en respuestas propias | Coincidencia en documentos | KL en documentos | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|
| 8 bits | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6 bits LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| **5 bits LayerFit (esta build)** | **20,9 GB** | **97,1 %** | **92,9 %** | **0,042** | **193/200** | **22,1 GB** |
| 4 bits LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 3 bits LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 2 bits LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor recomienda un Mac con 36 GB para esta build de 5 bits; la memoria pico medida en sus pruebas fue de 22,1 GB.
- GPU: exclusivamente Apple Silicon mediante MLX; no está pensada para GPU NVIDIA o AMD.
- Despliegue: librerías `mlx` y `mlx-vlm`; para solo texto, la variante text-only equivalente se ejecuta con `mlx-lm` usando menos memoria, y las imágenes se manejan con MLX-VLM cargando un add-on de visión de 1,7 GB al recibir la primera imagen.
- Variantes alternativas por máquina: 16 GB usa la build 2-bit TCQ text-only (7,5 GB, requiere `--trust-remote-code`); 24 GB la 3-bit (13,9 GB); 32 GB la 4-bit (17,4 GB); 36 GB esta 5-bit; 48 GB la 6-bit (24,3 GB); 64 GB o más la 8-bit (33,4 GB).
- Versiones GGUF para llama.cpp disponibles en repositorio separado.
- Latencia y throughput: no disponibles. Las pruebas del autor fueron en un MacBook Pro M5 Max con 128 GB, pero no publican tokens por segundo.

## Comparativa con modelos similares

| Aspecto | Esta build (5-bit MLX) | Build 8-bit MLX | Build 4-bit LayerFit | 4-bit INT4 de Meta |
|---|---|---|---|---|
| Tamaño | 20,9 GB | 33,4 GB | 17,4 GB | 16,5 GB |
| Coincidencia en respuestas propias | 97,1 % | 99,1 % | 94,0 % | 93,3 % |
| Coincidencia en documentos | 92,9 % | 97,1 % | 88,4 % | 84,4 % |
| KL en documentos | 0,042 | 0,011 | 0,086 | 0,133 |
| GSM8K | 193/200 | 193/200 | 193/200 | 194/200 |
| Memoria pico | 22,1 GB | 34,6 GB | 18,8 GB | 17,9 GB |

La build 5-bit LayerFit iguala en GSM8K a las versiones de mayor precisión, mientras que el INT4 de Meta, con 4,4 GB menos, cae al 84,4 % de coincidencia en documentos y un KL tres veces mayor. Frente a modelos comparables de otras familias (por ejemplo, variantes MLX de la serie Qwen o Llama) no hay datos en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan; el modelo base tampoco detalla sesgos conocidos en la información disponible.
- Alucinación: como todo modelo generativo de 30B, puede inventar datos; el 97,1 % de coincidencia con BF16 no elimina el riesgo, y las cuantizaciones bajas (3 bits o menos) degradan notablemente la fidelidad (coincidencia en documentos de 80,7 % en 3 bits).
- Idiomas: no concretados; las pruebas citan «otras lenguas» sin detallar, así que no hay garantía específica para español.
- Licencia Apache 2.0: permite uso comercial, pero la marca LayerFit™ es de NetProjects y las builds TCQ o text-only requieren `--trust-remote-code`, lo que implica ejecutar código del autor.
- Hardware: requiere Apple Silicon; no funciona en GPU NVIDIA sin conversión a otro formato.
- Razonamiento: llevar el esfuerzo al máximo con contexto de 1M multiplica el coste de cómputo y puede reducir la memoria disponible.
- Verificación de parámetros: el autor indica que el recuento de parámetros del repositorio no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build 2-bit TCQ text-only (16 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 3-bit LayerFit (24 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit LayerFit (32 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 6-bit LayerFit (48 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 8-bit (64 GB o más): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Add-on de visión (1,7 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Versiones GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Página del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
