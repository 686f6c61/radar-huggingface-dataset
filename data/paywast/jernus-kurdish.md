# paywast/jernus-kurdish

## Resumen

Jêrnûs (ژێرنووس, "el oído kurdo") es un modelo de reconocimiento automático del habla (ASR) para kurdo central (sorani, código `ckb`), distribuido en formato ONNX y cuantizado a 4 bits para su uso en dispositivos móviles. Lo publica el usuario `paywast` como artefacto de inferencia para la aplicación Android homónima, que descarga el fichero una sola vez y ejecuta el reconocimiento localmente en el teléfono, sin conexión a servidores externos.

El modelo no es un entrenamiento original: deriva de `RawaHazhar/sorani-asr` (licencia MIT), a su vez construido sobre w2v-BERT 2.0 de Meta (MIT). El trabajo de `paywast` consiste en la conversión a ONNX y en la cuantización de las matrices a 4 bits mediante `MatMulNBits` con bloques de 128, reduciendo el peso de 2,4 GB a 330 MB. Según la model card, la tasa de error de palabras (WER) en 44 frases del conjunto de desarrollo de FLEURS pasa de 24,0 % a 24,3 % tras la cuantización, sin modelo de lenguaje.

Su relevancia radica en que el kurdo sorani es un idioma con recursos limitados en tecnologías del habla, y este paquete ofrece una vía práctica de ASR en el dispositivo con un coste de memoria compatible con móviles de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (transformer con atención relativa), cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana por segmento no especificada) |
| Tipos de cuantizacion | 4 bits (`MatMulNBits`, bloques de 128) sobre ONNX |
| Idiomas soportados | kurdo central / sorani (`ckb`) |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es w2v-BERT 2.0 de Meta, un encoder transformer auto-supervisado para audio que combina predicción contrastiva y enmascarada, con atención de posiciones relativas. Sobre él se añade una cabeza de clasificación CTC para transcripción. La conversión a ONNX reescribe los filtros de anchura uno y tres como matrices y sustituye el cálculo de posiciones relativas en la atención por una búsqueda en tabla, manteniendo los resultados equivalentes según el autor.

El entrenamiento original de `RawaHazhar/sorani-asr` utilizó Common Voice (CC0) y FLEURS (CC BY 4.0). No se dispone de datos sobre número de tokens, composición exacta del dataset ni si hubo ajuste fino con RLHF o DPO; en un modelo ASR CTC estos mecanismos no son habituales. La innovación destacable del paquete es la cuantización a 4 bits con `MatMulNBits`, que permite ejecutar el encoder en ONNX Runtime 1.22 o superior con una huella de memoria reducida.

## Capacidades

- Transcripción de voz a texto en kurdo central (sorani) a partir de audio de 16 kHz.
- Extracción de características mediante `SeamlessM4TFeatureExtractor`: 80 bandas mel, dos tramas combinadas, entrada `[1, time, 160]`.
- Salida de log-probabilidades `[1, moments, 78]`, una por cada 40 ms, con vocabulario de 78 símbolos (75 es el token en blanco y 73 el espacio).
- Decodificación CTC, sin modelo de lenguaje integrado.
- Ejecución local en dispositivo mediante ONNX Runtime, sin dependencia de red tras la descarga.
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo puramente acústico de transcripción.

## Casos de uso

- Dictado en Android sin conexión: la app Jêrnûs carga el ONNX una vez y transcribe voz en el propio teléfono, útil en zonas con conectividad intermitente o para proteger la privacidad del audio.
- Subtitulado de grabaciones en kurdo sorani: procesar ficheros de audio de 16 kHz y obtener transcripciones con marcas temporales implícitas cada 40 ms a partir de la salida CTC.
- Indexación y búsqueda de archivos de audio: transcribir entrevistas, podcasts o notas de voz en sorani para hacerlos buscables por texto.
- Documentación de reuniones y clases: capturar audio en dispositivos de gama media y generar actas en kurdo central, aprovechando el bajo consumo de memoria de la versión cuantizada.
- Investigación lingüística y corpus: generar transcripciones preliminares de grabaciones en sorani para anotación posterior, con la advertencia de revisar los errores del 24 % de WER.
- Integración en pipelines de accesibilidad: añadir subtítulos automáticos a vídeos en kurdo central en entornos con recursos de GPU limitados, ejecutando el modelo en CPU mediante ONNX Runtime.

## Benchmarks y rendimiento

| Metrica | Antes de cuantizar | Despues de cuantizar (4 bits) |
|---|---|---|
| WER en 44 frases de FLEURS dev (sin LM) | 24,0 % | 24,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 330 MB de pesos en la versión de 4 bits, más el estado de activaciones y el runtime de ONNX; el original sin cuantizar ocupa 2,4 GB.
- GPU recomendadas: no disponible; el diseño está orientado a ejecución en CPU móvil mediante ONNX Runtime 1.22 o superior.
- Cabe en GPU de consumo y en móviles de gama media gracias a la cuantización a 4 bits; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime (versión 1.22 o superior) en Android y otros entornos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paywast/jernus-kurdish | no disponible | no aplica (ASR) | WER 24,3 % en FLEURS dev (44 frases) | MIT | Hugging Face, ONNX 4 bits |
| RawaHazhar/sorani-asr | no disponible | no aplica (ASR) | WER 24,0 % en FLEURS dev (44 frases) | MIT | Hugging Face, pesos originales (2,4 GB) |
| w2v-BERT 2.0 (Meta) | no disponible | no aplica (encoder de audio) | no disponible para sorani sin ajuste | MIT | Hugging Face |

No se dispone de datos de otros modelos ASR específicos para kurdo sorani en la información proporcionada.

## Limitaciones y advertencias

- La tasa de error de palabras del 24,3 % en FLEURS indica un margen de error considerable; las transcripciones requieren revisión humana en usos sensibles.
- No incorpora modelo de lenguaje, por lo que no corrige errores gramaticales ni contextuales durante la decodificación.
- Solo cubre kurdo central (sorani); no se ha validado para kurdo kurmanji ni para otros dialectos.
- La cuantización a 4 bits introduce una degradación leve (0,3 puntos de WER en la muestra evaluada), pero no se han publicado evaluaciones en dominios distintos de FLEURS.
- Licencia MIT en el modelo y en sus bases (w2v-BERT 2.0 y sorani-asr), lo que permite uso comercial; los datos de entrenamiento originales incluyen Common Voice (CC0) y FLEURS (CC BY 4.0), cuyas condiciones de atribución deben respetarse.
- El modelo está pensado para audio de 16 kHz con el extractor `SeamlessM4TFeatureExtractor`; otras frecuencias o extractores pueden degradar el rendimiento.
- No se han publicado datos de sesgos, latencia ni comportamiento en audio con ruido o acentos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/paywast/jernus-kurdish
- Modelo base: https://huggingface.co/RawaHazhar/sorani-asr
- w2v-BERT 2.0 de Meta: https://huggingface.co/facebook/w2v-bert-2.0
