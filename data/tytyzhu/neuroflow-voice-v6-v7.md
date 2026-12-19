# TYTYZhu/NeuroFlow-Voice-v6-v7

## Resumen

NeuroFlow-Voice v6 y v7 es un archivo de exploración de fronteras («Boundary Exploration Archive») publicado por el autor TYTYZhu dentro de la familia NeuroFlow-Voice, orientada a interfaces cerebro-computadora (BCI) intracorticales y neuroprótesis del habla. El repositorio agrupa checkpoints de PyTorch para dos variantes: v6, centrada en prosodia paralingüística volitiva y auto-reparación de deriva (*drift self-healing*), y v7, centrada en la desambiguación ortogonal entre habla manifiesta y habla interna (*inner speech*) junto con un cortafuegos de privacidad cognitiva.

El modelo resuelve el problema de convertir señal neural intracortical en voz sintetizada de forma causal y en streaming, con especial atención a pacientes con síndrome de enclaustramiento (*locked-in syndrome*) y a la protección de la privacidad de pensamientos no vocalizados. Técnicamente emplea *flow matching* (MeanFlow de dos pasos), puentes RNN-T causales y módulos residuales de prosodia, con una latencia declarada de 41,4 ms en modo S1.5 sin modelo de lenguaje.

Su relevancia radica en que documenta resultados negativos y límites fisiológicos de forma explícita (por ejemplo, el aumento de WER en v6 o el WER del 88,99 % en habla interna pura de v7), y en que el propio autor redirige el uso clínico activo hacia las variantes v5 y v5.1. El tamaño del repositorio es de 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes causales sobre un prior congelado de *flow matching* MeanFlow de 2 pasos (v5), con módulos RNN-T causales y puentes residuales de prosodia |
| Parametros totales | no disponible (el repositorio contiene checkpoints de 0,77 MB y 3,85 MB, pero no se indica el total de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para v6/v7 (la mainline v5.1 documenta INT8 Q8) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La familia se construye sobre un prior congelado de síntesis de voz de 160 hablantes con MeanFlow de dos pasos, definido en NeuroFlow-Voice-v5, al que se acoplan frontends causales de doble anclaje y módulos específicos por variante. En v6, el `VolitionalProsodyResidualBridge` (inicializado a cero) aporta entonación interrogativa, prominencia de palabra y modulación neural de tono y energía, mientras que el `CausalRNNTBridge` habilita síntesis en streaming en modo S1.5 sin modelo de lenguaje con 41,43 ms de latencia. v7 añade desacoplamiento en subespacios ortogonales entre habla manifiesta y habla interna en el mismo cerebro, más un cortafuegos de privacidad cognitiva con contraseña mental y conformidad IEC 62304.

El entrenamiento y la evaluación se realizaron de extremo a extremo en una NVIDIA L4 de 24 GB, bajo causalidad estricta de 0,0 de *lookahead* y con protocolos cronológicos y de deduplicación de texto para evitar fugas de datos. Los datos proceden de registros intracorticales de microelectrodos Utah en un único sujeto (T15) y de una parcelación de cuatro pacientes con síndrome de enclaustramiento. No se especifican el número de tokens ni la composición detallada del conjunto de entrenamiento.

## Capacidades

- Síntesis de voz en streaming a 24 kHz a partir de señal neural intracortical, con causalidad estricta de 0,0 de *lookahead*.
- Modulación de prosodia volitiva: entonación interrogativa y enunciativa (81,25 % de acierto en v6), prominencia de palabra y control de tono y energía.
- Auto-reparación de deriva (*drift self-healing*) con Sinkhorn sin prompt para desviaciones de 2025.
- Ejecución continua siempre activa (*always-on*) con tasa de falsos positivos por ventana declarada de 0,0 FWW/10m.
- Desambiguación entre habla manifiesta y habla interna mediante subespacios ortogonales (v7), con disociación anatómica entre i6v/55b y M1.
- Cortafuegos de privacidad cognitiva con contraseña mental y presupuesto de fuga de 0,0 bits.
- Reconocimiento de voz con RNN-T causal y métricas WER y PER.
- Soporte de múltiples modalidades de registro: Utah T15, ECoG de 128 canales (ALS) y ECoG vSMC de 256 canales.
- Capacidades de agente, *tool calling* y razonamiento multi-paso: no disponibles (el modelo no es un LLM de texto).

## Casos de uso

- Neuroprótesis del habla para pacientes con síndrome de enclaustramiento: el puente RNN-T causal convierte actividad intracortical en voz sintetizada con 41,43 ms de latencia, adecuado para comunicación en tiempo real donde la latencia perceptible debe ser mínima.
- Comunicación asistida con control de prosodia: el puente residual de prosodia permite generar preguntas y afirmaciones distinguibles (81,25 % de precisión en v6), útil en sistemas de comunicación aumentativa donde la entonación transmite intención.
- Protección de la privacidad cognitiva: el cortafuegos de v7 con contraseña mental y 0,0 bits de fuga permite que el sistema permanezca activo sin transcribir pensamientos no vocalizados, relevante en entornos clínicos y de investigación con datos sensibles.
- Detección de intención de habla en modo siempre activo: la tasa de 0,0 FWW/10m de v6 permite mantener el decodificador en escucha continua sin disparos falsos, aplicable a interfaces que deben permanecer disponibles sin activación manual.
- Investigación en disociación habla interna/manifiesta: la separación ortogonal de v7 entre regiones i6v/55b y M1 sirve como banco de pruebas para estudios de neurociencia del lenguaje y para diseñar decodificadores que distingan pensamiento de vocalización.
- Evaluación de generalización entre pacientes: la mainline v5.1 asociada demuestra adaptación *zero-shot* a cerebros no vistos (80,67 % PER en Bouchard GP33 y mejora de 7,54 pp de PER en Dutch sub-03 en 10 ensayos), lo que permite planificar despliegues clínicos con calibración reducida.
- Demostración en navegador con WASM: el espacio de demostración ejecuta inferencia de tres modalidades en el navegador con cuantización INT8 Q8 (13,87–13,91 MB, 2,70–3,34 ms de P50 en CPU), útil para validación rápida sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | v6 | v7 | Notas |
|---|---|---|---|
| Entonación pregunta/afirmación | 81,25 % | no disponible | v6 |
| Falsos positivos always-on | 0,0 FWW/10m | no disponible | v6 |
| WER modo S2 Whisper | 9,98 % → 17,04 % | no disponible | degradación al apilar parches de un solo sujeto |
| WER habla interna pura (125k vocabulario abierto) | no disponible | 88,99 % | limitado por SNR fisiológico |
| Fuga de privacidad cognitiva | no disponible | 0,0 bits | v7, cortafuegos con contraseña mental |
| Latencia modo S1.5 sin LM | 41,43 ms | no disponible | v6, RNN-T causal |

Datos de la mainline v5.1 asociada (no de v6/v7): PER de test en Angrick 2025 (ALS, 128 canales) de 66,22 % con alineamiento Mel-Viterbi solo en train (-10,86 pp frente a A0); PER de validación de 69,48 % con el ganador A3; adaptación zero-shot de 80,67 % PER en Bouchard GP33; compensación espacial UBM con 18 canales dispersos y 12 mm que aporta +35,59 pp de PER; paridad WER de ≤ 0,34 pp con INT8 Q8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los checkpoints de v6/v7 ocupan 0,77 MB y 3,85 MB, y el repositorio completo 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor indica que el entrenamiento y la evaluación se hicieron en NVIDIA L4 de 24 GB; para inferencia, cualquier GPU con unos pocos GB de VRAM es suficiente.
- GPU consumer: sí, cabe en tarjetas consumer como RTX 4090 o inferiores, dado el tamaño reducido de los pesos.
- Opciones de despliegue: PyTorch nativo; la mainline v5.1 incluye exportación ONNX y un espacio WASM con cuantización INT8 Q8 para ejecución en navegador. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 41,43 ms de latencia en modo S1.5 sin LM (v6); 2,70–3,34 ms de P50 en CPU con INT8 Q8 en el espacio WASM de v5.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroFlow-Voice v6/v7 (este) | no disponible | no disponible | 81,25 % entonación, 0,0 FWW/10m, 41,43 ms latencia, 88,99 % WER en habla interna | MIT | Hugging Face (TYTYZhu) |
| NeuroFlow-Voice v5 | no disponible | no disponible | Prior de 160 hablantes, MeanFlow de 2 pasos | MIT | Hugging Face (TYTYZhu) |
| NeuroFlow-Voice v5.1 Clinical iEEG | no disponible | no disponible | 66,22 % PER test en ALS 128 canales, 80,67 % PER zero-shot | MIT | Hugging Face (TYTYZhu) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor declara que v6 y v7 son exploraciones de frontera y recomienda usar v5 y v5.1 para síntesis cerebro-a-voz entre pacientes.
- Apilar parches de un solo sujeto produjo rendimientos decrecientes: en v6 el WER de Whisper en modo S2 empeoró de 9,98 % a 17,04 %.
- El habla interna pura de v7 con vocabulario abierto de 125k alcanza un 88,99 % de WER, limitado por el SNR fisiológico; no es utilizable como decodificador de habla interna en producción.
- Los datos provienen de un único sujeto (T15) más una parcelación de cuatro pacientes, por lo que la generalización a nuevos pacientes no está garantizada sin adaptación.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo de señal neural a audio, el riesgo principal es la generación de voz plausible a partir de señal ruidosa.
- La licencia MIT permite uso comercial, pero el modelo está orientado a investigación clínica y no sustituye la validación regulatoria correspondiente (el autor menciona conformidad IEC 62304 en v7, sin certificación declarada).
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de adopción externa ni de validación independiente.
- No hay información sobre cuantizaciones propias de v6/v7 ni sobre requisitos de calibración por paciente.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v6-v7
- NeuroFlow-Voice v5 (prior base): https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- NeuroFlow-Voice v5.1 Clinical iEEG (mainline clínica): https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG
- Demo WASM en el navegador: https://huggingface.co/spaces/TYTYZhu/NeuroFlow-Voice-v5-Demo
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Whitepaper 07 (v6): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/07_V6_Expressive_And_SelfHeal_Report.md
- Whitepaper 08 (v7): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/08_V7_InnerSpeech_And_Privacy_Report.md
- Whitepaper 09 (v5 baseline): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/09_V5_UniversalBrain_Clinical_iEEG_Report.md
- Whitepaper 10 (v5.1): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/10_V5_1_TimeDecoupled_MultiCohort_iEEG_Report.md
- Showcase de audio: https://innvation1.github.io/NeuroFlow-Voice/#v6-audio-demo
- Código del espacio WASM: https://github.com/INNVATION1/NeuroFlow-Voice/tree/main/hf_space_wasm_demo
