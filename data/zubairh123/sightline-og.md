# zubairH123/sightline-og

## Resumen

Sightline OG es un modelo de clasificacion de texto extremadamente pequeno (1.054.848 parametros, aproximadamente 1 MB en pesos de un byte por valor) desarrollado por Zubair Hussain para Sightline. Su funcion no es generar imagenes, sino tomar decisiones de diseno para imagenes Open Graph (OG): a partir del titulo de una pagina web predice el tema (20 categorias), el tono o sensacion (8 categorias) y, cuando el texto menciona un color, lo identifica. El codigo posterior se encarga de dibujar el fondo, la ilustracion y el texto exacto.

El modelo resuelve un problema concreto de automatizacion de vistas previas en redes sociales (Facebook, LinkedIn, WhatsApp, Slack, X) sin depender de APIs externas ni de GPU: esta pensado para ejecutarse en un navegador con NumPy puro. Se entreno por destilacion de conocimiento desde Qwen3-Embedding-0.6B sobre 392.000 titulos de pagina de FineWeb, con etiquetas generadas automaticamente, y se comprimio hasta su tamano final.

Es relevante ahora porque demuestra que tareas de clasificacion acotada con taxonomia cerrada pueden resolverse con modelos sub-megabyte ejecutables en cliente, reduciendo coste e infraestructura, a cambio de una precision moderada (79,4 % de acierto de tema en 160 titulos de prueba) y de limitaciones claras en idioma (solo ingles) y en calidad de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena sobre palabras, pares de palabras y piezas de cinco letras (bag-of-features / embedding ligero, no transformer) |
| Parametros totales | 1.054.848 (aproximadamente 1,05 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa titulos de pagina; sin ventana declarada) |
| Tipos de cuantizacion | Pesos almacenados a un byte por valor (formato propio .bin); no se declaran esquemas de cuantizacion adicionales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propio (sightline-og.bin) con configuracion en config.json; inferencia via NumPy (sightline_og.py); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

Sightline OG no es un transformer ni un modelo de lenguaje generativo. Es una red pequena que opera sobre representaciones de palabras, pares de palabras y fragmentos de cinco letras, disenada para clasificar el titulo de una pagina en tres salidas: tema (20 clases: software, ai, finance, health, food, travel, sport, education, fashion, music, photo, gaming, nature, science, home, business, security, cars, pets, shopping), sensacion (8 clases: calm, bold, premium, playful, serious, futuristic, warm, natural) y color cuando el texto lo menciona. El pipeline declarado en Hugging Face es text-classification.

El entrenamiento se hizo por destilacion de conocimiento: Qwen3-Embedding-0.6B (Apache 2.0) etiqueto 392.000 titulos de pagina procedentes de FineWeb (ODC-By 1.0), y la red pequena aprendio a reproducir esas etiquetas. Los colores se entrenaron con 79.999 frases generadas que usan los nombres de la encuesta de color de xkcd (CC0). El entrenamiento se realizo en GPU gratuita de Kaggle. No se mencionan fases de RLHF ni DPO, ni verificacion humana de las etiquetas de entrenamiento. El modelo se comprimio hasta los 1.054.848 parametros publicados; varias de las metricas de la model card se midieron antes de la compresion.

## Capacidades

- Clasificacion de tema de un titulo de pagina en 20 categorias cerradas.
- Clasificacion de sensacion o tono visual en 8 categorias (calm, bold, premium, playful, serious, futuristic, warm, natural).
- Deteccion de nombres de color mencionados en el texto (por ejemplo, "burnt orange background"), con capacidad de generalizar a nombres de color no vistos en entrenamiento (75,5 % de deteccion segun la model card).
- Toma de decisiones de diseno para imagenes Open Graph: el modelo elige tema, tono y color; el dibujo lo hace codigo posterior.
- Ejecucion en navegador con NumPy como unica dependencia, sin GPU.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generacion de texto libre, ni vision, ni audio.
- Capacidad multilingue limitada al ingles: en otros idiomas el autor indica que principalmente adivina.

## Casos de uso

