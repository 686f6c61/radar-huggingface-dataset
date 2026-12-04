# wasi-master/omniasr-ctc-300m-waxal-orm-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-orm-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) `waxal-benchmarking/omniasr-ctc-300m-waxal-orm`, publicada por el usuario wasi-master y empaquetada específicamente para el runtime sherpa-onnx. El modelo original, entrenado por waxal-benchmarking, emplea una arquitectura CTC (Connectionist Temporal Classification) de aproximadamente 300 millones de parámetros que recibe forma de onda cruda como entrada y emite logits CTC como salida. Esta versión concreta ha sido cuantizada a int8 para su uso en la función "Offline Omnilingual" del teclado WM Keyboard.

El interés de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo nuevo: el trabajo de entrenamiento y la evaluación científica corresponden al modelo base y al artículo asociado (arXiv:2606.02375). La exportación sigue el formato estándar de sherpa-onnx para modelos Omnilingual ASR, lo que permite ejecutar reconocimiento de voz offline en dispositivos sin depender de servicios en la nube.

Con 0,4 GB de tamaño de repositorio y licencia CC-BY-4.0, el modelo está pensado para integraciones de ASR en producción ligera, especialmente en escenarios multilingües y de bajos recursos. No obstante, la información pública disponible en la model card es muy escasa: no se detallan idiomas soportados, composición del dataset ni resultados de benchmarks en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre forma de onda cruda; exportación sherpa-onnx |
| Parametros totales | aproximadamente 300 M (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización aplicada en esta exportación) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con cabecera CTC que opera directamente sobre la forma de onda de audio de entrada, sin un frontend separado de características acústicas explícito en la descripción pública. La exportación a sherpa-onnx mantiene ese contrato: entrada de waveform cruda y salida de logits CTC, lo que simplifica la integración en el runtime. Esta versión ha sido cuantizada a int8, reduciendo el peso del repositorio a 0,4 GB.

El entrenamiento fue realizado íntegramente por waxal-benchmarking y se documenta en el artículo arXiv:2606.02375. La model card original indica explícitamente qué usos están y no están previstos para el modelo, aunque esos detalles no se reproducen en la información disponible para esta ficha. No se dispone de datos sobre número de tokens de audio, composición del dataset, ni sobre si se aplicaron técnicas de ajuste fino supervisado o preferencias.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio en formato de forma de onda.
- Salida de transcripciones mediante decodificación CTC.
- Ejecución offline en el runtime sherpa-onnx, sin dependencia de API externa.
- Cuantización int8 para despliegue en dispositivos con recursos limitados.
- Orientación multilingüe (el nombre "Omnilingual" sugiere cobertura de múltiples idiomas, aunque la lista concreta no está disponible).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por voz en el teclado WM Keyboard: esta exportación se creó específicamente para la función "Offline Omnilingual" del teclado, permitiendo transcripción local sin enviar audio a servidores.
- Transcripción offline en dispositivos móviles: el formato ONNX int8 y el runtime sherpa-onnx permiten ejecutar ASR en teléfonos y equipos de bajos recursos sin conexión.
- Subtitulado local de reuniones o notas de voz: el modelo puede integrarse en aplicaciones de escritorio que transcriban audio grabado sin salir del dispositivo.
- Procesamiento por lotes de archivos de audio en pipelines internos: al ser un modelo ONNX, puede ejecutarse con sherpa-onnx en servidores para transcribir grandes volúmenes de grabaciones.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con dificultades motoras, con procesamiento local que preserva la privacidad.
- Investigación en ASR multilingüe de bajo coste: sirve como punto de partida reproducible para experimentos con el modelo base y su artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de 300 M parámetros en int8 ocupa del orden de 0,3 GB de pesos, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 3060 o superiores, aunque no se documenta compatibilidad explícita.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,4 GB) y la cuantización int8, aunque no hay confirmación oficial.
- Opciones de despliegue: sherpa-onnx (runtime nativo de esta exportación); otras opciones como vLLM, llama.cpp u Ollama no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-orm-sherpa-onnx | ~300 M | no disponible | CC-BY-4.0 | ONNX (sherpa-onnx) | Hugging Face |
| waxal-benchmarking/omniasr-ctc-300m-waxal-orm (modelo base) | ~300 M | no disponible | no disponible | no disponible | Hugging Face |
| Whisper (variantes pequeñas) | 39 M - 244 M | 30 s de audio | MIT | safetensors, GGUF, etc. | Hugging Face, OpenAI |

La comparación con Whisper es orientativa por categoría (ASR de tamaño pequeño), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card de esta exportación es mínima; los detalles sobre idiomas, dominio y limitaciones deben consultarse en el modelo base y en el artículo arXiv:2606.02375.
- La cuantización int8 puede introducir una degradación de precisión en la transcripción respecto al modelo original en punto flotante.
- No se documentan sesgos conocidos, pero al ser un modelo ASR entrenado por un tercero, puede heredar sesgos acústicos y lingüísticos del dataset original.
- Riesgo de alucinación en transcripciones: los modelos CTC pueden producir salidas incorrectas en audio ruidoso o fuera de dominio.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar la licencia del modelo base y del artículo asociado.
- No se garantiza soporte para todos los idiomas pese al nombre "Omnilingual"; la lista concreta no está disponible.
- El formato ONNX para sherpa-onnx limita la portabilidad a otros runtimes sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-orm-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-orm
- Artículo: https://arxiv.org/abs/2606.02375
