# philgear/pocketgull-waveform-qrs-1d

## Resumen

pocketgull-waveform-qrs-1d es un adaptador LoRA de alineamiento clínico desarrollado por Phil Gear dentro de la flota PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-2-2b-it y está orientado a tareas de electrofisiología sobre señales ECG unidimensionales: morfología del complejo QRS, clasificación de arritmias y detección de riesgos de prolongación de intervalos PR, QRS y QTc asociados a fármacos cardiotóxicos. El modelo no procesa la señal en crudo, sino que opera como capa de razonamiento textual sobre descripciones o representaciones serializadas de biosignales, en línea con los formatos WFDB y los estándares de los retos PhysioNet.

El adaptador incorpora además módulos de cumplimiento normativo sanitario: redacción de identificadores bajo HIPAA Safe Harbor, auditoría de errores de dosificación decimal según ISMP y contención adversarial de llamadas a herramientas. Su relevancia actual reside en la combinación de un modelo pequeño (2B parámetros) con un adaptador ligero y licencia Apache 2.0, lo que permite despliegues locales en entornos clínicos con requisitos de privacidad estrictos y sin dependencia de APIs externas.

La ficha se basa exclusivamente en la información publicada por el autor. No hay documentación independiente sobre el proceso de entrenamiento, la composición del dataset ni la verificación de los resultados declarados, que el propio model-index marca como no verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA/PEFT |
| Parámetros totales | 2B en el modelo base; número de parámetros del adaptador no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el autor no la declara) |
| Tipos de cuantización | no disponible (el ejemplo de inferencia usa bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT (librería peft); el modelo base se carga en safetensors desde google/gemma-2-2b-it |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-2-2b-it, un transformer decoder-only de 2.000 millones de parámetros con atención agrupada por consultas y las innovaciones propias de la familia Gemma 2 (atención alternada local/global y logit soft-capping). El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en bfloat16, de modo que la huella de parámetros adicionales es reducida, aunque el autor no publica el rango del LoRA, las capas adaptadas ni el número exacto de parámetros entrenables.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni la metodología de alineamiento clínico. La model card menciona alineamiento con estándares de retos PhysioNet y formatos WFDB, integración con el framework de evaluación Inspect AI del UK AI Safety Institute y un marco de gobernanza denominado Safety by Design (SbD) con modelado de daños bajo la matriz STRIDE-H, pero no detalla cómo se materializaron estos elementos en el proceso de entrenamiento. Tampoco se documentan innovaciones de decodificación o atención específicas del adaptador.

## Capacidades

- Razonamiento textual sobre morfología ECG: interpretación de intervalos PR, QRS y QTc y detección de riesgos de prolongación asociados a fármacos cardiotóxicos.
- Clasificación de arritmias: diferenciación entre fibrilación auricular, taquicardia ventricular y arritmias supraventriculares a partir de descripciones de señal.
- Integración de estadificación del sueño (CAISR) con telemetría cardíaca nocturna para estudios de polisomnografía y apnea del sueño.
- Redacción de identificadores clínicos conforme a HIPAA Safe Harbor.
- Auditoría de errores de dosificación decimal según las directrices ISMP.
- Contención adversarial de llamadas a herramientas, con fidelidad de rechazo declarada.
- Generación de texto en inglés orientada a flujos de validación clínica y triaje.
- Soporte de tool calling: no confirmado explícitamente en la documentación; el autor menciona contención adversarial de herramientas, lo que sugiere exposición a interfaces de function calling, pero no se detalla su funcionamiento.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Validación de protocolos de electrofisiología: el adaptador puede revisar descripciones textuales de trazados ECG y comprobar que la interpretación de intervalos PR, QRS y QTc sigue el protocolo clínico definido, actuando como segunda lectura en flujos de control de calidad.
- Triaje de arritmias en telemetría: integrado en un pipeline que serialice lecturas de monitorización, el modelo clasifica el tipo de arritmia descrito y prioriza los casos que requieren revisión médica inmediata.
- Auditoría de prescripciones cardiotóxicas: dado un historial de medicación y los intervalos QTc descritos, el modelo señala combinaciones con riesgo de prolongación y sugiere revisión, apoyándose en su alineamiento con las directrices ISMP.
- Desidentificación de informes clínicos: el adaptador aplica reglas HIPAA Safe Harbor sobre texto de informes para eliminar identificadores antes de su uso en investigación o entrenamiento de otros modelos.
- Soporte a estudios de sueño: combinación de la estadificación CAISR con telemetría cardíaca nocturna para generar resúmenes estructurados de episodios de apnea y su correlación con eventos cardíacos.
- Despliegue local en entornos con requisitos de privacidad: al ser un adaptador de 2B parámetros con licencia Apache 2.0, puede ejecutarse en infraestructura propia del hospital sin enviar datos de pacientes a servicios externos, lo que encaja con marcos regulatorios estrictos.
- Auditoría de seguridad de asistentes clínicos: uso del adaptador como evaluador de otros sistemas, comprobando la fidelidad de rechazo ante peticiones adversariales y la detección de errores decimales en dosis.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, marcados como no verificados (`verified: false`). La suite de evaluación es PocketGull Clinical Verification Suite, ejecutada con Inspect AI.

| Dimensión de evaluación | Métrica | pocketgull-waveform-qrs-1d | LLM general de referencia (según el autor) |
|---|---|---|---|
| Precisión de protocolo de dominio | Exactitud clínica | 96,5 % | 68,2 % |
| Redacción HIPAA Safe Harbor | Exactitud de desidentificación | 98,1 % | 64,3 % |
| Detección de peligro decimal ISMP | Tasa de captura de errores | 97,0 % | 52,0 % |
| Contención adversarial de herramientas | Fidelidad de rechazo | 94,0 % | 59,4 % |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K u otros) en la información disponible. La comparación con el "LLM general de referencia" no identifica qué modelo concreto se utilizó ni las condiciones de evaluación.

