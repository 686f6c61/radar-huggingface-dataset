# VinyVan/quartznum-v0

## Resumen

QuartzNum v0 es un modelo de reconocimiento automático del habla (ASR) basado en QuartzNet 15x5 con decodificación CTC, desarrollado por VinyVan como un ajuste fino del checkpoint `RobotsMali/stt-bm-quartznet15x5-v2`. Con 18 millones de parámetros, está especializado exclusivamente en la transcripción de expresiones numéricas aisladas en bambara (código de idioma `bm`): importes hablados, números de cuenta y números de teléfono.

Su relevancia radica en que aborda un problema muy concreto y poco cubierto en ASR de bajos recursos: la captura de voz de datos numéricos en aplicaciones bancarias y de telefonía para hablantes de bambara. No pretende ser un ASR generalista, sino un componente estrecho que se integra en un pipeline junto a un normalizador de números en bambara, tal y como demuestra su uso en los proyectos `mobilebamspeech` y `mobileBAMking`.

La arquitectura es una red convolucional con convoluciones separables en tiempo y canal, un decodificador CTC a nivel de carácter y un vocabulario de caracteres en minúscula que incluye las letras bambara `ŋ`, `ɔ`, `ɛ` y `ɲ`. El checkpoint fue entrenado con NeMo 2.5.0 y se publica bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QuartzNet 15x5 (red convolucional con convoluciones separables en tiempo y canal, decodificacion CTC) |
| Parametros totales | 18 millones (18M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR sobre audio corto; no se especifica duracion maxima de audio) |
| Tipos de cuantizacion | No disponible (pesos en formato nativo NeMo; se menciona via de inferencia ONNX Runtime mediante NeMoOnnxSharp, sin detalle de cuantizacion) |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | NeMo (`.nemo`); ruta alternativa ONNX Runtime via NeMoOnnxSharp |
| Modelo base | `RobotsMali/stt-bm-quartznet15x5-v2` |
| Frecuencia de entrada | Mono, 16 kHz (preprocesado del modelo) |
| Tarea (pipeline) | Automatic speech recognition (ASR) |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

QuartzNet 15x5 es una red neuronal totalmente convolucional que emplea convoluciones separables en tiempo y canal (time-channel separable convolutions) seguidas de un decodificador CTC a nivel de caracteres, sin mecanismo de atención ni autoregresión. El modelo produce hipótesis CTC voraces (greedy) sobre un vocabulario de caracteres en minúscula que incorpora las letras propias del bambara `ŋ`, `ɔ`, `ɛ` y `ɲ`.

El entrenamiento se realizó con NeMo 2.5.0 en precisión mixta BF16, con lotes de tamaño 16, optimizador Adam a tasa de aprendizaje `5e-4` y enfriamiento coseno con 80 pasos de calentamiento. Se permitieron hasta 50 épocas con parada temprana de paciencia 15. Los clips de entrenamiento derivan de la colección de voz MobileBAMking de 588 comandos: para los comandos de transferencia se extraen por separado los audios de importe y de número de cuenta/teléfono, y las etiquetas se normalizan con `bambara-normalizer`. Este conjunto de entrenamiento recopilado por la aplicación no está publicado como dataset independiente en Hugging Face. El script de entrenamiento, la configuración y el resultado archivado están disponibles en el repositorio público `bambara-asr` (carpeta `quartznum`).

## Capacidades

- Transcripcion de expresiones numericas aisladas en bambara: importes hablados, numeros de cuenta y numeros de telefono.
- Decodificacion CTC voraz sobre vocabulario de caracteres en minuscula, incluida la ortografia bambara (`ŋ`, `ɔ`, `ɛ`, `ɲ`).
- Procesado de audio mono a 16 kHz mediante el preprocesador integrado de NeMo.
- Integracion en flujos de captura de voz para banca y telefonia (validando la salida con un parser/normalizador de numeros en bambara).
- Via de inferencia en ONNX Runtime/.NET para Android mediante NeMoOnnxSharp.
- Carga y transcripcion mediante NVIDIA NeMo (`EncDecCTCModel.from_pretrained`).
- No soporta: transcripcion de habla general en bambara, verificacion de hablante, tool calling, razonamiento, vision, ni calibracion de confianza.

## Casos de uso

