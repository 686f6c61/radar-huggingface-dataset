# TYTYZhu/NeuroFlow-Voice-v6-v7

## Resumen

NeuroFlow-Voice v6 y v7 son dos variantes de una misma familia de modelos de neuroprótesis del habla desarrollada por TYTYZhu (repositorio INNVATION1), diseñadas para decodificar señales intracorticales en audio sintetizado a 24 kHz. El modelo aborda el problema de la síntesis de voz a partir de actividad neuronal en pacientes con síndrome de enclaustramiento (locked-in syndrome), y la v6 añade control prosódico volitivo y auto-reparación frente a deriva de sesión, mientras que la v7 introduce desenredo ortogonal entre habla abierta e inner speech con una pasarela de privacidad cognitiva. La relevancia actual reside en que ambas variantes operan en modo causal estricto (0.0 lookahead) y sobre un prior congelado de 160 hablantes, lo que las hace desplegables en streaming de baja latencia.

Arquitectónicamente, la familia combina un prior 2-Step MeanFlow con frontends causales de doble ancla, un puente RNN-T causal para síntesis sin LM externo y módulos LoRA de adaptación por sesión. La v6 se centra en prosodia paralingüística volitiva (entonación interrogativa, prominencia léxica) y auto-curación de deriva temporal; la v7 añade un decodificador de contraseña mental y un desenredo de subespacios para separar habla manifiesta de habla interna. El repositorio ocupa 0.2 GB e incluye checkpoints PyTorch, 19 archivos WAV de demostración y telemetría JSON de evaluación.

