# StargateAfrica/Ukuzola-0.24B

## Resumen

Ukuzola-0.24B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, especializado en las lenguas nguni de Sudáfrica: zulú (isiZulu), xhosa (isiXhosa), ndebele (isiNdebele) y suazi (siswati). Se trata de la variante nguni del modelo de entrada de la familia Ukuzola y está construido sobre OpenAI Whisper Small, lo que le confiere una arquitectura transformer encoder-decoder con aproximadamente 244 millones de parámetros (de ahí la denominación 0.24B).

El modelo aborda un problema de infrarepresentación: las lenguas nguni, pese a contar con decenas de millones de hablantes (15 millones de zulú, 10 millones de xhosa, 2 millones de suazi y 1 millón de ndebele), disponen de muy pocos recursos de reconocimiento del habla adaptados a acentos y patrones locales. Ukuzola-0.24B se presenta como una base para la investigación académica y la evaluación comparativa de ASR en estas lenguas.

La relevancia actual del modelo radica en su enfoque en acentos sudafricanos y en la publicación de benchmarks propios (Mzansi Voice 100 y Mzansi Lekker Voice 100) que documentan mejoras sustanciales de WER frente al modelo control `openai/whisper-small`. Su licencia Apache 2.0 y su formato GGML lo hacen accesible para experimentación en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~244 millones (0.24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper Small, 30 s por segmento) |
| Tipos de cuantizacion | no disponible (distribucion en GGML) |
| Idiomas soportados | Zulú (zu), xhosa (xh), ndebele (nr), suazi (ss) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-Ukuzola-0.24B.bin`); repo de 7,3 GB |

## Arquitectura y entrenamiento

Ukuzola-0.24B parte de OpenAI Whisper Small, un transformer encoder-decoder diseñado para transcripción de audio con ventanas de 30 segundos y decodificación autoregresiva. El modelo hereda el pipeline de ASR de Whisper y se ha adaptado específicamente a las cuatro lenguas nguni, con énfasis en acentos y variantes de habla de Sudáfrica.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como fine-tuning supervisado, RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de la adaptación del modelo base. La información disponible se limita a la evaluación comparativa frente a `openai/whisper-small` sobre dos conjuntos de 100 enunciados por lengua.

## Capacidades

- Reconocimiento automático del habla en zulú, xhosa, ndebele y suazi.
- Transcripción de audio con segmentación por ventanas de 30 segundos (herencia de Whisper).
- Soporte multilingüe restringido a las cuatro lenguas nguni.
- Compatibilidad con `pywhispercpp` para inferencia en CPU mediante el formato GGML.
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Investigación académica en ASR para lenguas bantúes: el modelo sirve como punto de partida para estudios comparativos de reconocimiento del habla en zulú, xhosa, ndebele y suazi, con benchmarks publicados que permiten medir avances frente a Whisper Small.
- Evaluación de acentos regionales sudafricanos: los conjuntos Mzansi Voice 100 y Mzansi Lekker Voice 100 permiten analizar el rendimiento diferencial por acento y variedad dialectal.
- Desarrollo de tecnologías del habla para comunidades infrarrepresentadas: puede integrarse en prototipos de transcripción para servicios públicos o educativos en Sudáfrica, siempre en fase de investigación.
- Transcripción de audio en entornos con recursos limitados: al distribuirse en GGML y ejecutarse con `pywhispercpp`, es viable en CPU sin GPU dedicada, lo que facilita su uso en laboratorios académicos con hardware modesto.
- Análisis de variación lingüística: la comparación de WER entre los dos benchmarks permite estudiar cómo afectan las diferencias de acento y calidad de grabación al reconocimiento.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y sobre Whisper Small, puede servir como inicialización para modelos más especializados o para ampliar cobertura a otras lenguas nguni.

## Benchmarks y rendimiento

Los resultados publicados comparan `ggml-Ukuzola-0.24B.bin` (test) frente a `openai/whisper-small` (control) con decodificación ASR simple; menor WER es mejor. Cada benchmark contiene 100 enunciados por lengua.

**Mzansi Voice 100** (dataset: `StargateAfrica/mzansi_voice_100`)

| Idioma | Enunciados | WER control | WER test | Δ test-control |
|---|---:|---:|---:|---:|
| nr | 100 | 5,091 | 0,069 | -5,022 |
| ss | 100 | 5,297 | 0,075 | -5,222 |
| xh | 100 | 6,295 | 0,035 | -6,259 |
| zu | 100 | 2,766 | 0,192 | -2,574 |

**Mzansi Lekker Voice 100** (dataset: `StargateAfrica/mzansi_lekker_voice_100`)

| Idioma | Enunciados | WER control | WER test | Δ test-control |
|---|---:|---:|---:|---:|
| nr | 100 | 5,091 | 0,069 | -5,022 |
| ss | 100 | 5,297 | 0,075 | -5,222 |
| xh | 100 | 3,680 | 0,522 | -3,159 |
| zu | 100 | 3,251 | 0,274 | -2,978 |

Las cifras de WER del modelo test son notablemente bajas (0,035–0,522), lo que sugiere una evaluación sobre conjuntos muy controlados o de dominio restringido; deben interpretarse con cautela hasta disponer de validación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo de ~244M de parámetros en GGML, la huella de memoria es reducida y cabe en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con unos pocos GB de VRAM sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna (RTX 3060 o superior), aunque no se documenta explícitamente.
- Opciones de despliegue: `pywhispercpp` (documentado en la model card); al ser compatible con Whisper, cabría esperar soporte en llama.cpp/whisper.cpp, si bien no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ukuzola-0.24B | ~244M | 30 s/segmento (Whisper Small) | zu, xh, nr, ss | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244M | 30 s/segmento | multilingüe (99 idiomas) | MIT | Hugging Face / OpenAI |
| Whisper Small fine-tuned genérico | ~244M | 30 s/segmento | variable | variable | Hugging Face |

Frente a `openai/whisper-small`, Ukuzola-0.24B reduce el WER de forma drástica en los dos benchmarks publicados para las cuatro lenguas nguni, a costa de restringir su cobertura lingüística a esas cuatro lenguas. No se dispone de comparativas con otros modelos específicos para lenguas nguni en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento puede variar según acento, dialecto, velocidad de habla, ruido de fondo y calidad de grabación (advertencia explícita de la model card).
- Los benchmarks publicados usan 100 enunciados por lengua y decodificación simple; el WER extremadamente bajo del modelo test sugiere posibles sesgos de evaluación y requiere validación independiente.
- Riesgo de alucinación en transcripciones con audio ruidoso o fuera de dominio, comportamiento heredado de Whisper.
- Cobertura lingüística limitada a zulú, xhosa, ndebele y suazi; no apto para otras lenguas sin ajuste.
- Uso comercial: la model card indica que requiere autorización separada bajo la licencia aplicable, pese a figurar como Apache 2.0; conviene contactar con contact@stargateafrica.org antes de un despliegue comercial.
- Orientado a investigación y uso académico; no se documentan garantías de robustez para producción.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-0.24B
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- PyWhisperCPP: https://github.com/absadiki/pywhispercpp
- Contacto del autor: contact@stargateafrica.org
