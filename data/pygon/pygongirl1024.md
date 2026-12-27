# Pygon/PygonGirl1024

## Resumen

PygonGirl1024 es una coleccion de adaptadores LoRA para generacion de imagen a partir de texto (text-to-image), entrenados sobre el modelo base MOSS-Image (version Base, no la SFT) por el usuario Pygon. Cada adaptador codifica la identidad facial y corporal de una actriz concreta del panorama audiovisual chino, mediante un disparador de tres terminos en formato chino-pinyin-genero (por ejemplo, `唐嫣, tangyan, woman`). El repositorio agrupa once personajes en doce ficheros de pesos, con configuraciones de entrenamiento y material grafico de muestra publicados.

El proyecto es relevante para la comunidad porque documenta de forma completa y reproducible una receta de ajuste fino de bajo rango: hiperparametros, criterios de curaduria del dataset, estrategia de etiquetado y una justificacion tecnica de por que el caption no debe describir rasgos faciales. El entrenamiento se realizo en una unica GPU de consumo (RTX 4060 Ti de 16 GB) en unas tres horas por adaptador, lo que lo convierte en una referencia practica para quien quiera replicar el metodo con recursos limitados.

El tamano total del repositorio es de 1,6 GB y los pesos se distribuyen en formato safetensors. La licencia figura como "other" y la model card impone restricciones severas: uso exclusivamente academico y personal, prohibicion de uso comercial y de redistribucion, y borrado de los ficheros en 24 horas. Ademas, los adaptadores reproducen la imagen de personas reales, lo que anade riesgos legales y eticos sobre derechos de imagen y deepfakes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion MOSS-Image (rank 32, alpha 32) |
| Parametros totales | No disponible (adaptadores LoRA de rango 32; el modelo base no declara cifra en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) en los prompts; los captions de entrenamiento se generaron con Qwen3-VL-4B |
| Licencia | other (uso solo academico y personal, sin uso comercial ni redistribucion) |
| Formato de pesos | safetensors (un fichero por personaje y version) |

## Arquitectura y entrenamiento

Cada fichero es un adaptador LoRA de rango 32 con alpha 32 acoplado a la version Base de MOSS-Image. El entrenamiento emplea el entrenador ai-toolkit v0.13.40, con tasa de aprendizaje 1,5e-4, planificador coseno, 2000 pasos, batch size 1 y resolucion por buckets de 512, 768 y 1024 pixeles. El coste computacional declarado es de unas tres horas en una RTX 4060 Ti de 16 GB por adaptador.

El dataset de cada personaje consta de entre 120 y 200 imagenes (algunas versiones registran cifras mayores, como 416 imagenes en el caso de 邓恩熙 v1), con filtro duro de lado corto mayor o igual a 1024 pixeles, equilibrio entre planos de primer plano, busto, medio cuerpo y cuerpo entero, y deduplicacion por hash perceptual dHash con umbral de distancia de Hamming menor o igual a 6. La innovacion metodologica principal esta en el etiquetado: los captions contienen unicamente el disparador (`nombre chino, pinyin, woman`) y descripciones de elementos variables (ropa, pose, emocion, escenario, iluminacion, encuadre y angulo de camara), excluyendo deliberadamente cualquier rasgo facial, peinado, complexion o edad. El autor argumenta que describir la apariencia en el caption ensena al modelo a ignorarla, degradando el parecido facial. El etiquetado se automatizo con Qwen3-VL-4B en local a unos 39 segundos por imagen.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto a partir de prompts textuales, con control de iluminacion, encuadre, vestuario, pose y escenario.
- Especializacion en retrato y planos de primer plano, busto y medio cuerpo (los planos de cuerpo entero tienen menor fiabilidad).
- Consistencia de identidad controlada por intensidad de LoRA (peso recomendado entre 1,0 y 1,2 sobre MOSS-Image).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multietapa, que no tienen sentido en un adaptador text-to-image.
- Capacidad multilingue limitada al chino en los disparadores y en el vocabulario de entrenamiento; no se reportan prestaciones en otros idiomas.
- Sin modo "thinking" ni capacidades de audio o video.
- Compatible con ComfyUI mediante el nodo LoRA Loader; la model card no documenta compatibilidad con otros runners.

## Casos de uso

