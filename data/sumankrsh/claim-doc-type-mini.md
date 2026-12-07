# sumankrsh/claim-doc-type-mini

## Resumen

claim-doc-type-mini es un modelo de clasificación de texto y un conjunto de reglas asociado, publicado por Suman Mukherjee bajo el identificador sumankrsh. No es un modelo de lenguaje: se trata de una regresión logística multinomial implementada con scikit-learn, con ocho clases de salida, que clasifica el tipo de documento de una página de expediente de seguro de salud a partir del texto obtenido por OCR. Lo acompanan un modulo JavaScript sin dependencias (checker.js) que evalua la completitud del expediente, y un conjunto de scripts de generacion y evaluacion.

El modelo se entrena exclusivamente con datos sinteticos de una aseguradora ficticia llamada Corvane Life, y su proposito es demostrar como construir comprobaciones documentales que sobrevivan a cambios de redaccion. El repositorio incluye el modelo en formato JSON (unos 350 KB), 4.213 caracteristicas binarias (palabras en minusculas, pares de palabras y 4-gramas de caracteres del texto OCR) y ocho clases de documento.

Es relevante por su enfoque metodologico: separa un conjunto held-out de un conjunto fresh generado con redaccion independiente, congela los artefactos antes de puntuar y compara contra dos lineas base del benchmark. No obstante, es una demostracion, no un modelo de produccion, y no debe usarse para decidir, aprobar o rechazar siniestros reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (scikit-learn, C = 10) sobre 4.213 caracteristicas binarias L2-normalizadas |
| Parametros totales | No disponible (modelo lineal; tamano de archivo aproximado de 350 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por pagina, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | No disponible (los datos sinteticos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (doc_type_model.json); modulo JS para el checker |

## Arquitectura y entrenamiento

El clasificador de tipo de documento es una regresion logistica multinomial con ocho clases, entrenada con scikit-learn usando C = 10 sobre 4.213 caracteristicas binarias extraidas del texto OCR: palabras en minusculas, pares de palabras y 4-gramas de caracteres, con normalizacion L2. El entrenamiento se realizo en dos fases: primero un ajuste de hiperparametros sobre train y dev, y despues un ajuste final sobre train mas dev.

Los datos son completamente sinteticos. El conjunto train contiene 180 expedientes con 1.152 paginas en estilo fotografia de movil, generadas a partir de cuatro plantillas (4-7) cuyos titulos, etiquetas, formatos de fecha e importe y pools de nombres se escribieron en esta misma construccion. El conjunto dev son los 80 archivos de desarrollo (plantillas 0-1) del dataset claim-file-cases, usados para ajuste y luego incorporados al ajuste final. Las fotos borrosas y oscuras se excluyen del entrenamiento porque la comprobacion de legibilidad las gestiona; las fotos cortadas si se conservan. La redaccion evita deliberadamente seis cadenas held-out que la model card del dataset senala en su analisis de fallos.

Alrededor del modelo, checker.js implementa comprobaciones de tipo de documento, legibilidad, partes clave, checklist y coherencia entre documentos, ademas de la redaccion de la peticion al usuario. El script run_ocr.mjs usa Tesseract.js 7.0.0 para el OCR, y score.mjs evalua el checker y las dos lineas base congeladas del benchmark.

## Capacidades

- Clasificacion del tipo de documento de una pagina de expediente de salud a partir de texto OCR, con ocho clases.
- Deteccion de legibilidad: identifica fotos demasiado borrosas, demasiado oscuras o cortadas en la parte clave.
- Comprobacion de partes clave presentes en cada documento.
- Comprobacion de checklist: determina que documentos faltan en el expediente.
- Comprobacion de coherencia entre documentos: nombre del paciente, fecha de ingreso, importe y numero de factura.
- Generacion de una peticion unica priorizada, indicando que accion debe realizarse primero.
- Ejecucion en navegador y en Node 22 como modulo ES sin dependencias.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Ayuda al asegurado para enviar un expediente completo: el checker indica que documentos faltan, que fotos deben repetirse y que datos no coinciden, con una sola peticion priorizada. Es adecuado porque combina clasificacion de tipo de documento con reglas de checklist y coherencia.
- Validacion previa al envio en un portal web: integrado como modulo JS en el navegador, permite comprobar el expediente antes de subirlo al backend, reduciendo rechazos por documentacion incompleta.
- Demostracion tecnica de comprobaciones documentales robustas a cambios de redaccion: el repositorio incluye el conjunto fresh con redaccion independiente y los scripts de evaluacion, util como ejemplo para desarrolladores.
- Prototipo de triaje de documentacion en un flujo de atencion al cliente: el checker puede ejecutarse sobre el texto OCR de las fotos recibidas para pedir al usuario la correccion concreta antes de la revision manual.
- Evaluacion comparativa de lineas base: score.mjs puntua el checker frente a las lineas base de reglas de checklist y de tipos por palabras clave, util para investigacion sobre metodos de validacion documental.
- Entrenamiento y regeneracion de conjuntos sinteticos: make_sets.py y gen_base.py permiten regenerar los conjuntos train y fresh, util para experimentar con nuevas plantillas y formatos.

## Benchmarks y rendimiento

Resultados publicados en la model card. El checker se congelo (FROZEN.sha256) antes de puntuar held-out y fresh, una sola vez cada uno. Una peticion coincide con el problema etiquetado cuando coinciden el tipo y el tipo de documento (o el campo, en caso de discrepancia).

| Conjunto | Metodo | Problemas detectados | Primera peticion correcta | Expedientes completos reconocidos | Peticiones innecesarias | Exactamente la peticion correcta |
|---|---|---|---|---|---|---|
| held-out (120) | este checker | 83 de 84 | 79 | 32 de 36 | 11 | 108 de 120 |
| held-out | reglas de checklist (base) | 63 de 84 | 9 | 0 de 36 | 309 | 0 de 120 |
| held-out | tipos por palabras clave (base) | 22 de 84 | 20 | 13 de 36 | 73 | 27 de 120 |
| fresh (120) | este checker | 81 de 84 | 79 | 35 de 36 | 6 | 114 de 120 |
| fresh | reglas de checklist (base) | 53 de 84 | 8 | 0 de 36 | 377 | 0 de 120 |
| fresh | tipos por palabras clave (base) | 18 de 84 | 18 | 36 de 36 | 10 | 54 de 120 |
| dev (80) | este checker | 56 de 56 | 54 | 23 de 24 | 4 | 76 de 80 |

Por tipo, en held-out: faltantes 28 de 28, ilegibles 28 de 28, contradictorios 27 de 28. En fresh: 28 de 28, 26 de 28 y 27 de 28.

El modelo de tipos de documento por si solo acierta en todas las paginas legibles: 779 de 779 en held-out, 805 de 805 en fresh y 497 de 497 en dev (entrenado solo con train, antes del ajuste final). La model card advierte que todos los documentos del benchmark comparten lineas fijas (pies como "Medicines sold against prescription" y nombres de campo como "UHID"), lo que facilita la clasificacion respecto a documentacion real.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresion logistica de unos 350 KB en JSON y no requiere GPU.
- CPU: suficiente para inferencia en navegador o Node 22; el OCR con Tesseract.js 7.0.0 es la parte mas costosa y se ejecuta en el cliente.
- GPU recomendadas: ninguna.
- Cabe en cualquier equipo consumer: si, al ser un modelo lineal de menos de 1 MB.
- Opciones de despliegue: navegador (modulo ES), Node 22, o cualquier entorno que ejecute JavaScript; el modelo puede cargarse como JSON desde Python con scikit-learn.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claim-doc-type-mini | Regresion logistica scikit-learn | No disponible (~350 KB) | No aplica | Apache 2.0 | Hugging Face |
| Reglas de checklist (linea base del benchmark) | Reglas deterministas | No aplica | No aplica | No disponible | Incluida en el benchmark |
| Tipos por palabras clave (linea base del benchmark) | Reglas deterministas | No aplica | No aplica | No disponible | Incluida en el benchmark |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una demostracion, no un modelo de produccion; no debe usarse para decidir, aprobar o rechazar siniestros reales.
- El checklist esta inventado para Corvane Life, una aseguradora ficticia; no representa las reglas de ninguna aseguradora real.
- Todos los datos de entrenamiento son sinteticos; no se han usado personas, documentos, aseguradoras, hospitales ni datos de empleadores reales.
- El conjunto held-out no es completamente ciego para este checker, porque su construccion leyo la model card del benchmark, que nombra cinco etiquetas held-out que hicieron fallar a las lineas base. El conjunto fresh se genero con redaccion independiente y se puntuo despues del congelado.
- En held-out, 7 de las 11 peticiones innecesarias se deben a un nombre de paciente mal leido por OCR.
- Los documentos del benchmark comparten lineas fijas (pies y nombres de campo), lo que hace la clasificacion de tipos mas facil que en documentacion real.
- Las fotos borrosas y oscuras se excluyen del entrenamiento; la comprobacion de legibilidad las gestiona, pero su comportamiento en esos casos no se detalla.
- El uso previsto exige que una persona lea la peticion generada; no se contempla ningun uso sin supervision humana.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento fuera del dominio sintetico de seguros de salud en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumankrsh/claim-doc-type-mini
- Dataset claim-file-cases: https://huggingface.co/datasets/sumankrsh/claim-file-cases
- Space "Is my claim file complete?": https://huggingface.co/spaces/sumankrsh/claim-file-checker
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/sumanmukherjee91k
