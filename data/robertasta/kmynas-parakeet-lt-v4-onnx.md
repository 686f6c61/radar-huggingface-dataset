# RobertasTa/kmynas-parakeet-lt-v4-onnx

## Resumen

RobertasTa/kmynas-parakeet-lt-v4-onnx es una conversión a ONNX en int8 del modelo de reconocimiento automático del habla kristijonas/kmynas-parakeet-lt-v4, un ajuste fino en lituano del modelo NVIDIA parakeet-tdt-0.6b-v3 realizado por Kristijonas Jakubsonas sobre el corpus LIEPA-3. El modelo resultante reconoce voz en lituano y se distribuye empaquetado en el formato de ficheros que espera Parakeetype, un teclado con dictado por voz de código abierto.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una arquitectura propia, sino de una artefacto de despliegue. Su valor está en que permite ejecutar un ASR lituano de 600 millones de parámetros en entornos con recursos limitados gracias a la cuantización int8 y al formato ONNX, que es portable entre runtimes (ONNX Runtime, etc.) y no requiere el stack de PyTorch.

La información publicada por el autor es mínima: la model card se limita a describir el origen, la licencia, el layout de ficheros y los hashes SHA-256 de verificación. No se publican datos de entrenamiento, benchmarks ni detalles de la cuantización más allá de que es int8. Cualquier dato no documentado se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer con decodificador de duración por token, FastConformer en el encoder), heredada de nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 0,6 mil millones (600M, segun el nombre del modelo base de NVIDIA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la ventana de audio depende del runtime, no se documenta) |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner en int8 ONNX) |
| Idiomas soportados | lituano (lt) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + vocab.txt |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer RNN-T de la familia Parakeet de NVIDIA, con encoder FastConformer y decodificador TDT (token-and-duration transducer), que predice conjuntamente tokens y duraciones para acelerar la decodificación. El ajuste fino en lituano lo realizó Kristijonas Jakubsonas sobre el corpus LIEPA-3, partiendo de nvidia/parakeet-tdt-0.6b-v3. Esta conversión concreta no aporta entrenamiento nuevo: solo transforma los pesos a ONNX int8 y los organiza en el layout que consume Parakeetype.

No se documentan en la información disponible el número de horas de audio, la composición del corpus LIEPA-3, ni si hubo etapas de RLHF o ajuste adicional. La cuantización a int8 se aplicó a los tres componentes del transducer (encoder, decoder y joiner), y el autor publica los hashes SHA-256 de cada fichero para verificación de integridad, lo que es una práctica relevante para pipelines de distribución automatizada.

## Capacidades

- Reconocimiento automático del habla en lituano (transcripción de audio a texto).
- Salida de transcripciones mediante un transducer TDT, con decodificación conjunta de tokens y duraciones.
- Ejecución en formato ONNX int8, apta para runtimes ligeros sin dependencia de PyTorch.
- Integración verificada con Parakeetype: el script `devtools/package-model.sh` descarga los ficheros desde una revisión fijada y comprueba cada uno por SHA-256.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio más allá de la transcripción de voz.
- Capacidad multilingüe limitada al lituano; no se documentan otros idiomas.

## Casos de uso

- Dictado por voz en lituano en escritorio y móvil: es el caso de uso nativo del artefacto, ya que el layout de ficheros coincide con el que espera Parakeetype, un teclado con entrada por voz. El usuario habla y el modelo transcribe en local.
- Aplicaciones Android de dictado: el autor distribuye los mismos ficheros en `parakeet-lt-kmynas-int8.zip` del repositorio Android LT, por lo que se puede empaquetar el modelo en una app Android con ONNX Runtime sin convertir pesos.
- Subtitulado y transcripción de reuniones en lituano: al ser un modelo de 600M en int8, cabe en equipos de gama media y permite procesar audio por lotes en local sin enviar datos a la nube.
- Archivado y búsqueda de audio en lituano: transcripción masiva de grabaciones para indexación y búsqueda textual, con la ventaja de que el modelo es pequeño y la inferencia es barata.
- Pipelines de verificación de integridad de modelos: los hashes SHA-256 publicados permiten usar este repositorio como fuente fijada en scripts de empaquetado y CI, como hace Parakeetype.
- Prototipado de ASR en entornos sin GPU: al ser ONNX int8, se puede ejecutar en CPU con ONNX Runtime para validar flujos de transcripción antes de escalar a otros modelos.
- Investigación sobre ASR de bajos recursos: sirve como referencia de un fine-tune lituano sobre LIEPA-3 para comparar con otros sistemas en lituano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER ni comparaciones con otros sistemas, ni para el modelo base ni para esta conversión int8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 600M parámetros en int8, el peso de los ficheros ronda 1 GB en total (tamaño del repo), por lo que la memoria necesaria es del orden de 1-2 GB, aunque el autor no lo documenta.
- GPU recomendadas: no disponible. Al ser ONNX int8, está pensado para ejecución en CPU y en dispositivos móviles; no se documentan requisitos de GPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño (600M en int8), pero no hay datos publicados de rendimiento en GPU concretas.
- Opciones de despliegue: ONNX Runtime (formato nativo), Parakeetype (layout de ficheros soportado y verificado), Android LT (paquete zip con los mismos ficheros). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RobertasTa/kmynas-parakeet-lt-v4-onnx | 600M | no disponible | lt | CC BY 4.0 | ONNX int8 | Conversión de despliegue, sin benchmarks publicados |
| kristijonas/kmynas-parakeet-lt-v4 | 600M | no disponible | lt | CC BY 4.0 | no disponible | Modelo base del que deriva esta conversión |
| nvidia/parakeet-tdt-0.6b-v3 | 600M | no disponible | multilingüe (no detallado) | no disponible | no disponible | Modelo original de NVIDIA sobre el que se hizo el fine-tune |

No se dispone de datos de rendimiento comparado (WER/CER) para ninguno de los tres en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Solo reconoce lituano; no es un modelo multilingüe ni traduce.
- No hay benchmarks publicados: no se puede afirmar su calidad frente a alternativas sin evaluar WER en un conjunto propio.
- La cuantización int8 puede degradar la precisión respecto al modelo base en fp32/fp16; el autor no documenta la pérdida.
- Riesgo de alucinación en ASR: como todo transducer, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en LIEPA-3.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que conservar LICENSE.txt y NOTICE.txt, que documentan los cambios respecto al original.
- El artefacto está atado a un layout de ficheros concreto (Parakeetype); usarlo en otro runtime requiere adaptar la carga de encoder, decoder, joiner y vocab.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- No se documentan requisitos de memoria, latencia ni límites de duración de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobertasTa/kmynas-parakeet-lt-v4-onnx
- Modelo base: https://huggingface.co/kristijonas/kmynas-parakeet-lt-v4
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Parakeetype (teclado con dictado): https://github.com/theScrabi/Parakeetype
- Android LT (paquete con los mismos ficheros): https://github.com/RobertasTa/android-lt