- Investigacion de metodologia LoRA: el repositorio publica configuraciones YAML y criterios completos de curaduria, por lo que sirve como caso de estudio para replicar un pipeline de ajuste fino de bajo rango en una GPU asequible.
- Evaluacion comparativa de estrategias de etiquetado: las versiones v3 y v4 del adaptador de 唐嫣 permiten contrastar el efecto de variar composicion del dataset y orden de disparadores sobre el parecido facial.
- Pruebas de deduplicacion y filtrado de datasets: el uso de dHash con umbral de Hamming y la exigencia de lado corto mayor o igual a 1024 pixeles se pueden validar o reutilizar en proyectos propios de recoleccion de imagenes.
- Generacion de retratos de estudio con control fino de encuadre y luz en ComfyUI, usando prompts detallados de vestuario y escenario con entre 20 y 30 pasos de muestreo y CFG entre 4 y 5.
- Sintesis de escenas con control de poses y acciones a traves de prompts estructurados (por ejemplo, sujeto, ropa, postura, luz, camara), apoyandose en la separacion entre disparador y descripcion variable.
- Reproduccion controlada de fallos conocidos: el repositorio documenta debilidades en cuerpo entero y en escenas con varias personas, utiles como banco de pruebas para diagnosticar perdida de identidad en composiciones complejas.
- Fines academicos de analisis de sesgos y derechos de imagen: los modelos permiten estudiar los riesgos de clonacion facial de personas reales mediante LoRA de rango 32 entrenados con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP-Score ni distancia de identidad facial, ni tampoco tiempos de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica requisitos de inferencia; apenas el coste de entrenamiento (RTX 4060 Ti de 16 GB durante unas tres horas por adaptador).
- GPU recomendadas: no disponible para inferencia. El entrenamiento se realizo en una RTX 4060 Ti de 16 GB.
- Encaje en GPU de consumo: depende del modelo base MOSS-Image, cuyos requisitos no se detallan en la informacion disponible. Los adaptadores LoRA por si solos son ligeros (el repositorio completo ocupa 1,6 GB con doce ficheros y las imagenes de muestra).
- Opciones de despliegue: ComfyUI con un nodo LoRA Loader sobre MOSS-Image como modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles. Como referencia interna, el etiquetado con Qwen3-VL-4B tardo unos 39 segundos por imagen; no hay datos de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PygonGirl1024 | LoRA de personaje | MOSS-Image Base | rank 32 / alpha 32 | 1024x1024 recomendado | other (no comercial) | Hugging Face (Pygon) |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 3 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre adaptadores equivalentes de personaje entrenados sobre MOSS-Image para comparar parametros, calidad o licencia. Los LoRA de personajes para flux o SDXL no son comparables por modelo base, aunque comparten el enfoque de rank 32 y dataset de 100 a 200 imagenes.

## Limitaciones y advertencias

- Uso de imagen de personas reales: los once adaptadores reproducen el rostro de actrices identificables sin constancia de autorizacion. Esto plantea riesgos legales por derechos de imagen y por generacion de deepfakes.
- Licencia restrictiva: la model card prohibe expresamente el uso comercial, la redistribucion y cualquier uso ilegal, y exige borrar los ficheros en 24 horas. No es apta para produccion ni para integracion en servicios.
- Planos de cuerpo entero: en la version v4 el 3 % del dataset corresponde a plano completo, lo que reduce la estabilidad de estas composiciones frente a retrato y medio cuerpo.
- Escenas con varias personas: el dataset es de imagen unica por sujeto y se documenta perdida de identidad cuando aparecen varios personajes.
- Sin control de edad, complexion ni otros atributos: los captions excluyen estos rasgos a proposito, de modo que no se pueden fijar con prompts.
- Alucinacion y artefactos propios de la difusion: no hay metricas publicadas de fidelidad, lo que impide garantizar el parecido facial.
- Idioma: los disparadores estan en chino con pinyin; el comportamiento con prompts en castellano no esta documentado.
- Sesgos del dataset: la seleccion de actrices responde a criterios esteticos y de popularidad audiovisual, con un sesgo de genero y de normas de belleza contemporaneas.
- Curaduria manual insuficiente en algunas versiones: el autor reconoce revisiones de duplicados posteriores en adaptadores como el de 金晨, lo que sugiere calidad variable entre ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pygon/PygonGirl1024
- Modelo base MOSS-Image: no se proporciona enlace directo en la informacion disponible
- Entrenador ai-toolkit v0.13.40: no se proporciona enlace directo en la informacion disponible
- Modelo de etiquetado Qwen3-VL-4B: no se proporciona enlace directo en la informacion disponible
