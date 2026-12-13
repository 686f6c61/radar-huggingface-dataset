# yj0942/H3MD-Director

## Resumen

H3MD Director (H3MD 导演台) es un paquete de nodos para ComfyUI, no un modelo de pesos en sentido estricto. Lo desarrolla el autor independiente yj0942 (cuenta de GitHub 1113800942) y su funcion es orquestar el modelo de video MiniMax H3 para generar clips largos de 2 a 3 minutos en 1080P en una sola ejecucion, con soporte de 2K para clips sueltos de 15 segundos. El repositorio de Hugging Face es un espejo de descarga del paquete; el codigo fuente, la documentacion y las actualizaciones viven en GitHub.

El problema que aborda es la fragmentacion tipica de la generacion de video largo: en lugar de encadenar clips cortos manualmente, el nodo "Director" gestiona un plan de escenas (shots), la continuidad entre segmentos, el reescalado de baja a alta resolucion y el reuso de cache. La version documentada es la 0.7.0, con un motor de muestreo de dos pasadas propio desde la 0.6.94 y correcciones para Apple Silicon (MPS) en la 0.6.93.

Es relevante ahora porque demuestra un flujo de produccion reproducible sobre MiniMax H3 dentro de ComfyUI, con planes de ejemplo exportables (un videoclip de 11 planos y 2 min 40 s, y un plan de intercambio de personas en un clip de danza de 28,5 s). El repo ocupa 2,7 GB, casi todo correspondiente a los ZIP de versiones acumuladas. No hay pesos de modelo alojados aqui: el nodo descarga los modelos de MiniMax H3 aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo contiene nodos de ComfyUI que orquestan MiniMax H3; no incluye pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en video: clips de hasta 2-3 minutos en 1080P; 2K para clips de 15 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (documentacion en ingles y chino; los prompts dependen de MiniMax H3) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica; el repo distribuye archivos .zip con el paquete de nodos, workflows de ejemplo y planes |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una capa de software sobre MiniMax H3. El paquete implementa un motor de muestreo de dos pasadas propio desde la version 0.6.94, que sustituyo al sampler Luna-H3-Sampler que iba incluido anteriormente; el autor afirma que el resultado es identico bit a bit y que las caches siguen siendo validas. Desde esa version un upscaler de latentes es obligatorio y los parametros rho, w_min y w_max quedan ocultos y sin efecto.

El flujo de trabajo se organiza en torno a un nodo Director que interpreta un "plan" de escenas con todos sus ajustes. La generacion se hace primero en baja resolucion y luego se completa con una pasada de alta resolucion; en la version 0.7.0, cuando hay video de referencia, cada tira de alta resolucion lleva solo su porcion correspondiente del video de referencia, lo que acelera la pasada de alta resolucion hasta 4,4 veces (2,7 veces el segmento completo, con el mismo clip y semilla en una RTX 5090). Las imagenes de referencia se codifican una sola vez. El modo "Seamless long video" requiere ComfyUI 0.44 o superior y encadena grupos de segmentos sin corte visible. No hay datos publicados sobre el entrenamiento de MiniMax H3 en esta informacion.

## Capacidades

- Generacion de video largo: renderiza clips de 2 a 3 minutos en 1080P en una sola ejecucion mediante un plan de escenas multiple.
- Alta resolucion: 2K para clips individuales de 15 segundos.
- Modo sin costuras (Seamless long video): continuidad entre grupos de segmentos, disponible con ComfyUI 0.44+.
- Copia de movimiento y cambio de persona (motion copy / direct swap): usa un video de referencia para transferir movimiento o sustituir interpretes; el plan de ejemplo hace un intercambio de tres bailarines por tres personajes en 28,5 s con dos cambios de posicion y un apagon.
- Planes exportables e importables: el nodo Director importa un plan con todos sus ajustes ("Plan + all settings"), lo que permite reproducir un proyecto completo.
- Reanudacion desde cache: `resume_from_cache` evita repetir tomas de baja resolucion ya validas y anade solo la pasada de alta resolucion con la semilla original.
- Tomas de prueba en baja resolucion: permite iterar rapido antes de lanzar el render completo.
- Compatibilidad con ComfyUI Manager y Comfy Registry para la instalacion.
- Soporte de Apple Silicon (MPS) desde la 0.6.93, aunque no es plataforma probada oficialmente.

