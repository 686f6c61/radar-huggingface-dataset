# NilEneb/ukde-translator-models

## Resumen

El repositorio `NilEneb/ukde-translator-models` no es un modelo entrenado de forma original, sino un paquete de modelos empaquetados y cuantizados para alimentar una aplicacion Android de traduccion offline entre ucraniano y aleman (`Nileneb/ukde-translator`, licencia GPL-3.0). El autor, NilEneb, publica en un unico repositorio de 1,3 GB los artefactos necesarios para traduccion de texto, reconocimiento de voz, sintesis de voz, deteccion de actividad de voz y OCR, todos ellos ejecutables en el dispositivo sin conexion a internet.

La pieza central de traduccion automatica es una conversion a CTranslate2 en int8 de los modelos OPUS-MT `Helsinki-NLP/opus-mt-tc-big-zle-de` y `opus-mt-tc-big-de-zle`, desarrollados por el grupo de Jorg Tiedemann. El reconocimiento de voz se resuelve con `nvidia/parakeet-tdt-0.6b-v3` exportado a ONNX int8 mediante sherpa-onnx, mientras que la sintesis de voz emplea voces Piper (`uk_UA-ukrainian_tts-medium` y `de_DE-thorsten-medium`) bajo licencia CC0. Se completa el conjunto con Silero VAD (MIT) y los datos de Tesseract `ukr` y `deu` (Apache-2.0).

El interes del paquete es practico: demuestra como componer un pipeline multilingue completo (ASR, MT, TTS, OCR y VAD) con modelos abiertos y cuantizados para entornos sin conectividad, un escenario relevante en contextos humanitarios, sanitarios o de campo. La licencia del bundle es CC-BY-4.0, aunque cada componente conserva su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MT OPUS-MT), Conformer/RNN-T (Parakeet-TDT ASR), VITS (Piper TTS), red neuronal ligera (Silero VAD), LSTM+CNN (Tesseract OCR) |
| Parametros totales | No disponible por componente (bundle de 1,3 GB); Parakeet-TDT es 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (CTranslate2 para MT; ONNX int8 para ASR) |
| Idiomas soportados | Ucraniano (uk) y aleman (de) |
| Licencia | CC-BY-4.0 (bundle); componentes con licencias propias (CC-BY-4.0, CC0, MIT, Apache-2.0) |
| Formato de pesos | CTranslate2 (MT), ONNX (ASR, VAD, TTS via sherpa-onnx), tessdata (OCR) |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: reempaqueta y cuantiza modelos existentes. La traduccion usa la familia OPUS-MT, basada en arquitectura Transformer con atencion multi-cabeza estandar, entrenada por Helsinki-NLP sobre corpus OPUS. La variante `tc-big` corresponde a modelos de mayor capacidad del proyecto OPUS-MT, y el autor solo aplica conversion de formato a CTranslate2 y cuantizacion int8 para reducir el peso y acelerar la inferencia en CPU movil.

El ASR descansa en Parakeet-TDT 0.6B v3 de NVIDIA NeMo, un modelo de reconocimiento de voz con arquitectura RNN-Transducer y decodificacion TDT (Token-and-Duration Transducer), exportado a ONNX int8 por sherpa-onnx. La sintesis de voz usa voces Piper de tipo VITS, exportadas tambien a sherpa-onnx. El VAD es Silero, una red neuronal ligera especializada en deteccion de actividad vocal. No hay informacion sobre datos de entrenamiento propios ni sobre procesos de RLHF/DPO, ya que el autor no entrena.

## Capacidades

- Traduccion de texto bidireccional ucraniano-aleman y aleman-ucraniano mediante OPUS-MT.
- Reconocimiento automatico de voz en ucraniano y aleman con Parakeet-TDT (0,6B parametros).
- Sintesis de voz en ucraniano (voz `ukrainian_tts-medium`) y aleman (`thorsten-medium`).
- Deteccion de actividad de voz (VAD) para segmentar audio antes del ASR.
- OCR de documentos en ucraniano y aleman con Tesseract (tessdata_fast).
- Funcionamiento completamente offline tras la descarga inicial del bundle.
- Verificacion de integridad de cada archivo mediante SHA-256 contra `manifest.json`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de traduccion, no un LLM generativo.

