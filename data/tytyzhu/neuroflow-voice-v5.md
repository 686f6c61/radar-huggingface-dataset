# TYTYZhu/NeuroFlow-Voice-v5

## Resumen

NeuroFlow-Voice-v5 es un modelo de decodificación neuronal del habla (brain-to-speech) desarrollado por TYTYZhu, orientado a interfaces cerebro-computadora (BCI). Su componente principal es una fundación de voz de 160 hablantes entrenada sobre LibriTTS-R (100 horas) que mapea una interfaz de fonemas y prosodia (SAPPI, 45 dimensiones) a espectrogramas Mel de 24 kHz mediante un esquema MeanFlow de dos pasos (NFE=2). Sobre esta base se construyen frontends causales para señales neuronales (ECoG y sEEG) y puentes de prosodia que permiten síntesis de voz en tiempo real a partir de actividad cerebral.

El modelo destaca por su arquitectura de doble reloj causal, sin fuga de información futura, y por su capacidad de cambio de voz sin reentrenamiento. Se distribuye con artefactos ONNX Q8 listos para inferencia en navegador mediante ONNX Runtime Web (WASM SIMD), lo que permite ejecución en cliente con coste cero de servidor. La versión v5.1 añade destilación de un modelo fundacional de "Universal Brain" de Meta FAIR (113.000 horas) hacia estudiantes causales de 13,87–13,91 MB en INT8.

