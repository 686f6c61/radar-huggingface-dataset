# ngesa254/TinyASR-Swahili-SafariNjema-E1

## Resumen

SafariNjema E1 (`ngesa254/TinyASR-Swahili-SafariNjema-E1`) es un checkpoint experimental de reconocimiento automatico del habla (ASR) para kiswahili, desarrollado por Ngesa Marvin dentro del proyecto SafariNjema y afinado a partir de los pesos base de `TelegramMessenger/TinyASR`. El objetivo es ofrecer transcripcion de voz offline-first para lenguas africanas en dispositivos con recursos muy limitados: el modelo ocupa 36,81 MB en exportacion INT4 y declara 66.530.913 parametros, lo que lo situa en la categoria de modelos desplegables en movil o entornos sin GPU.

La arquitectura es Zapformer v10 combinada con TDT (Token-and-Duration Transducer), con un vocabulario de 2.080 tokens y entrenamiento sobre `DigitalUmuganda/Afrivoice_Swahili`. Se trata de un "E1 Smoke Test": unicamente 20 pasos de optimizador sobre cortes de desarrollo, sin metrica de WER o CER publicada. Es relevante como referencia temprana de una linea de trabajo de ASR ligero para kiswahili, pero no como modelo listo para produccion.

La pieza practica mas util del repositorio es la medicion de rendimiento en CPU (Colab, no telefono): con 1 hilo procesa 7,1 minutos de audio en 1,03 s de carga y alcanza un RTF de 0,1224 con 140 MB de RAM pico reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 + TDT (Token-and-Duration Transducer) |
| Parametros totales | 66.530.913 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (exportacion de runtime) |
| Idiomas soportados | sw (kiswahili); slot de idioma en runtime: `sq` |
| Licencia | no disponible |
| Formato de pesos | `.tzf.gz` (runtime tinyasr) + `silero_vad.onnx.gz` para VAD |
| Vocabulario | 2.080 tokens |
| Tamano comprimido | 36,81 MB |
| SHA-256 | `cda85e5d312b713f3f931f5b743d35120d7a49affa0a4a919782b72a9cfc0049` |
| Libreria | tinyasr (requiere `tinyasr==0.2.0`) |
| Modelo base | TelegramMessenger/TinyASR |
| Dataset | DigitalUmuganda/Afrivoice_Swahili (CC BY 4.0 segun el proveedor) |

## Arquitectura y entrenamiento

El modelo emplea Zapformer v10 junto con una cabeza TDT, un esquema de decodificacion tipo transducer que predice simultaneamente tokens y duraciones, lo que reduce el coste de decodificacion frente a CTC o attention encoder-decoder clasico en entornos de baja latencia. Los pesos parten de `TelegramMessenger/TinyASR` y se afinan mediante un finetune sobre el corpus `DigitalUmuganda/Afrivoice_Swahili`.

El entrenamiento documentado es deliberadamente minimo: 20 pasos de optimizador sobre cortes de desarrollo, etiquetado por el autor como "smoke test" de ingenieria y no como experimento de precision independiente. No se declara numero de tokens de entrenamiento, composicion detallada del dataset, ni uso de RLHF o DPO. La evaluacion con FLEURS esta prevista para la fase E2 y posteriores, no para este checkpoint. El repositorio incluye `TRAINING_PROVENANCE.json`, `LICENSE` y `LICENSE-SILERO` para trazabilidad, aunque la licencia del modelo en la ficha de Hugging Face aparece como no disponible.

## Capacidades