- Generacion automatica de imagenes Open Graph en un CMS: al publicar un articulo, se pasa el titulo del articulo al modelo para obtener tema, tono y color, y una plantilla de codigo dibuja la imagen OG. Es adecuado porque elimina la necesidad de un servicio de generacion de imagenes en servidor y funciona con 1 MB de pesos.
- Previsualizacion de enlaces en el navegador: una extension o un script de cliente puede clasificar el titulo de la pestana activa y generar una vista previa social al vuelo, ya que el modelo corre con NumPy sin GPU.
- Enriquecimiento de metadatos SEO en pipelines estaticos (por ejemplo, generacion de sitios con Hugo, Eleventy o Astro): durante el build se ejecuta el modelo sobre cada titulo y se emiten etiquetas og:image con la imagen generada, sin depender de APIs externas.
- Clasificacion rapida de titulos para analitica de contenidos: agrupar por tema los titulos de un archivo de paginas (por ejemplo, un export de logs o de un sitemap) para obtener un desglose tematico aproximado con coste casi nulo.
- Eleccion de paleta coherente en herramientas de diseno asistido: dado un titulo de campana, el modelo propone una sensacion (por ejemplo, "premium" o "playful") y un color, que alimentan un selector de plantilla en una interfaz web.
- Prototipado de tarjetas para Twitter/X y LinkedIn en entornos sin conectividad: al ser un modelo de 1 MB con inferencia NumPy, puede incrustarse en aplicaciones de escritorio o en demos offline.
- Filtrado previo de titulos en un pipeline de moderacion o catalogacion: usar la prediccion de tema como primera capa de etiquetado barata antes de modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por terceros):

| Prueba | Resultado |
|---|---|
| Tema correcto en 160 titulos de prueba | 79,4 % (rango del 95 %: 73,1 % a 85,6 %) |
| Tema correcto entre los tres primeros | 90,6 % |
| Modelo profesor grande en los mismos titulos | 90,0 % |
| Adivinar al azar | 5,0 % |
| Mismo tema que el profesor en titulos web no vistos | 60,7 % |
| Misma sensacion que el profesor en esos titulos | 59,0 % |
| Nombres de color no vistos detectados como color | 75,5 % |
| Titulos sin color en los que detecto uno | 1,3 % |

Nota de la model card: los 160 titulos de prueba (8 por tema) se escribieron con asistencia de IA y son ejemplos claros, por lo que los titulos reales resultan mas dificiles. La primera fila corresponde al modelo comprimido que se descarga; el resto se midio antes de la compresion.

## Requisitos de hardware

- VRAM estimada: practicamente nula; los pesos ocupan aproximadamente 1,05 MB (1.054.848 bytes a un byte por valor).
- GPU recomendadas: no requiere GPU; el autor indica que funciona en CPU y en navegador.
- Cabe en cualquier GPU de consumo y tambien en CPU, Raspberry Pi o entorno de navegador.
- Opciones de despliegue: script Python con NumPy (sightline_og.py), integracion en el navegador con NumPy, o ejecucion desde la demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican al formato .bin propio).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera que sean muy bajos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sightline OG | 1.054.848 | No disponible | 79,4 % de tema (160 titulos) | Apache 2.0 | Hugging Face + Space + GitHub |
| Qwen3-Embedding-0.6B (profesor usado para etiquetar) | 0,6 B | No disponible en la informacion | 90,0 % de tema en los mismos 160 titulos | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de texto generica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otros modelos comparables especificamente disenados para elegir parametros de diseno de imagenes Open Graph.

## Limitaciones y advertencias

- Solo lee ingles; en otros idiomas el autor recomienda elegir el tema manualmente.
- Las etiquetas de entrenamiento provienen de otro modelo (Qwen3-Embedding-0.6B) y no fueron revisadas por personas, por lo que puede repetir sus errores y sesgos.
- La clasificacion de sensacion es subjetiva; la metrica publicada solo mide la coincidencia con el modelo profesor.
- La evaluacion se hizo sobre 160 titulos escritos con asistencia de IA y considerados ejemplos claros; el rendimiento en titulos reales sera inferior (60,7 % de coincidencia con el profesor en titulos web no vistos).
- Riesgo de alucinacion de color: en el 1,3 % de titulos sin color detecto uno; tambien puede asignar un tema erroneo cuando el titulo es ambiguo.
- No es un modelo de imagenes ni tiene relacion con modelos generativos de imagen; solo produce etiquetas de diseno.
- Las metricas del model-index figuran como no verificadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El formato de pesos es propio (.bin) y la inferencia depende del script sightline_og.py con NumPy; no hay integracion directa con ecosistemas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/sightline-og
- Demo (OG image generator): https://huggingface.co/spaces/zubairH123/sightline-og
- Codigo en GitHub: https://github.com/Zubair-hussain/sightline-og
- Guia de tamanos de imagen OG: https://zubair-hussain.github.io/sightline-og/og-image-size/
- Perfil del autor: https://zubairhussain.xyz
- Sitio de Sightline: https://sightaud.com
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Encuesta de color de xkcd: https://xkcd.com/color/rgb/
