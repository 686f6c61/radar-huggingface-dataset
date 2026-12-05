# roboegypt/quran_asr_tarteel_tiny

## Resumen

`roboegypt/quran_asr_tarteel_tiny` es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario `roboegypt`. Por el identificador y el sufijo `tarteel` (nombre de una conocida aplicación de recitación coránica) y `tiny`, cabe inferir que se trata de un modelo compacto orientado a la transcripción de recitación del Corán, presumiblemente derivado de la familia Whisper en su variante *tiny*. El repositorio tiene un tamaño de 0,1 GB, lo que es coherente con un modelo de decodificador transformer de muy pocos parámetros (del orden de decenas de millones), y se distribuye en formato ONNX.

La relevancia de este modelo radica en su especialización: los sistemas ASR genéricos rinden mal sobre recitación coránica por el estilo prosódico (tajwid), la mezcla de árabe clásico y dialectal y la presencia de terminología religiosa poco frecuente. Un modelo pequeño especializado permite despliegue en dispositivos de bajos recursos o en el navegador vía ONNX Runtime Web.

No obstante, la información pública disponible es extremadamente escasa: la model card únicamente contiene la licencia Apache 2.0, sin descripción de arquitectura, datos de entrenamiento, métricas ni idiomas. Todos los datos que no se puedan deducir del identificador o del tamaño del repositorio se marcarán como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el sufijo `tiny` y el pipeline ASR, probablemente Whisper tiny o similar) |
| Parametros totales | no disponible (estimado en el rango de decenas de millones por el tamano del repo de 0,1 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (Whisper tiny usa ventanas de 30 s de audio, no confirmado) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; cuantizacion int8 probable pero no confirmada) |
| Idiomas soportados | no disponible (por el nombre, arabe coranico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El tag `onnx` y el tamano del repositorio (0,1 GB) apuntan a un modelo transformer encoder-decoder de tipo Whisper en su variante *tiny* (del orden de 39 millones de parametros en la version original de OpenAI), exportado a ONNX. El sufijo `tarteel` sugiere un ajuste fino sobre datos de recitacion coranica, posiblemente el dataset Tarteel Quran o similar.

No hay informacion disponible sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos, ni sobre si se aplico alguna fase de alineacion o ajuste supervisado adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el identificador del modelo.
- Especializacion probable en recitacion coranica en arabe, aunque no confirmada por el autor.
- Despliegue en entornos con ONNX Runtime (incluido navegador y dispositivos de bajos recursos), por el formato de pesos.
- No hay evidencia de soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el modelo parece monoproposito sobre arabe coranico.

## Casos de uso

- Transcripcion de recitacion coranica en aplicaciones de aprendizaje: el modelo puede convertir audio de recitacion en texto para comparar con el texto canonico y detectar errores de pronunciacion o tajwid.
- Verificacion de memorizacion (hifz): integrado en una app movil, permite al estudiante recitar y recibir retroalimentacion automatica sobre la correspondencia con el texto esperado.
- Busqueda por voz en bibliotecas de audio coranico: indexar grabaciones por versiculo recitado mediante transcripcion automatica.
- Subtitulado automatico de recitaciones en directo o grabadas para plataformas de contenido religioso.
- Despliegue en el navegador mediante ONNX Runtime Web para herramientas de recitacion sin conexion ni envio de audio a servidores.
- Prototipado rapido de pipelines ASR especializados en arabe clasico en entornos con recursos limitados (Raspberry Pi, moviles de gama baja) gracias al reducido tamano del modelo.
- Filtrado y moderacion de contenido de audio: clasificar si un audio contiene recitacion coranica frente a otro tipo de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de este tamano; en la practica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona bien en CPU. Una RTX 4090 o A100 no aportan ventaja significativa frente a una CPU para un modelo de este tamano.
- Cabe en cualquier GPU de consumo e incluso en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), con posibilidad de conversion a otros formatos si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| roboegypt/quran_asr_tarteel_tiny | no disponible (estimado decenas de millones) | no disponible | apache-2.0 | ONNX | Recitacion coranica (probable) |
| openai/whisper-tiny | ~39 M | 30 s de audio | MIT | PyTorch, ONNX (comunitario) | ASR multilingue generico |
| openai/whisper-small | ~244 M | 30 s de audio | MIT | PyTorch | ASR multilingue generico |

No se dispone de informacion sobre rendimiento comparado con estos modelos.

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento ni evaluacion; no es posible verificar la calidad del modelo sin pruebas propias.
- Riesgo elevado de alucinacion en pasajes fuera del dominio coranico, dado el caracter especializado del ajuste.
- No hay informacion sobre sesgos; un modelo entrenado solo con recitacion coranica puede degradar gravemente en arabe dialectal o en otros idiomas.
- El modelo se publica con 0 descargas y 0 likes, sin validacion de la comunidad; debe tratarse como experimental.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentacion sobre procedencia de los datos de entrenamiento impide garantizar el cumplimiento de derechos de terceros sobre el audio utilizado.
- El formato ONNX limita algunas optimizaciones disponibles en frameworks nativos; verificar la compatibilidad con la version de ONNX Runtime objetivo antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/roboegypt/quran_asr_tarteel_tiny
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
