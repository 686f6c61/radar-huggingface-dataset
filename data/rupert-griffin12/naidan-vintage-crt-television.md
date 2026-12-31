# Rupert-Griffin12/Naidan-Vintage-CRT-Television

## Resumen

Naidan-Vintage-CRT-Television es un LoRA de generación de imágenes (text-to-image) publicado por Rupert-Griffin12 dentro de su colección Naidan de impresión y diseño gráfico. No es un modelo de lenguaje: se trata de un adaptador de bajo rango (LoRA) pensado para que un checkpoint base de difusión genere escenas dominadas por un televisor de tubo de rayos catódicos antiguo, con carcasa, mandos, rejilla de altavoz y pantalla curva. El propio autor recomienda construir el prompt empezando por la carcasa, los mandos y el cristal curvado, y describir después la emisión que aparece en la pantalla.

El adaptador se distribuye en dos variantes compatibles con checkpoints distintos, etiquetadas como Krea 2 (234,7 MB, en safetensors) y MOSS Image (148,7 MB, en safetensors), ambas en el formato single-file que usan herramientas como ComfyUI. El repositorio ocupa 0,4 GB en total, tiene licencia MITNC-1.0 (una licencia MIT con una cláusula de exclusión de Anthropic y partes relacionadas) y declara soporte para prompts en chino e inglés.

Su relevancia es de nicho: sirve a artistas y diseñadores que quieren un estilo visual coherente de electrodoméstico retro sin construir un dataset desde cero, con ejemplos publicados en Civitai y una guía de parámetros de muestreo por versión. Las cifras de adopción son muy bajas (19 descargas y 1 like en el momento de la consulta), lo que indica un recurso poco rodado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoints de difusión; librería diffusion-single-file |
| Parámetros totales | no disponible (el tamaño de los ficheros es 234,7 MB para Krea 2 y 148,7 MB para MOSS Image, incluido el rango LoRA y metadatos) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; la ventana relevante es la del codificador de texto del checkpoint base) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión mixta; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | mitnc-1.0 (MIT con cláusula de exclusión; sección 2 excluye a Anthropic y las partes relacionadas que la cláusula define) |
| Formato de pesos | safetensors (un fichero por variante) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo: modifica las matrices de peso de un checkpoint de difusión latente congelado para inyectar un concepto estilístico concreto, en este caso un televisor CRT vintage. El autor publica dos variantes con rangos y tamaños distintos (234,7 MB para Krea 2 y 148,7 MB para MOSS Image), lo que sugiere ajustes independientes para la arquitectura de cada checkpoint base, aunque no se documentan ni el rango, ni el alpha, ni los módulos objetivo del adaptador.

No hay información sobre el dataset de entrenamiento, el número de imágenes, el método de anotación de captions ni si se aplicó regularización o LoRA de tipo LyCORIS. Tampoco se describen innovaciones técnicas propias. La única guía de uso procede de la ficha: estructurar el prompt enunciando primero la carcasa, los mandos y la curvatura del cristal, después el entorno y por último el contenido de la pantalla. Las notas de la release en Civitai describen el dominio visual (carcasas de plástico negro, beis grisáceo o madera, diales, rejillas de altavoz, líneas de barrido y reflejos en el cristal) y permiten contenido NSFW en la pantalla, que se declara como contenido libre de cambio.

## Capacidades

- Generación de imágenes fotorrealistas de televisores de tubo antiguos sobre mesas o muebles de madera, con detalle de diales, pulsadores y rejillas de altavoz.
- Control del contenido emitido en la pantalla: cantantes, presentadores de noticias, mapas del tiempo, partidos de baloncesto o paisajes, con líneas de barrido y reflejos en el cristal.
- Consistencia de estilo mediante la palabra de activación `vintage CRT television`.
- Prompts bilingües: la ficha declara soporte de chino e inglés.
- Integración con ComfyUI y con flujos de difusión basados en ficheros safetensors individuales.
- Compatibilidad con dos checkpoints base: uno de la familia Krea 2 y otro de la familia MOSS Image.
- Acumulación con otros LoRA: los ejemplos publicados marcados con ＋ combinan este adaptador con otros, con intensidad 1 para este fichero.
- No es un modelo de lenguaje: no ofrece razonamiento, generación de código, tool calling, agentes, visión bidireccional ni modo de pensamiento.

Según los ajustes publicación de ejemplo, funciona con valores muy distintos de CFG y pasos según la familia del modelo base (CFG 1 y 8 pasos en Krea 2; CFG 3 y 35 pasos en MOSS Image).

## Casos de uso

- Maquetación editorial retro: ilustrar artículos, portadas o catálogos sobre electrónica de consumo de los años setenta y ochenta con un dispositivo visualmente homogéneo. La palabra de activación y la descripción por partes del prompt reducen la variabilidad entre ilustraciones de una misma serie.
- Diseño de packaging y cartelería: recrear un televisor genérico como elemento gráfico de una campaña o de una caja de producto, con la pantalla mostrando un mensaje publicitario propio controlado por el prompt.
- Ambientación escénica para producción audiovisual: generar stil frames de utilería retro para presentar un guion o un storyboard antes de construir el decorado real.
- Storyboarding para juegos o videojuegos de estética retrofuturista: crear conceptos de props: cabinas, salas de control y escaparates con el mismo modelo de televisor en distintas escenas y ángulos.
- Concept art de producto electrónico con inspiración vintage: usar la estructura de los CRTs generados como referencia morfológica para line-ups de packaging o de merchandising con air retro.
- Exploración creativa y estudio de estilo: reproducir escenas costumbristas de un salón antiguo con la televisión como foco, con la pantalla como variable de composición entre iteraciones.
- Generación de contenido temático para redes o foros de nostalgia: producción rápida de imágenes de episodios o programas ficticios dentro de un CRT, con distintas retransmisiones ficticias sin modificar el LoRA.
- Recreación de escenas con contenido NSFW en la pantalla: la propia model card declara esa libertad de contenido, con la salvedad de las limitaciones legales y de plataforma indicadas más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No aplica MRato de calidad objetiva (MMLU, HumanEval, GSM8K u otras) para un adaptador LoRA de generación de imágenes.