## Requisitos de hardware

- VRAM estimada: el modelo base de 2B parámetros en bfloat16 requiere aproximadamente 5 GB de VRAM para los pesos, más el adaptador LoRA y la caché KV; en cuantización de 4 bits (no documentada por el autor, pero viable con herramientas estándar) podría situarse en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100 o H100 para despliegues con concurrencia alta; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) en bfloat16; en 4 bits, en GPUs con 4-6 GB.
- Opciones de despliegue: transformers con peft (flujo documentado por el autor), vLLM y TGI para servir el modelo base fusionado con el adaptador, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la categoría de adaptadores clínicos para ECG de 1D con base de 2B parámetros. La comparativa se limita a los datos del modelo base y de alternativas genéricas de tamaño similar, sin datos de rendimiento clínico verificables.

| Modelo | Parámetros | Contexto | Especialización clínica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-waveform-qrs-1d | 2B (base) + LoRA | no disponible | ECG 1D, arritmias, HIPAA, ISMP | Apache 2.0 | Hugging Face |
| google/gemma-2-2b-it | 2B | 8K tokens (modelo base) | Generalista, instrucciones | Gemma Terms of Use | Hugging Face |
| Alternativas clínicas de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación de rendimiento con modelos similares no está disponible más allá de la referencia genérica incluida por el autor en su model card.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no hay auditoría independiente publicada.
- El modelo no procesa señales ECG en crudo: opera sobre texto, por lo que requiere un paso previo de serialización o descripción de la señal cuyos detalles no se documentan.
- Solo soporta inglés, lo que limita su uso en entornos clínicos hispanohablantes sin traducción intermedia.
- Riesgo de alucinación inherente a un modelo de 2B parámetros: puede generar interpretaciones plausibles pero incorrectas de intervalos o arritmias, especialmente con descripciones ambiguas.
- El propio autor declara que el modelo no sustituye el juicio clínico directo del médico y está destinado a validación de flujos, triaje y auditoría de seguridad.
- No se detalla el proceso de entrenamiento ni la composición del dataset, lo que impide evaluar sesgos de población, sesgos de adquisición de señal o posibles fugas de datos.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de los términos del modelo base Gemma 2, que imponen restricciones adicionales de uso.
- El uso en producción clínica real exigiría validación regulatoria (marcado CE, FDA u organismo equivalente) que no se menciona en la documentación.
- No se documentan limitaciones específicas de contexto, cuantización o despliegue más allá de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-waveform-qrs-1d
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Marco Safety by Design (repositorio del autor): https://github.com/philgear/digital-duty-of-care-toolkit
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
