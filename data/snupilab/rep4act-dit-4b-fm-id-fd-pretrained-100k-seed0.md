# snupilab/Rep4Act-DiT-4B-FM-ID-FD-Pretrained-100k-seed0

## Resumen

Rep4Act-DiT-4B-FM-ID-FD-Pretrained-100k-seed0 es un modelo de difusion para generacion de acciones ("action DiT") orientado a robotica, publicado por el usuario snupilab en Hugging Face bajo la etiqueta de pipeline "robotics". Forma parte de la linea Rep4Act y se presenta como un checkpoint preentrenado con 100k pasos o episodios y semilla 0, sin que la informacion disponible aclare la unidad exacta de esa cifra. Los metadatos del Hub indican 5.792.993.313 parametros almacenados, un tamano de repositorio de 19,5 GB y formato safetensors.

El modelo resuelve el problema de politica viso-motora para manipulacion robotica: dado un estado u observacion y una instruccion, genera una secuencia de acciones mediante un Transformer de difusion (DiT). La nomenclatura sugiere una variante de flujo o campo vectorial ("FM") con entrenamiento de imitacion ("ID" y "FD"), aunque no hay documentacion publica que desarrolle estas siglas. Es relevante ahora porque los modelos de difusion de acciones se han consolidado como alternativa a las politicas autoregresivas en control continuo de alta frecuencia, y este es un ejemplo de escala 4B poco habitual en ese nicho.

No hay informacion disponible sobre el dataset de entrenamiento, la composicion de datos, la arquitectura interna detallada ni resultados de evaluacion. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (action DiT), segun etiquetas del repositorio |
| Parametros totales | 5.792.993.313 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repositorio: 19,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un Diffusion Transformer (DiT) aplicado a acciones robotizadas, dentro del proyecto Rep4Act, con las etiquetas "actiondit", "rep4act" y "pretraining". El sufijo del identificador apunta a un preentrenamiento de 100k (pasos o episodios, no se especifica) con semilla 0, y a componentes denotados como "FM", "ID" y "FD", cuyo significado exacto no esta documentado publicamente. No se dispone de datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion, uso de atencion lineal o de esquemas de decodificacion especulativa.

Tampoco hay informacion sobre el corpus de entrenamiento: no se indica el numero de trayectorias, la composicion de tareas ni el tipo de datos (teleoperacion, simulacion, video humano). Se desconoce si hubo fases de ajuste fino con preferencias (RLHF, DPO) o refuerzo por recompensa; en el ambito de politica robotica seria habitual usar ajuste por imitacion o metodos de puntuacion, pero no esta confirmado en la documentacion entregada.

## Capacidades

- Generacion de acciones continuas para control robotico mediante un modelo de difusion basado en Transformer.
- Preentrenamiento especifico para tareas de manipulacion viso-motora, segun el pipeline "robotics" declarado en el Hub.
- Integracion prevista en pilas de robotica que consumen pesos en safetensors.
- No hay informacion disponible sobre capacidades de generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay informacion disponible sobre soporte de tool calling, function calling o comportamiento de agente.
- No hay informacion disponible sobre capacidades multilingues.
- No hay informacion disponible sobre modos especiales (thinking mode, entrada de audio o similar).

## Casos de uso

- Manipulacion de objetos en laboratorio: el modelo puede generar secuencias de acciones continuas a partir de observaciones viso-motoras, lo que permite entrenar politicas de agarre y colocacion en tareas de mesa.
- Investigacion en difusion de acciones: sirve como checkpoint de referencia para estudiar el efecto del preentrenamiento a 100k pasos y comparar semillas, dado que el identificador indica semilla 0 y un regimen de preentrenamiento concreto.
- Transferencia a tareas especificas: al partir de un modelo preentrenado, se puede ajustar en un conjunto pequeno de demostraciones teleoperadas para tareas concretas de pick-and-place sin partir de inicializacion aleatoria.
- Experimentos de escalado: con 5,79 mil millones de parametros, permite medir en que punto la escala del action DiT mejora la calidad de las trayectorias frente a politicas mas pequenas.
- Benchmarking interno de la pila Rep4Act: el checkpoint puede actuar como linea base para comparar variantes (por ejemplo, las componentes "ID" y "FD") en simuladores de manipulacion.
- Reproducibilidad de experimentos: el identificador incluye semilla 0, lo que facilita reproducir o contrastar resultados con otras semillas entrenadas bajo la misma receta.
- Evaluacion de coste de inferencia en control en bucle: permite medir latencia por paso de difusion y decidir si la variante de 4B es viable en el bucle de control del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): alrededor de 12 GB solo para pesos, mas memoria para activaciones y buffers de difusion; en la practica se recomienda reservar 16-24 GB o mas segun el numero de pasos de denoising y el tamano de lote.
- La cuantizacion a 8 bits reduciria los pesos a unos 6 GB y a 4 bits a unos 3 GB, pero no se han publicado checkpoints cuantizados ni herramientas de cuantizacion verificadas para este modelo.
- GPU recomendadas: A100 (40/80 GB), H100 y L40S para inferencia o ajuste con holgura; RTX 4090 (24 GB) deberia ser suficiente para inferencia en bf16 si las activaciones son moderadas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 de 24 GB en bf16 y en tarjetas de 12-16 GB si se cuantiza a 8 bits, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de difusion para acciones, lo esperable es cargarlo desde PyTorch con la libreria del proyecto Rep4Act. TGI y vLLM no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles. En modelos de difusion de acciones la latencia depende del numero de pasos de denoising, parametro que no se especifica en la informacion entregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rep4Act-DiT-4B-FM-ID-FD-Pretrained-100k-seed0 | 5,79 eV9 (metadatos) | no disponible | Generacion de acciones roboticas (DiT) | no disponible | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de los datos proporcionados, por lo que no es posible establecer una comparativa numerica de parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe arquitectura interna, datos de entrenamiento, hiperparametros de difusion ni protocolo de evaluacion.
- Licencia no declarada: sin terminos explicitos, no hay autorizacion clara para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en el Hub, lo que anade una dependencia administrativa y de trazabilidad.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas: como todo modelo generativo de trayectorias, puede producir comandos fuera de limites articulares o incompatibles con la geometria de la escena, por lo que necesita capas de seguridad y filtros de cinematica.
- Incertidumbre sobre el significado de "100k": no se especifica si son pasos de optimizacion, episodios o trayectorias, lo que dificulta interpretar el regimen de preentrenamiento.
- Sin soporte de idiomas declarado: al ser un modelo de acciones, la entrada linguistica (si la hay) no esta documentada.
- Sin benchmarks publicados: no se puede verificar la calidad de las politicas generadas frente a alternativas conocidas.
- Escala de 5,79 mil millones de parametros: aunque no implica necesariamente un coste de inferencia alto por paso, si lo hace frente a modelos de difusion de acciones de decenas o cientos de millones de parametros, lo que puede excluir el despliegue a bordo en robots con computo limitado.
- Aviso de reproducibilidad: al ser un modelo con semilla fija y sin receta publicada, no se garantiza que los resultados se puedan reproducir fuera del entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snupilab/Rep4Act-DiT-4B-FM-ID-FD-Pretrained-100k-seed0
- Repositorio del autor en Hugging Face: https://huggingface.co/snupilab
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
