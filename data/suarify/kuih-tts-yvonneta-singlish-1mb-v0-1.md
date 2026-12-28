# Suarify/kuih-tts-yvonneta-singlish-1mb-v0.1

## Resumen

Kuih TTS Yvonetta Singlish 1MB v0.1 es un modelo de sintesis de voz (text-to-speech) de apenas 1 MB en formato ONNX int8, desarrollado por Suarify, que genera una voz femenina capaz de alternar entre Singlish (ingles de Singapur), malayo, mandarin y tamil romanizado dentro de una misma locucion. El modelo resuelve el problema del code-switching en TTS: la mayoria de los sistemas de voz estan entrenados para un unico idioma y degradan la pronunciacion o cambian de voz cuando el texto mezcla idiomas, algo frecuente en el sudeste asiatico.

Su relevancia radica en el despliegue: con 985.965 bytes y una unica salida a 24 kHz mono, funciona en CPU y en navegador mediante el runtime JavaScript de suarify/kuih-tts, sin necesidad de GPU ni de token de Hugging Face. Es un modelo destilado (student) a partir de una voz de referencia clonada, pensado para entornos con recursos muy limitados.

La informacion disponible no detalla la arquitectura interna ni el numero de parametros, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo destilado tipo student, exportado a ONNX) |
| Parametros totales | No disponible (peso del fichero ONNX int8: 985.965 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto generativo) |
| Tipos de cuantizacion | int8 (formato ONNX incluido en el repo) |
| Idiomas soportados | Ingles (Singlish), malayo (Manglish), mandarin, tamil romanizado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero `kuih-tts-yvonneta-singlish-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento

La model card no publica la arquitectura interna del modelo. Lo que si indica es el proceso de construccion: se clono una voz de referencia sobre lineas en ingles de Singapur, malayo, mandarin y tamil romanizado, y a partir de esos clips se entreno un modelo student pequeno. El resultado se exporto a ONNX con cuantizacion int8, en una unica voz identificada como `yvonneta`. La salida es audio mono a 24 kHz.

No se han publicado datos sobre el numero de horas de audio, la composicion del dataset, el numero de pasos de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma habitual en TTS). Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion concretos. El tamil se aprendio a partir de texto romanizado, y la propia model card advierte de que el guion tamil se convierte a forma romanizada antes de la lectura, con perdida de matices foneticos.

## Capacidades

- Sintesis de voz femenina con identidad concreta (voz `yvonneta`).
- Code-switching dentro de una misma locucion entre Singlish, malayo, mandarin y tamil romanizado.
- Salida de audio a 24 kHz mono.
- Ejecucion en CPU y en navegador mediante el runtime JavaScript, y en Python mediante el runtime correspondiente.
- Descarga anonima: no requiere token ni inicio de sesion en Hugging Face.
- Soporte de tres tamanos alternativos (1MB, 1MB Fast y 9MB) con la misma voz.

No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generacion de codigo, vision ni audio de entrada. Es exclusivamente un modelo de conversion texto a voz.

## Casos de uso

- Locucion de menus y avisos en comercios de Singapur y Malasia: el modelo lee frases que mezclan ingles, malayo y mandarin sin cambiar de voz, algo habitual en carteles y avisos reales de la region.
- Demos web interactivas en navegador: al ejecutarse en CPU y estar disponible el runtime JavaScript, se puede integrar la sintesis en una pagina sin backend ni GPU.
- Dispositivos embebidos y cajas de voz low-cost: el fichero de 985.965 bytes cabe en memoria de microcontroladores con espacio limitado y evita servicios en la nube.
- Prototipado rapido de asistentes de voz multilingues: sirve para validar dialogos con code-switching antes de invertir en modelos de mayor tamano.
- Accesibilidad en aplicaciones para la comunidad de Singapur: lectura en voz alta de contenido que mezcla idiomas para usuarios con discapacidad visual o de lectura.
- Agentes conversacionales offline: al no requerir conexion ni autenticacion, puede acompañar a asistentes locales que priorizan la privacidad y el funcionamiento sin red.
- Evaluacion comparativa de tamanos: los tres ficheros (1MB Fast, 1MB, 9MB) permiten elegir un equilibrio entre latencia y calidad segun el caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card indica explicitamente que la calidad de este tamano aun no se ha medido.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecucion en CPU. El fichero ocupa 985.965 bytes en int8.
- GPU recomendadas: no se requieren; cualquier GPU es superflua.
- Cabe en consumer GPU: si, aunque no es necesario; tambien en entornos sin GPU (CPU, Telefono, navegador).
- Opciones de despliegue: runtime JavaScript de suarify/kuih-tts (con demo en navegador), runtime Python de suarify/kuih-tts-py, y cualquier motor capaz de ejecutar ONNX.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| Kuih TTS Yvonetta 1MB v0.1 | 985.965 bytes (int8) | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 |
| Kuih TTS Yvonetta 1MB Fast 0.1 | 987.322 bytes (int8) | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 |
| Kuih TTS Yvonetta 9MB v0.1 | 9.270.946 bytes | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 |

Las dos primeras filas son los hermanos del mismo autor y permiten comparar tamano y velocidad; el 9MB es la variante de mayor capacidad. No se dispone de comparativas con otros sistemas TTS multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- El tamil es el idioma mas debil y no ha sido revisado por un hablante nativo; aprendido desde texto romanizado, el paso de guion tamil a romanizacion pierde diferencias de sonido.
- Algunas jergas y nombres propios pueden pronunciarse de forma incorrecta.
- La calidad de este tamano no se ha medido; no hay benchmark publico que la respalde.
- El modelo solo dispone de una voz, por lo que no sirve para aplicaciones que requieran multiples locutores.
- No hay warranty: la licencia Apache-2.0 se aplica a pesos y codigo, pero el autor declara que el modelo se entrega AS IS sin garantia ni responsabilidad.
- La dependencia del runtime externo (kuih-tts o kuih-tts-py) obliga a verificar el mantenimiento de esos repositorios antes de ponerlo en produccion.
- Repositorio con 0 descargas y 1 like en el momento de la ficha: senal de modelo muy nuevo y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-v0.1
- Hermano 1MB Fast: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.1
- Hermano 9MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1
- Runtime JavaScript y demo de navegador: https://github.com/suarify/kuih-tts
- Runtime Python: https://github.com/suarify/kuih-tts-py