La relevancia actual radica en su enfoque de despliegue práctico: checkpoints pequeños, latencia de milisegundos en CPU mononúcleo (2,70–3,34 ms P50) y licencia MIT, lo que facilita la investigación reproducible en decodificación del habla para pacientes con ELA u otras condiciones que afectan la comunicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeanFlow (flow matching) con frontend causal dual-clock (B2V25 100 Hz + B2T25 50 Hz) y puentes de prosodia (CausalSAPPIProsodyPredictor + CausalWordLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 Q8 (ONNX), pesos PyTorch en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX (Q8) |

## Arquitectura y entrenamiento

El modelo combina una fundación de voz de 160 hablantes con hidden=512 entrenada sobre LibriTTS-R (100 horas) mediante MeanFlow, un esquema de flow matching que permite generar espectrogramas Mel de 24 kHz con solo dos evaluaciones de función (NFE=2, ruta 0 → 0,55 → 1,0) y refinamiento de ráfagas consonánticas. El frontend neuronal es estrictamente causal, con dos relojes (B2V25 a 100 Hz y B2T25 a 50 Hz) y cero solapamiento de prompt entre dos anclas cronológicas (prospective_day195 y prospective_2025_drift).

Sobre esta base se añaden dos puentes: el Modo S2, con un predictor de prosodia causal entre palabras y un LM de palabras con prefix-trie de 3 capas en streaming; y el Modo S1-Dense, con LoRA gated de residuo acotado y un pacer disártrico refractario de 0,0 ms de lookahead. La versión v5.1 destila el modelo Universal Brain de Meta FAIR (113.000 horas, solo split train) en estudiantes causales INT8 de 13,87–13,91 MB con latencia P50 de 2,70–3,34 ms en CPU mononúcleo, sin reentrenar la fundación de voz.

## Capacidades

- Decodificación neuronal a voz: convierte señales ECoG y sEEG en audio sintetizado en tiempo real.
- Síntesis de voz multi-hablante: 160 voces con cambio de hablante sin reentrenamiento.
- Inferencia causal estricta: cero fuga de información futura (verificado 4/4 con 0,000000 de fuga).
- Ejecución en navegador: artefactos ONNX Q8 para ONNX Runtime Web con WASM SIMD.
- Streaming de audio: latencia E2E de 48,0 ms en WASM para Utah Microelectrode (256 canales).
- Puentes de prosodia y LM de palabras en streaming con prefix-trie.
- Pacer disártrico con 0,0 ms de lookahead para habla con disartria.
- Soporte multilingüe: solo inglés.
- No se documenta tool calling, function calling ni capacidades de agente.

## Casos de uso

- Comunicación asistida para pacientes con ELA: el modelo decodifica señales ECoG de 128 canales y sintetiza voz en tiempo real, con un pacer disártrico que gestiona pausas y ritmo sin lookahead, adecuado para usuarios con habla degradada.
- Prótesis de voz en navegador sin servidor: al distribuirse como ONNX Q8 ejecutable con ONNX Runtime Web (WASM SIMD), permite demos clínicas en cliente con coste cero de infraestructura y latencia de 48 ms E2E.
- Investigación en BCI con reproducibilidad: checkpoints INT8 de ~14 MB y licencia MIT facilitan la replicación de experimentos de decodificación del habla en entornos académicos con recursos limitados.
- Cambio de voz personalizado sin reentrenamiento: la fundación de 160 hablantes permite seleccionar la voz del paciente o una voz de reemplazo en tiempo de inferencia, útil en rehabilitación y pruebas clínicas.
- Evaluación de generalización entre sujetos: el modelo B1 con 12 cerebros en 3D-MNI transfiere a 3 cerebros no vistos en 5,2–5,5 s, aplicable a estudios de transferencia zero-shot en nuevos pacientes.
- Compensación espacial con electrodos dispersos: con 18 canales dispersos a 12 mm se obtiene una ganancia de +35,59 pp en PER frente a configuración densa, útil en implantes de menor densidad.
- Análisis de privacidad cognitiva: los experimentos de inner-speech con compuerta de privacidad (0,0 bits de fuga bloqueada) sirven para evaluar riesgos de fuga de pensamiento en interfaces neuronales.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| PER test (A2, train-only Mel-Viterbi) | 66,22% | Angrick 2025, ECoG 128-ch ALS; -10,86 pp vs A0, -13,37 pp vs Scratch |
| PER val (A3, ganador val) | 69,48% | Mismo corpus |
| MCD (Mode S1) | 4,464 dB | Mismo corpus |
| Transferencia zero-shot (Bouchard GP33) | 80,67% PER | 12 cerebros 3D-MNI, 3 no vistos, 5,2–5,5 s |
| C→V MAE (Bouchard GP33, 10 trials) | -90,88 ms | Transferencia zero-shot |
| Ganancia con 18-ch dispersos 12 mm | +35,59 pp PER | vs configuración densa; supera 128-ch 4 mm Scratch en 7,48 pp |
| Paridad WER tras INT8 Q8 | ≤ 0,34 pp | 4/4 pruebas de fuga 0,000000 |
| Latencia CPU mononúcleo P50 | 2,70–3,34 ms | Estudiantes INT8 13,87–13,91 MB |
| Latencia WASM E2E | 48,0 ms | Utah Microelectrode 256-ch |
| PER greedy CTC (bouchard_GP31, 2 fonemas) | +29,42 pp | Sensibilidad a margen de blank por PTQ; WER +0,22 pp |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,9 GB en pesos PyTorch, y los estudiantes INT8 ocupan 13,87–13,91 MB.
- GPU recomendadas: no especificadas por el autor; la inferencia documentada es en CPU mononúcleo (2,70–3,34 ms P50) y en navegador vía WASM SIMD.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los estudiantes INT8; no se detallan modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime Web (WASM SIMD) para navegador; PyTorch para inferencia local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,0 ms E2E en WASM para Utah 256-ch; 2,70–3,34 ms P50 en CPU mononúcleo para estudiantes INT8; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroFlow-Voice-v5 | no disponible (repo 1,9 GB; estudiantes ~14 MB) | no disponible | PER 66,22% test (ALS ECoG 128-ch); 80,67% zero-shot | MIT | Hugging Face + demo WASM |
| Meta Universal Brain (referencia del autor) | no disponible | no disponible | Modelo fundacional de 113.000 h usado como profesor | no disponible | no disponible |
| NeuroFlow-Voice-v5-Clinical-iEEG | estudiantes 13,87–13,91 MB INT8 | no disponible | v5.1 con mejoras sobre v5 | MIT | Hugging Face |
| NeuroFlow-Voice-v6-v7 | no disponible | no disponible | Archivo histórico de T15 (81,25% entonación, RNN-T 41,4 ms) | no disponible | Hugging Face |

No se dispone de comparativas con modelos externos de decodificación neuronal del habla en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el entrenamiento en LibriTTS-R (inglés) limita la cobertura lingüística y de acentos.
- Riesgo de alucinación: no evaluado en el material disponible; en síntesis de voz el riesgo se manifiesta como contenido no intencionado, no como texto generado.
- Limitaciones de contexto o idioma: solo inglés; el modelo depende de señales ECoG/sEEG de calidad y de la alineación temporal del frontend.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se apoya en Universal Brain de Meta FAIR (solo split train) cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: el corpus Bouchard EC2/GP31 sin audio (0 pistas mel_50) mantiene A0 con -99,47/-9,40 pp PER frente a Scratch y MAE C→V de 332,6–344,6 ms; el pooling de 12 profesores UBM desalineados (B2) rinde peor que B1; bouchard_GP31 muestra sensibilidad al margen de blank tras PTQ (+29,42 pp PER greedy).
- La transferencia zero-shot y las ganancias con electrodos dispersos se han medido en cohortes concretas y no garantizan generalización a otros pacientes o configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- Demo en vivo (Space): https://huggingface.co/spaces/TYTYZhu/NeuroFlow-Voice-v5-Demo
- Checkpoints clínicos iEEG: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG
- Archivo v6 y v7: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v6-v7
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Monorepo de investigación BCI: https://github.com/INNVATION1/BCI-Research
- Whitepaper 09 (baseline clínico): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/09_V5_UniversalBrain_Clinical_iEEG_Report.md
- Whitepaper 10 (v5.1 time-decoupled): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/10_V5_1_TimeDecoupled_MultiCohort_iEEG_Report.md
- Showcase de audio: https://innvation1.github.io/NeuroFlow-Voice/#v5-ubm-ieeg-demo
- Código de la demo WASM: https://github.com/INNVATION1/NeuroFlow-Voice/tree/main/hf_space_wasm_demo
