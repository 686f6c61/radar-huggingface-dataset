# zj-hu/VAGA-ABD

## Resumen

VAGA-ABD es un detector de fronteras de accion (action-boundary detector) preentrenado para video multivista de robots, desarrollado por zj-hu como componente del trabajo *VAGA: Towards Scalable Subtask Supervision for Robot Foundation Models*. El modelo predice, para cada fotograma de la vista principal, una probabilidad de que se produzca una frontera de accion; los picos locales de esa probabilidad definen los intervalos de eventos. Su proposito es servir de etapa de segmentacion temporal dentro de pipelines de supervision de subtareas para modelos fundacionales de robotica.

Tecnicamente es un modelo pequeno (34,66 millones de parametros segun los pesos en safetensors, aunque la model card cita un fichero de 138.693.652 bytes) que combina un encoder visual ResNet-50 compartido, un encoder temporal tambien compartido con contexto de 17 fotogramas y una fusion ordenada de caracteristicas de vista principal, muneca izquierda y muneca derecha. Trabaja sobre imagenes de 224x224 con normalizacion ImageNet y procesa el video en bloques de 100 fotogramas con un halo de 10 fotogramas a cada lado.

Es relevante porque aborda un problema concreto y poco cubierto: la deteccion automatica de limites de accion en video de robotica con multiples camaras, que es un paso previo necesario para anotar subtareas a escala. No obstante, el lanzamiento es parcial: no incluye recetas de entrenamiento ni datos, el codigo de inferencia se anuncia para una publicacion futura y el modelo no genera instrucciones de subtarea ni juicios de exito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50) + encoder temporal, fusion multivista ordenada |
| Parametros totales | 34.662.349 (safetensors); fichero de pesos de 138.693.652 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto temporal de 17 fotogramas; bloques de 100 fotogramas con halo de 10 por lado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferencia, sin estado de optimizador) |

## Arquitectura y entrenamiento

El modelo usa un encoder visual ResNet-50 compartido, del que solo se emplean las dos primeras etapas residuales, seguido de un encoder temporal compartido que opera con un contexto de 17 fotogramas y produce caracteristicas de 512 dimensiones por vista. Las caracteristicas de las tres vistas (principal, muneca izquierda y muneca derecha) se fusionan de forma ordenada; cuando una vista falta, sus caracteristicas se ponen a cero en lugar de sustituirse por la otra muneca. La entrada se redimensiona a 224x224 y se normaliza con media y desviacion tipica de ImageNet. La inferencia se realiza en bloques de 100 fotogramas con un halo de 10 fotogramas a cada lado, y los picos se extraen con un umbral estricto p > 0,2 sobre maximos locales originales, sin supresion de no maximos ni separacion temporal minima.

El codigo incorpora componentes de EfficientGEBD, segun se indica en la seccion de agradecimientos y licencias del README del repositorio de inferencia. No se han publicado en esta entrega los datos de entrenamiento, el numero de tokens o muestras, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card indica explicitamente que las recetas y los datos de entrenamiento no estan incluidos en esta primera version.

## Capacidades

- Deteccion de fronteras de accion en video de robotica: produce una probabilidad de frontera por fotograma de la vista principal.
- Segmentacion temporal de eventos: los picos locales de probabilidad definen intervalos de accion.
- Entrada multivista: acepta camara principal y, opcionalmente, camaras de muneca izquierda y derecha.
- Enmascaramiento de vistas ausentes: las vistas que faltan se anulan en el espacio de caracteristicas.
- Inferencia solo con vista principal: soportada por la implementacion, aunque la model card advierte que su precision no esta establecida en el paper.
- Procesamiento por lotes de episodios: la CLI admite un manifiesto de metadatos para procesar benchmarks completos.
- No genera instrucciones de subtarea, juicios de exito ni agrupacion semantica de eventos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; el modelo no procesa texto y esta etiquetado solo para ingles.

## Casos de uso

- Anotacion automatica de subtareas en datasets de robotica: el modelo marca los limites de accion en el video y reduce el trabajo manual de segmentacion antes de que un anotador o un VLM asigne etiquetas semanticas a cada intervalo.
- Preprocesado para modelos fundacionales de robot: las fronteras detectadas permiten trocear episodios largos en segmentos coherentes que alimentan etapas posteriores de entrenamiento o evaluacion.
- Evaluacion estandarizada en VAGA-Bench: la CLI acepta el manifiesto de metadatos del benchmark y genera predicciones por episodio, lo que facilita comparaciones reproducibles entre metodos de deteccion de fronteras.
- Analisis de teleoperacion y demostraciones: en grabaciones con camara principal y camaras de muneca, el modelo identifica transiciones entre acciones (por ejemplo, aproximarse, agarrar, mover) para construir timelines de la demostracion.
- Control de calidad de datos de robot: detectar fronteras permite verificar que los episodios contienen el numero esperado de eventos y descartar grabaciones mal sincronizadas o con vistas corruptas.
- Investigacion en segmentacion temporal: sirve como linea base reproducible para comparar nuevas arquitecturas de deteccion de fronteras en video multivista de robotica.
- Etapa previa a la agregacion con VLM: combinado con un VLM externo (no incluido en este bundle), permite construir el pipeline ABD + VLM que el paper evalua para obtener subtareas con descripcion semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 34,66 millones de parametros y pesos en safetensors de aproximadamente 0,14 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA; la CLI acepta `--device cuda:0`. Para procesar episodios largos en lote conviene una GPU con al menos 8 GB, aunque el requisito real depende del pipeline de decodificacion de video.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: el paquete `vaga_abd` con su extra `abd` y la CLI `vaga-abd`. No se debe usar `transformers.AutoModel` como interfaz de carga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de fronteras de accion en video de robotica ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Las recetas y los datos de entrenamiento no estan incluidos en esta primera version, lo que impide reproducir el entrenamiento.
- El codigo de inferencia y los enlaces de descarga se anuncian para una publicacion futura; en el momento de la ficha no estan disponibles.
- Las predicciones dependen de la calidad de imagen, la disponibilidad de vistas, la alineacion de marcas de tiempo y la cobertura de dominio.
- La inferencia solo con vista principal esta soportada por la implementacion, pero su precision no esta establecida en el paper.
- Una frontera de accion puede ocurrir dentro de una subtarea semantica; ambos niveles de anotacion no deben confundirse.
- El modelo no produce instrucciones de subtarea, juicios de exito ni agrupacion semantica de eventos.
- Los resultados de ABD + VLM aggregation del paper requieren una etapa VLM adicional que no forma parte de este bundle.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (no aplica en el sentido generativo, pero si a falsos positivos o negativos en la deteccion) ni evaluaciones fuera de dominio.
- El umbral estricto p > 0,2 y la ausencia de NMS o separacion temporal minima pueden producir picos redundantes o fragmentacion en funcion del ruido de la senal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zj-hu/VAGA-ABD
- Pagina del proyecto VAGA: https://hu-zijing.github.io/VAGA/