- Captura de importes por voz en aplicaciones de banca movil: el modelo transcribe el importe hablado en bambara y el pipeline pasa el texto por `bambara-normalizer` para obtener el valor numerico normalizado antes de mostrarlo o confirmarlo.
- Dictado de numeros de cuenta o telefono en formularios: el usuario lee el numero y el componente lo transcribe como cadena de caracteres numericos, evitando teclados poco ergonomicos para usuarios de bajos recursos.
- Integracion en el demo `mobilebamspeech`: el modelo actua como componente de reconocimiento de numeros dentro del flujo de voz del proyecto de integracion.
- Prueba de concepto `mobileBAMking`: reconocimiento de numeros en comandos de transferencia, donde se separan los audios de importe y de cuenta/teléfono y se normalizan las etiquetas.
- Despliegue en Android con NeMoOnnxSharp: gracias a sus 18M de parametros y al repo de 0.1 GB, encaja en una via de inferencia ONNX Runtime para dispositivos moviles.
- Investigacion de ASR en lenguas de bajos recursos: sirve como referencia para estudiar el ajuste especifico de dominio sobre un modelo base de bambara (`RobotsMali/stt-bm-quartznet15x5-v2`).
- Transcripcion offline de lotes de audios numericos para validacion de un parser de numeros bambara y analisis de errores a nivel de token.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card; `verified: false`):

| Dataset | Split | Decoding | WER (%) ↓ | Test loss |
|---|---|---|---|---|
| MobileBAMking spoken-number test split (bm) | test | Greedy CTC | 17.24 | 36.29 |

Nota: el WER mide transcripcion a nivel de token, no exactitud del valor numerico de extremo a extremo. El split es pequeno, de dominio estrecho y procedente del mismo flujo de recogida que el entrenamiento, por lo que la cifra no debe generalizarse a hablantes o condiciones acusticas arbitrarias.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 18M de parametros (repo de 0.1 GB); la huella de memoria es muy reducida y cabe en tarjetas de consumo y en telefonos mediante la via ONNX Runtime.
- GPU recomendadas: no se especifican en la informacion; por tamano, funciona en CPU y en cualquier GPU de consumo (p. ej. RTX 4090) sin problema de memoria.
- Cabe en consumer GPU: si, y tambien en inferencia en dispositivo movil (Android con NeMoOnnxSharp).
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit[asr]`, `EncDecCTCModel.from_pretrained`), ONNX Runtime/.NET via NeMoOnnxSharp; llama.cpp y Ollama no aplican a este formato NeMo.
- Latencia y throughput estimados: no disponible en la informacion.
- Compatibilidad: creado con NeMo 2.5.0; en NeMo 2.7.x puede fallar la carga por el esquema estricto de decodificacion (espera `key_phrase_items_list`), con workaround publicado (ver `NVIDIA-NeMo/Speech#15658`).

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados de este modelo frente a alternativas de la misma categoria en la informacion proporcionada. Como referencia estructural, el checkpoint base del que deriva es `RobotsMali/stt-bm-quartznet15x5-v2` (mismo fabricante de familia, ASR general en bambara), y los proyectos de integracion asociados son `mobilebamspeech` y `mobileBAMking`. No se dispone de datos comparables de otros modelos ASR de bambara en esta ficha.

| Modelo | Tipo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VinyVan/quartznum-v0 | QuartzNet 15x5 CTC, dominio numerico | 18M | No disponible | CC BY 4.0 | Hugging Face / NeMo |
| RobotsMali/stt-bm-quartznet15x5-v2 | QuartzNet 15x5 CTC, bambara general (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos ASR de bambara | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Domain muy estrecho: solo numeros hablados (importes, cuentas, telefonos); las palabras y frases generales en bambara quedan fuera de su ambito previsto.
- El WER del 17,24% se obtiene en un split pequeno y de dominio estrecho procedente del mismo flujo de recogida que el entrenamiento, por lo que no es generalizable a hablantes o acustica arbitrarios.
- La exactitud puede degradarse con ruido, solapamiento de habla, dialectos, hardware de grabacion o formas numericas ausentes en el entrenamiento.
- Las cadenas largas de digitos pueden ser costosas aunque solo falle un caracter; hay que validar explicitamente el valor parseado antes de usarlo.
- El modelo no ofrece calibracion de confianza, verificacion de hablante ni controles de seguridad transaccional; no debe usarse por si solo para autorizar transacciones.
- No apto para identificar hablantes ni para transcribir habla no restringida.
- Incompatibilidad conocida entre NeMo 2.5.0 y versiones posteriores (p. ej. 2.7.x) al cargar el checkpoint; requiere el workaround documentado.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el checkpoint es investigacion y el autor desaconseja usarlo como unico componente en autorizacion de operaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/quartznum-v0
- Modelo base: https://huggingface.co/RobotsMali/stt-bm-quartznet15x5-v2
- Script de entrenamiento, configuracion y resultado archivado (carpeta `quartznum`): https://github.com/RobotsMali-AI/bambara-asr/tree/main/quartznum
- Demo de integracion `mobilebamspeech`: https://github.com/RobotsMali-AI/mobilebamspeech
- Prueba de concepto `mobileBAMking`: https://github.com/RobotsMali-AI/mobileBAMking
- Inferencia ONNX Runtime/.NET para Android (`NeMoOnnxSharp`): https://github.com/RobotsMali-AI/NeMoOnnxSharp
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
