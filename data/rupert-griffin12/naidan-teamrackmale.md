# Rupert-Griffin12/Naidan-Teamrackmale

## Resumen

Naidan-Teamrackmale (tambien titulado "双人机械装置 · Teamrackmale") es un LoRA de generacion de imagenes texto-a-imagen publicado por Rupert-Griffin12, pensado para usarse sobre el checkpoint Krea 2 en flujos de trabajo con ComfyUI. El archivo se distribuye como un unico safetensors de 234,7 MB (0,2 GB de repositorio) con el disparador o cue de prompt `teamrackmale`, y esta orientado a la representacion de escenas con dos o tres personajes masculinos ficticios adultos y una puesta en escena muy especifica.

El modelo se publica con la etiqueta not-for-all-audiences y bajo la licencia MITNC-1.0, una variante que excluye de forma explicita a Anthropic y a las partes relacionadas que se definen en su seccion 2. La model card documenta una unica configuracion de ejemplo: checkpoint `darkbeast5c_fp8`, intensidad de LoRA 0,8, 8 pasos, CFG 1 y muestreador Euler con planificador simple, en la que se combina con otros LoRA adicionales.

Su relevancia es acotada: no es un modelo fundacional, sino un adaptador especializado de bajo coste computacional que exige emparejamiento con un checkpoint base concreto y cuyas directrices de uso incluyen contenido sexual explicito entre personajes adultos ficticios, lo que restringe seriamente su uso en entornos academicos o de produccion. El artefacto fue creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, con 18 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion; no disponible la arquitectura del checkpoint base |
| Parametros totales | No disponible (adaptador de 234,7 MB en safetensors; el numero de parametros no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: el archivo se distribuye como safetensors en un unico fichero; no se publican variantes cuantizadas del LoRA |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (etiqueta `license: other`; seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | safetensors (single file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base de difusion para desplazar su distribucion de salida hacia un concepto o estilo concreto. El fichero pesa 234,7 MB y se carga como adaptador sobre Krea 2 en ComfyUI; la model card especifica que fue probado con el checkpoint `darkbeast5c_fp8` y que en los ejemplos publicados se apilo junto a otros LoRA adicionales, aplicando el presente con intensidad 0,8.

No se publica informacion sobre el dataset de entrenamiento: numero de imagenes, resoluciones, composicion, uso de captions sinteticos, pasos de entrenamiento, tasa de aprendizaje ni si se emplearon tecnicas de regularizacion o de refuerzo. Tampoco se documenta el rango del LoRA ni que proyecciones (Q/K/V/O, atencion cruzada, MLP) se adaptan. La unica referencia metodologica concreta es la recomendacion de prompt en dos pasos que da el autor: primero distinguir la posicion de los sujetos y despues describir estructuras e iluminacion por regiones.

## Capacidades

- Generacion texto-a-imagen de escenas con dos o tres personajes masculinos ficticios adultos en un escenario de tipo equipo deportivo (gimnasio de baloncesto, vestuario de futbol, sala de lucha, hangar de remo, vestuario de hockey, piscina, pabellon de voleibol, almacen de material de beisbol).
- Control fino del concepto mediante el cue de prompt `teamrackmale`, que activa el motivo del adaptador.
- Aplicacion de una puesta en escena muy especifica: personaje atado con correas negras en un botiquin, banco o tabla inclinada, con muñequeras y tobilleras, antifaz y calcetines de equipo, junto a una jarra de vidrio etiquetada "TEAM SOCKS" y un tubo nasal transparente.
- Variantes de escena documentadas por el autor: version SFW (personaje atado con su camiseta mientras el equipo se rie) y version NSFW explicita, incluyendo escenas de "aftermath" en duchas con cadenas y nota del equipo en la pared.
- Compatibilidad declarada con ComfyUI y con flujos de trabajo basados en `diffusion-single-file`.
- No se documentan capacidades de vision por entrada de imagen ni de edicion, inpainting o control estructural (ControlNet, IP-Adapter) en la informacion disponible.
- Multiples idiomas de prompt: chino e ingles.

## Casos de uso

- Ilustracion de ficcion adulta de tematica deportiva: el adaptador reproduce de forma fiable el motivo completo (correas, antifaz, calcetines, jarra etiquetada, companeros de equipo) gracias al cue `teamrackmale`, algo que con un checkpoint generico requeriria prompts muy largos y daria resultados inconsistentes.
- Generacion de portadas y arte de promocion para obras de ficcion para adultos autoeditadas (webtoon, novelas, revistas digitales): el LoRA permite mantener un motivo recurrente coherente entre capitulos con 8 pasos y CFG 1, lo que abarata el coste por imagen.
- Exploracion de variantes de escenario: la model card indica que basta cambiar el entorno (gimnasio, vestuario, piscina, almacen) y el colorido del uniforme y los calcetines, de modo que el mismo adaptador sirve para una serie tematica amplia.
- Creacion de referencias visuales para guionistas o escritores de ficcion: la escena "aftermath" descrita en las notas de publicacion puede usarse como referencia de ambientacion para redactar descripciones literarias.
- Proyectos de investigacion sobre sesgos y contenido no seguro en modelos de difusion: el adaptador es un caso controlado de concepto hiperespecifico para analizar como los LoRA desplazan la distribucion de salida y evaluar filtros de contenido.
- Prototipado rapido de flujos ComfyUI con apilamiento de LoRA: el ejemplo oficial (0,8 de intensidad, 8 pasos, Euler simple) sirve como caso de partida para medir el efecto marginal de adaptadores adicionales en la misma cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas objetivas (FID, CLIP-score, evaluaciones humanas) ni comparaciones cuantitativas con otros LoRA. La unica informacion de rendimiento es la configuracion de inferencia del ejemplo: `darkbeast5c_fp8`, LoRA 0,8, 8 pasos, CFG 1, muestreador Euler con planificador simple.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El adaptador pesa 234,7 MB, pero la VRAM depende por completo del checkpoint base Krea 2 cargado, no del LoRA; con CFG 1 (sin clasificador libre en la practica) el coste de memoria baja respecto a configuraciones con CFG alto.
- GPU recomendadas: no disponibles; la model card no indica requisitos. Dado el uso declarado con ComfyUI y 8 pasos de muestreo, se trata de un escenario de inferencia de baja latencia, pero no hay datos de la configuracion empleada en los ejemplos.
- Encaje en GPU de consumo: no confirmado; depende del checkpoint base y de la resolucion de salida, datos no publicados.
- Opciones de despliegue: ComfyUI (flujo previsto por el autor) y cualquier runtime que cargue safetensors single-file compatible con el checkpoint base; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Base / compatibilidad | Licencia | Contexto adicional |
|---|---|---|---|---|---|
| Naidan-Teamrackmale | LoRA de difusion texto-a-imagen | 234,7 MB | Krea 2 | MITNC-1.0 | 18 descargas, 1 like; motivo hiperespecifico |
| Naidan-Male-Milking | LoRA de difusion texto-a-imagen | No disponible | No disponible | No disponible | Publicado por el mismo autor; concepto adulto de maquinaria |
| Naidan-FlashCup | LoRA de difusion texto-a-imagen | No disponible | No disponible | No disponible | Publicado por el mismo autor; concepto adulto de producto |
| Naidan-Sneakerjob | LoRA de difusion texto-a-imagen | No disponible | No disponible | No disponible | Publicado por el mismo autor; concepto adulto de calzado |

Los unicos comparables identificables en la informacion son los tres LoRA hermanos del mismo autor listados en la model card; no se dispone de sus especificaciones tecnicas mas alla del nombre y del concepto tratado.

## Limitaciones y advertencias

- Contenido para adultos: la etiqueta `not-for-all-audiences` y las notas de publicacion describen escenas sexuales explicitas en las que se representa a un personaje atado, con los ojos vendados y sometido por su equipo; el propio autor exige que todos los personajes sean adultos ficticios.
- Riesgo legal y de politica de uso: aunque la licencia MITNC-1.0 permite uso general, el contenido sexual explicito y las representaciones de ataduras pueden incumplir las politicas de proveedores de nube, plataformas de despliegue y normativa sobre contenido adulto segun la jurisdiccion.
- Licencia con exclusiones: la seccion 2 de MITNC-1.0 excluye explicitamente a Anthropic y a las partes relacionadas que define, de modo que no es una licencia permisiva estandar ni equivalente a MIT en ese punto; existen derechos de terceros y terminos de las obras upstream que no cambian.
- Dependencia estricta del checkpoint base: el adaptador fue probado con `darkbeast5c_fp8` y puede degradar su comportamiento sobre otros checkpoints; no se documentan resultados fuera de esa combinacion.
- Estilo muy limitado: no es un modelo generico; fuera del motivo `teamrackmale` su utilidad es marginal, y el autor recomienda prompts estructurados en dos fases (posicion y luego iluminacion por region), lo que indica sensibilidad alta del adaptador al texto.
- Alucinaciones morfologicas: como cualquier LoRA de difusion de concepto, puede distorsionar anatomia, numeros de personas en escena y textos dentro de la imagen (la etiqueta "TEAM SOCKS" no esta garantizada en todos los muestreos); no se publican evaluaciones cuantitativas al respecto.
- Sesgo demografico: las notas de publicacion describen un motivo racial y fisico muy concreto sin variantes documentadas, lo que limita la diversidad de representaciones.
- Idiomas: solo se declaran chino e ingles; un prompt en castellano no esta soportado oficialmente.
- Trazabilidad: la model card remite a una web de portafolio, una ficha de Civitai y un fichero SHA-256, pero no ofrece documentacion sobre el proceso de entrenamiento ni sobre la procedencia de los datos.
- Madurez y adopcion: 18 descargas y 1 like; no hay evidencia de uso en produccion ni de soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Teamrackmale
- Pesos (safetensors, version v3408211): https://huggingface.co/Rupert-Griffin12/Naidan-Teamrackmale/resolve/main/teamrackmale--v3408211.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Teamrackmale/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Teamrackmale/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie adulta y conceptos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Conceptos de dispositivos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultconcept
- Version en portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3408211
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3004128
- Ficha original en Civitai: https://civitai.com/models/3004128
- Version en Civitai: https://civitai.com/models/3004128?modelVersionId=3408211
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Milking, https://huggingface.co/Rupert-Griffin12/Naidan-FlashCup, https://huggingface.co/Rupert-Griffin12/Naidan-Sneakerjob
