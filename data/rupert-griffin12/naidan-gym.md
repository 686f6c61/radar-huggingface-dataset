# Rupert-Griffin12/Naidan-Gym

## Resumen

Naidan-Gym es un LoRA de generacion de imagenes texto-a-imagen especializado en escenas de gimnasio, publicado por Rupert-Griffin12 dentro de la serie Naidan de escenas y espacios. No es un modelo base, sino un adaptador de bajo rango que se carga sobre checkpoints de difusion como Krea 2 o MOSS Image para guiar la generacion hacia un concepto muy concreto: gimnasios realistas con equipamiento identificable (mancuernas, racks de sentadillas, cintas de correr, bancos), personas realizando acciones naturales y una composicion de camara controlada. El problema que resuelve es la falta de consistencia y realismo en la generacion de entornos deportivos interiores, que los modelos generales suelen representar de forma estereotipada o con equipamiento incoherente.

El proyecto propone una metodologia de prompting muy estricta: nombrar el equipamiento en uso, la accion de la persona y la posicion de los espejos, con la palabra clave `gymconcept` al inicio y un cierre explicito de camara y colocacion (por ejemplo, "Wide eye-level view. He stands right of center."). El repositorio tiene un tamano de 0,4 GB e incluye dos variantes: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). El model card esta redactado en chino e ingles, lo que se corresponde con los idiomas declarados.

