# sybeeria/halo-cad-ministral3-8b-lora

## Resumen

Halo CAD Ministral 3 8B LoRA es un adaptador LoRA sobre el modelo base Ministral 3 8B Instruct (BF16), desarrollado por el usuario sybeeria para la competicion White Circle Halo Competition (track ft-mistral). Su proposito es convertir descripciones textuales de una pieza mecanica en codigo Python editable usando la libreria build123d, un enfoque de CAD programatico que permite generar geometria solida a partir de lenguaje natural.

El adaptador no es un modelo autonomo: requiere cargarse sobre el checkpoint BF16 de Ministral 3 8B Instruct y utilizar una plantilla de chat con una instruccion de sistema concreta y un ejemplo inicial que guia la generacion. El modelo esta especializado en piezas de un unico solido solido, con dimensiones, ejes y caracteristicas expresadas en milimetros, y devuelve un programa Python cercado que asigna el solido a la variable `result`.

Es relevante porque demuestra un caso de uso muy especifico de ajuste fino con LoRA (rango 64, alpha 128) sobre un modelo de 8B para generacion de codigo CAD, con evidencia cuantitativa de evaluacion (655/1.800 aciertos geometricos frente a 1/1.800 del modelo base en el conjunto original de 600 disenos). No obstante, el propio autor lo califica como prototipo de investigacion y advierte de que no garantiza correspondencia con la especificacion ni aptitud para fabricacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral 3 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite de generacion de 1.536 tokens en evaluacion; entrenamiento con tope de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base referenciado es BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct en precision BF16 (checkpoint `fb3313d27dd71163eb24636a1845883489b542f2`), y el adaptador debe cargarse en la revision `1f0f0c54ced318eb021be5c35f878bbd27689a1f`. El entrenamiento se realizo con Halo SFT en dos epocas sobre una unica GPU Modal H200, con LoRA de rango 64, alpha 128, batch efectivo de 8, semilla 42, tope de 4.096 tokens y perdida solo sobre la completion (completion-only loss). El checkpoint publicado (B1) corresponde al paso 1.267.

El conjunto de entrenamiento contiene 10.130 conversaciones: 7.500 pares CAD procedurales y 2.630 ejemplos de dialogo, herramientas y aritmetica. El dataset esta disponible como `sybeeria/halo-cad-sft` y el de evaluacion como `sybeeria/halo-cad-eval`. El peso del adaptador tiene SHA-256 `1e8b7eac3f7fb3d5abf83a512f4a7261681269373aa5d24a8a7064b25ddf1002`.

## Capacidades

- Generacion de codigo Python para CAD programatico con la libreria build123d a partir de descripciones textuales de una pieza mecanica de un unico solido.
- Produccion de programas Python cercados que asignan el solido resultante a la variable `result`.
- Manejo de dimensiones, ejes y caracteristicas expresadas en milimetros.
- Capacidad de edicion de parametros: el codigo generado es editable para modificar dimensiones sin regenerar desde cero.
- Soporte de conversaciones multi-turno segun la plantilla de chat del modelo base, con instruccion de sistema y ejemplo inicial obligatorios.
- Capacidades residuales de dialogo, uso de herramientas y aritmetica, heredadas de los 2.630 ejemplos mixtos del dataset de entrenamiento.
- Generacion de geometria exportable a STEP (la exportacion pierde los parametros Python, pero conserva la geometria).

## Casos de uso

- Generacion de codigo CAD desde especificaciones: el modelo convierte una descripcion textual de una pieza (por ejemplo, un soporte con un agujero pasante de 10 mm) en un programa build123d que asigna el solido a `result`, lo que permite iterar sobre el diseno editando el codigo en lugar de redibujar.
- Edicion parametrica de piezas existentes: al conservar el codigo Python fuente, un ingeniero puede cambiar dimensiones concretas (por ejemplo, un espesor de 2 mm) y regenerar la geometria sin volver a invocar al modelo, como demuestra la prueba de edicion de 2 mm con 624 ensayos.
- Prototipado rapido de componentes mecanicos: para piezas de un unico solido como soportes, carcasas de rodamientos o bridas, el modelo acelera la generacion de un primer borrador de codigo CAD que luego se revisa y ajusta manualmente.
- Integracion en pipelines de diseno asistido por IA: el adaptador puede cargarse sobre el base BF16 en un servicio de generacion de codigo CAD, siempre que se respete la plantilla de chat y la instruccion de sistema, y el codigo generado se ejecute en un entorno aislado antes de su uso.
- Generacion de geometria para exportacion a STEP: el codigo producido puede ejecutarse para exportar la pieza a STEP, util para alimentar visores o flujos de fabricacion aditiva una vez validada la forma.
- Investigacion en generacion de codigo CAD: el adaptador y los datasets asociados sirven como linea base reproducible para estudiar el ajuste fino de modelos de lenguaje en tareas de CAD programatico con evaluacion geometrica automatizada.
- Educacion y demostraciones: el espacio de Hugging Face asociado permite editar un soporte y descargar un STEP, lo que lo hace util como demostracion interactiva de generacion de CAD con modelos de lenguaje.

