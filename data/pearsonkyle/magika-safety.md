# pearsonkyle/magika-safety

## Resumen

`pearsonkyle/magika-safety` es una variante modificada de Magika, el modelo de deteccion de tipos de fichero por contenido desarrollado originalmente por Google. El autor, pearsonkyle, no entrena un modelo nuevo desde cero: edita la capa de salida del Magika original para anadir dos etiquetas adicionales, `avi` y `unknown` (para ficheros que parecen estar empalmados), y lo acompana de un escáner que recorre el fichero completo en busca de programas y archivos comprimidos ocultos.

El problema que aborda es concreto: un fichero descargado llamado `movie.mkv` puede ser en realidad un ejecutable renombrado, o un video legitimo con un programa incrustado en su interior. El Magika original no tiene etiqueta para video AVI (responde `wav` o `unknown`) y solo inspecciona el primer y ultimo kilobyte del fichero, por lo que un programa escondido en el byte 734.003.200 pasa desapercibido.

La relevancia practica reside en su ligereza y portabilidad: los pesos ONNX ocupan entre 0,8 MB y 3,2 MB segun cuantizacion, se ejecutan en navegador con `onnxruntime-web` y en Python con la libreria `magika`. No obstante, el propio autor advierte de que el modelo parcheado por si solo detecta menos de la mitad de los programas ocultos y que es el escáner, no la red neuronal, quien los localiza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Magika (red neuronal ligera de clasificacion de tipo de fichero, originalmente de Google; capa de salida editada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de fichero; el Magika original lee primer y ultimo 1 KB) |
| Tipos de cuantizacion | FP32 (`model.onnx`, 3,2 MB), FP16 (`model_fp16.onnx`, 1,6 MB), INT8 (`model_int8.onnx`, 0,8 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Magika: un clasificador neuronal compacto que identifica el tipo de un fichero a partir de sus bytes iniciales y finales, en lugar de fiarse de la extension. El autor no reentrena la red; aplica una edicion de pesos (`weight-editing`) sobre la capa final para incorporar dos clases nuevas: `avi`, ausente en el Magika original, y `unknown`, destinada a ficheros con contenido que parece estar empalmado o mezclado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que no es un modelo generativo. La innovacion tecnica destacable no esta en la red sino en el componente complementario: un escáner de fichero completo (`embedded.py`, tambien en `js/`) que busca firmas de programas y archivos comprimidos incrustados a cualquier offset, algo que el Magika original no hace al limitarse a los extremos del fichero. El autor reporta que los pesos originales no se modificaron en su totalidad ("original weights changed: none"), solo la capa de salida.

## Capacidades

- Clasificacion de tipo de fichero por contenido (no por extension), con etiquetas que incluyen `mkv`, `elf`, `powershell`, `avi` y `unknown`, entre otras heredadas de Magika.
- Deteccion de ficheros renombrados: identifica un `movie.mkv` que en realidad es un programa Linux (`elf`) o un script de PowerShell.
- Escaneo de fichero completo en busca de programas y archivos comprimidos ocultos en cualquier posicion del binario.
- Ejecucion en Python (libreria `magika` y script `embedded.py` sin dependencias externas) y en JavaScript (navegador y Node 20+).
- Procesamiento local en el navegador: los ficheros se leen por trozos en el dispositivo del usuario y no se suben a ningun servidor.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Analisis de descargas sospechosas en un navegador: el modulo JavaScript (`magika_safety.mjs`) lee el fichero por trozos en el cliente y devuelve si un supuesto video contiene un programa oculto, sin subir el binario a ningun servidor. Adecuado porque los pesos FP16 ocupan 1,6 MB y la inferencia corre en `onnxruntime-web`.
- Validacion de adjuntos en un portal de subida: antes de aceptar un fichero multimedia, el back-end en Python ejecuta `check()` y rechaza ficheros cuyo tipo real no coincida con el declarado (por ejemplo, un `elf` disfrazado de `mkv`).
- Triaje en pipelines de analisis de malware: como primera pasada barata, el escáner localiza offsets concretos donde hay programas o archivos incrustados (por ejemplo, "has a Windows program hidden at byte 734,003,200") y los pasa a herramientas de analisis mas pesadas.
- Proteccion de estaciones de trabajo en educacion o administracion publica: un script en Python (`embedded.py`, sin dependencias) revisa directorios de descargas compartidos y marca ficheros con contenido empalmado.
- Filtrado en CDN o pasarelas de correo: integracion del modulo Node para inspeccionar adjuntos antes de su distribucion, usando la cuantizacion INT8 de 0,8 MB para minimizar el coste por peticion.
- Auditoria de integridad de archivos multimedia en repositorios: verificar que los videos almacenados contienen unicamente streams de video/audio y no codigo anadido, detectando los casos en que el modelo devuelve `unknown` por contenido spliced.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Metrica | Resultado |
|---|---|
| Ficheros AVI reconocidos | 451 de 451 (Magika original: 0) |
| Programas y archivos ocultos encontrados | 900 de 900 |
| Pesos originales modificados | ninguno |
| Divergencias FP16 frente al modelo completo (2.200 ficheros) | 0 |
| Divergencias INT8 frente al modelo completo (2.200 ficheros) | 8, ninguna en ficheros genuinos donde el modelo tenia alta confianza |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un clasificador de tipo de fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en cualquier cuantizacion; los pesos van de 0,8 MB (INT8) a 3,2 MB (FP32).
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador mediante WebAssembly/WebGPU con `onnxruntime-web`.
- Cabe en cualquier GPU de consumo, incluso en iGPU y en moviles, y tambien en CPU de un solo nucleo sin problema de memoria.
- Opciones de despliegue: `magika` (Python, version 1.0.3), `embedded.py` (Python puro sin dependencias), `onnxruntime-web` 1.31.1 en navegador y Node 20+, y `demo.html` servido con `python -m http.server`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la lectura por trozos del escáner, se espera que el coste dominante sea el I/O del fichero, no la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Deteccion de contenido oculto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pearsonkyle/magika-safety` | Clasificador de tipo de fichero + escáner | 0,8-3,2 MB (ONNX) | Si, escaneo de fichero completo | Apache 2.0 | Hugging Face |
| Magika original (Google) | Clasificador de tipo de fichero | no disponible en esta ficha | No (solo primer y ultimo 1 KB) | Apache 2.0 | Repositorio de Google / libreria `magika` |
| `file` / libmagic | Deteccion por firmas | no aplica | No | BSD-like | Sistema operativo |
| Escaneres antivirus (ClamAV, etc.) | Firmas de malware | no disponible | Parcial | GPL / propietaria | Distribuciones |

La diferencia clave frente al Magika original es la etiqueta `avi` (451 de 451 ficheros reconocidos frente a 0) y el escáner complementario. Frente a libmagic, el enfoque neuronal generaliza mejor en ficheros ofuscados, pero el autor insiste en que no sustituye a un antivirus.

## Limitaciones y advertencias

- El modelo parcheado por si solo detecta menos de la mitad de los programas ocultos; es imprescindible usar conjuntamente el escáner (`embedded.py` o `js/`).
- No es un antivirus: ni el modelo ni el escáner pueden garantizar que un video genuino este libre de exploits.
- El Magika original solo lee el primer y ultimo 1 KB; el escáner amplia la cobertura, pero no sustituye un analisis de seguridad completo.
- La cuantizacion INT8 introduce 8 divergencias frente al modelo completo en 2.200 ficheros; aunque ninguna afecta a ficheros genuinos con alta confianza, conviene usar FP16 por defecto en entornos sensibles.
- No se dispone de informacion sobre sesgos, idiomas ni evaluacion en ficheros no multimedia.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se han documentado restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es 0,0 GB (los pesos reales son de pocos MB); conviene verificar la integridad de los ficheros antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pearsonkyle/magika-safety
- Libreria `magika` (dependencia): disponible en PyPI como `magika==1.0.3`
- `onnxruntime-web`: disponible en npm como `onnxruntime-web@1.31.1`
- Demo incluida en el repositorio: `js/demo.html` (servir con `python -m http.server` dentro de `js/`)
