# rahulxc/football-colorizer

## Resumen

football-colorizer es un modelo de colorización de imagen a imagen desarrollado por el usuario de Hugging Face rahulxc. Se trata de un ajuste fino (fine-tuning) del modelo DDColor de piddnad, especializado en dar color a metraje histórico de fútbol en blanco y negro. El modelo parte de la arquitectura DDColor con encoder ConvNeXt-L y un decodificador de color multiescala, con un total de 227.921.855 parámetros.

El problema que resuelve es concreto: los colorizadores genéricos tienden a producir resultados poco realistas sobre película antigua con grano, desenfoque, parpadeo y arañazos, y a menudo colorean mal elementos clave como el césped (que sale rosa, azul o amarillo en lugar de verde). Este ajuste fino entrena específicamente con fotogramas de retransmisiones de fútbol degradados para parecer película antigua, mezclados con fotografías cotidianas para no perder la capacidad de generalizar a cielos, árboles y personas.

El modelo es relevante para proyectos de archivo audiovisual y restauración de patrimonio deportivo, ya que mejora sustancialmente las métricas de error de color (CIEDE2000) frente al DDColor preentrenado en conjuntos de prueba como la final del Mundial de 1966. La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 0,5 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor (encoder ConvNeXt-L + decodificador de color multiescala) |
| Parametros totales | 227.921.855 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-to-image |
| Modelo base | piddnad/ddcolor_modelscope |
| Tamano del repositorio | 0,5 GB |
| Entrada | canal L (luminancia) como imagen gris de 3 canales, 256x256 en entrenamiento, 384 en inferencia |
| Salida | canales a y b (Lab), continuos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DDColor: un encoder ConvNeXt-L que extrae características de la imagen de entrada (el canal de luminancia L repetido en tres canales) y un decodificador de color multiescala que predice los canales a y b del espacio de color Lab. La salida siempre conserva la luminancia original de la entrada; el modelo solo añade color. En inferencia se usa un tamaño de entrada de 384, seleccionado sobre un conjunto de validación tras probar 256, 384 y 512.

El entrenamiento se realizó sobre 140.736 imágenes: 21.477 fotogramas de Bundesliga (5 de 6 sesiones de grabación), 972 fotogramas de otros partidos y 118.287 fotos de COCO train. El muestreo fue del 45% Bundesliga, 20% otros partidos y 35% COCO. La aumentación incluyó recorte cuadrado aleatorio del 50 al 100% del lado corto, volteo horizontal y degradación al estilo de película antigua en el 85% de las muestras. La función de pérdida combinó 0,1 x L1 sobre ab + 5 x pérdida perceptual VGG16 + 0,5 x (1 - colorfulness). Se usó AdamW con lr de 5e-6 para el encoder y 2e-5 para el decodificador, batch 8, precisión mixta fp16 y recorte de gradiente 1.0. El entrenamiento duró 11.024 pasos (88.192 muestras vistas) en 156 minutos sobre una T4, con checkpoint seleccionado en el paso 10.500 de 8 comprobaciones de validación. Se verificó la ausencia de duplicados cercanos (dHash de 64 bits) entre test y entrenamiento.

## Capacidades

- Colorización de imagen en blanco y negro a color, preservando la luminancia original.
- Colorización de vídeo fotograma a fotograma mediante el script `colorize_video.py`, que mitiga el parpadeo.
- Detección de cortes de plano basada en miniaturas normalizadas de luminancia de 32x24 con correlación inferior a 0,5, robusta al parpadeo de película.
- Propagación de color entre fotogramas mediante flujo óptico (Farneback) con mezcla 35% predicción nueva / 65% color arrastrado.
- Mantenimiento de rótulos y títulos en blanco y negro (detección de planos con pocos medios tonos).
- Colorización de césped de forma realista (verde) en metraje antiguo.
- Tratamiento natural de piel, camisetas blancas y trajes oscuros.
- Generalización a fotografías cotidianas (cielos, árboles, personas) gracias a la mezcla con COCO.
- No soporta tool calling, agentes ni razonamiento multi-step (es un modelo de imagen).

## Casos de uso

- Restauración de archivo deportivo: colorizar metraje histórico de fútbol en blanco y negro (por ejemplo, finales de los años 60) para documentales y archivos audiovisuales, usando el script de vídeo para evitar parpadeo entre fotogramas.
- Digitalización de patrimonio televisivo: procesar retransmisiones antiguas de ligas (Bundesliga, MLS, ligas egipcias) con degradación de película, donde el modelo mejora el error de color de 14,0 a 5,2 en CIEDE2000 sobre estilo película antigua.
- Producción de contenido para plataformas: generar versiones coloreadas de clips históricos para redes sociales o programas de divulgación deportiva, con licencia Apache 2.0 que permite uso comercial.
- Investigación en visión por computador: servir como baseline especializado en colorización de dominios concretos (deportes, película antigua) para comparar con modelos genéricos.
- Preprocesado para pipelines de análisis: colorear fotogramas antes de tareas posteriores de detección o seguimiento, donde el color ayuda a distinguir equipaciones y elementos del campo.
- Demostraciones interactivas: el Space de Hugging Face permite probar la colorización de fotogramas sueltos sin infraestructura propia.
- Colorización de fotografías cotidianas: aunque especializado en fútbol, mantiene capacidad razonable en fotos generales (mejora de 14,2 a 9,1 en CIEDE2000 sobre COCO val con estilo antiguo).

