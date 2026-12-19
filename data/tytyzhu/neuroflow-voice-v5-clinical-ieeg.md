# TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG

## Resumen

NeuroFlow-Voice v5 / v5.1 × Clinical iEEG es un conjunto de checkpoints de destilación causal para neuroprótesis del habla, desarrollado por TYTYZhu (repositorio GitHub INNVATION1/NeuroFlow-Voice). El modelo convierte señales de electrofisiología intracraneal (ECoG subdural, ECoG de alta densidad en vSMC y sEEG 3D) en representaciones que alimentan un sintetizador de voz congelado, permitiendo síntesis de voz en tiempo real a partir de actividad cerebral. Resuelve el problema de la comunicación asistida en pacientes con ELA u otras condiciones que impiden el habla, escalando desde un único paciente con microelectrodos Utah intracorticales a 15 sujetos clínicos en tres modalidades de registro.

La arquitectura del estudiante es un transformer causal de 6 capas con dimensión 384, RoPE y KV-cache en anillo, precedido por un módulo de lectura `PerceiverCoordReadIn` con kernel cortical de Fourier 3D. El modelo tiene 0,0 ms de lookahead futuro y se ejecuta en CPU mononúcleo a 2,70–3,34 ms por paso en INT8 Q8 (6,22–7,00 ms en FP32). Se distribuye con pesos PyTorch, ONNX FP32/INT8 y bundles WebAssembly para inferencia en navegador, con licencia MIT y tamaño de repositorio de 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 6 capas, d=384, RoPE, KV-cache en anillo; entrada `PerceiverCoordReadIn` con kernel cortical de Fourier 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8 Q8 (WASM-safe dinámico) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX (FP32 e INT8 Q8), WebAssembly (onnx_web/) |

## Arquitectura y entrenamiento

El estudiante `CausalDistilledIEEGStudent` combina un módulo de lectura de coordenadas `PerceiverCoordReadIn` basado en kernel cortical de Fourier 3D con un transformer causal de 6 capas y dimensión 384, con RoPE y KV-cache en anillo. El diseño es estrictamente causal (0,0 ms de lookahead futuro), lo que permite inferencia en tiempo real paso a paso. La salida del estudiante se conecta a un sintetizador de voz `2-Step MeanFlow` congelado, entrenado con 160 hablantes de LibriTTS-R (100 h), alojado en el repositorio `TYTYZhu/NeuroFlow-Voice-v5`.

El entrenamiento se basa en destilación de conocimiento desde el modelo fundacional `Universal Brain` de Meta FAIR (113.000+ horas multimodales, licencia CC BY-NC 4.0), utilizado exclusivamente en un subproceso offline aislado para exportar objetivos suaves solo del split de entrenamiento (sin fuga de val/test). Los checkpoints distribuidos no contienen pesos ni dependencias de `Universal Brain` ni de `torchtitan/neuraltrain`. El conjunto de datos de referencia es `openslr/libritts_r`. Las métricas declaradas son WER y PER. En el track intracortical (T15, 45 sesiones) se reportan 6,03 % Text WER y 9,98 % Whisper WER con 33,62 ms en modo S1-Dense. En el track clínico de 15 cerebros se reportan adaptación cross-subject 3D-MNI de 5,4 s y compensación espacial de pitch de +35,59 pp con 12 mm (18 canales).

## Capacidades

- Síntesis de voz a partir de señales neuronales (ECoG subdural de 128 canales, ECoG vSMC de 256 canales y sEEG 3D de 10 sujetos).
- Inferencia causal en tiempo real con 0,0 ms de lookahead futuro.
- Ejecución en CPU mononúcleo (2,70–3,34 ms por paso en INT8 Q8) y en navegador mediante ONNX Runtime Web con WASM SIMD.
- Adaptación cross-subject en espacio 3D-MNI (5,4 s).
- Compensación espacial de pitch para desplazamientos de electrodos (12 mm, 18 canales).
- Soporte de cuantización INT8 Q8 dinámica compatible con WASM.
- Visualización sincronizada de mapa de calor cortical 3D-MNI a 50 FPS en la demo.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni razonamiento general.

## Casos de uso

