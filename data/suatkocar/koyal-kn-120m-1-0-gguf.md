# suatkocar/koyal-kn-120m-1.0-GGUF

## Resumen

Koyal Kannada 120M 1.0 (GGUF) es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) `adalat-ai/koyal-kn-120m-1.0`, desarrollado por Adalat AI y convertido por el usuario `suatkocar`. El modelo transcribe voz en kannada (código de idioma `kn`) y está pensado para ejecutarse en local, sin conexión a internet, en un Mac mediante la librería `transcribe.cpp`. La aplicación Talkzz lo utiliza para dictado.

La conversión no implica reentrenamiento: se reescriben los pesos del archivo `.nemo` original (commit `a169f0b9`) en formato GGUF y se redondean las matrices grandes a 4 bits (`Q4_K_M`), lo que produce un único archivo de 101 MB. Se omite el segundo decodificador del modelo original (CTC).

Su relevancia práctica es acotada pero concreta: ofrece transcripción de voz en kannada de bajo coste computacional y ejecutable en CPU/Apple Silicon, con licencia permisiva CC BY 4.0 y trazabilidad hacia el modelo base (un Conformer derivado de MahaDhwani de AI4Bharat, entrenado sobre 279.000 horas de voz en 22 idiomas indios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (ASR), heredada de MahaDhwani via el modelo base `adalat-ai/koyal-kn-120m-1.0` |
| Parametros totales | 119.807.110 (~120M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, ventana de audio no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Kannada (`kn`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (un unico archivo `koyal-kannada-120m-Q4_K_M.gguf`, 101 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla basado en arquitectura Conformer, cuya genealogia se documenta en la model card: Koyal comenzó como MahaDhwani, un Conformer entrenado por AI4Bharat sobre 279.000 horas de audio en 22 idiomas indios (licencia MIT). Sobre esa base se desarrolló `adalat-ai/koyal-kn-120m-1.0`, con alrededor de 120 millones de parámetros, especializado en kannada.

La contribución de esta ficha no es el entrenamiento, sino la cuantizacion y empaquetado: los números del archivo `.nemo` original se escribieron en GGUF y las matrices grandes se redondearon a 4 bits. No se entrenó nada adicional. El modelo original dispone de dos decodificadores; esta conversión conserva únicamente uno y elimina el decodificador CTC. El script de conversión está publicado en el repositorio `suatkocar/Talkzz-models` (carpeta `make`), y la ejecución requiere una pequeña adición al motor `transcribe.cpp` disponible en la carpeta `engine` del mismo repositorio.

## Capacidades

- Transcripcion de voz a texto (ASR) en kannada a partir de audio WAV, 16 kHz, mono.
- Ejecucion local y sin conexion, orientada a equipos Mac.
- Compatible con `transcribe.cpp` 0.6.0 (mas el parche del autor) mediante la CLI `transcribe-cli`.
- Modelo unico en un solo archivo GGUF de 101 MB, facil de distribuir.
- No dispone de soporte de tool calling, agentes, vision ni audio en otros idiomas.
- No se documentan capacidades multilingues: el idioma soportado es exclusivamente kannada (`kn`).

## Casos de uso

- Dictado en local en Mac: la aplicacion Talkzz lo emplea para convertir voz en texto en kannada sin depender de servicios en la nube, con un unico archivo de 101 MB.
- Transcripcion offline en entornos sin conectividad: al ejecutarse con `transcribe.cpp` sobre CPU/Apple Silicon, es adecuado para portatiles que operan en campo o con redes restringidas.
- Procesamiento por lotes de grabaciones en kannada: la CLI `transcribe-cli -m ... recording.wav` permite automatizar la transcripcion de archivos WAV 16 kHz mono en scripts.
- Integracion en aplicaciones de accesibilidad: transcripcion de voz para usuarios de kannada en escritorio, con huella de memoria reducida por la cuantizacion a 4 bits.
- Prototipado de ASR en investigación: como punto de partida reproducible (conversion publicada en GitHub) para experimentar con modelos Conformer en formato GGUF.
- Archivado y transcripcion de audio historico o entrevistas en kannada: el modelo es pequeno y ejecutable localmente, lo que permite procesar colecciones sin subir contenido sensible a terceros.
- Evaluacion comparativa de motores de inferencia: util como caso de prueba de `transcribe.cpp` frente a otros runtimes de ASR con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo original (`adalat-ai/koyal-kn-120m-1.0`) para métricas de calidad.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 101 MB en disco; la huella en memoria es del orden de cientos de MB (no se publica un valor medido).
- GPU recomendadas: no disponible. El modelo está orientado a ejecutarse en CPU/Apple Silicon con `transcribe.cpp`.
- GPU de consumo: por su tamano (~120M parámetros en Q4_K_M) es viable en cualquier GPU de consumo de memoria media o baja, aunque no se documentan pruebas oficiales.
- Opciones de despliegue: `transcribe.cpp` 0.6.0 con `transcribe-cli` (requiere la adición del autor en la carpeta `engine` del repositorio Talkzz-models). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos de audio: WAV, 16 kHz, un canal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koyal Kannada 120M 1.0 (GGUF) | 119.807.110 | No disponible | No disponible | CC BY 4.0 | GGUF, Hugging Face |
| `adalat-ai/koyal-kn-120m-1.0` (base) | ~120M | No disponible | No disponible | No disponible en la informacion proporcionada | Formato `.nemo`, Hugging Face |
| MahaDhwani Conformer (AI4Bharat) | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para realizar una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Idioma único: solo kannada (`kn`); no es adecuado para otras lenguas.
- Sesgos: no se documentan sesgos específicos, aunque el modelo procede de un corpus de 279.000 horas en 22 idiomas indios y la model card no detalla la composicion del dataset de kannada.
- Riesgo de alucinacion: no se cuantifica; en ASR el riesgo se manifiesta como transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con acentos no representados.
- Cuantizacion: las matrices grandes se redondearon a 4 bits, lo que puede degradar la precision frente al modelo `.nemo` original; no se aportan mediciones del impacto.
- Decodificador CTC eliminado: la conversion excluye el segundo decodificador del modelo base, lo que puede limitar modos de decodificacion disponibles en el original.
- Dependencia de parche: requiere `transcribe.cpp` 0.6.0 más una adición no incluida en la version oficial del motor.
- Entrada restringida: solo audio WAV de 16 kHz y un canal.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion; la model card pide conservar los créditos a Adalat AI, AI4Bharat (MahaDhwani) y Talkzz.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/suatkocar/koyal-kn-120m-1.0-GGUF
- Modelo base: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
- MahaDhwani Conformer (AI4Bharat): https://huggingface.co/ai4bharat/MahaDhwani_pretrained_conformer
- Repositorio de conversion: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Adicion al motor: https://github.com/suatkocar/Talkzz-models/tree/main/engine
- Incidencias: https://github.com/suatkocar/Talkzz-models/issues
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Talkzz: https://talkzz.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