- Transcripcion de voz a texto en kiswahili (`automatic-speech-recognition`, pipeline `automatic-speech-recognition`).
- Deteccion de actividad de voz integrada mediante Silero VAD (`silero_vad.onnx.gz`), necesaria para segmentar audio antes de transcribir.
- Ejecucion totalmente offline (`offline=True` en la API de `tinyasr`).
- Control de hilos en inferencia (`threads=1`, `2`, `4`) para ajustar latencia y consumo de memoria.
- Exportacion cuantizada a INT4 con un tamano de 36,81 MB.
- Soporte de un unico idioma: kiswahili (etiqueta `sw`), aunque el slot de idioma en runtime es `sq`.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, timestamps por palabra, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion offline en dispositivos sin conectividad: el modelo se ejecuta con `offline=True` y 36,81 MB de pesos, por lo que puede integrarse en aplicaciones de campo donde no hay red ni GPU.
- Procesamiento por lotes en CPU de bajo coste: con un RTF de 0,1224 a 1 hilo, un servidor modesto puede transcribir varias horas de audio kiswahili en minutos sin acelerador.
- Preprocesado de corpus de voz para proyectos de datos abiertos: transcripcion preliminar de grabaciones en kiswahili antes de revision humana, aprovechando el VAD incluido para recortar silencios.
- Prototipado de interfaces de voz en kiswahili: validar el flujo completo (captura, VAD, transcripcion) sobre `tinyasr==0.2.0` antes de invertir en un modelo mayor.
- Filtrado y busqueda de archivo de audio: indexar grabaciones historicas o entrevistas en kiswahili para busqueda por texto, con revision humana obligatoria en resultados sensibles.
- Base para experimentos de ASR en lenguas africanas: el checkpoint sirve como punto de partida reproducible (SHA-256 publicado, procedencia documentada) para comparar tecnicas de cuantizacion INT4 o estrategias de afinetune.
- Evaluacion comparativa de runtimes ligeros: los datos de hilos, tiempo de carga, RTF y RAM pico permiten calibrar despliegues en entornos con restricciones de memoria (140-196 MB reportados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (WER, CER) en la informacion disponible. El autor indica explicitamente que no reclama ninguna cifra de WER ni CER.

Unica medicion publicada: benchmark de CPU en Colab (no en telefono).

| Hilos | Clips | Audio (min) | Carga (s) | x tiempo real | RTF | RAM pico (MB reportada) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 7,1 | 1,03 | 8,2 | 0,1224 | 140 |
| 2 | 20 | 7,1 | 0,64 | 8,4 | 0,1189 | 157 |
| 4 | 20 | 7,1 | 0,63 | 7,2 | 0,1381 | 196 |

## Requisitos de hardware

- Memoria: la tabla del autor reporta 140 MB de RAM pico con 1 hilo, 157 MB con 2 y 196 MB con 4; los pesos comprimidos ocupan 36,81 MB.
- VRAM: no disponible. No se documenta despliegue en GPU; el benchmark disponible es exclusivamente CPU.
- GPU recomendadas: no disponible. El modelo esta disenado para CPU y ejecucion on-device.
- GPU de consumo: no aplica segun la informacion publicada; cabe en cualquier CPU moderna por su huella de memoria (por debajo de 200 MB).
- Movil: el autor declara que no se hace ninguna afirmacion de rendimiento en Android ni iOS.
- Despliegue: libreria `tinyasr==0.2.0` en Python compatible, con `hf_hub_download` para descargar los ficheros `.tzf.gz` y `silero_vad.onnx.gz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,1189 a 0,1224 con 1-2 hilos (aproximadamente 8,2-8,4 veces mas rapido que tiempo real en Colab); el rendimiento empeora ligeramente a 4 hilos (RTF 0,1381).

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible; la model card no incluye comparativas con otros sistemas ASR.

| Modelo | Parametros | Contexto / tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-Swahili-SafariNjema-E1 | 66.530.913 | 36,81 MB (INT4) | RTF 0,1189-0,1381 en CPU; sin WER/CER | no disponible | Hugging Face (ngesa254) |
| TelegramMessenger/TinyASR (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros ASR para kiswahili | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental: solo 20 pasos de optimizador; el propio autor lo califica de "smoke test" y "no production-ready".
- Sin metrica de precision: no hay WER ni CER publicados, por lo que no se puede estimar su calidad real de transcripcion.
- Dominios no validados: los dominios de AfriVoice con prompt de imagen no establecen precision en conversacion, audio con ruido, cambio de codigo (code-switching) ni uso movil.
- Revision humana obligatoria en usos de alto riesgo (ambito sanitario, legal, financiero o administrativo).
- Licencia no disponible en la ficha de Hugging Face: antes de cualquier uso comercial hay que revisar `LICENSE`, `LICENSE-SILERO` y las condiciones del dataset `DigitalUmuganda/Afrivoice_Swahili` (declarado CC BY 4.0 por el proveedor) y las licencias de los pesos originales de `TelegramMessenger/TinyASR`.
- Silero VAD tiene su propia licencia (`LICENSE-SILERO`), separada de la del modelo.
- Unico idioma admitido: kiswahili; el slot de idioma de runtime es `sq`, lo que exige pasar `language="sq"` en la API y puede inducir a confusion.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamano de repo de 0,0 GB reportado: disponibilidad y mantenimiento no garantizados.
- Posible riesgo de alucinacion o transcripciones erroneas en audio ruidoso o fuera de dominio; no hay datos que cuantifiquen este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngesa254/TinyASR-Swahili-SafariNjema-E1
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de afinado: https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Swahili
- Dataset de evaluacion previsto (E2+): https://huggingface.co/datasets/google/fleurs
- Repositorio y documentacion adicional: no disponible
