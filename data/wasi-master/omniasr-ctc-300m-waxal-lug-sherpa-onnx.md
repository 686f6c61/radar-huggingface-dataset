# wasi-master/omniasr-ctc-300m-waxal-lug-sherpa-onnx

## Resumen

`omniasr-ctc-300m-waxal-lug-sherpa-onnx` es una exportación en formato ONNX del modelo `waxal-benchmarking/omniasr-ctc-300m-waxal-lug`, un sistema de reconocimiento automático del habla (ASR) de 300 millones de parámetros basado en CTC. El autor de esta conversión es `wasi-master`, que lo ha adaptado al formato y las convenciones de exportación de sherpa-onnx y lo ha cuantizado a int8 para su uso en la aplicación WM Keyboard (función Offline Omnilingual). El entrenamiento original corresponde a `waxal-benchmarking`, documentado en el paper arXiv:2606.02375.

El modelo resuelve el problema de la transcripción de voz a texto en entornos sin conexión, con un consumo de recursos reducido gracias a su tamaño moderado y a la cuantización int8. Su integración con sherpa-onnx lo hace desplegable en dispositivos de borde y aplicaciones de teclado, y el sufijo `lug` del identificador sugiere que el modelo base está orientado a una lengua concreta del conjunto Waxal (probablemente luganda), aunque la model card no lo confirma explícitamente.

La relevancia actual radica en la combinación de un modelo ASR compacto con un runtime de inferencia ligero y un formato de pesos portable. No obstante, la información publicada en la model card es mínima: no se detallan los idiomas soportados, los datos de entrenamiento ni los resultados de benchmarks, por lo que esta ficha indica "no disponible" en todos los campos que no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (según el nombre del modelo y el tipo de exportación; detalles no disponibles) |
| Parametros totales | 300 M (según el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización aplicada en la exportación a ONNX) |
| Idiomas soportados | no disponible (el sufijo `lug` sugiere luganda, sin confirmación en la model card) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con decodificación CTC, tal como indica su nombre (`omniasr-ctc-300m`) y la descripción de la exportación: la entrada es la forma de onda cruda (raw waveform) y la salida son los logits CTC. Esta exportación concreta sigue el procedimiento estándar de sherpa-onnx para modelos Omnilingual ASR, lo que implica que el grafo ONNX incluye el frontend de extracción de características y el encoder con la cabeza CTC, de modo que el runtime recibe audio directamente sin necesidad de un extractor de features externo.

El entrenamiento original fue realizado íntegramente por `waxal-benchmarking` y se documenta en el paper arXiv:2606.02375. La model card no proporciona detalles sobre el número de tokens de audio, la composición del dataset, el uso de técnicas de ajuste fino supervisado o de optimización por preferencias, ni innovaciones técnicas adicionales. El modelo se ha cuantizado a int8 para reducir el tamaño y el coste computacional en inferencia, manteniendo presumiblemente una degradación de precisión limitada, aunque no se publican métricas que lo cuantifiquen.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio en forma de onda cruda, con salida de logits CTC.
- Transcripción offline: el modelo está diseñado para ejecutarse sin conexión a red, según su uso en la función Offline Omnilingual de WM Keyboard.
- Inferencia ligera mediante sherpa-onnx, con pesos ONNX cuantizados a int8.
- Capacidades multilingües: no disponible; el identificador sugiere una lengua concreta (luganda), pero no se confirma.
- Soporte de tool calling / function calling: no disponible (no es una capacidad propia de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio generativo): no disponible.

## Casos de uso

- Dictado por voz en teclados móviles: el modelo se integra en WM Keyboard como motor de reconocimiento offline, transcribiendo el habla del usuario sin enviar audio a servidores externos y con un consumo de memoria reducido gracias a la cuantización int8.
- Transcripción de reuniones y notas de voz en local: al ejecutarse sobre sherpa-onnx, puede desplegarse en portátiles y dispositivos de escritorio para convertir grabaciones en texto sin depender de servicios en la nube.
- Subtitulado automático de vídeo en tiempo casi real: un modelo de 300 M parámetros en int8 permite inferencia de baja latencia en CPU, adecuada para generar subtítulos en grabaciones o emisiones con requisitos moderados de precisión.
- Asistentes de voz embebidos: la combinación de ONNX y sherpa-onnx facilita la integración en aplicaciones de escritorio y sistemas empotrados que necesitan reconocimiento de comandos o dictado sin conexión.
- Procesamiento por lotes de archivos de audio: el modelo puede utilizarse en pipelines de transcripción masiva donde el coste por hora de audio es un factor crítico, aprovechando su reducido tamaño frente a modelos ASR de mayor escala.
- Aplicaciones de accesibilidad: transcripción de voz a texto para personas con dificultades motoras o auditivas en entornos sin conectividad, donde un modelo local y ligero es preferible a soluciones cloud.
- Investigación en lenguas de bajos recursos: al derivar del conjunto Waxal, el modelo puede servir como punto de partida para experimentos de ASR en lenguas africanas, siempre que se verifique la lengua concreta cubierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 300 M parámetros en int8, el peso de los pesos ronda los 0,3 GB, y el repo ocupa 0,4 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder ejecutarlo con holgura, aunque no se publican requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, dado el tamaño del modelo cuantizado; no confirmado por el autor.
- Opciones de despliegue: sherpa-onnx (runtime principal y único documentado); al ser un modelo ONNX, podría ejecutarse con otros runtimes compatibles con ONNX, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-lug-sherpa-onnx | 300 M | no disponible | CC BY 4.0 | ONNX int8 | Exportación sherpa-onnx para uso offline |
| Modelo base omniasr-ctc-300m-waxal-lug | 300 M | no disponible | no disponible en esta ficha | safetensors (presumiblemente) | Entrenamiento original de waxal-benchmarking |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (por ejemplo, Whisper small o modelos ASR compactos de otros autores), ya que no se han publicado métricas de rendimiento ni especificaciones detalladas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta la composición del dataset de entrenamiento ni posibles sesgos demográficos o lingüísticos.
- Riesgo de alucinación: inherente a los modelos CTC en condiciones de audio ruidoso o fuera de dominio; no se publican tasas de error ni evaluaciones al respecto.
- Limitaciones de contexto o idioma: la cobertura lingüística no está confirmada; el sufijo `lug` apunta a luganda, pero la model card no lo especifica, por lo que no debe asumirse soporte multilingüe.
- Restricciones de licencia: CC BY 4.0 permite uso comercial y modificaciones con atribución; es necesario citar al autor original y conservar el aviso de licencia.
- Caveats para producción: la model card remite a la del modelo base para conocer qué usos están y no están previstos; la cuantización int8 puede degradar la precisión respecto al modelo original, aunque no se cuantifica esa pérdida; el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La exportación es específica de sherpa-onnx; su uso fuera de ese runtime no está documentado ni garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-lug-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-lug
- Paper de referencia: https://arxiv.org/abs/2606.02375