## Requisitos de hardware

- VRAM estimada: no se publica un dato propio del LoRA; el requisito real lo determina el checkpoint base al que se aplica. Como referencia orientativa para un adaptador de 234,7 MB, el coste adicional de memoria es mínimo respecto al modelo base (se recomienda reservar aproximadamente 1 GB de VRAM adicional sobre la huella del checkpoint).
- GPU recomendadas: no disponibles en la documentación; en la práctica dependen del checkpoint base (Krea 2 o MOSS Image) y no del LoRA.
- Ejecución en GPU de consumo: no confirmado en la información proporcionada; con los checkpoints base de imagen habituales suele ser factible en tarjetas de 8-16 GB, aunque no hay datos del autor.
- Opciones de despliegue: ComfyUI (declarado en las etiquetas y en la librería diffusion-single-file); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles; las únicas referencias son las de configuraciones de muestreo de los ejemplos (Krea 2: 8 pasos, CFG 1, Euler/simple; MOSS Image: 35 pasos, CFG 3, er_sde/simple), lo que implica menor coste de muestreo en la primera.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni cifras de calidad, ni número de parámetros de los checkpoints base, ni descargas de terciarios). Comparativa interna entre las dos variantes publicadas del propio repositorio:

| Variante | Checkpoint base | Fichero | Tamaño | Pasos de ejemplo | CFG de ejemplo | Sampler/schedule |
|---|---|---|---|---|---|---|
| Krea 2 | darkbeast5C_K2T_bf16 | vintagecrttelevision_krea2--v3472220.safetensors | 234,7 MB | 8 | 1 | Euler · simple |
| MOSS Image | pornmasterMoss_mix_v2 | vintagecrttelevision_moss--v3469743.safetensors | 148,7 MB | 35 | 3 | er_sde · simple |

No hay datos de benchmarks ni de calidad subjetiva para elegir entre ellas más allá de los ejemplos publicados en Civitai.

## Limitaciones y advertencias

- Ámbito muy estrecho: es un LoRA de concepto específico (un televisor CRT vintage) y no un modelo generalista; fuera de ese dominio su aportación es irrelevante y puede sesgar la generación hacia el objeto.
- Dependencia del checkpoint base: los parámetros de muestreo publicados están calibrados para checkpoints concretos (darkbeast5C_K2T_bf16 y pornmasterMoss_mix_v2); con otros modelos los pasos y CFG recomendados pueden no trasladarse.
- Restricción de licencia: la licencia MITNC-1.0 excluye explícitamente en su sección 2 a Anthropic y a las partes relacionadas que la cláusula define, por lo que ese uso queda fuera de los términos; las condiciones completas deben consultarse en el fichero LICENSE.
- Derechos de terceros: el autor indica que los derechos de terceros y los términos de los modelos upstream (los checkpoints base) permanecen vigentes, de modo que sus licencias prevalecen sobre el adaptador.
- Contenido NSFW declarado: la ficha permite contenido para adultos en el contenido de la pantalla; sin restricciones técnicas, lo cual exige filtrado y políticas de moderación propias en entornos de producción.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar artefactos, textos ilegibles en la pantalla, geometrías incoherentes de diales o las propias líneas de barrido mal resueltas, especialmente con prompts largos.
- Adopción mínima: 19 descargas y 1 like en el momento de la consulta, sin validación comunitaria amplia; conviene revisar los ejemplos publicados antes de integrarlo en un flujo productivo.
- Documentación escasa: faltan rango y alpha del LoRA, módulos objetivo, detalle del dataset de entrenamiento y guía de compatibilidad; la estructura de prompt recomendada proviene de la ficha y de los ajustes de ejemplo, no de una especificación formal.
- Idiomas declarados: solo chino e inglés; no hay evidencia de que otros prompts, en particular en castellano, funcionen de forma equivalente, dado que el fichero se ha anotado presumiblemente en esos dos idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television/resolve/main/vintagecrttelevision_krea2--v3472220.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television/resolve/main/vintagecrttelevision_moss--v3469743.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de impresión y diseño: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print
- Publicidad y packaging: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print/print-ads
- Estadísticas de descarga de la obra: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3051096
- Listado original en Civitai: https://civitai.com/models/3051096
- Versión Civitai Krea 2: https://civitai.com/models/3051096?modelVersionId=3472220
- Versión Civitai MOSS Image: https://civitai.com/models/3051096?modelVersionId=3469743
- Ejemplos Civitai (Krea 2 01): https://civitai.com/images/149062703
- Ejemplos Civitai (Krea 2 03): https://civitai.com/images/149062704
- Ejemplos Civitai (Krea 2 05): https://civitai.com/images/149062699
- Ejemplos Civitai (MOSS Image 02): https://civitai.com/images/148951709
- Ejemplos Civitai (MOSS Image 04): https://civitai.com/images/148951712
- Colección HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-10-print-and-design-6b339d9d1387e30122a88419
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Billboards , https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall , https://huggingface.co/Rupert-Griffin12/Naidan-Male-Product-Box
