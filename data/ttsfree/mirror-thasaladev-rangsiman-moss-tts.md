# ttsfree/mirror-thasaladev-rangsiman-moss-tts

## Resumen

`ttsfree/mirror-thasaladev-rangsiman-moss-tts` es un espejo sin modificaciones del repositorio original `thasaladev/rangsiman-moss-tts`, mantenido por TTSFree4U para garantizar la disponibilidad de los ficheros de inferencia en caso de que el repositorio de origen desaparezca o se mueva. No es un modelo entrenado por el autor del espejo: todos los derechos y la autoría corresponden a los autores originales, y el espejo no anade ninguna licencia nueva.

Se trata de un modelo de sintesis de voz (TTS) en formato ONNX con un unico fichero de pesos `model.w8.onnx` de 24.236.420 bytes (aproximadamente 23,1 MiB), lo que indica una cuantizacion a 8 bits y un modelo muy compacto, apto para inferencia en CPU o en dispositivos de baja capacidad. Segun las notas de atribucion, el modelo emplea voces sinteticas, frases de Common Voice bajo licencia CC0 y un lexico de pronunciacion en tailandes generado con TLTK (BSD-3-Clause), lo que situa el foco idiomatico en tailandes.

La relevancia de este repositorio es de caracter operativo mas que de investigacion: fija una revision concreta del origen (commit `9dc76e373d9628625aaa2f901b51bb29435a98c9`) con verificacion de integridad SHA-256, de modo que un servicio en produccion puede depender de los ficheros de forma reproducible. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en ONNX; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (un unico fichero ONNX de 24.236.420 bytes, cuantizacion int8) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, segun el nombre del fichero `model.w8.onnx` |
| Idiomas soportados | no disponible en la model card; el repositorio hace referencia a un lexico de pronunciacion en tailandes |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.w8.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (familia, capas, encoders de texto o vocoder). Lo unico verificable es que se distribuye un unico grafo ONNX cuantizado a 8 bits (`model.w8.onnx`) junto con un lexico de pronunciacion en tailandes, lo que sugiere un pipeline TTS de tipo texto a fonemas/lexico y sintesis acustica integrada en el propio grafo.

Respecto a los datos, las notas de atribucion indican que las voces son sinteticas, que las frases provienen de Common Voice bajo licencia CC0 y que el lexico se genero con TLTK (BSD-3-Clause). No se indican horas de audio, numero de hablantes, metodo de entrenamiento, ni si hubo fine-tuning o evaluacion subjetiva (MOS). El espejo fija la revision `9dc76e373d9628625aaa2f901b51bb29435a98c9` del repositorio original y verifica el fichero con SHA-256 `7f399f292a62c510b277ae85d88bab9fcd071ad0864fb11017e12f2b2930b3b4`.

## Capacidades

- Sintesis de voz (texto a audio) en tailandes, segun la referencia al lexico de pronunciacion y a las voces del modelo original.
- Inferencia via ONNX Runtime, sin necesidad de GPU.
- Modelo de muy bajo peso (23,1 MiB en disco), adecuado para entornos con restricciones de memoria.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni manejo de contexto largo.
- No consta soporte de vision ni de audio como entrada.
- No se documentan capacidades multilingues; el unico idioma con indicios claros es el tailandes.

## Casos de uso

- Lectura de textos en tailandes en aplicaciones web: el modelo se carga con ONNX Runtime en el cliente o en el servidor y convierte cadenas de texto en audio, con un peso de 23,1 MiB que facilita el despliegue sin GPU.
- Avisos y locuciones en aplicaciones de transporte o comercio: mensajes cortos generados de forma dinamica, donde el coste computacional reducido permite sintetizar bajo demanda.
- Accesibilidad en contenidos digitales: convertir articulos o mensajes en audio para usuarios con discapacidad visual en idioma tailandes, siempre que la calidad de sintesis resulte aceptable tras una evaluacion propia.
- Prototipado de asistentes conversacionales: integracion como capa TTS en un pipeline de dialogo, sustituible por un modelo mayor si la calidad no alcanza los requisitos.
- Sistemas embebidos y edge: el formato ONNX cuantizado a int8 permite ejecucion en Raspberry Pi o dispositivos similares con CPU, sin dependencia de servicios en la nube.
- Cache de audio en servicios de terceros: el repositorio actua como origen fiable y verificado por SHA-256 para que un servicio como TTSFree4U pueda regenerar voces si el repositorio original se mueve.
- Evaluacion comparativa de modelos TTS pequenos: sirve como linea base de calidad y latencia frente a alternativas como Piper o Coqui TTS en tailandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el fichero de pesos ocupa 23,1 MiB y la inferencia es viable en CPU. La memoria en tiempo de ejecucion depende del grafo ONNX y del buffer de audio, sin datos concretos proporcionados.
- GPU recomendadas: no disponibles; no se requiere GPU para el despliegue.
- GPU de consumo: cabe en cualquier GPU de consumo, e incluso en CPU, por el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/WebAssembly); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repositorio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ttsfree/mirror-thasaladev-rangsiman-moss-tts` | TTS ONNX int8 | 0,0 GB declarados; fichero de 23,1 MiB | Apache-2.0 | Hugging Face (espejo) | Revision fijada, SHA-256 verificado |
| `thasaladev/rangsiman-moss-tts` | TTS ONNX int8 | no disponible | Apache-2.0 | Hugging Face (origen) | Repositorio de origen del espejo |
| Piper (rhasspy/piper) | TTS ONNX | variable por voz | MIT en el codigo; licencias por voz | Hugging Face y GitHub | Alternativa comun para TTS ONNX en CPU; soporte limitado de tailandes no confirmado |
| Coqui TTS | TTS | variable | MPL-2.0 en el codigo; licencias por modelo | GitHub y Hugging Face | Framework generalista; no se dispone de datos comparativos con este modelo |

## Limitaciones y advertencias

- Es un espejo, no el repositorio de origen: la informacion tecnica y las actualizaciones dependen de `thasaladev/rangsiman-moss-tts`, que puede cambiar o desaparecer.
- No hay model card tecnica completa: faltan arquitectura, datos de entrenamiento, evaluaciones y guia de uso, lo que impide validar la calidad del modelo sin pruebas propias.
- El idioma principal es el tailandes; usarlo con otro idioma o mezclar idiomas puede producir pronunciacion incorrecta.
- Las voces son sinteticas y las frases de entrenamiento provienen de Common Voice CC0. Aunque la licencia del modelo es Apache-2.0, conviene revisar los terminos de las fuentes de datos antes de un uso comercial a gran escala.
- Riesgo de alucinacion acustica y artefactos en textos largos, cifras, siglas o nombres propios no cubiertos por el lexico; se recomienda dividir entradas y validar auditivamente.
- No se documentan sesgos de genero, acento o hablante; al tratarse de voces sinteticas, la variabilidad de rasgos puede ser limitada.
- Sin datos de latencia, throughput ni MOS, no conviene asumir rendimiento en produccion sin una prueba previa en el hardware objetivo.
- El repositorio no declara pipeline en Hugging Face; no puede usarse con la API de inferencia de la plataforma y requiere integracion manual con ONNX Runtime.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-thasaladev-rangsiman-moss-tts
- Repositorio de origen: https://huggingface.co/thasaladev/rangsiman-moss-tts
- Servicio que mantiene el espejo: https://ttsfree4u.vercel.app
- Revision fijada del origen: `9dc76e373d9628625aaa2f901b51bb29435a98c9`
- Licencia Apache-2.0: http://www.apache.org/licenses/
