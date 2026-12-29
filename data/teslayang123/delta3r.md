# TeslaYang123/Delta3R

## Resumen

Delta3R es un modelo de reconstruccion 3D a partir de secuencias ordenadas de imagenes RGB. Dado un video o una secuencia de fotogramas, predice de forma conjunta las poses de camara, los parametros intrinsecos, un mapa de profundidad y la confianza asociada a esa profundidad. Lo desarrolla un equipo de investigacion encabezado por Yang Liu y publicado en arXiv (2612.31363), y esta distribuido en el Hub bajo el identificador `TeslaYang123/Delta3R` como checkpoint de inferencia "Balance".

La propuesta tecnica central, segun el titulo del paper, es una "delta memory" orientada a reconstruccion 3D en streaming: el modelo puede procesar fotogramas de forma incremental manteniendo un estado de memoria, y ofrece ademas un modo offline con ventanas solapadas y cierre de bucle para secuencias con revisitas. El checkpoint contiene 1.148.183.458 parametros en FP32 (aproximadamente 1,15 mil millones) y ocupa 4,6 GB en el repositorio.

Es relevante ahora porque cubre una tarea de vision por computador que tradicionalmente requeria pipelines multi-etapa (SLAM, SfM, MVS) y las unifica en un unico modelo neuronal con prediccion conjunta de geometria y camara, incluyendo incertidumbre por pixel. No obstante, el modelo es muy reciente (publicado en diciembre de 2026), tiene cero descargas en el momento de redactar esta ficha y su licencia impone restricciones territoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconstruccion 3D con memoria delta para streaming; familia y detalles internos no disponibles |
| Parametros totales | 1.148.183.458 (segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en tokens; ventana de 64 fotogramas con 16 de solapamiento en modo `window_loop` |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en FP32 |
| Idiomas soportados | Ingles (en) y chino (zh) en la documentacion y metadatos |
| Licencia | Tencent HunyuanWorld-Mirror Community License Agreement (`license: other`), con restricciones territoriales |
| Formato de pesos | `model.safetensors` (FP32) |
| Pipeline declarado | `depth-estimation` |
| Tareas declaradas | Reconstruccion 3D, vision por computador, estimacion de profundidad, estimacion de pose de camara, video |
| Framework | PyTorch |
| Backend nativo | Operadores para GPU NVIDIA Hopper |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

La model card no desglosa la arquitectura interna: no se especifica si el backbone es un transformer, un modelo hibrido o una variante de difusion, ni el numero de capas, dimensiones o cabezales. Lo que si se documenta es el disenio funcional: el modelo recibe fotogramas RGB ordenados y emite simultaneamente poses de camara, intrinsecos, profundidad y un mapa de confianza de profundidad. Existe un modo KV para procesamiento en streaming y un modo `window_loop` para reconstruccion offline sobre secuencias con revisitas, con ventanas de 64 fotogramas y 16 fotogramas de solapamiento.

El checkpoint publicado contiene unicamente los pesos de inferencia en FP32 junto con un buffer de convencion de camara. Se excluyen explicitamente las sondas de profundidad usadas solo en entrenamiento, el estado del optimizador, el estado del scheduler y los metadatos de entrenamiento. Por tanto, no es posible reanudar un entrenamiento exacto desde este archivo: solo sirve para inferencia o para fine-tuning con cabezales auxiliares inicializados de nuevo. No se informa del numero de tokens, del corpus de imagenes o video empleado, ni de si se aplicaron tecnicas de alineamiento como RLHF o DPO.

## Capacidades

- Reconstruccion 3D de escenas a partir de secuencias ordenadas de imagenes RGB.
- Estimacion de pose de camara (posicion y orientacion) por fotograma.
- Estimacion de parametros intrinsecos de camara.
- Estimacion de profundidad densa por pixel.
- Prediccion de confianza de profundidad, util para filtrar regiones poco fiables.
- Procesamiento en streaming mediante modo KV.
- Reconstruccion offline de secuencias largas con revisitas mediante `window_loop` y solapamiento de ventanas.
- Exportacion por defecto de nube de puntos y trayectoria de camara.
- Soporte de fine-tuning con nuevos cabezales auxiliares.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision-lenguaje ni modo de razonamiento.

## Casos de uso

- Digitalizacion de espacios interiores: grabar un recorrido continuo con una camara movil y reconstruir la escena en nube de puntos con trayectoria de camara, usando el modo `window_loop` si el recorrido vuelve sobre zonas ya vistas.
- Inspeccion de obra o instalaciones: procesar video de un tecnico recorriendo una sala para obtener geometria aproximada de paredes, suelos y equipos, con la salvedad de que la propia model card advierte de verificar la reconstruccion antes de tomar medidas.
- Robots moviles y navegacion: integrar el modo KV en bucle para estimar la pose relativa de la camara fotograma a fotograma, lo que resulta adecuado por su procesamiento incremental.
- Drones y captura aerea: reconstruccion de terrenos o estructuras a partir de secuencias de video estabilizado, usando la trayectoria estimada como referencia complementaria a telemetria GPS/IMU.
- Efectos visuales y postproduccion: generar nubes de puntos y trayectorias de camara para emparejar elementos CGI con metraje realista sin necesidad de marcadores.
- Vision artificial en comercio minorista: analisis geometrico de pasillos o vitrinas a partir de recorridos de video, aprovechando la confianza de profundidad para descartar regiones con oclusion.
- Investigacion en vision 3D: servir como linea base reproducible para comparar metodos de reconstruccion streaming frente a pipelines clasicos de SfM/MVS, con fine-tuning sobre dominios propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint se distribuye en FP32 con 1.148.183.458 parametros; los pesos ocupan del orden de 4,6 GB y el repositorio completo mide 4,6 GB.
- El backend nativo documentado apunta a GPU NVIDIA Hopper (H100/H200); no se indica compatibilidad verificada con arquitecturas anteriores.
- No se detallan requisitos de VRAM para inferencia; por tamano de pesos en FP32 hacen falta al menos unos 5 GB solo para el modelo, mas el margen de activaciones y estado KV, que no se cuantifica.
- No se documenta si cabe en GPU de consumo; no hay informacion sobre RTX 4090, 3090 ni similares.
- Opciones de despliegue: `python -m delta3r.pipeline --checkpoint ... --images ... --output ...` desde el repositorio de WorldMirror 3 / Delta3R; se puede cargar el `.safetensors` con herramientas PyTorch/safetensors estandar. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta3R (Balance) | 1.148.183.458 | Ventana de 64 fotogramas, solapamiento de 16 en modo offline | Pose, intrinsecos, profundidad y confianza | Tencent HunyuanWorld-Mirror Community (con restricciones territoriales) | Hugging Face, checkpoint de inferencia |
| Otros modelos comparables de reconstruccion 3D monocular/streaming | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de benchmarks ni de parametros de modelos alternativos en la informacion proporcionada; la comparativa numerica no se puede completar sin inventar cifras.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las predicciones de camara y profundidad pueden derivar en secuencias largas.
- Recomendacion del autor: inspeccionar visualmente las reconstrucciones antes de usarlas para mediciones medicas, de ingenieria o similares.
- Requisito de entrada: los fotogramas deben ser secuencias ordenadas con aspect ratio consistente y nombres que respeten el orden de reproduccion.
- El backend nativo apunta a NVIDIA Hopper; puede no funcionar en hardware anterior sin adaptacion.
- El checkpoint no permite reanudar entrenamiento exacto: faltan sondas de profundidad, estado del optimizador y del scheduler.
- Licencia Tencent HunyuanWorld-Mirror Community: incluye restricciones territoriales explicitas en el acuerdo; hay que revisar `License.txt` y `Notice.txt` antes de uso comercial.
- Modelo con cero descargas y un unico "like" en el Hub en la fecha de creacion: ecosistema de uso practico sin validar por la comunidad.
- Riesgo de alucinacion geometrica: como cualquier estimador denso de profundidad, puede generar superficies plausibles pero inexistentes en zonas sin textura, con oclusion o movimiento.
- Idiomas declarados en metadatos: ingles y chino, referidos a documentacion; no hay informacion sobre el tratamiento de textos en escena.
- No se indican sesgos conocidos del modelo en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeslaYang123/Delta3R
- Pagina del proyecto: https://dekuliutesla.github.io/delta3r.github.io/
- Paper en arXiv: https://arxiv.org/abs/2612.31363
- Licencia: https://huggingface.co/TeslaYang123/Delta3R/blob/main/License.txt
- Avisos legales (Notice): https://huggingface.co/TeslaYang123/Delta3R/blob/main/Notice.txt
- Repositorio de codigo mencionado: WorldMirror 3 / Delta3R (sin URL directa en la informacion disponible)
- Dependencias: `delta3r.pipeline` y `hf download TeslaYang123/Delta3R model.safetensors`
