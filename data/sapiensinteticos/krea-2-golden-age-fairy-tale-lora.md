# Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA

## Resumen

Krea-2-Golden-Age-Fairy-Tale-LoRA es un adaptador LoRA de estilo para el modelo de difusion de texto a imagen Krea-2-Turbo (krea/Krea-2-Turbo), publicado por Sapiensinteticos (@Sapiensinteticos). Su proposito es reproducir la estetica de las laminas de cuento de la Edad de Oro de la ilustracion editorial, en el registro de Arthur Rackham y Edmund Dulac: linea de tinta fina, aguadas de acuarela que no terminan de cubrir la forma y figuras de proporciones alargadas.

El adaptador pesa 218 MB en un unico archivo safetensors y se activa con la palabra detonante `dulacsint` al principio del prompt. Se usa sobre Krea-2-Turbo con 10 pasos, CFG 1, muestreador euler/simple y resolucion 1024 x 1280, sin necesidad de anadir terminos de estilo al texto. El repositorio tiene 521 descargas y 1 like, y se actualizo por ultima vez el 28 de diciembre de 2026.

Su relevancia practica es acotada: no es un modelo base, sino un ajuste estilistico de un solo proposito, util para ilustracion editorial, libros infantiles, portadas y material de narrativa visual con acabado vintage. La licencia es propia (Sint.fyi Model License) y anade restricciones sobre reupload, hosting de pago y entrenamiento de terceros con sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Krea-2-Turbo) |
| Parametros totales | No disponible (adaptador de 218 MB; el modelo base no declara su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la ventana viene determinada por el codificador de texto del modelo base, no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles en todos los ejemplos de la model card) |
| Licencia | Sint.fyi Model License (licencia propia, con creditos obligatorios y restricciones de reupload); aplica tambien la licencia del modelo base |
| Formato de pesos | safetensors (`krea-2-golden-age-fairy-tale_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea-2-Turbo. No se ha publicado informacion sobre el rango, las capas adaptadas, el dataset de entrenamiento, el numero de imagenes ni la funcion de perdida empleada. El autor si declara la procedencia estetica del estilo: laminas de cuento de dominio publico de la Edad de Oro de la ilustracion, con Rackham y Dulac como referentes explicitos.

El adaptador se distribuye con la etiqueta `base_model_relation: adapter` y libreria `diffusers`, y se puede cargar en ComfyUI dejando el archivo en `models/loras` sobre el modelo base. No hay informacion sobre tecnicas de entrenamiento (DreamBooth, LoRA clasico, enfoque de destilacion) ni sobre si el modelo base incorpora decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de imagenes de texto a imagen con estetica de lamina de cuento: tinta, acuarela, papel grueso y paleta vintage.
- Estilizacion consistente mediante la palabra detonante `dulacsint` situada como primera palabra del prompt.
- Composicion de escenas narrativas: figuras de cuerpo entero, planos medios y planos generales descritos en lenguaje natural.
- Ilustracion de atmosfera gotica o de cuento clasico: bosques lunares, castillos, paisajes nevados, interiores de palacio.
- Control de encuadre y angulo mediante instrucciones explicitas en el prompt (`full figure`, `medium shot`, `wide view`, `low angle`).
- No es un modelo de lenguaje: no soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision por entrada de imagen distinta a la generacion ni capacidades de audio.
- Soporte multilingue de prompt no documentado; todos los ejemplos publicados estan en ingles.

## Casos de uso

- Ilustracion editorial de cuentos clasicos: el LoRA reproduce la lamina de libro antiguo sin necesidad de describir el estilo, lo que permite generar escenas de cuento con instrucciones narrativas breves y mantener la coherencia visual entre paginas.
- Libros infantiles autopublicados: genera ilustraciones a 1024 x 1280 con linea de tinta y aguada, un formato adecuado para maquetacion de pagina completa antes de un ajuste fino de color.
- Prototipado de portadas de novela de fantasia: el registro vintage de la Edad de Oro encaja con novela gotica y cuento de hadas; el LoRA evita competir con el terminado fotografico o 3D habitual en modelos base.
- Direccion de arte y moodboards: se generan laminas de referencia para fijar paleta, tipo de linea y proporcion de figura antes de encargar ilustracion humana.
- Escenografia y storyboard para teatro o animacion: el control de encuadre con `wide view`, `medium shot` y `low angle` permite producir planos de referencia de escena con personajes concretos.
- Contenido para impresion de laminas y proyectos de artesania: la estetica de grabado y acuarela es adecuada para laminas decorativas, aunque la licencia exige revisar las condiciones antes de explotacion comercial.
- Prototipado de personajes de una serie de cuentos reutilizando la misma palabra detonante para mantener el estilo entre episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas cuantitativas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparativas con otros LoRA de estilo.

## Requisitos de hardware

- El LoRA en si ocupa 218 MB, por lo que el requisito real lo marca Krea-2-Turbo y no el adaptador.
- VRAM estimada para inferencia: no disponible para el modelo base en la informacion proporcionada. A 1024 x 1280 y en precision nativa, un modelo de difusion de este tipo suele requerir GPUs con 16 GB o mas, pero la cifra no esta confirmada por el autor.
- GPU recomendadas: no disponibles.
- Posibilidad de ejecucion en GPU de consumo: no confirmada; depende de los requisitos del modelo base y de las opciones de cuantizacion, no documentadas.
- Opciones de despliegue: ComfyUI (carpeta `models/loras`), libreria `diffusers`, y servicios alojados de terceros: AItag Connect en navegador (0,05 USD por imagen, con 1 USD de credito de prueba) y la pagina de Civitai.
- Parametros de inferencia recomendados por el autor: 10 pasos, CFG 1, euler/simple, fuerza del LoRA 1.0, resolucion 1024 x 1280.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Palabra detonante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Golden-Age-Fairy-Tale-LoRA | LoRA de estilo | Krea-2-Turbo | `dulacsint` | Sint.fyi Model License | Hugging Face, Civitai, AItag Connect |
| Ever After Inc (mismo autor) | LoRA de estilo | Krea-2 | no disponible | no disponible | Civitai (id 3040114) |
| Otros LoRA de estilo de cuento para Krea 2 | no disponible | Krea-2-Turbo | no disponible | no disponible | no disponible |

Fuera de su pareja declarada (Ever After Inc, que el autor describe como la version contemporanea del mismo estilo), no se han encontrado en la informacion disponible modelos comparables con los que establecer una comparativa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Las escenas modernas derivan hacia un grabado gris: el estilo solo responde bien dentro del registro de cuento clasico.
- Puede aparecer la palabra detonante impresa sobre carteles o rotulos en blanco dentro de la imagen generada.
- Defecto conocido: ocasionalmente aparece un garabato tenue en una esquina inferior, a modo de firma; hay que recortarlo o retocarlo.
- Riesgo de alucinacion visual y de composicion: la informacion disponible no aporta evaluaciones de coherencia anatomica o de texto renderizado.
- Sesgos: no se han documentado analisis de sesgos; el estilo evoca ilustracion europea de principios del siglo XX, con el sesgo de representacion que ello implica.
- Idioma: los ejemplos publicados estan solo en ingles; el comportamiento con prompts en castellano no esta documentado.
- Licencia restrictiva: exige atribucion, las fusiones mantienen los mismos terminos y prohiben reupload o hosting de pago sin permiso; ademas, reupload del LoRA o entrenar otro modelo con sus salidas requiere autorizacion previa del autor. Tambien aplica la licencia del modelo base (NOTICE).
- Para produccion, hay que asumir que el adaptador solo sera util con la version de Krea-2 indicada (`krea-1-0`) y sus parametros de inferencia recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina original en Civitai: https://civitai.com/models/3061044
- Modelo hermano Ever After Inc: https://civitai.com/models/3040114
- Generacion en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-golden-age
- Web del autor: https://www.sapiensinteticos.com/
- Contacto del autor: https://www.sapiensinteticos.com/en/contact
- Perfil en Civitai: https://civitai.com/user/AriaMaiven
- Telegram del autor: https://t.me/ariamaiven
- Instagram: https://www.instagram.com/sapiensinteticos/
- AItag: https://www.aitag.app
- Helen Ailith: https://helenai.wtf