## Casos de uso

- Comunicacion sanitaria en campo: el pipeline ASR + MT + TTS permite a personal sanitario mantener conversaciones con pacientes ucranianos o alemanes sin conexion, usando el VAD para turnos de palabra y la sintesis para la respuesta hablada.
- Traduccion de documentos medicos escaneados: el OCR de Tesseract extrae texto de informes en ucraniano o aleman y el modelo OPUS-MT lo traduce, util en entornos con conectividad limitada.
- Atencion a refugiados y desplazados: la app puede instalarse una vez y funcionar en zonas sin red, cubriendo la combinacion ucraniano-aleman frecuente en contextos de acogida en Alemania.
- Uso en dispositivos Android de gama media: la cuantizacion int8 y el formato CTranslate2/ONNX permiten ejecutar el pipeline en CPU movil sin GPU dedicada.
- Traduccion de rotulacion y senalizacion: con OCR y traduccion de texto se pueden interpretar carteles o formularios en ambos idiomas.
- Integracion en aplicaciones de terceros: al ser un bundle con manifiesto y licencia CC-BY-4.0, otros desarrolladores pueden reutilizar los artefactos en sus propias apps offline respetando la atribucion.
- Formacion o asistencia linguistica: la combinacion TTS + MT permite practicar pronunciacion o generar audio traducido para material didactico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas BLEU, WER ni latencias; solo indica que los modelos son conversiones cuantizadas de OPUS-MT y Parakeet-TDT, cuyos rendimientos originales pueden consultarse en las model cards de origen.

## Requisitos de hardware

- Inferencia en CPU movil (Android): el bundle esta disenado para ejecutarse en dispositivo; el tamaño de 1,3 GB condiciona el almacenamiento, no la VRAM.
- VRAM estimada: no aplica para el caso de uso previsto (CPU); no disponible para despliegue en GPU.
- GPU recomendadas: no disponibles; el pipeline no esta pensado para GPU.
- Cabe en GPU consumer: tecnicamente si (los modelos son pequenos), pero el autor no documenta despliegue en GPU.
- Opciones de despliegue: CTranslate2 (MT), sherpa-onnx (ASR, TTS, VAD) y Tesseract (OCR); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ukde-translator-models (este bundle) | No disponible (bundle 1,3 GB); ASR 0,6B | No disponible | uk, de | CC-BY-4.0 (bundle) | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-zle-de | No disponible | No disponible | zle (familia eslava) a de | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | No disponible | Multiples (incluye uk, de) | CC-BY-4.0 | Hugging Face |
| Piper voices (uk_UA, de_DE) | No disponible | No aplica | uk, de | CC0 | Hugging Face / GitHub |

La comparativa directa con otros bundles offline es limitada porque este repositorio agrega varios modelos; las alternativas reales son los modelos originales por separado o pipelines propios con Whisper + NLLB + Piper.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier limitacion de OPUS-MT, Parakeet-TDT, Piper o Tesseract se hereda directamente.
- Cobertura linguistica restringida a ucraniano y aleman; no soporta otras lenguas.
- OPUS-MT puede producir traducciones literales o fallos en terminologia especializada (medica, legal, tecnica).
- El ASR Parakeet-TDT puede degradarse con ruido de fondo, acentos marcados o audio de baja calidad.
- Riesgo de alucinacion en traduccion: el MT puede inventar contenido en frases ambiguas o muy cortas.
- El OCR con tessdata_fast prioriza velocidad sobre precision; documentos complejos o de baja resolucion pueden dar errores.
- La licencia CC-BY-4.0 exige atribucion; cada componente tiene su propia licencia (CC0, MIT, Apache-2.0) que debe respetarse por separado.
- El bundle tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- El repositorio se creo y actualizo en diciembre de 2026, con una unica revision; no hay historial de mantenimiento.
- La app asociada es GPL-3.0, lo que puede condicionar la redistribucion si se integra en productos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NilEneb/ukde-translator-models
- App Android: https://github.com/Nileneb/ukde-translator
- OPUS-MT uk-de: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-de
- OPUS-MT de-uk: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-de-zle
- Parakeet-TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Referencia OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la informacion proporcionada.