## Casos de uso

- Produccion de videoclips musicales: el plan de ejemplo "Above the Clouds" (11 planos, 2 min 40 s) demuestra el flujo completo con imagenes, musica y ajustes; sirve como plantilla para montar un videoclip propio importando el plan y sustituyendo los recursos.
- Intercambio de interpretes en metraje existente: el plan multiswap permite reemplazar a tres bailerines por tres personajes manteniendo el movimiento original, util para prototipos de casting virtual o pruebas de vestuario sin rodaje adicional.
- Prototipado rapido de secuencias largas: las tomas de prueba en baja resolucion permiten validar encuadre y continuidad antes de gastar horas de GPU en la pasada de alta resolucion.
- Generacion de cortinillas y piezas promocionales de 2-3 minutos: el modo sin costuras evita los cortes visibles tipicos del encadenado manual de clips cortos.
- Transferencia de movimiento para animacion: con un video de referencia se puede aplicar el movimiento de una grabacion real a personajes generados, util en previsualizacion de animacion.
- Iteracion con cache en produccion: al reanudar desde cache y fijar semillas por toma, un equipo puede rehacer solo los planos problematicos sin repetir el render completo.
- Integracion en un pipeline ComfyUI existente: al ser nodos nativos, se combinan con el resto de nodos de ComfyUI para postproceso, interpolacion o composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de ejecucion aportados por el autor:

| Escenario | Hardware | Tiempo |
|---|---|---|
| Primer segmento del plan de ejemplo | RTX 5090 | ~8 minutos |
| Clip de 30 s a 1088x1920 | RTX 5090 | 43-48 minutos |
| Pasada de alta resolucion con video de referencia (0.7.0) | RTX 5090 | hasta 4,4x mas rapida; segmento completo 2,7x |

## Requisitos de hardware

- VRAM minima: 16 GB; recomendado 24 GB o mas, segun la model card.
- GPU probada por el autor: RTX 5090 (tiempos citados arriba).
- Apple Silicon (MPS): funciona desde la 0.6.93, pero no es plataforma probada oficialmente.
- Software: ComfyUI 0.43 o superior; 0.44 o superior para el modo sin costuras.
- Despliegue: el paquete se instala descomprimiendolo en `ComfyUI/custom_nodes/` o desde ComfyUI Manager / Comfy Registry.
- Modelos: los pesos de MiniMax H3 no se incluyen en este repo; ComfyUI ofrece la descarga cuando falta un modelo.
- Almacenamiento: el repo espejo ocupa 2,7 GB por la acumulacion de ZIP de versiones; solo hace falta el ZIP de la version elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros paquetes de nodos de video largo para ComfyUI ni datos comparables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo: quien busque pesos para inferencia directa no los encontrara aqui. El rendimiento real depende de MiniMax H3 y de los modelos auxiliares que descargue ComfyUI.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y sobre el uso en red; conviene revisarla antes de integrarlo en un producto comercial o servicio alojado.
- El repositorio de Hugging Face es solo un espejo; la fuente de verdad es GitHub, por lo que pueden aparecer desfases entre versiones.
- Documentacion principalmente en chino e ingles; no hay traduccion al castellano.
- Los tiempos de render citados corresponden a una RTX 5090; en GPUs de 16 GB o en Apple Silicon seran considerablemente mayores y no estan documentados.
- El modo sin costuras exige ComfyUI 0.44+; con versiones anteriores el flujo de video largo no esta disponible.
- Desde la 0.6.94 el upscaler de latentes es obligatorio y los parametros rho, w_min y w_max ya no tienen efecto: los workflows antiguos que dependian de ellos pueden comportarse distinto.
- Proyecto de autor individual con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validacion independiente ni de soporte a largo plazo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al tratarse de generacion de video, aplican los sesgos del modelo base MiniMax H3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yj0942/H3MD-Director
- Codigo fuente y documentacion: https://github.com/1113800942/comfy-h3md-director
- Espejo de descarga para China: https://hf-mirror.com/yj0942/H3MD-Director