## Benchmarks y rendimiento

| Evaluacion | Halo CAD Ministral 3 8B LoRA (B1) | Modelo base Ministral 3 8B Instruct |
|---|---|---|
| Evaluacion original de 600 disenos (3 semillas, 1 muestra por diseno, 1.800 intentos) | 655/1.800 aciertos en comprobaciones geometricas | 1/1.800 |
| Ejecucion de entrenamiento separada (mismo conjunto) | 551/1.800 | No disponible |
| 200 carcasas de rodamiento retenidas tras la seleccion de checkpoint | 0 aciertos en cada semilla | No disponible |
| Prueba de edicion de 2 mm sin nueva llamada al modelo (624 ensayos) | Geometria original y editada coinciden con la referencia tras exportar y reimportar STEP en los 624 ensayos; 31 programas correctos inicialmente carecian de control unico bajo esta regla | No disponible |

Nota: las puntuaciones del conjunto original eran visibles durante la seleccion de checkpoint, por lo que la evaluacion retenida de 200 carcasas de rodamiento (0 aciertos) es la medida mas representativa de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,4 GB y el modelo base BF16 de 8B requiere aproximadamente 16 GB en BF16, menos con cuantizacion (no se documentan cuantizaciones del adaptador).
- GPU recomendadas: el entrenamiento se realizo en una Modal H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el base es de 8B y el adaptador es ligero, pero no se documenta su ejecucion en GPU de consumo.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el base BF16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados en evaluacion: una muestra, temperatura 0,7, top-p 0,95 y tope de 1.536 tokens de completion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base Ministral 3 8B Instruct sin adaptador, que obtuvo 1/1.800 aciertos frente a 655/1.800 del adaptador en la evaluacion original de 600 disenos.

| Modelo | Parametros | Contexto | Rendimiento en evaluacion CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo CAD Ministral 3 8B LoRA (B1) | Adaptador sobre base de 8B | No disponible | 655/1.800 (conjunto original); 0 en 200 carcasas retenidas | Apache 2.0 | Hugging Face (32 descargas) |
| Ministral 3 8B Instruct (base) | 8B | No disponible | 1/1.800 | No disponible en la informacion | Hugging Face |
| Otros modelos CAD/LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Prototipo de investigacion: el autor lo califica explicitamente como prototipo para piezas de un unico solido especificadas; no es un modelo de produccion.
- Riesgo de alucinacion geometrica: modelos que parecen correctos pueden omitir caracteristicas, orientar mal un taladro o ignorar silenciosamente una dimension.
- Un build exitoso no garantiza correspondencia con la especificacion, rendimiento estructural ni aptitud para fabricacion.
- Generalizacion limitada: en 200 carcasas de rodamiento retenidas tras la seleccion de checkpoint, el modelo obtuvo 0 aciertos en cada semilla.
- Sensibilidad al prompt: en una comprobacion con prompt corto, el modelo llamaba a menudo a `box` y `cylinder` en minuscula en lugar de `Box` y `Cylinder` de build123d; la guia del primer mensaje es importante.
- Requiere una plantilla de chat concreta: instruccion de sistema y ejemplo inicial exactos (archivo `b1-messages.json`), mantener el primer mensaje intacto y sustituir el contenido del segundo por la descripcion de la pieza.
- El codigo generado debe tratarse como codigo no confiable: inspeccionarlo, ejecutarlo solo en aislamiento y comprobar la forma antes de usarlo.
- La exportacion a STEP conserva la geometria pero no los parametros Python, por lo que se recomienda conservar el codigo fuente para editar dimensiones.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0, pero el uso comercial debe verificar tambien la licencia del modelo base Ministral 3 8B Instruct, no detallada en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sybeeria/halo-cad-ministral3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de entrenamiento: https://huggingface.co/datasets/sybeeria/halo-cad-sft
- Dataset de evaluacion: https://huggingface.co/datasets/sybeeria/halo-cad-eval
- Demo (editar soporte y descargar STEP): https://huggingface.co/spaces/sybeeria/halo-cad
- Video de demostracion (reparacion y edicion): https://huggingface.co/spaces/sybeeria/halo-cad/resolve/main/gallery/halo-cad-demo.mp4
- Plantilla de mensajes (instruccion de sistema y ejemplo): https://huggingface.co/sybeeria/halo-cad-ministral3-8b-lora/resolve/main/b1-messages.json
