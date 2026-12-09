# ReportAId/medwhisper-large-v3-ita

## Resumen

MedWhisper Large ITA es un modelo de reconocimiento automatico del habla (ASR) especializado en terminologia clinica en italiano. Lo desarrolla el equipo de IA de ReportAId como una variante adaptada al dominio de OpenAI Whisper Large v3 Turbo, sobre el que se aplico un ajuste fino con LoRA. El modelo parte de los 808,9 millones de parametros del checkpoint base y mantiene la arquitectura encoder-decoder transformer propia de la familia Whisper.

El problema que aborda es la baja fidelidad de los sistemas ASR genericos ante jerga medica, abreviaturas y expresiones formulaicas del ambito sanitario italiano (por ejemplo, terminos como "Anamnesi" o "Holter delle 24 ore"). Segun la model card, en el conjunto de test retenido el modelo reduce la tasa de error de palabras (WER) del 7,9 % al 4,5 % respecto al modelo base, lo que supone una reduccion relativa del error de aproximadamente el 43 %, con las mejoras mas marcadas en vocabulario especifico de dominio.

Es relevante ahora porque la transcripcion clinica fiable es un cuello de botella para la generacion automatica de informes medicos y para la digitalizacion de consultas. El modelo se distribuye bajo licencia AGPL-3.0, esta etiquetado como compatible con endpoints y solo declara soporte para italiano, lo que lo hace util para despliegues centrados en el sistema sanitario italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con ajuste fino LoRA |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; la model card no especifica duracion maxima) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Italiano (it) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper Large v3 Turbo, un transformer encoder-decoder disenado para transcripcion de audio a texto, y se adapta mediante LoRA (Low-Rank Adaptation) sobre el checkpoint base. El ajuste se realizo sobre un corpus propietario de grabaciones sinteticas de visitas de especialidades ambulatorias en italiano, construido a partir de 800 terminos clinicos priorizados, con 7 frases de ejemplo generadas por un LLM por cada termino y validadas por el equipo clinico de ReportAId. Las frases se convirtieron a audio mediante sintesis de voz, con correcciones humanas puntuales para corregir pronunciaciones o prosodia poco natural.

El volumen de datos de entrenamiento fue de aproximadamente 57 horas en el split de entrenamiento, 6,5 horas en validacion y 3,3 horas en test. El conjunto de test es el mismo empleado para evaluar el modelo base, lo que permite una comparacion directa. No se detalla en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, ni innovaciones de decodificacion especulativa o atencion lineal. La model card recomienda normalizar y recortar el audio como preprocesamiento, dado que los modelos Whisper son propensos a alucinaciones en silencios prolongados o segmentos con baja relacion senal-ruido.

## Capacidades

- Transcripcion automatica de voz a texto en italiano, con enfasis en terminologia clinica y medica.
- Reconocimiento de jerga sanitaria, abreviaturas y expresiones formulaicas frecuentes en consultas ambulatorias italianas.
- Transcripcion fiel de terminos multipalabra poco comunes y vocabulario de dominio especifico.
- Manejo de equivalencias semanticas en cifras y fechas (por ejemplo, numeros escritos con letras frente a digitos), segun la evaluacion cualitativa descrita.
- Uso directo en sistemas de informes, transcripcion de reuniones y conversion voz a texto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la propia transcripcion.
- Capacidad multilingue limitada: solo se declara italiano.

## Casos de uso