## Benchmarks y rendimiento

Los resultados se miden con CIEDE2000 (menor es mejor) comparando el color predicho con el color real de fotogramas que se han pasado a blanco y negro.

| Conjunto de prueba | Fotogramas | DDColor preentrenado | Este modelo | Fotogramas mejorados |
|---|---|---|---|---|
| Final Mundial 1966, British Pathé (película en color real de 1966) | 300 | 17,3 | 7,3 | 86% de los 597 fotogramas de ambos clips de 1966 |
| Final Mundial 1966, British Movietone (película en color real de 1966) | 297 | 12,2 | 9,1 | (mismo dato) |
| Partido de Bundesliga reservado, estilo película antigua | 200 | 14,0 | 5,2 | 100% |
| Retransmisión de Egipto (dataset separado), estilo película antigua | 200 | 16,5 | 7,6 | 99% |
| Fotos cotidianas (COCO val), estilo película antigua | 190 | 14,2 | 9,1 | 96% |
| Partido de Bundesliga reservado, limpio | 200 | 9,2 | 5,3 | 100% |
| Retransmisión de Egipto, limpio | 200 | 28,4 | 7,5 | 98% |
| Fotos cotidianas (COCO val), limpio | 190 | 10,3 | 8,3 | 85% |

En colorido (colorfulness) sobre el metraje de 1966, el modelo se acerca a la película real: 29,8 frente a 30,4 en Pathé y 36,9 frente a 33,5 en Movietone, mientras que el preentrenado sobrecolorea (45,7 y 41,5). El autor advierte que los conjuntos de Bundesliga y Egipto provienen cada uno de un solo partido, por lo que los fotogramas no son independientes; la magnitud de la mejora es significativa, pero los p-valores muy pequeños de la prueba de Wilcoxon pareada no lo son.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 228M parámetros; en fp32 ocupa aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB. Con activaciones y entrada de 384x384, cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para imágenes sueltas, aunque más lento. El entrenamiento se realizó en una T4 en 156 minutos.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch (el código de la model card usa `PyTorchModelHubMixin` y la clase `DDColor` del repositorio de GitHub piddnad/DDColor), script de línea de comandos `colorize.py` y script de vídeo `colorize_video.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento de 11.024 pasos en una T4 da una referencia aproximada de velocidad, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| football-colorizer (este) | 227,9M | DDColor ajustado a fútbol/película antigua | no aplica | Apache 2.0 | Hugging Face |
| piddnad/ddcolor_modelscope | 228M (aprox.) | DDColor genérico | no aplica | no disponible en la información | Hugging Face / ModelScope |
| DDColor original (piddnad/DDColor) | 228M (aprox.) | Colorización genérica | no aplica | no disponible en la información | GitHub / Hugging Face |

El modelo base y el original comparten arquitectura y tamaño; la diferencia está en el ajuste fino y en el rendimiento sobre dominios concretos: en la final del Mundial de 1966 el error CIEDE2000 baja de 17,3 a 7,3 (Pathé) y de 12,2 a 9,1 (Movietone), y en Bundesliga antigua de 14,0 a 5,2. No se dispone de datos de benchmarks de otros colorizadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Los colores de las equipaciones son una conjetura: ningún colorizador puede saber el color real de una camiseta a partir de un fotograma en gris. Las camisetas rojas pequeñas y lejanas suelen salir amarronadas; los primeros planos funcionan mejor.
- Los planos generales de público en película muy antigua (años 20) pueden quedar casi en gris.
- Los rótulos y títulos pueden adquirir un tinte; el script de vídeo los mantiene en blanco y negro, pero la inferencia por imagen suelta no lo hace.
- El modelo solo añade color y conserva la luminancia de entrada; no corrige exposición, ruido ni daños físicos del metraje.
- Riesgo de alucinación de color: en ausencia de información cromática en la imagen, el modelo tiende a elegir colores seguros o genéricos.
- Sesgos de dominio: entrenado mayoritariamente con fútbol (Bundesliga) y COCO; puede rendir peor en otros deportes, escenarios o culturas visuales no representadas.
- Los conjuntos de prueba de Bundesliga y Egipto provienen de un solo partido cada uno, lo que limita la independencia estadística de las métricas.
- Licencia Apache 2.0: permite uso comercial con atribución; conviene revisar las licencias de los datos de entrenamiento (COCO, Bundesliga) si se redistribuye el modelo o derivados.
- No dispone de soporte de texto, tool calling ni agentes; es exclusivamente un modelo de imagen a imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulxc/football-colorizer
- Demo (Space): https://huggingface.co/spaces/rahulxc/football-colorizer
- Repositorio DDColor (GitHub): https://github.com/piddnad/DDColor
- Modelo base: https://huggingface.co/piddnad/ddcolor_modelscope
