# Rupert-Griffin12/Naidan-Male-Everyday-Spaces

## Resumen

Naidan-Male-Everyday-Spaces es un LoRA de concepto escénico para generación de imagen texto-a-imagen, publicado por el usuario Rupert-Griffin12 bajo la familia Naidan. Su propósito es generar espacios vitales masculinos cotidianos —dormitorios universitarios, vestuarios deportivos, pisos compartidos y aulas o laboratorios— con una estética de fotografía amateur de móvil, lejos del interiorismo publicitario. El archivo de pesos es un único safetensors de 228,6 MB (el repositorio completo ocupa 0,2 GB), entrenado sobre Krea 2 y utilizado habitualmente en ComfyUI.

El caso de uso diferencial es la coherencia semántica de objetos por tipo de habitación: el LoRA está entrenado con 150 imágenes sintéticas SFW (60 dormitorios, 55 vestuarios, 25 pisos compartidos y 10 aulas/laboratorios) y evita mezclar objetos ilógicos entre escenarios, por ejemplo ropa interior en un aula. Se activa con la palabra clave `malespaceconcept` y se distribuye con licencia `mitnc-1.0` (no estándar, alojada en el propio repositorio), con soporte declarado para chino e inglés.

Su relevancia es acotada pero clara: es un recurso especializado para pipelines de generación de escenarios realistas con marca de "vida cotidiana", y su entrenamiento íntegramente sintético lo hace interesante desde el punto de vista de la procedencia de datos. No es un modelo base ni un modelo de lenguaje: es un adaptador de difusión de un solo archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango) para modelo base Krea 2; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible; se distribuye un unico safetensors de 228,6 MB (sin variantes GGUF/FP8 publicadas) |
| Idiomas soportados | chino (zh) e ingles (en) en las indicaciones de texto |
| Licencia | `mitnc-1.0` (campo `license: other`, `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (`Male_Everyday_Spaces_V1--v3248203.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atención y proyección de un modelo de difusión base. El modelo base declarado en la model card es Krea 2, y el ejemplo publicado se probó con el checkpoint `darkbeast3_krea2_fp8`. El repositorio no detalla el rango del LoRA, las capas objetivo ni la tasa de aprendizaje, por lo que esos hiperparámetros quedan como no disponibles.

El entrenamiento se realizó sobre 150 imágenes completamente sintéticas y SFW, sin personas reales, cuerpos humanos, reflejos ni retratos. La composición del conjunto es: 60 escenas de dormitorio universitario masculino, 55 vestuarios escolares ordinarios, 25 espacios de piso compartido y alquiler, y 10 aulas universitarias y laboratorios. No se documenta el número de pasos, la resolución de entrenamiento, el optimizador ni si hubo etapas de refinamiento o ajuste por preferencias. La innovación destacable es de tipo de datos y de control semántico por escenario: el conjunto se diseñó para que cada categoría de habitación contenga únicamente objetos plausibles, lo que produce un sesgo controlado hacia el desorden moderado (ropa, calzado, papeleras) sin llegar a la suciedad extrema.

## Capacidades

- Generación texto-a-imagen de escenarios interiores masculinos de uso diario: dormitorios con literas y escritorios, vestuarios con taquillas desgastadas, baños compartidos, salones, balcones, recibidores, pasillos, aulas y laboratorios.
- Activación mediante la palabra clave `malespaceconcept`, colocada al inicio del prompt, seguida de tipo de habitación, objetos, hora del día, iluminación y estilo fotográfico.
- Control explícito de la ausencia de figuras humanas mediante prompts negativos (`people, person, human, man, body, face, portrait, reflection of a person`).
- Estética orientada a fotografía de móvil: luz natural o fluorescente, mobiliario gastado, desgaste leve y desorden moderado.
- Coherencia de objetos por escenario (evita elementos ilógicos como ropa interior en aulas o laboratorios).
- Indicaciones de texto en chino e inglés.
- Integración con ComfyUI mediante la etiqueta `comfyui` y el formato de archivo único.
- Compatibilidad con el apilado de otros LoRA: el ejemplo publicado marca con "＋" el uso conjunto de otros adaptadores, con intensidad 0,52 para este archivo.
- No dispone de capacidades de razonamiento, tool calling, agentes ni multimodalidad de entrada; no es un modelo de lenguaje.

## Casos de uso

- Generación de fondos para narrativa visual o videojuegos ambientados en residencias universitarias: el LoRA reproduce dormitorios con literas, escritorios desordenados y mochilas, manteniendo la sensación de habitación ocupada y vacía a la vez, lo que sirve como fondo para personajes añadidos en posproducción.
- Diseño de vestuarios deportivos escolares para previsualización de arte conceptual: con `malespaceconcept, locker room, worn lockers, wooden benches, ...` se obtienen taquillas desgastadas y bancos de madera con ropa de entrenamiento, un escenario difícil de conseguir con modelos base genéricos sin deriva hacia estética de gimnasio comercial.
- Creación de material para testimonios o reportajes simulados sobre vivienda compartida: la estética de foto de móvil con luz de tarde y desorden moderado encaja en piezas de prensa o documental, y el prompt negativo permite excluir personas del encuadre.
- Producción de escenarios para anuncios de productos de limpieza o menaje: el LoRA ofrece un estado "antes" realista y controlable (ropa en el suelo, toallas usadas, suelo húmedo) sobre el que se puede componer el mensaje publicitario.
- Aulas y laboratorios universitarios para ilustración educativa: la restricción de objetos a libros, portátiles, botellas de agua y material de laboratorio evita los artefactos incoherentes que aparecen en modelos generales, lo que reduce el retoque en ilustraciones de manual o curso.
- Composición dentro de flujos de ComfyUI con otros LoRA: al ser un archivo único de 228,6 MB, se apila con adaptadores de personaje o de estilo y se ajusta su intensidad (el ejemplo registrado usa 0,52) para modificar solo el escenario sin arrastrar el resto de la imagen.
- Generación de conjuntos de datos sintéticos de interiores: al proceder de un conjunto de entrenamiento 100 % sintético y estar etiquetado por categoría de habitación, puede usarse para aumentar corpus de visión por computador centrados en desorden doméstico o reconocimiento de espacios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para este LoRA; al ser un adaptador de 228,6 MB, su coste adicional en memoria es de unos cientos de megabytes sobre el modelo base, pero el requisito real lo determina Krea 2 (no documentado en la información disponible).
- GPU recomendadas: no disponible; el ejemplo publicado usa el checkpoint `darkbeast3_krea2_fp8`, lo que sugiere ejecución en GPU con soporte de FP8, pero no se indica modelo concreto.
- Ajuste en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` declarada y formato `diffusion-single-file`); otras herramientas (vLLM, llama.cpp, Ollama, TGI) no son aplicables a un LoRA de difusión y no aparecen en la información.
- Parámetros de inferencia registrados: 22 pasos, CFG 1,25, muestreador Euler con planificador `simple`, intensidad del LoRA 0,52 sobre `darkbeast3_krea2_fp8`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas). La información disponible permite únicamente señalar que el modelo base de referencia es Krea 2 y que este LoRA se distribuye como adaptador de un solo archivo.

## Limitaciones y advertencias

- Licencia `mitnc-1.0`, no estándar: incluye condiciones específicas de la familia Naidan; es necesario leer el archivo `LICENSE` del repositorio antes de cualquier uso comercial, y no se documenta en la ficha si se permite uso comercial, redistribución de pesos derivados o publicación de imágenes generadas.
- Ámbito muy estrecho: el LoRA está entrenado para interiores masculinos cotidianos; fuera de ese dominio (exteriores, interiores femeninos, espacios comerciales, retratos) su efecto será nulo o contraproducente.
- Sesgo de dominio: el conjunto de entrenamiento son 150 imágenes sintéticas generadas, con una distribución fija (60/55/25/10), lo que limita variedad arquitectónica y cultural a la de las imágenes fuente; los escenarios presentados son de tipo universitario occidentalizado o internacionalizado, no documentado por región.
- Riesgo de alucinación de objetos: pese a la restricción por escenario, no se documentan tasas de fallo ni pruebas cuantitativas de coherencia; en aulas y laboratorios puede aún aparecer mobiliario doméstico no deseado.
- Ausencia de figuras humanas: el modelo está pensado para espacios vacíos; si se pide una persona, no hay garantía de anatomía correcta, y el autor recomienda excluirla con prompts negativos.
- Repositorio muy poco utilizado (12 descargas y 1 like): el soporte de la comunidad y la validez de los ajustes publicados no están respaldados por volumen de uso.
- Documentación incompleta: no se publican parámetros del LoRA (rango, capas), hiperparámetros de entrenamiento ni benchmarks de calidad de imagen, lo que dificulta la reproducibilidad y la evaluación objetiva.
- Dependencia del modelo base Krea 2: el LoRA no es autosuficiente; exige cargar el checkpoint y su rendimiento depende de la versión de este y de la cuantización empleada (`fp8` en el ejemplo).
- Los prompts negativos sugeridos incluyen términos en inglés; con indicaciones en chino puede ser necesario ajustar el texto para que los filtros del modelo base se comporten igual.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces
- Pesos (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces/resolve/main/Male_Everyday_Spaces_V1--v3248203.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces/blob/main/SHA256SUMS.txt
- Portfolio de escenarios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Portfolio de espacios de campus y vivienda: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Ficha de versión: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3248203
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2874603
- Modelo en Civitai: https://civitai.com/models/2874603?modelVersionId=3248203
- Ejemplo 01 en Civitai: https://civitai.com/images/140270709
- Ejemplo 02 en Civitai: https://civitai.com/images/140270971
- Muestra 01: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/140270709.jpg
- Muestra 02: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/140270971.jpg
