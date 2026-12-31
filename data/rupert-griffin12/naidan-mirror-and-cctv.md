# Rupert-Griffin12/Naidan-Mirror-and-CCTV

## Resumen

Naidan-Mirror-and-CCTV es un LoRA de concepto para generacion de imagen texto-a-imagen, desarrollado por el usuario Rupert-Griffin12 y publicado en un unico archivo de difusion compatible con ComfyUI. No es un modelo de lenguaje: se trata de un adaptador de bajo rango (LoRA) de unos 228,6 MB que se carga sobre un checkpoint base de la familia Krea 2 y modifica la generacion para producir dos tipos de composicion fotografica realista.

El adaptador cubre dos casos disjuntos: escenas de espejo en las que el sujeto y su reflejo aparecen juntos (espejos de cuerpo entero, bano, armario, hotel y gimnasio) y escenas de camara de vigilancia con angulo alto fijo y perspectiva gran angular (pasillos, ascensores, escaleras, parkings, entradas de tienda y recibidores). El conjunto de entrenamiento declarado por el autor consta de 200 imagenes independientes, 100 de cada categoria, con composiciones de una y dos personas.

Su relevancia es acotada pero practica: resuelve dos problemas de generacion conocidos, la coherencia del reflejo especular y el aspecto de camara fija no posada, mediante dos disparadores separados (`mirrormaleconcept` y `cctvmaleconcept`) que se usan de forma excluyente. El publico objetivo es flujo de trabajo de difusion en ComfyUI, no produccion de texto ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusion Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible; el archivo distribuido es safetensors de 228,6 MB; el ejemplo del autor usa checkpoint FP8 (`darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en |
| Licencia | other, con nombre `mitnc-1.0` |
| Formato de pesos | safetensors (single-file de difusion, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un LoRA aplicado sobre un modelo de difusion latente de la familia Krea 2. El repositorio no detalla la arquitectura del modelo base, la dimension de ranking del adaptador ni el metodo de entrenamiento (no se indica si se uso DreamBooth, LoRA estandar o variantes como LoCon). El archivo principal es `mirrorV1--v3254318.safetensors`, de 228,6 MB, y el autor proporciona un fichero `SHA256SUMS.txt` para verificacion de integridad.

El dataset declarado en las notas de publicacion contiene 200 imagenes independientes: 100 de escenas de espejo y 100 de camaras de vigilancia, con casos de una y dos personas. No se especifican numero de pasos de entrenamiento, learning rate, resolucion de entrenamiento, composicion linguistica de los captions ni si hubo etapas de refinamiento. El autor indica que la parte de espejo prioriza composiciones donde el sujeto real y su reflejo coexisten, y que la parte de CCTV prioriza angulo alto fijo, gran angular y encuadre no posado. El modelo se declara explicitamente como SFW.

## Capacidades

- Generacion de imagenes fotorrealistas de hombres en escenas de espejo, con sujeto y reflejo en el mismo encuadre.
- Generacion de imagenes con estetica de camara de vigilancia: angulo alto fijo, gran angular, iluminacion ordinaria y sujetos que no miran a camara.
- Dos disparadores independientes (`mirrormaleconcept` y `cctvmaleconcept`) que deben emplearse por separado, uno por imagen.
- Composiciones de una y dos personas; el autor recomienda describir rasgos, peinados y ropa distintos para separar a los sujetos.
- Escenarios de espejo cubiertos: cuerpo entero, bano, armario, hotel y gimnasio.
- Escenarios de CCTV cubiertos: pasillo, ascensor, escalera, parking, entrada de comercio y recibidor de apartamento.
- Puntuacion de prompts en chino e ingles.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes, audio ni vision. No hay modo de pensamiento ni funcionalidad de chat.

## Casos de uso

- Fotomontaje de interiorismo y decoracion: el disparador de espejo permite generar una estancia domotica con espejo de cuerpo entero y un sujeto cuyo reflejo manteniene coherencia de pose y vestuario, util para bocetos de ambientacion antes de una sesion fotografica real.
- Creacion de storyboards de suspense o thriller: el disparador de CCTV produce encuadres de camara fija en pasillos, ascensores o parkings, lo que permite previsualizar escenas de vigilancia sin rodaje.
- Pruebas de concepto para produccion audiovisual: validar composicion de plano, altura de camara y encuadre gran angular con imagenes de referencia generadas antes de montar el set.
- Diseno de material grafico para escaparatismo y comercio: generar vistas de entrada de tienda o recibidor con camara elevada para estudiar visibilidad de producto y recorrido de cliente.
- Edicion de ilustracion y novela grafica: obtener referencias rapidas de personajes en escenas de espejo de hotel o gimnasio, con reflejo consistente, para guiar el trabajo de un ilustrador.
- Investigacion sobre coherencia en difusion: el conjunto de 200 imagenes y los dos disparadores permiten estudiar el fallo tipico de reflejos en poses complejas y comparar variantes de peso de LoRA.
- Prototipado de interfaz para aplicaciones de seguridad simulada: generar imagenes de celdas de vigilancia ficticias para maquetas de producto o demos, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el LoRA ocupa 228,6 MB adicionales sobre el checkpoint base. El peso total de VRAM depende del checkpoint Krea 2 empleado, de la resolucion de salida y del uso de FP8 u otras cuantizaciones.
- El autor documenta un unico ajuste registrado: checkpoint `darkbeast3_krea2_fp8`, peso de LoRA 0,78, 22 pasos, CFG 1,25, sampler Euler con schedule simple. La configuracion CFG 1,25 sugiere un modelo de difusion destilado, pero no se detalla.
- GPU recomendadas: no disponible en la documentacion aportada; al ser un LoRA sobre un checkpoint de difusion de imagen, el requisito real lo marca dicho checkpoint.
- Capacidad de ejecucion en GPU de consumo: no confirmada por el autor; depende integramente del modelo base seleccionado.
- Opciones de despliegue: ComfyUI es el entorno indicado por las etiquetas y por las notas del autor; el archivo safetensors de difusion solo es compatible con cargadores de LoRA para difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de archivo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Mirror-and-CCTV | LoRA de concepto sobre Krea 2 | 228,6 MB | no aplica | no disponible | other (`mitnc-1.0`) | Hugging Face y Civitai |
| Naidan-Ceiling-Fisheye-Cam | LoRA de concepto (misma serie) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan-Car-Cabin-CCTV | LoRA de concepto (misma serie) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan-Pinhole-Cam-View | LoRA de concepto (misma serie) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

Los tres modelos comparables son del mismo autor y cubren otros encuadres de camara: techo ojo de pez, interior de vehiculo y vista de camara pinhole. No hay datos de rendimiento cuantitativo para ninguno de ellos, por lo que la comparacion se limita a cobertura de encuadre, formato y procedencia.

## Limitaciones y advertencias

- Riesgo de alucinacion estructural: el propio autor advierte que las poses complejas producen reflejos inconsistentes; recomienda empezar con pose sencilla y un espejo completamente visible.
- Incompatibilidad de disparadores: los dos terminos de activacion no deben combinarse en una misma imagen; hacerlo mezcla las dos esteticas y degrada el resultado.
- Sesgo de sujeto: el conjunto de entrenamiento se centra en hombres, segun la descripcion del autor; el comportamiento con otros sujetos no esta documentado.
- Riesgo de falsa autenticidad: las imagenes de CCTV generadas pueden parecer grabaciones reales de vigilancia. Su uso en contextos periodisticos, legales o de difusion publica exige etiquetado claro como contenido sintetico.
- Licencia poco convencional: la licencia declarada es `other` con nombre `mitnc-1.0`. No se describen en la informacion disponible los terminos exactos; deben leerse en el fichero LICENSE del repositorio antes de cualquier uso comercial.
- Dependencia total del modelo base: el LoRA no funciona de forma autonoma; la calidad final, el requisito de hardware y las condiciones de uso del checkpoint Krea 2 subyacente condicionan el resultado.
- Cobertura linguistica limitada: los idiomas declarados son chino e ingles; no hay indicacion de funcionamiento fiable con prompts en castellano.
- Repositorio de muy baja adopcion (11 descargas, 1 like) y publicado hace dos dias respecto de la fecha de actualizacion; no hay evidencia de validacion externa.
- Ausencia de documentacion sobre cuantizacion, resolucion de entrenamiento y parametros del adaptador; no se recomienda su uso en produccion critica sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV
- Fichero de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV/resolve/main/mirrorV1--v3254318.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV/blob/main/LICENSE
- Checksums: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV/blob/main/SHA256SUMS.txt
- Guia: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version en Civitai: https://civitai.com/models/2879518?modelVersionId=3254318
- Ejemplos en Civitai: https://civitai.com/images/140558617, https://civitai.com/images/140558616, https://civitai.com/images/140558629
- Serie de camara: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie CCTV y mirillas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-cctv
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2879518
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Car-Cabin-CCTV
