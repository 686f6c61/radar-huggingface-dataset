# StatsGary/florence-2-large-vizwiz-captions

## Resumen

`StatsGary/florence-2-large-vizwiz-captions` es un ajuste fino de Florence-2-large-ft (Microsoft) para describir en una sola frase fotografías tomadas por personas ciegas o con baja visión, siguiendo el estilo del corpus VizWiz-Captions. El problema que aborda es la accesibilidad: generar descripciones breves y útiles de imágenes cotidianas tomadas por usuarios de la aplicación VizWiz. El modelo tiene 770.418.688 parámetros según los metadatos del Hub, un tamaño de repositorio de 1,5 GB y se distribuye en formato safetensors, con licencia CC BY 4.0.

La relevancia técnica radica en que el ajuste mejora de forma clara el rendimiento del modelo base: alcanza un CIDEr-D de 1,133 sobre 1.500 fotos de test, frente a 0,930 del Florence-2-large-ft sin ajustar (ganancia de +0,203, IC 95 % +0,172 a +0,233). El ajuste se realizó congelando el codificador de imagen, usando 5.082 fotos y 41 minutos de entrenamiento en una NVIDIA L4. Es un modelo declarado como tutorial educativo, por lo que el autor advierte explícitamente de que puede generar descripciones erróneas con seguridad y no debe usarse donde un error cause daño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2 (modelo vision-lenguaje, image-text-to-text) |
| Parametros totales | 770.418.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (unica lengua de las descripciones) |
| Licencia | CC BY 4.0 (modelo base Florence-2: MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `florence-community/Florence-2-large-ft`, un modelo vision-lenguaje de la familia Florence-2 de Microsoft con encoder de imagen y decoder de texto. Durante el ajuste se congeló el encoder de imagen y se entrenó sobre 5.082 fotos de VizWiz-Captions que tenían al menos tres descripciones humanas; el split se hizo por foto, manteniendo las fotos idénticas en un mismo lado. En cada época se muestreó una de las descripciones humanas por foto.

El entrenamiento duró 3 épocas con batch 4 por 4 acumulaciones, learning rate 1e-05 con decaimiento coseno y precisión fp16, durante 41 minutos en una NVIDIA L4. La mejor época se eligió sobre 400 fotos de validación (CIDEr-D por época: 1,0636; 1,0895; 1,0832) y el número de haces se decidió también en validación (CIDEr-D por beams: 1: 1,051; 3: 1,087; 5: 1,125). La evaluación usó CIDEr-D implementado desde cero y verificado contra `pycocoevalcap`, con tokenización en minúsculas y búsqueda en haz de 5.

## Capacidades

- Generación de descripciones de imágenes en una sola frase, en inglés y con estilo de descripciones de multitud (crowd captions).
- Entrada imagen-texto (`image-text-to-text`) mediante la tarea `<CAPTION>` del procesador de Florence-2.
- Descripción orientada a accesibilidad para fotos tomadas por personas ciegas o con baja visión.
- Decodificación con búsqueda en haz configurable (el autor usó 5 haces).
- No dispone de soporte documentado de tool calling, agentes, modo de razonamiento ni capacidades multimodales adicionales como audio.

## Casos de uso

- Descripción automática para usuarios de VizWiz: el modelo genera una frase por foto tomada con un móvil, en línea con la tarea de accesibilidad para la que se ajustó.
- Integración en flujos de asistencia visual en apps móviles: sustituir o complementar descripciones manuales con una inferencia breve y de bajo coste.
- Investigación en accesibilidad visual: punto de partida reproducible para comparar estrategias de ajuste de modelos vision-lenguaje sobre VizWiz-Captions.
- Evaluación de metricas de captioning: la implementación de CIDEr-D verificada contra `pycocoevalcap` permite reutilizar la metodología en otros conjuntos.
- Material didáctico sobre ajuste fino de modelos multimodal: tutorial paso a paso del proyecto hug-and-tune (notebook 19) para aprender a congelar el encoder y ajustar el decoder.
- Prototipos de generación de texto alternativo corto: una frase en inglés como base de `alt text` antes de revisión humana.

## Benchmarks y rendimiento

| Sistema | CIDEr-D | IC 95 % | Palabra no soportada | Palabras medias |
|---|---|---|---|---|
| Misma descripción para todas las fotos | 0,105 | 0,093 a 0,118 | 88,1 % | 9,0 |
| hadamelino/blip-vizwiz | 0,119 | 0,107 a 0,131 | 99,0 % | 14,0 |
| Descripción de la foto de entrenamiento más cercana | 0,320 | 0,298 a 0,343 | 98,5 % | 11,6 |
| Florence-2-base-ft, zero-shot | 0,425 | 0,396 a 0,457 | 30,7 % | 4,1 |
| BLIP-large (COCO), zero-shot | 0,587 | 0,560 a 0,617 | 88,7 % | 13,1 |
| adityawagh07/blip-vizwiz (contaminado) | 0,782 | 0,738 a 0,828 | 82,3 % | 10,5 |
| Florence-2-large-ft, zero-shot | 0,930 | 0,893 a 0,970 | 71,8 % | 9,2 |
| Florence-2-large-ft ajustado (este modelo) | 1,133 | 1,092 a 1,177 | 72,1 % | 10,9 |

Evaluación sobre 1.500 fotos de test de VizWiz-Captions con 3 a 5 descripciones humanas por foto y búsqueda en haz de 5 para todos los sistemas. En el subconjunto de 352 fotos de test que `adityawagh07/blip-vizwiz` dejó fuera de su entrenamiento, este modelo obtiene 1,218 frente a 0,601 del otro (+0,617, IC 95 % +0,524 a +0,712).

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,5 GB en safetensors; la inferencia en fp16 requiere aproximadamente algo más de 1,5 GB de pesos más activaciones y buffers, aunque la cifra exacta no está publicada.
- Entrenamiento documentado: 41 minutos en una NVIDIA L4 con encoder congelado, batch 4 × 4 acumulaciones, fp16, 3 épocas.
- GPU consumer: por tamaño de pesos, cabe en GPUs consumer con al menos 4-6 GB de VRAM, aunque no se han publicado pruebas concretas.
- Opciones de despliegue: la model card demuestra inferencia con `transformers` (`AutoProcessor` y `AutoModelForImageTextToText`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CIDEr-D (VizWiz test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| florence-2-large-vizwiz-captions (este) | 770.418.688 | No disponible | 1,133 (0,930 en base) | CC BY 4.0 | Hub, transformers |
| Florence-2-large-ft (base) | No disponible en la ficha | No disponible | 0,930 zero-shot | MIT (Florence-2) | Hub |
| Florence-2-base-ft | No disponible en la ficha | No disponible | 0,425 zero-shot | MIT (Florence-2) | Hub |
| adityawagh07/blip-vizwiz | No disponible en la ficha | No disponible | 0,782 (test contaminado); 0,601 en el subconjunto limpio | No disponible | Hub |
| hadamelino/blip-vizwiz | No disponible en la ficha | No disponible | 0,119 | No disponible | Hub |

## Limitaciones y advertencias

- Modelo declarado como tutorial: el autor advierte de que las descripciones pueden ser incorrectas con seguridad y no debe usarse donde un error cause daño.
- Detalles inventados: un 72,1 % de las descripciones generadas contiene palabras de contenido que ninguno de los cinco humanos usó; algunas son sinónimos inocuos y otras son errores.
- Solo genera una frase, en inglés, con el estilo de las descripciones de VizWiz.
- Sesgo de fuente de datos: entrenamiento y test provienen de una misma app y un mismo periodo, por lo que otras cámaras y usuarios pueden comportarse distinto.
- Conjunto de test pequeño (1.500 fotos): las diferencias inferiores a los intervalos de confianza no son significativas.
- Licencia CC BY 4.0 con atribución obligatoria; el modelo base Florence-2 es MIT. Sin restricciones comerciales adicionales documentadas.
- No hay información de contexto máximo, cuantización ni rendimiento en otros conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/florence-2-large-vizwiz-captions
- Modelo base: https://huggingface.co/florence-community/Florence-2-large-ft
- Dataset: https://huggingface.co/datasets/mm-eval/VizWiz-Captions
- Proyecto tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- VizWiz: https://vizwiz.org
- Comparativa citada: https://huggingface.co/adityawagh07/blip-vizwiz
- Comparativa citada: https://huggingface.co/hadamelino/blip-vizwiz
- Paper VizWiz-Captions (Gurari et al., ECCV 2020): no se proporciona URL en la información disponible.
