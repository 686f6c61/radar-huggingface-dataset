# phanlipo/bioclip2-europe

## Resumen

phanlipo/bioclip2-europe es un paquete de datos publicado en Hugging Face que contiene 512 especies europeas seleccionadas como conjunto de referencia para clasificación de imagenes de biodiversidad con BioCLIP 2. Incluye un fichero `europe.json` con nombres de especies, preprocesado y vectores de texto cuantizados en INT8 (768 componentes por especie, codificados en base64) pensados para acompanar al encoder de imagen `chichama/bioclip-2-onnx-int8`, derivado a su vez de `imageomics/bioclip-2`.

No es un modelo entrenado de forma independiente ni un clasificador autonomo: es un artefacto de inferencia cero-shot que permite comparar el embedding de imagen producido por el encoder ONNX contra los vectores de texto de 512 taxones europeos. La seleccion se hizo a partir de observaciones de calidad "research" en iNaturalist para Europa (place_id=97391), ordenadas por numero de observaciones, cruzadas con el dataset de embeddings de texto de LocalNaturalist mediante el taxon ID de iNaturalist.

Su relevancia es practica: facilita un clasificador ligero de flora y fauna europea en entornos con recursos limitados (ONNX INT8) sin necesidad de reentrenar, aunque con limitaciones explicitas de cobertura y de calibracion de las puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; paquete de datos (vectores de texto cuantizadosINT8) para el encoder de imagen BioCLIP 2 (arquitectura ViT tipo CLIP, segun el modelo base) |
| Parametros totales | No disponible (los pesos residen en el modelo base `imageomics/bioclip-2` y en el encoder ONNX de terceros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo de vision-lenguaje tipo contraste, sin contexto textual) |
| Tipos de cuantizacion | Vectores de texto a INT8 (768 bytes con signo por especie, escalados al maximo absoluto 127); el encoder de imagen se distribuye como ONNX INT8 por el tercero `chichama` |
| Idiomas soportados | No disponibles (etiquetas de especie en latin/nomenclatura cientifica; codigos de idioma no declarados) |
| Licencia | MIT |
| Formato de pesos | JSON (`europe.json`) con cadenas base64 de vectores INT8; el encoder de imagen en ONNX |

## Arquitectura y entrenamiento

El paquete no contiene entrenamiento propio: es una seleccion y cuantizacion de vectores de texto derivados de BioCLIP 2 (`imageomics/bioclip-2`, articulo arXiv:2505.23883), un modelo contrastivo imagen-texto de tipo CLIP ajustado al dominio biologico. La seleccion de las 512 especies europeas se realizo ordenando las observaciones de calidad "research" en iNaturalist para la region Europa y filtrando las que tienen embedding de texto en el dataset de LocalNaturalist (`bioclip2-onnx-fp32-with-inat-embeddings`, licencia MIT), emparejando por taxon ID.

El procedimiento de cuantizacion descrito es por fila: para cada especie, se toma el maximo valor absoluto de sus 768 componentes, se escala a 127 y se redondea a entero con signo; los bytes se codifican en base64 y se disponen en el campo `vectors` en el mismo orden que `labels`. En inferencia, se normalizan las filas a norma uno, se normaliza tambien el vector de imagen y se ordenan las especies por producto escalar descendente. No se aportan probabilidades calibradas.

## Capacidades

- Clasificacion cero-shot de imagenes de organismos contra 512 especies europeas predefinidas mediante similitud coseno (producto escalar de vectores normalizados).
- Recuperacion ordenada por similaridad: devuelve un ranking de especies, no una etiqueta unica ni una distribucion calibrada.
- Integracion ligera: al ser vectores INT8 en JSON, se puede cargar en memoria en cualquier runtime (Python, JavaScript, C++) junto a un encoder ONNX.
- Funciona con el encoder de imagen `chichama/bioclip-2-onnx-int8`; no incluye el encoder por si mismo.
- Sugiere candidatos tambien para especies fuera de la lista, aunque sin garantia de cobertura.
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingue declaradas.

## Casos de uso

