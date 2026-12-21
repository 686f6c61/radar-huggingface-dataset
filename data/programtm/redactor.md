# ProgramTM/redactor

## Resumen

Redactor v1.2 (work3net1) es un modelo de etiquetado por token (token classification) a nivel de caracter disenado para detectar y marcar informacion sensible en texto extraido de capturas de pantalla: claves, contrasenas, tokens, direcciones de correo, telefonos, direcciones postales, identificadores, nombres y fechas. Lo desarrolla el usuario ProgramTM y se distribuye en formato ONNX bajo licencia CC BY 4.0.

El modelo parte de CANINE-s de Google Research (132 millones de parametros, Apache 2.0), un encoder que opera directamente sobre caracteres en lugar de subpalabras, y lo afina como etiquetador por caracter. La entrada son lineas de pantalla procedentes de OCR o de accesibilidad, agrupadas en bloques de hasta 512 caracteres; la salida es una etiqueta por caracter entre `O`, `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID`, `SECRET` y `WORK`.

Su relevancia practica radica en que permite ejecutar la redaccion de datos sensibles localmente en el ordenador del usuario mediante ONNX Runtime, sin enviar informacion a servidores externos, antes de que una captura de pantalla se pase a un agente de IA u otro programa. Es un componente de privacidad para pipelines de agentes que operan sobre la pantalla del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CANINE-s (encoder transformer a nivel de caracter, Google Research), afinado como etiquetador por caracter |
| Parametros totales | 132 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de hasta 512 caracteres |
| Tipos de cuantizacion | FP32 y FP16 (dos ficheros ONNX con la misma red) |
| Idiomas soportados | Ingles (EE. UU. y britanico) y portugues de Brasil declarados; datos de entrenamiento tambien en aleman, espanol, frances e italiano |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo se basa en CANINE-s, un encoder transformer que tokeniza a nivel de caracter (codificacion Unicode mediante codepoints) en lugar de usar vocabulario de subpalabras. Sobre esa base se realiza un afinado de token classification por caracter, de modo que cada caracter de la linea de pantalla recibe una etiqueta de la taxonomia (`O`, `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID`, `SECRET`, `WORK`). El modelo se distribuye en dos ficheros ONNX equivalentes: FP32, mas rapido en CPU, y FP16, con menor consumo de memoria grafica.

El entrenamiento se realizo exclusivamente con datos sinteticos generados por el autor (pantallas e interfaces de aplicacion y web), sin secretos ni datos personales reales. Se estructuro en etapas sucesivas, cada una partiendo del mejor checkpoint anterior; la ultima (work3net1) reforzo los identificadores de red y de contacto. La puerta de aceptacion exigia como maximo 21 secretos de linea aislada sin cubrir y 0 en pantallas coherentes. La composicion linguistica de las lineas de entrenamiento es aproximadamente 25-30 % portugues de Brasil, 25-30 % ingles de EE. UU. y el resto aleman, espanol, frances, italiano e ingles britanico, generadas por el autor y no por hablantes nativos; no se incluyo chino, japones, coreano, arabe ni cirilico.

## Capacidades

- Deteccion de secretos: claves, contrasenas y tokens, tanto en lineas aisladas como dentro de frases.
- Deteccion de datos personales: nombres, direcciones, telefonos, correos electronicos, fechas e identificadores.
- Deteccion de identificadores de red: direcciones IP y MAC.
- Clasificacion opcional de nombres de trabajo (`WORK`: empresa, repositorio, canal), desactivada por defecto.
- Etiquetado por caracter, lo que permite marcar exactamente el fragmento sensible dentro de una linea.
- Ejecucion local en ONNX Runtime, sin envio de datos a servidores.
- Entrada a partir de texto de OCR o de accesibilidad de la pantalla.
- Capacidad multilingue limitada a los idiomas de entrenamiento (ingles, portugues y, en menor medida, aleman, espanol, frances e italiano).

## Casos de uso

- Redaccion previa a agentes de IA que operan sobre la pantalla: el modelo marca secretos y datos personales en el texto OCR antes de que la captura se envie al agente, reduciendo la exposicion de credenciales en flujos de computer-use.
- Proteccion de capturas de pantalla en herramientas de soporte remoto: al compartir pantalla o adjuntar capturas en un ticket, el modelo cubre correos, telefonos, direcciones e identificadores antes de que el operador los vea.
- Enmascarado de credenciales en registros de depuracion: al volcar lineas de consola o logs de aplicacion capturados por OCR, el modelo detecta tokens y contrasenas para redactarlos antes de almacenarlos.
- Cumplimiento de privacidad en pipelines de automatizacion RPA: en flujos que leen interfaces de aplicacion mediante accesibilidad, el modelo filtra nombres, telefonos y correos antes de persistir el texto extraido.
- Preprocesado de datos para entrenamiento o analisis: al construir conjuntos de datos a partir de capturas de interfaz, el modelo permite eliminar informacion sensible de forma automatizada y local.
- Filtrado de identificadores de red en entornos de administracion: deteccion de direcciones IP y MAC en pantallas de paneles de gestion para evitar su exposicion en informes o capturas compartidas.
- Ejecucion en portatiles sin GPU: la variante FP32 en CPU procesa una pantalla completa (OCR incluido) en aproximadamente 1,3 s, lo que permite integrarlo en herramientas de escritorio sin aceleracion grafica.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre datos sinteticos retenidos (sin OCR ni reglas, solo la salida del modelo, umbrales de producto, variante work3net1):

| Categoria | Sin cubrir / total | Cobertura |
|---|---|---|
| Secretos, lineas aisladas | 11 / 14.966 | 99,93 % |
| Secretos, pantallas coherentes | 0 / 1.555 | 100 % |
| Secretos cortos | 0 / 2.215 | 100 % |
| Contrasenas dentro de una frase | 14 / 4.492 | 99,69 % |
| Direcciones IP y MAC | 2 / 6.798 | 99,97 % |
| Nombres | 101 / 12.327 | 99,18 % |
| Direcciones | 71 / 7.304 | 99,03 % |
| Fechas | 57 / 3.928 | 98,55 % |
| Identificadores | 6 / 7.879 | 99,92 % |
| Telefonos | 1 / 3.159 | 99,97 % |
| Correos electronicos | 2 / 4.240 | 99,95 % |

Palabras limpias cubiertas por error: 4,13 %.

Benchmarks publicos sobre capturas de pantalla (umbral 0,5; metrica "pantallas sin fuga", que no cuenta nombres ni fechas):

| Benchmark | Sin fuga, Work off (por defecto) | Work on |
|---|---|---|
| ScreenLeak, imagenes "Sample 30" | 16 de 22 (72,7 %), poca evidencia | 21 de 22 (95,5 %) |
| WebPII (300 pantallas muestreadas) | 130 de 136 (95,6 %) | 130 de 136 (95,6 %) |

| Otras medidas | Work off | Work on |
|---|---|---|
| Cobertura de lo declarado, ScreenLeak | 88,5 % | 98,1 % |
| Cobertura de lo declarado, WebPII | 99,0 % | 99,0 % |
| Texto no personal cubierto por error, WebPII | 15,4 % | 18,1 % |

Fuentes de los benchmarks: ScreenLeak v0 (screenpipe, Louis Beaumont; codigo Apache 2.0, datos CC BY 4.0) y WebPII (`WebPII/webpii`, arXiv 2603.17357, Nathan Zhao; Apache 2.0 para paginas, etiquetas y valores generados). El autor advierte que las fugas reportadas por benchmarks de capturas no siempre son reales (cajas desplazadas, elementos no sensibles contados como fugas, valores sensibles sin etiqueta) y recomienda revisar las pantallas antes de confiar en una cifra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 132 millones de parametros y se ofrece en FP16 para reducir el consumo de memoria grafica.
- GPU recomendadas: el autor probo con una tarjeta NVIDIA de 4 GB; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, segun la prueba del autor con una GPU NVIDIA de 4 GB.
- Opciones de despliegue: ONNX Runtime (unico runtime declarado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pantalla completa con OCR incluido en un PC de prueba con 6 nucleos fisicos y GPU NVIDIA de 4 GB: aproximadamente 0,4 s con GPU y 1,3 s en CPU.

## Comparativa con modelos similares

No se proporcionan comparativas con otros modelos de redaccion de PII en la informacion disponible. Como referencia de la arquitectura base, el modelo parte de google/canine-s (132 millones de parametros, Apache 2.0), pero no se ofrecen datos de rendimiento de alternativas comparables en la misma tarea.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProgramTM/redactor (CANINE-s afinado) | 132 M | 512 caracteres | CC BY 4.0 | ONNX, Hugging Face |
| google/canine-s (base) | 132 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de redaccion de PII | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Reduce el riesgo, no lo garantiza: en pantallas reales la cobertura puede ser inferior a la obtenida en conjuntos sinteticos.
- Entrenado solo con interfaces de aplicacion y web, no con prosa continua (documentos largos, correos, PDF).
- Los numeros sinteticos son del propio autor y no son una promesa para pantallas reales; los conjuntos publicos son pequenos (ScreenLeak: 22 pantallas).
- Nombres y fechas se cubren peor que secretos, correos y telefonos, y no se incluyen en la metrica "sin fuga".
- Depende del texto leido por OCR o accesibilidad: lo que el OCR no capture, el modelo nunca lo ve.
- Los nombres de trabajo (empresa, repositorio, canal) estan desactivados por defecto; activarlos aumenta la cobertura pero tambien el texto no personal cubierto por error (15,4 % a 18,1 % en WebPII).
- Cobertura multilingue limitada: no se ha medido en benchmarks publicos en idiomas distintos del ingles; no se incluyo chino, japones, coreano, arabe ni cirilico en el entrenamiento.
- La licencia CC BY 4.0 exige atribucion; no se indican restricciones adicionales para uso comercial.
- El modelo no envia datos, pero la imagen cubierta se envia al programa que la solicito (por ejemplo, un agente de IA): la redaccion no protege frente a lo que ese programa haga despues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProgramTM/redactor
- Historial de entrenamiento: https://huggingface.co/ProgramTM/redactor/blob/main/TRAINING-HISTORY.md
- Modelo base: https://huggingface.co/google/canine-s
- Benchmark ScreenLeak: https://github.com/screenpipe/screenleak
- Benchmark WebPII: https://huggingface.co/datasets/WebPII/webpii
- Paper WebPII: arXiv 2603.17357 (Nathan Zhao)