- Comunicación asistida para pacientes con ELA: el modelo convierte ECoG subdural crónico de 128 canales en representaciones de voz que el sintetizador MeanFlow transforma en habla sintetizada, permitiendo comunicación verbal a pacientes con pérdida del habla por esclerosis lateral amiotrófica.
- Neuroprótesis de habla intracortical: con microelectrodos Utah de 256 canales (track T15, 45 sesiones), el estudiante causal genera representaciones para síntesis continua de frases con 6,03 % Text WER, adecuado para implantes de alta densidad.
- Investigación clínica con sEEG 3D: los checkpoints de 10 sujetos permiten adaptación cross-subject en 5,4 s en espacio 3D-MNI, facilitando estudios multi-paciente sin reentrenamiento completo.
- Inferencia en navegador para demostración y validación: los bundles WASM INT8 Q8 (13,9 MB) permiten ejecutar los estudiantes clínicos en el navegador sin coste de servidor, útil para validación remota por parte de clínicos e investigadores.
- Compensación de deriva de electrodos: la compensación espacial de pitch (+35,59 pp con 12 mm) permite mantener calidad de síntesis cuando los electrodos se desplazan, reduciendo recalibraciones en implantes crónicos.
- Integración en pipelines de investigación BCI: el formato ONNX FP32/INT8 y PyTorch permite integrar el estudiante en flujos de decodificación neuronal existentes que alimenten sintetizadores de voz.
- Evaluación de destilación causal: el modelo sirve como referencia para estudiar destilación de modelos fundacionales neuronales a estudiantes causales con restricciones de latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Text WER | 6,03 % | Track intracortical T15, 45 sesiones |
| Whisper WER | 9,98 % | Track intracortical T15, 45 sesiones |
| Latencia modo S1-Dense | 33,62 ms | Track intracortical T15 |
| Val PER | 69,48 % | Angrick 2025, 128-ch ALS 50words, estudiante A3 |
| Test PER | 70,32 % | Angrick 2025, 128-ch ALS 50words, estudiante A3 |
| Mode S1 MCD | 4,464 dB | Angrick 2025, 128-ch ALS 50words |
| Adaptación cross-subject 3D-MNI | 5,4 s | Track clínico 15 cerebros |
| Compensación espacial de pitch | +35,59 pp | 12 mm (18 canales) |
| Paso CPU INT8 Q8 | 2,70–3,34 ms | Mononúcleo |
| Paso CPU FP32 | 6,22–7,00 ms | Mononúcleo |

No se han publicado resultados de benchmarks comparativos con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el estudiante se ejecuta en CPU mononúcleo, por lo que no requiere GPU.
- GPU recomendadas: no aplica para inferencia del estudiante; el sintetizador MeanFlow congelado puede requerir GPU según el despliegue, dato no disponible.
- Cabe en CPU consumer: sí, con 2,70–3,34 ms por paso en INT8 Q8 y 6,22–7,00 ms en FP32 en un solo núcleo.
- Cabe en navegador: sí, mediante ONNX Runtime Web con WASM SIMD (bundles de 13,87–13,91 MB en INT8 Q8).
- Opciones de despliegue: ONNX Runtime (CPU y Web), PyTorch, WebAssembly (`onnx_web/`).
- Latencia y throughput: 2,70–3,34 ms por paso en INT8 Q8; 33,62 ms en modo S1-Dense para el track intracortical; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroFlow-Voice v5.1 Clinical iEEG | no disponible | no disponible | Text WER 6,03 % (T15); PER 70,32 % (Angrick 50words) | MIT | Hugging Face, GitHub, demo WASM |
| Universal Brain (Meta FAIR) | no disponible | no disponible | no disponible | CC BY-NC 4.0 | GitHub |
| NeuroFlow-Voice v5 (sintetizador MeanFlow) | no disponible | no disponible | no disponible | MIT (según repo) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay soporte multilingüe documentado.
- Los corpus públicos clínicos de ECoG/sEEG para producción de habla solo ofrecen sesiones cortas de palabra o sílaba (15–60 min) y no existen corpus abiertos multi-hora de frases continuas en inglés, lo que limita la evaluación en frases clínicas continuas.
- El modelo fundacional profesor (Universal Brain) tiene licencia CC BY-NC 4.0, pero los checkpoints distribuidos son MIT y no contienen pesos del profesor; el uso comercial de los estudiantes no está restringido por la licencia del profesor según la model card.
- Riesgo de alucinación en la síntesis de voz: no se documentan mecanismos de detección de errores en la salida de habla.
- La generalización cross-subject requiere adaptación (5,4 s en 3D-MNI); sin adaptación el rendimiento puede degradarse.
- La compensación de deriva de electrodos solo se valida hasta 12 mm (18 canales); desplazamientos mayores no están cubiertos.
- El modelo está formalmente sellado en v5.1.0 y no se prevén actualizaciones hasta que se publiquen datasets clínicos multi-hora.
- No se documentan sesgos específicos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG
- Sintetizador congelado: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- Demo WASM: https://huggingface.co/spaces/TYTYZhu/NeuroFlow-Voice-v5-Demo
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Whitepaper 10 (v5.1): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/10_V5_1_TimeDecoupled_MultiCohort_iEEG_Report.md
- Whitepaper 09 (v5): https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/09_V5_UniversalBrain_Clinical_iEEG_Report.md
- Showcase de audio: https://innvation1.github.io/NeuroFlow-Voice/#v5-ubm-ieeg-demo
- Código de la demo: https://github.com/INNVATION1/NeuroFlow-Voice/tree/main/hf_space_wasm_demo
- Universal Brain (Meta FAIR): https://github.com/facebookresearch/universal-brain