- Clasificacion de fauna y flora europea en aplicaciones moviles o de campo: cargar `europe.json` y el encoder ONNX INT8 permite un clasificador de 512 taxones con requisitos de memoria reducidos.
- Triage de imagenes de camaras trampa o trampas de insectos: obtener el top-k de物种 similares al embedding de imagen para filtrar y posteriormente validar con expertos.
- Prototipado de proyectos de ciencia ciudadana: alinear las predicciones del modelo con taxones de iNaturalist usando el mismo taxon ID, facilitando la integracion con plataformas ya existentes.
- Educacion y aplicaciones de identificacion asistida: mostrar las 5-10 especies mas cercanas con su similitud coseno para que un usuario humano valide la sugerencia.
- Sistemas de monitorizacion de biodiversidad en zonas sin GPU: el flujo ONNX INT8 + JSON es compatible con CPU y dispositivos de borde.
- Evaluacion comparativa de encoders: usar el conjunto de 512 vectores como referencia fija para medir la calidad de un encoder de imagen alternativo comparando rankings frente a observaciones reales.
- Deteccion de especies fuera de la lista europea (con cautela): el ranking puede servir como senal debil de "no coincide con ninguna de las 512", aunque el autor advierte que tambien se proponen candidatos para especies fuera de la lista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete `europe.json` ocupa aproximadamente 512 x 768 bytes (~384 KiB) en vectores INT8 mas overhead base64 (~33 %, en torno a 500 KiB), trivial en memoria.
- El coste computacional real lo marca el encoder de imagen `chichama/bioclip-2-onnx-int8`, cuyos requisitos concretos no se detallan en la informacion disponible.
- Al ser un encoder ONNX INT8, es razonable ejecutarlo en CPU, GPU consumer (por ejemplo RTX 4090, RTX 3060) y dispositivos de borde, aunque no se dispone de mediciones de VRAM, latencia ni throughput para confirmarlo.
- Opciones de despliegue compatibles: ONNX Runtime (CPU/CUDA), Hugging Face Transformers para el modelo base BioCLIP 2 y cualquier runtime que permita comparar embeddings; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un paquete JSON de vectores).
- No hay datos de latencia ni de throughput disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| phanlipo/bioclip2-europe | Paquete de vectores de texto INT8 para BioCLIP 2 | 512 especies de Europa (seleccion no exhaustiva) | MIT | JSON + encoder ONNX INT8 (terceros) | Hugging Face, 0 descargas / 0 likes a fecha de creacion |
| imageomics/bioclip-2 | Modelo base contrastivo imagen-texto | Catalogo amplio (no especificado en la informacion disponible) | No disponible en la informacion | Pesos del modelo base (no especificado) | Hugging Face (modelo base referenciado) |
| LocalNaturalist/bioclip2-onnx-fp32-with-inat-embeddings | Dataset de embeddings de texto/vectores en FP32 | Taxones de iNaturalist cruzados | MIT | ONNX/FP32 | Hugging Face |
| chichama/bioclip-2-onnx-int8 | Encoder de imagen ONNX cuantizado INT8 | Deriva de BioCLIP 2 | No disponible en la informacion | ONNX INT8 | Hugging Face |

## Limitaciones y advertencias

- No es un clasificador independiente: requiere obligatoriamente el encoder de imagen compatible; sin el, el JSON por si solo no produce predicciones.
- La seleccion de 512 especies es incompleta y no representativa segun el propio autor; se basa en frecuencia de observaciones en iNaturalist, lo que sesga hacia especies comunes y sobre-representadas en Europa.
- Las puntuaciones resultantes no son probabilidades calibradas; solo ordenan por similitud coseno y no deben usarse como confianza absoluta.
- Riesgo de falsos positivos y de sugerencias erroneas para organismos fuera de la lista: el autor advierte que tambien se proponen candidatos para especies no incluidas.
- La cuantizacion INT8 por fila con redondeo puede degradar la separabilidad entre especies morfologicamente cercanas; no se han publicado metricas de exactitud.
- Licencia MIT del paquete; conviene verificar por separado las licencias del encoder ONNX (`chichama/bioclip-2-onnx-int8`) y del modelo base `imageomics/bioclip-2` antes de uso comercial.
- No hay soporte multilingue, generacion de texto, agentes ni tool calling.
- El artefacto tiene 0 descargas y 0 likes y fue creado el 2026-12-30; no hay evidencia publica de uso en produccion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/phanlipo/bioclip2-europe
- Fichero de vectores: https://huggingface.co/phanlipo/bioclip2-europe/resolve/main/europe.json
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Articulo citado (arXiv:2505.23883): https://arxiv.org/abs/2505.23883
- Encoder de imagen ONNX INT8: https://huggingface.co/chichama/bioclip-2-onnx-int8
- Dataset de embeddings de texto de LocalNaturalist: https://huggingface.co/LocalNaturalist/bioclip2-onnx-fp32-with-inat-embeddings/tree/aa27fbc25eff1aca7cf210f1fdfba0df8f50873d
- Consulta de especies de iNaturalist para Europa: https://api.inaturalist.org/v1/observations/species_counts?place_id=97391&quality_grade=research&per_page=200