La relevancia actual es acotada: se trata de un adaptador de nicho, con 16 descargas y 1 like en el momento de la consulta, orientado a generacion de imagenes estilizada o artistica y a pipelines de ComfyUI, no a un modelo de proposito general. Su interes tecnico esta en el enfoque de "escena + espacio" y en las notas de publicacion, que documentan parametros reales de muestreo por checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; libreria diffusion-single-file |
| Parametros totales | No disponible (adaptador LoRA; el model card no declara rango ni numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors, presumiblemente en el formato de precision del checkpoint base (el model card cita un checkpoint bf16 como referencia de pruebas, no como datos del adaptador) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (licencia "other" declarada en el model card) |
| Formato de pesos | safetensors, archivos unicos por version |

| Version | Checkpoint base | Cue de prompt | Tamano | Archivo |
|---|---|---|---|---|
| Krea 2 | Krea 2 | `gymconcept` | 234,7 MB | gymconcept_krea2--v3478089.safetensors |
| MOSS Image | MOSS Image | `gymconcept` | 148,7 MB | gymconcept_moss--v3467861.safetensors |

Conviene senalar que el model card indica que varios ejemplos publicados se generaron anadiendo otros LoRA al mismo tiempo (marcados con "+"), por lo que las muestras no aislar por completo el efecto de este adaptador.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del checkpoint base ni sobre el proceso de entrenamiento del LoRA: el model card no detalla el numero de imagenes del dataset, el rango del adaptador, la tasa de aprendizaje, los pasos de entrenamiento ni si se aplico algun tipo de ajuste posterior. Lo unico documentado es la libreria declarada (diffusion-single-file) y la naturaleza de LoRA, que implica un conjunto de matrices de bajo rango que modifican los pesos de atencion o proyeccion del modelo de difusion sin reentrenarlo por completo.

La innovacion practica del proyecto no esta en la arquitectura sino en la metodologia de composicion de prompt. El model card prescribe un esquema en tres partes: (1) la palabra clave `gymconcept` seguida de coma; (2) el tipo de gimnasio y su equipamiento (por ejemplo, "A worn industrial gym with exposed beams, squat racks ..."); (3) la ropa y la accion de la persona, terminando con camara y posicion ("Wide eye-level view. He stands right of center."). Ademas, la autoria declara que el adaptador esta entrenado para cubrir variedad de espacios: gimnasios de barrio, sotanos, naves industriales con vigas vistas y estudios privados compactos, con figuras en acciones naturales (atarse los zapatos, limpiar bancos, caminar en cinta, llevar esterillas) en lugar de poses de estudio.

Los ajustes de muestreo documentados en los ejemplos publicados son los siguientes:

| Version | Checkpoint probado | LoRA | Steps | CFG | Sampler y schedule |
|---|---|---|---|---|---|
| Krea 2 | darkbeast5C_K2T_bf16 | 1 | 8 | 1 | Euler, simple |
| MOSS Image | pornmasterMoss_mix_v2 | 1 | 35 | 3 | er_sde, simple |

## Capacidades

- Generacion de imagenes de gimnasios y espacios deportivos interiores con equipamiento reconocible: racks de sentadillas, mancuernas, bancos, cintas de correr y ventanales grandes.
- Representacion de acciones humanas cotidianas y no posadas (atarse los zapatos, limpiar un banco, caminar en cinta, sostener una esterilla).
- Control explicito de composicion y colocacion de sujetos mediante descripciones de camara y posicion al final del prompt.
- Diferenciacion de tipologias de espacio: gimnasio de barrio, sotano, nave industrial con vigas vistas y estudio privado compacto.
- Compatibilidad declarada con flujos de ComfyUI y con el ecosistema de LoRA.
- Uso en dos checkpoints base distintos (Krea 2 y MOSS Image), con ficheros separados por base.
- Capacidad de combinacion con otros LoRA (los ejemplos publicados utilizan superposicion de adaptadores).
- Soporte de prompt en chino e ingles.
- No ofrece, por su naturaleza, generacion de texto, razonamiento, codigo, tool calling, agentes, vision de entrada ni modo de razonamiento.

## Casos de uso

- Documentacion de escenarios para guiones y storyboards: el adaptador permite generar vistas coherentes de un mismo tipo de gimnasio (sotano, nave industrial) con la camara y la colocacion del personaje especificadas al final del prompt, lo que facilita la consistencia visual entre planos.
- Diseno de conceptos para produccion audiovisual o videojuegos: generar referencias de interior deportivo con equipamiento concreto y rata de realismo variable segun el checkpoint base elegido.
- Ilustracion editorial o de prensa sobre deporte y vida saludable: escenas con personas realizando acciones realistas (limpiar un banco, atarse los zapatos) en lugar de poses publicitarias forzadas.
- Creacion de packs de imagenes de fondo para prototipos de apps de fitness o plataformas de reserva de gimnasios, donde se necesita variedad de espacios con atributos concretos (ventanales grandes, vigas vistas, suelo de goma negro).
- Exploracion artistica en ComfyUI: el adaptador se puede combinar con otros LoRA para series tematicas dentro de la coleccion Naidan de escenas y espacios, manteniendo una direccion de arte comun.
- Generacion de referencias para diseno de interiores y arquitectura: probar configuraciones como gimnasios compactos privados o naves industriales con vigas, variando la descripcion del equipamiento en el prompt.
- Curación de datasets de imagenes de interiores: producir pares de imagen y descripcion con estructura de prompt muy definida (equipamiento, accion, camara), util para experimentos de captions estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye FID, CLIP score ni evaluaciones humanas o automaticas; unicamente proporciona ejemplos cualitativos enlazados a Civitai.

Los unicos datos cuantitativos de rendimiento indirectos son los ajustes de muestreo de los ejemplos: 8 pasos con CFG 1 en Krea 2 y 35 pasos con CFG 3 en MOSS Image. Esos valores permiten estimar el coste computacional de inferencia segun el checkpoint base, pero no constituyen una medicion formal de calidad.

## Requisitos de hardware

- No es posible estimar la VRAM a partir del tamano del LoRA (234,7 MB / 148,7 MB): la memoria necesaria la marca el checkpoint base que se cargue, no el adaptador.
- Checkpoint de referencia en las pruebas: darkbeast5C_K2T_bf16 (bf16) para la variante Krea 2. La carga de un checkpoint en bf16 de difusion tipico requiere varias decenas de GB de VRAM, aunque el model card no declara cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada. Para la variante MOSS Image no se especifica requisito de precision ni tamano del checkpoint base.
- Cabe en GPU de consumo: no disponible como afirmacion; depende del checkpoint base y de la cuantizacion aplicada por el usuario. El adaptador, por si solo, es ligero.
- Opciones de despliegue: ComfyUI (declarado en las etiquetas del repositorio) y cualquier stack que soporte LoRA sobre difusion; no se documentan despliegues con vLLM, TGI, Ollama ni llama.cpp (no aplicables a difusion de imagenes).
- Latencia y throughput: no disponible. Como referencia de coste, los ejemplos usan 8 pasos (Euler simple, CFG 1) en Krea 2 y 35 pasos (er_sde simple, CFG 3) en MOSS Image, lo que sugiere un perfil de inferencia bastante distinto entre ambas variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Gym (Krea 2 / MOSS Image) | LoRA sobre difusion texto-a-imagen | No disponible | No aplica | Sin benchmarks; 16 descargas y 1 like | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Locker-Room | LoRA de la misma serie, escena de vestuario | No disponible | No aplica | Sin benchmarks en la informacion proporcionada | No disponible | Hugging Face (Rupert-Griffin12) |
| Naidan-Public-Bathhouse | LoRA de la misma serie, escena de banos publicos | No disponible | No aplica | Sin benchmarks en la informacion proporcionada | No disponible | Hugging Face (Rupert-Griffin12) |
| Naidan-Medical-Checkup | LoRA de la misma serie, escena de reconocimiento medico | No disponible | No aplica | Sin benchmarks en la informacion proporcionada | No disponible | Hugging Face (Rupert-Griffin12) |

No se dispone de datos de modelos comparables de la misma categoria (LoRA de interiores deportivos) fuera de la serie Naidan; la seleccion anterior se limita a los modelos relacionados enlazados por el propio autor.

## Limitaciones y advertencias

- Muy baja adopcion en el momento de la consulta (16 descargas, 1 like): no hay evidencia comunitaria suficiente de estabilidad en produccion.
- Ausencia total de documentacion de entrenamiento: se desconocen el dataset, el rango del LoRA y los pasos, lo que limita la reproducibilidad y el diagnostico de sesgos.
- Sesgo de estilo y composicion inducido por el adaptador: sesga la generacion hacia la tipologia de gimnasio descrita por el autor y hacia un esquema de prompt muy concreto; fuera de ese esquema, el efecto del LoRA puede degradarse.
- Dependencia del checkpoint base: las dos versiones no son intercambiables; usar la variante de Krea 2 sobre otro checkpoint o la de MOSS Image sobre Krea 2 no esta documentado.
- Las muestras publicadas en Good Examples combinan el adaptador con otros LoRA, por lo que no representan el comportamiento aislado del modelo.
- Riesgo de alucinacion de equipamiento (mancuernas deformadas, maquinas inconsistentes) inherente a la difusion de imagenes; el model card insiste en nombrar el equipamiento y la accion precisamente para mitigarlo.
- Idiomas: solo se declaran chino e ingles, y el prompt de ejemplo esta en ingles; no hay validacion documentada en castellano.
- Licencia MITNC-1.0: la seccion 2 excluye expresamente a Anthropic y a las partes relacionadas que la propia clausula define. Los derechos de terceros y las condiciones de los modelos base (Krea 2, MOSS Image) siguen vigentes y son independientes del LoRA. Cualquier uso comercial debe revisar tanto MITNC-1.0 como la licencia del checkpoint base enlazado.
- En la lista de etiquetas del repositorio aparece la etiqueta region:us, no relevante tecnicamente pero a tener en cuenta en el filtrado de repositorios.
- No hay informacion sobre evaluacion de seguridad de contenido ni sobre filtros aplicados durante el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Gym
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Gym/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Gym/blob/main/SHA256SUMS.txt
- Portfolio de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas y espacios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie de deporte e instalaciones publicas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-facilities
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3049629
- Listado original en Civitai: https://civitai.com/models/3049629
- Version Krea 2 en Civitai: https://civitai.com/models/3049629?modelVersionId=3478089
- Version MOSS Image en Civitai: https://civitai.com/models/3049629?modelVersionId=3467861
- Imagenes de ejemplo: https://civitai.com/images/149417805, https://civitai.com/images/149417811, https://civitai.com/images/149417817, https://civitai.com/images/148854216, https://civitai.com/images/148854215
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelo relacionado, vestuario: https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room
- Modelo relacionado, banos publicos: https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse
- Modelo relacionado, reconocimiento medico: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup
