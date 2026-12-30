# ProgramTM/redactor

## Resumen

Redactor es un modelo de etiquetado de tokens a nivel de caracter, desarrollado por ProgramTM (dentro del proyecto work3apps), especializado en detectar y marcar informacion sensible en el texto extraido de capturas de pantalla: claves, contrasenas, tokens, direcciones de correo, telefonos, nombres, direcciones, fechas e identificadores. Se construye mediante ajuste fino de CANINE-s de Google Research (132 millones de parametros, encoder por caracteres), lo que le permite operar sobre cadenas sin tokenizacion subword y manejar de forma natural cadenas de secretos como tokens o hashes.

El modelo resuelve un problema concreto para herramientas de privacidad y agentes de IA que consumen pantalla: redactar automaticamente contenido sensible antes de reenviarlo a terceros. Su entrada son lineas de pantalla (procedentes de OCR o de la API de accesibilidad) agrupadas en bloques de hasta 512 caracteres, y su salida es una etiqueta por caracter: `O`, `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID`, `SECRET` y `WORK`. Se distribuye en formato ONNX (FP32 y FP16) para ejecucion local con ONNX Runtime.

Es relevante ahora por su enfoque de entrenamiento exclusivamente sintetico (sin datos reales personales ni secretos reales) y por su integracion en una aplicacion gratuita de Windows con servidor MCP. El repositorio ocupa 1,6 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CANINE-s (encoder transformer por caracteres, ajustado a etiquetado por caracter) |
| Parametros totales | 132 millones (modelo base CANINE-s) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres por bloque de entrada |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 (misma red) |
| Idiomas soportados | en, pt (entrenamiento con aproximadamente 25-30% de portugues de Brasil, 25-30% de ingles estadounidense y el resto en aleman, espanol, frances e italiano, segun la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo parte de CANINE-s de Google Research (licencia Apache-2.0), un encoder transformer que opera directamente sobre Unicode a nivel de caracter en lugar de sobre tokens subword. Sobre esa base, ProgramTM realizo un ajuste fino como etiquetador por caracter (token classification), de modo que cada posicion de la entrada recibe una de las etiquetas `O`, `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID`, `SECRET` o `WORK`. El contexto maximo es de 512 caracteres por bloque, y la etiqueta `WORK` (empresas, repositorios y canales) es opcional y viene desactivada por defecto.

El entrenamiento se realizo exclusivamente con datos sinteticos: pantallas e interfaces de aplicacion y web generadas por el propio equipo, sin secretos reales ni datos personales reales. Se siguio un esquema de etapas sucesivas partiendo en cada una del mejor checkpoint anterior: las ultimas anadieron pantallas de editor de codigo, hoja de calculo, notas y terminal (work3apps1), y despues reincorporaron nombres y fechas (work3apps2). Como puerta de aceptacion se fijo dejar como maximo 21 secretos en lineas aisladas sin cubrir y 0 en pantallas coherentes. No se menciona uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Deteccion de secretos: claves, contrasenas y tokens, tanto en lineas aisladas como embebidos en frases o en pantallas de aplicaciones (editor, hoja de calculo, notas, terminal).
- Deteccion de datos personales: nombres, direcciones, telefonos, correos electronico, fechas e identificadores.
- Deteccion de direcciones IP y MAC.
- Etiquetado a nivel de caracter, lo que permite cubrir exactamente los tramos sensibles dentro de una linea de pantalla.
- Entrada pensada para texto de OCR o de la API de accesibilidad, agrupado en bloques de hasta 512 caracteres.
- Categoria opcional `WORK` para nombres de empresas, repositorios y canales.
- Multilingue: ingles y portugues como idiomas declarados, con presencia de aleman, espanol, frances e italiano en los datos de entrenamiento.
- Ejecucion local en el equipo del usuario mediante ONNX Runtime (sin envio de datos por parte de la aplicacion Redactor).
- Soporte de integracion con agentes de IA a traves de un servidor MCP incluido en la aplicacion Redactor.

## Casos de uso

- Redaccion previa al envio a agentes de IA: antes de que un agente que opera el ordenador reciba el texto de una captura de pantalla, el modelo marca secretos y datos personales para que se oculten, lo que reduce el riesgo de exposicion de credenciales en flujos de computer-use.
- Agentes de navegador automatizados: al capturar paginas web con formularios, cuentas o perfiles, el tagger cubre correos, telefonos, direcciones e identificadores antes de que el contenido salga del equipo; es adecuado por su etiquetado por caracter y su ejecucion local con ONNX.
- Proteccion de capturas de terminal y editores de codigo: las etapas de entrenamiento incluyen pantallas de terminal, editor y hojas de calculo, donde es habitual encontrar tokens de API y cadenas de conexion; el modelo cubre esos tramos aunque aparezcan sueltos en una linea.
- Copias de seguridad y registro local de actividad de pantalla: en herramientas que almacenan historial visual de actividad, el modelo puede aplicarse al texto OCR para redactar credenciales y datos personales antes de persistirlos.
- Soporte tecnico y depuracion de incidencias: al compartir transcripciones o capturas de un fallo, el modelo permite ocultar automaticamente rutas de identificacion, correos, telefonos y nombres en el texto extraido.
- Cumplimiento y revision de documentos en pantalla: para flujos que exigen minimizar datos personales antes de enviar texto a terceros, el modelo ofrece una capa de preprocesado con categorias diferenciadas (nombre, direccion, ID, fecha) que permiten politicas de redaccion distintas por tipo.
- Filtrado de secretos en cadenas de captura de pantalla durante desarrollo: con la etiqueta `WORK` activada se cubren tambien nombres de empresas, repositorios y canales, util en entornos donde estas referencias se consideran sensibles.

## Benchmarks y rendimiento

Resultados de la evaluacion interna del autor (sinteticos, reservados; ninguna pantalla real; solo salida del modelo, sin OCR ni reglas), con el modelo work3apps2 y los umbrales del producto:

| Categoria | Sin cubrir / total | Cubierto |
|---|---|---|
| Secretos, lineas aisladas | 11 / 14.966 | 99,93% |
| Secretos, pantallas coherentes | 0 / 1.555 | 100% |
| Secretos, pantallas de aplicacion (editor, hoja de calculo, notas, terminal) | 13 / 3.782 | 99,66% |
| Secretos cortos | 0 / 2.215 | 100% |
| Contrasenas dentro de una frase | 15 / 4.492 | 99,67% |
| Direcciones IP y MAC | 2 / 6.798 | 99,97% |
| Nombres | 120 / 12.327 | 99,03% |
| Direcciones | 79 / 7.304 | 98,92% |
| Fechas | 50 / 3.928 | 98,73% |
| Identificadores | 4 / 7.879 | 99,95% |
| Telefonos | 2 / 3.159 | 99,94% |
| Correos electronicos | 2 / 4.240 | 99,95% |

Falsos positivos: palabras limpias cubiertas por error del 4,32% en lineas aisladas, 0,92% en pantallas coherentes y 11,77% en pantallas de aplicacion. El modelo anterior (work3net1) dejaba 195 de los 3.782 secretos de pantallas de aplicacion visibles y cubria el 30,18% de palabras limpias en ese mismo conjunto.

Benchmarks publicos sobre capturas (umbral 0,5). El autor advierte que estas cifras corresponden al modelo anterior (work3net1) y que no se han vuelto a ejecutar con work3apps2:

| Benchmark | Pantallas sin fuga, Work desactivado (por defecto) | Work activado |
|---|---|---|
| ScreenLeak, imagenes "Sample 30" | 16 de 22 (72,7%), poca evidencia | 21 de 22 (95,5%) |
| WebPII (300 pantallas muestreadas) | 130 de 136 (95,6%) | 130 de 136 (95,6%) |

| Otras medidas | Work desactivado | Work activado |
|---|---|---|
| Cobertura de lo declarado, ScreenLeak | 88,5% | 98,1% |
| Cobertura de lo declarado, WebPII | 99,0% | 99,0% |
| Texto no personal cubierto por error, WebPII | 15,4% | 18,1% |

En "pantallas sin fuga" no se cuentan nombres ni fechas, aunque el modelo los detecta. El autor incluye ademas una advertencia sobre los benchmarks de capturas: al revisar visualmente las pantallas fallidas de un conjunto de terceros encontraron valores cubiertos contados como omitidos (cajas etiquetadas desplazadas o demasiado anchas), elementos no sensibles contados como fugas y valores sensibles sin etiquetar.

## Requisitos de hardware

- Modelo de 132 millones de parametros en ONNX; el autor indica que la version FP32 es la mas rapida en procesador y la FP16 consume mucha menos memoria de video en tarjeta grafica.
- En el equipo de prueba del autor (6 nucleos fisicos y tarjeta NVIDIA de 4 GB), una pantalla completa con OCR incluido tarda aproximadamente 0,5 s con la tarjeta y aproximadamente 0,9 s en el procesador.
- No se especifica la VRAM exacta necesaria; el autor solo indica que FP16 reduce el consumo de memoria de video.
- Cabe en tarjetas de consumo: la prueba se realizo con una NVIDIA de 4 GB, por lo que GPU de gama media y baja reciente son suficientes.
- Opciones de despliegue: ONNX Runtime en local; la aplicacion Redactor de Windows incluye la ejecucion del modelo, perfiles y un servidor MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: los tiempos anteriores son la unica referencia publicada y dependen del procesador, la memoria y las pantallas empleados.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. El propio autor solo compara con su version anterior (work3net1), indicando que en pantallas de aplicacion work3net1 dejaba 195 de 3.782 secretos visibles y cubria el 30,18% de palabras limpias, frente a 13 de 3.782 y 11,77% en work3apps2. No hay datos de parametros, contexto, licencia o disponibilidad de otras herramientas de redaccion comparables en el material proporcionado.

## Limitaciones y advertencias

- Todos los resultados internos son sobre datos sinteticos generados por el propio autor; no se ha evaluado sobre pantallas reales de usuarios.
- Los benchmarks publicos (ScreenLeak y WebPII) corresponden al modelo anterior work3net1 y no se han repetido con los pesos publicados en este repositorio, segun el propio autor.
- Tasa de falsos positivos apreciable en pantallas de aplicaciones: 11,77% de palabras limpias cubiertas por error (frente a 4,32% en lineas aisladas y 0,92% en pantallas coherentes).
- "Pantallas sin fuga" en los benchmarks publicos no contabiliza nombres ni fechas, aunque el modelo los detecta; las cifras de 72,7% y 95,5% en ScreenLeak se basan en 22 pantallas y el autor las califica de poca evidencia.
- Con `WORK` desactivado (opcion por defecto), los nombres de empresas, repositorios y canales quedan visibles voluntariamente, aunque ScreenLeak los considere sensibles.
- El contexto esta limitado a bloques de 512 caracteres, por lo que el texto de una pantalla debe segmentarse en bloques; las entidades que crucen limites de bloque pueden verse afectadas.
- Idiomas declarados en la model card: ingles y portugues; el entrenamiento incluye aleman, espanol, frances e italiano en menor proporcion, pero su rendimiento en esos idiomas no tiene cifras publicadas.
- El modelo no incluye OCR ni reglas propias: depende del texto extraido por OCR o por la API de accesibilidad, y los errores de extraccion se trasladan a la deteccion.
- El autor advierte de que los benchmarks de capturas pueden sobrestimar fugas por cajas mal etiquetadas o por etiquetar como sensibles elementos que no lo son.
- Licencia cc-by-4.0 sobre los pesos del ajuste; CANINE-s de Google Research es Apache-2.0 segun la model card. conviene revisar las condiciones de atribucion si se redistribuye.
- La aplicacion Redactor no envia datos por si misma, pero la imagen cubierta se entrega al programa que la solicito (por ejemplo, un agente de IA): el riesgo de exposicion depende del consumidor posterior.

## Enlaces

- Hugging Face: https://huggingface.co/ProgramTM/redactor
- Aplicacion Redactor: https://programtm.com/redactor/
- Historial de entrenamiento: TRAINING-HISTORY.md (referenciado en la model card del repositorio)
- CANINE-s (modelo base): google/canine-s en Hugging Face
- ScreenLeak: https://github.com/screenpipe/screenleak
- WebPII: https://huggingface.co/datasets/WebPII/webpii (arXiv 2603.17357)