- Transcripcion de consultas de especialidades ambulatorias: el modelo convierte grabaciones de visitas medicas en italiano en texto con mayor fidelidad en terminos clinicos que el modelo base, lo que reduce la necesidad de correccion manual posterior.
- Generacion de informes clinicos asistida: sirve como primer paso de un pipeline que transcribe la consulta y alimenta un sistema de redaccion de informes, aprovechando su mejor manejo de expresiones formulaicas como "Anamnesi" o "Holter delle 24 ore".
- Documentacion de historias clinicas electronicas (EHR): integrado en flujos de captura de voz, permite poblar campos de historia clinica con transcripciones mas exactas de sintomas, medicacion y constantes.
- Dictado medico en consulta: el profesional dicta hallazgos y el modelo transcribe en italiano con vocabulario especializado, reduciendo errores en nombres de pruebas y farmacos.
- Sistemas de voz a texto para reuniones clinicas: transcripcion de sesiones de equipo sanitario donde abunda la terminologia medica y las abreviaturas.
- Evaluacion e investigacion en ASR clinico: al compararse sobre el mismo test que el modelo base, sirve como referencia para estudiar adaptacion de dominio con LoRA en entornos sanitarios.
- Prototipos de asistentes de documentacion para hospitales italianos: el modelo puede integrarse en demos de captura de voz a texto para validar la calidad de transcripcion antes de un despliegue mayor.

## Benchmarks y rendimiento

Los resultados publicados en la model card se evaluan sobre un conjunto de test clinico retenido, el mismo usado para el modelo base.

| Metrica | Whisper Large v3 Turbo | MedWhisper Large ITA |
|---|---|---|
| WER en test clinico | 7,9 % | 4,5 % |
| % de frases con WER = 0 | 39,3 % | 55,8 % |
| % de frases (con WER > 0) juzgadas semanticamente equivalentes | 96,63 % | 97,42 % |
| WER medio en frases no equivalentes semanticamente | 14,01 % | 10,36 % |

La reduccion relativa del WER es de aproximadamente el 43 %. La evaluacion de equivalencia semantica se realizo con GPT-5 como juez, con ejemplos como "vertebra l2" frente a "vertebra l due" o "pressione 120/80" frente a "pressione centoventi su ottanta". No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 808,9 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 3,2 GB de pesos; en fp16 alrededor de 1,6 GB, mas memoria para activaciones y buffers de audio.
- GPU recomendadas: tarjetas con al menos 4-6 GB de VRAM para fp16, como RTX 3060, RTX 4060 o superiores; A100 y H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer modernas con 6 GB o mas de VRAM en fp16.
- Opciones de despliegue: transformers (libreria declarada), ademas de servidores compatibles con endpoints; no se documentan variantes GGUF para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (test clinico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedWhisper Large ITA | 808,9 M | no disponible | 4,5 % | AGPL-3.0 | Hugging Face |
| Whisper Large v3 Turbo | no disponible en la informacion | no disponible | 7,9 % | licencia de OpenAI (no detallada aqui) | Hugging Face |
| Whisper Large v3 | no disponible en la informacion | no disponible | no disponible | licencia de OpenAI (no detallada aqui) | Hugging Face |

La comparacion directa disponible se limita al modelo base Whisper Large v3 Turbo sobre el mismo test clinico. No se dispone de datos de otros modelos ASR especializados en italiano clinico en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en italiano; no se garantiza un rendimiento adecuado en otros idiomas.
- El corpus de entrenamiento es sintetico y propietario, lo que puede introducir un sesgo hacia el estilo y la prosodia de la sintesis de voz y no reflejar toda la variabilidad del habla real.
- Riesgo de alucinacion en silencios prolongados o segmentos con baja relacion senal-ruido, segun advierte la propia model card; se recomienda normalizar y recortar el audio.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; conviene revisar su compatibilidad con productos comerciales cerrados.
- La model card indica que el modelo se libera para fines de investigacion y experimentacion, aunque la etiqueta de licencia del repositorio es AGPL-3.0; existe una posible ambiguedad que debe aclararse antes de un uso en produccion.
- El conjunto de evaluacion es pequeno (3,3 horas) y especifico de visitas ambulatorias, por lo que los resultados pueden no generalizarse a otros contextos clinicos.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita opciones de despliegue ligero.
- Solo 31 descargas y 13 likes en el momento de la consulta, lo que indica una validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ReportAId/medwhisper-large-v3-ita
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Sitio de ReportAId: https://reportaid.ai/
- Articulo sobre Word Error Rate (WER): https://en.wikipedia.org/wiki/Word_error_rate