La licencia es MIT, el idioma declarado es inglés y el pipeline es audio-to-audio. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K), sino métricas específicas de neuroprótesis (correlación de energía, voicing, pitch, WER de Whisper y PER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prior 2-Step MeanFlow congelado + frontends causales de doble ancla + puente RNN-T causal + LoRA Sinkhorn por sesión + puente residual de prosodia + rescorer Transformer causal (v6) + read-in ortogonal y pasarela de contraseña mental (v7) |
| Parametros totales | no disponible (checkpoints individuales entre 0.77 MB y 109.83 MB; repo total 193.62 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming causal continuo, sin ventana declarada en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La familia se construye sobre el prior congelado `NeuroFlow-Voice-v5`, un modelo 2-Step MeanFlow entrenado con 160 hablantes, al que se acoplan frontends causales de doble ancla. La v6 incorpora un `VolitionalProsodyResidualBridge` inicializado a cero que modula pitch y energía neuronales para entonación interrogativa y prominencia léxica, un `CausalRNNTBridge` que habilita síntesis streaming en modo S1.5 sin LM externo (41.43 ms E2E P50, 1.425 ms por paso en CPU de un núcleo) y un `CausalTransformerWordRescorer` de 19.61 MB para rescoring de lattice Top-K en modo S2-v6. La auto-reparación de deriva se implementa mediante `SinkhornLoRASessionReadIn` centrado y 105 guardarraíles de rollback InfoMax, operando en modo Test-Then-Adapt sin etiquetas supervisadas.

La v7 añade un `OrthogonalIntentReadIn` y un modelo T15 adaptado para transferencia open-vocabulary de habla manifiesta a habla interna pura (109.83 MB), junto con un `CausalMentalPasswordGate` de 57.01 MB que actúa como firewall de privacidad cognitiva con contraseña mental ("chitty chitty bang bang"), 0.0-bit de fuga bloqueada y 3.55 ms P50 en CPU. Todo el entrenamiento y evaluación se realizó en una NVIDIA L4 (24 GB) bajo streaming causal estricto de 0.0 lookahead y firewalls cronológicos con deduplicación de texto para evitar fugas. No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de las sesiones intracorticales referenciadas (t15_day193, t15_day195, t15_day482, sesiones de 2025).

## Capacidades

- Síntesis de voz a partir de señales intracorticales en streaming causal continuo a 24 kHz.
- Control prosódico volitivo: entonación interrogativa frente a declarativa (81.25% de precisión a nivel de forma de onda) y prominencia léxica (30.56% de precisión en energía de pico).
- Modo S1.5 sin LM externo con 41.43 ms E2E P50 y WER de Whisper del 46.54%.
- Modo S2-v6 expresivo con rescoring por Transformer causal: 6.03% WER de texto comprometido y 17.04% WER de voz sintetizada.
- Auto-reparación de deriva de sesión sin etiquetas (Test-Then-Adapt), con convergencia de PER de 66.69% a 56.65% en sesiones de 2025.
- Stream continuo always-on de 5.80 minutos sin segmentar con 0.0 falsos positivos en reposo (según telemetría citada).
- Habla interna (inner speech) open-vocabulary en v7, con desenredo ortogonal respecto al habla manifiesta.
- Pasarela de privacidad cognitiva mediante contraseña mental con 0.0-bit de fuga bloqueada.
- No se declaran capacidades de tool calling, function calling, agentes multi-paso ni visión.

## Casos de uso

- Restauración de comunicación en síndrome de enclaustramiento: el modelo decodifica actividad intracortical en voz sintetizada a 24 kHz en streaming causal, permitiendo a pacientes sin control motor generar habla inteligible con latencia P50 de 41.43 ms en modo S1.5.
- Prótesis de voz con prosodia natural: el puente residual de prosodia permite generar preguntas con entonación ascendente (81.25% de precisión) y enfatizar palabras clave, mejorando la inteligibilidad percibida frente a síntesis monótona.
- Comunicación con privacidad cognitiva: la pasarela de contraseña mental de la v7 bloquea la síntesis de habla interna no autorizada, adecuada para entornos donde el usuario necesita decidir cuándo se emite su pensamiento.
- Adaptación a deriva de electrodo a lo largo del tiempo: el mecanismo de auto-reparación Sinkhorn LoRA permite recalibrar el modelo en sesiones nuevas sin etiquetas supervisadas, reduciendo el PER en 10.04 puntos en sesiones con deriva severa.
- Investigación en neurociencia del habla: la separación ortogonal entre habla manifiesta e interna de la v7 permite estudiar la representación cortical del lenguaje interno con transferencia open-vocabulary.
- Despliegue en hardware modesto: los checkpoints pequeños (0.77 MB a 109.83 MB) y la inferencia en CPU de un núcleo (1.425 ms por paso) permiten ejecutar el sistema en estaciones clínicas sin GPU dedicada.
- Evaluación clínica multi-paciente: la v7 incluye escalado a 4 pacientes con parálisis clínica y desglose de parcelación cortical HCP de 15 arrays, útil para protocolos de validación en ensayos con neuroprótesis.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Referencia |
|---|---|---|
| brain2voice t15_day195, mean 20d r | 0.5577 | Baseline oficial Nature 2025 (36 trials) |
| energy_c0 r | 0.9249 | V6-M1 |
| voicing r | 0.8368 | V6-M1 |
| pitch r | 0.6682 | V6-M1 |
| hf_cepstra_4_10 r | 0.5287 | V6-M1 |
| Entonación interrogativa vs. declarativa (t15_day482) | 81.25% | V6-M2, 48 trials |
| Prominencia léxica (energía de pico) | 30.56% | V6-M2, 36 trials |
| Modo S1.5 sin LM: paso CPU / E2E P50 / WER Whisper | 1.425 ms / 41.43 ms / 46.54% | V6-M3 (-18.63 pp vs. v5 S1: 65.17%) |
| Modo S2-v6: WER texto / WER Whisper / HF Flux | 6.03% / 17.04% / 0.8389 | V6-M3 |
| Auto-reparación deriva 2025 (t15.2025.03.14) | 66.69% → 56.65% PER (-10.04 pp) | V6-M4, sin etiquetas |
| Auto-reparación macro 5 sesiones | 54.76% → 54.23% PER | V6-M4 |
| Stream continuo 5.80 min | 0.0 falsos positivos en reposo | V6-M5 |
| Transferencia overt → inner speech (v7) | -10.24 pp PER vs. from-scratch | V7 |
| Pasarela de contraseña mental (v7) | 0.0-bit de fuga bloqueada, 3.55 ms CPU P50 | V7 |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el entrenamiento y evaluación se realizaron en una NVIDIA L4 de 24 GB, por lo que la inferencia cabe holgadamente en ese perfil.
- GPU recomendadas: NVIDIA L4 (24 GB) como referencia de desarrollo; cualquier GPU con al menos 24 GB debería ser suficiente dado el tamaño del repo (193.62 MB de checkpoints).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y superiores, dado el reducido tamaño de los checkpoints; no confirmado en la información disponible.
- Inferencia en CPU: el puente RNN-T opera a 1.425 ms por paso en un solo núcleo; la pasarela de contraseña mental a 3.55 ms P50 en CPU.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo audio-to-audio.
- Latencia y throughput: E2E P50 de 41.43 ms en modo S1.5; streaming causal continuo de 5.80 minutos demostrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroFlow-Voice v6 | no disponible (checkpoints 0.77–19.61 MB) | streaming causal continuo | WER Whisper 46.54% (S1.5), 17.04% (S2-v6); 81.25% entonación | MIT | Hugging Face |
| NeuroFlow-Voice v7 | no disponible (checkpoints 57.01–109.83 MB) | streaming causal continuo | -10.24 pp PER vs. from-scratch en inner speech | MIT | Hugging Face |
| NeuroFlow-Voice v5 (base prior) | no disponible | streaming causal | WER Whisper 65.17% (S1) | MIT | Hugging Face |
| Modelos comparables de neuroprótesis del habla (p. ej., Willett et al. 2023, Metzger et al. 2023) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

La información proporcionada no incluye comparativas directas con otros modelos de neuroprótesis del habla más allá de la referencia al baseline oficial Nature 2025 y a la versión v5 de la propia familia.

## Limitaciones y advertencias

- El modelo está entrenado y validado sobre señales intracorticales de un conjunto reducido de pacientes (referencias a t15 y escalado a 4 pacientes en v7); la generalización a otras cohortes, implantes o configuraciones de arrays no está demostrada.
- El idioma declarado es únicamente inglés; no hay soporte multilingüe documentado.
- El WER de Whisper en modo S1.5 sin LM es del 46.54%, elevado para aplicaciones de comunicación crítica; el modo S2-v6 mejora a 17.04% pero requiere el rescorer Transformer.
- La auto-reparación de deriva reduce el PER pero no lo elimina (54.23% macro en 5 sesiones de 2025), por lo que la calidad puede degradarse con el tiempo tras el implante.
- La privacidad cognitiva depende de una contraseña mental concreta ("chitty chitty bang bang"); la robustez frente a ataques adversariales o variaciones individuales de la firma neural no se detalla en la información disponible.
- Riesgo de alucinación y de síntesis no intencionada: la telemetría reporta 0.0 falsos positivos en un stream de 5.80 minutos, pero no se documentan pruebas de estrés más largas.
- Licencia MIT permite uso comercial, pero el contexto clínico exige cumplimiento regulatorio (la v7 referencia IEC 62304) que no se detalla.
- No se especifican tipos de cuantización ni formato GGUF, lo que limita el despliegue en entornos sin PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v6-v7
- Modelo base v5: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- Demo en vivo (Space WASM): https://huggingface.co/spaces/TYTYZhu/NeuroFlow-Voice-v5-Demo
- Showcase de audio: https://innvation1.github.io/NeuroFlow-Voice/#v6-audio-demo
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Monorepo de investigación BCI: https://github.com/INNVATION1/BCI-Research
- Whitepaper v6: https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/07_V6_Expressive_And_SelfHeal_Report.md
- Whitepaper v7: https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/08_V7_InnerSpeech_And_Privacy_Report.md
