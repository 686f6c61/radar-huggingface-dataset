# TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG

## Resumen

NeuroFlow-Voice v5 Clinical iEEG es un conjunto de checkpoints de destilación causal para síntesis de voz a partir de señales de electrocorticografía (ECoG) y estereoelectroencefalografía (sEEG) en pacientes con esclerosis lateral amiotrófica (ELA) y otras condiciones clínicas. Lo desarrolla TYTYZhu (organización INNVATION1) y se publica bajo licencia MIT en formato PyTorch y ONNX. El modelo resuelve el problema de convertir actividad cortical invasiva en habla sintetizada en tiempo real, con latencia cero hacia el futuro (0.0 ms de lookahead), algo que los modelos fundacionales no causales no consiguen.

La pieza central es un estudiante causal destilado (`CausalDistilledIEEGStudent`) que combina un read-in cortical con kernel de Fourier 3D (`PerceiverCoordReadIn`) y un transformer causal de 6 capas con `d=384`, RoPE y buffer circular de KV-cache. Se entrena por destilación de un profesor offline (Meta FAIR Universal Brain, CC BY-NC 4.0) usado exclusivamente en un subproceso aislado, sin que sus pesos queden embebidos en los checkpoints publicados. El estudiante se conecta a un sintetizador de voz congelado (`NeuroFlow-Voice-v5`, 160 hablantes, LibriTTS-R 100h, MeanFlow de 2 pasos) para producir audio a 24 kHz.

La relevancia actual está en que escala la neuroprótesis de habla desde arrays intracorticales Utah de un solo paciente a ECoG subdural clínico de 128 canales en ELA, sEEG de 10 sujetos y ECoG de alta densidad de 256 canales en la corteza motora ventral (vSMC). Los resultados reportados muestran mejoras sustanciales frente al profesor fundacional no causal y frente a entrenamiento desde cero, con pasos de inferencia de 6.54–7.21 ms en CPU de un solo núcleo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (6 capas, `d=384`, RoPE) con read-in cortical `PerceiverCoordReadIn` (kernel de Fourier 3D) y buffer circular de KV-cache; sintetizador de voz MeanFlow de 2 pasos |
| Parametros totales | no disponible (checkpoints de ~55 MB en PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana causal fija de 20 ms por paso (50 Hz); sin lookahead futuro (0.0 ms) |
| Tipos de cuantizacion | FP32 en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El estudiante causal procesa señales iEEG en ventanas de 20 ms (50 Hz) con 0.0 ms de lookahead futuro, lo que lo hace apto para inferencia en tiempo real. La arquitectura consta de un read-in que proyecta coordenadas de electrodos mediante un kernel de Fourier 3D sobre la corteza, seguido de un transformer causal de 6 capas con dimensión 384, RoPE y un buffer circular de KV-cache que permite estado incremental por paso. El modelo se exporta a ONNX FP32 con equivalencia numérica verificada por debajo de 1e-5 y sin fugas de información futura.

El entrenamiento se basa en destilación de conocimiento desde Meta FAIR Universal Brain (modelo fundacional multimodal de 113.000+ horas, 21.000+ sujetos, CC BY-NC 4.0), usado exclusivamente offline en un subproceso aislado para exportar objetivos suaves solo del split de entrenamiento (0.0 fuga en val/test). Los checkpoints publicados son independientes y no requieren dependencias de `torchtitan`/`neuraltrain`. Los datos de entrenamiento incluyen los conjuntos clínicos Angrick 2025 (ECoG 128 canales en ELA, 50 palabras y NGSLS), Bouchard EC2 y GP31 (ECoG 256 canales en vSMC, articulación CV de 57 sílabas) y un conjunto sEEG de 10 sujetos. La síntesis final se realiza con el prior acústico congelado `NeuroFlow-Voice-v5` (MeanFlow de 2 pasos, 160 hablantes, LibriTTS-R 100h).

## Capacidades

- Síntesis de voz a partir de ECoG subdural de 128 canales y sEEG 3D de 10 sujetos, además de ECoG de alta densidad de 256 canales.
- Decodificación de habla en tiempo real con ventanas causales de 20 ms y 0.0 ms de lookahead.
- Articulación fonémica: decodificación de sílabas CV (57 clases) y palabras abiertas (~700 palabras NGSLS).
- Detección de actividad de voz (VAD) con AUROC reportado de 0.8457.
- Robusta a deriva crónica de señal (+17m documentado en ECoG de ELA).
- Inferencia en CPU de un solo núcleo vía ONNX Runtime (6.54–7.21 ms por paso P50).
- Salida de audio a 24 kHz mediante el sintetizador MeanFlow congelado.
- Modos de síntesis `Mode S2` y `Mode S1-Dense`.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni capacidades multilingües más allá del inglés.

## Casos de uso

- Neuroprótesis de habla para pacientes con ELA: el modelo decodifica ECoG subdural crónico de 128 canales y genera voz sintetizada en tiempo real, adecuado por su latencia causal de 20 ms y su robustez a deriva de señal a largo plazo.
- Comunicación asistida en ensayos clínicos con sEEG: permite evaluar decodificación de habla en cohortes de 10 sujetos con electrodos de profundidad, útil para protocolos de investigación multicéntricos.
- Rehabilitación post-ictus con ECoG de alta densidad: la suite vSMC de 256 canales permite mapear articulación fonémica para terapias de recuperación del habla.
- Investigación en neurociencia del lenguaje: el modelo sirve como banco de pruebas causal para estudiar la dinámica temporal de la producción del habla a resolución de 20 ms.
- Despliegue en hardware embebido o de borde: los grafos ONNX de un solo núcleo con 6.54–7.21 ms por paso permiten integrar el decodificador en sistemas portátiles sin GPU.
- Evaluación comparativa de modelos fundacionales: al destilar un profesor no causal de 500 ms a un estudiante causal de 20 ms, sirve para estudiar el compromiso entre regularización fundacional y resolución temporal.
- Generación de datasets sintéticos de habla para aumento de datos en investigación de BCI, usando el prior acústico congelado con hablantes controlados.

## Benchmarks y rendimiento

| Suite clínica | Desde cero causal (0.0 ms) | Profesor Universal Brain (>= 500 ms) | Estudiante destilado (0.0 ms) | ONNX CPU P50 / P99 |
|---|---|---|---|---|
| Angrick 2025 ELA 128-ch ECoG 50words (1.500 train / 300 test) | 77.25% PER / 69.67% WER | Base-LoRA 77.39% PER / 75.67% WER | 66.28% PER / 57.67% WER (42.33% exact word, W2V 79.17%) | 6.54 / 7.83 ms |
| Angrick 2025 25% low-data (375 trials) y deriva +17m | 98.59% PER; +17m 10-trial 90.82% WER | no disponible | 81.90% PER (-16.69 pp); +17m 10-trial 89.80% | no disponible |
| Angrick NGSLS (~700 palabras abiertas) | no disponible | no disponible | 89.06% PER; VAD AUROC 0.8457 | no disponible |
| Bouchard EC2 (256-ch vSMC, 57 sílabas CV) | no disponible | no disponible | 63.36% PER; 47.45% active frame acc | no disponible |
| Bouchard GP31 (256-ch fronto-temporal, 3.428 train / 904 test) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (checkpoints de ~55 MB en PyTorch; el coste dominante es el sintetizador MeanFlow congelado, no cuantificado en la información).
- GPU recomendadas: no se especifican; el decodificador está optimizado para CPU de un solo núcleo.
- Cabe en GPU de consumo: sí, el estudiante causal es de tamaño reducido (~55 MB); el sintetizador de voz requiere recursos adicionales no detallados.
- Opciones de despliegue: ONNX Runtime (CPU de un solo núcleo, verificado), PyTorch nativo; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline audio-a-audio).
- Latencia y throughput: 6.54–7.21 ms P50 y 7.83 ms P99 por paso en CPU de un solo núcleo; 50 pasos por segundo de señal (20 ms por ventana).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto temporal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuroFlow-Voice v5 Clinical iEEG | no disponible (~55 MB por checkpoint) | 20 ms causal, 0.0 ms lookahead | MIT | Hugging Face, GitHub | Destilado de Universal Brain; decodificador causal + sintetizador MeanFlow |
| Meta FAIR Universal Brain | no disponible | 500 ms (2.0 Hz) no causal | CC BY-NC 4.0 | GitHub | Profesor fundacional; no causal, no apto para tiempo real |
| NeuroFlow-Voice v5 (prior acústico) | no disponible | no aplica (síntesis) | MIT | Hugging Face | Sintetizador MeanFlow de 2 pasos, 160 hablantes, congelado |
| Modelos BCI de habla intracortical (Utah array) | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa numérica en la información |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Entrenado y validado en cohorts clínicas pequeñas (1.500 trials en Angrick 50words, 375 en low-data), lo que limita la generalización a nuevos pacientes y montajes de electrodos.
- Depende de la geometría específica de los electrodos (128-ch, 256-ch, sEEG 3D); no es un modelo plug-and-play para cualquier configuración.
- El rendimiento cae drásticamente con pocos datos (98.59% PER desde cero en low-data) y con deriva crónica de señal (89.80% WER a 10 trials tras +17m).
- Riesgo de alucinación en la síntesis de voz: el prior acústico congelado puede generar audio plausible no fiel a la intención neural, especialmente en palabras fuera de vocabulario.
- Sesgos de los datasets de entrenamiento (LibriTTS-R y cohorts clínicas) no documentados; posibles sesgos de hablante, edad y condición clínica.
- Licencia MIT en los checkpoints, pero el profesor Universal Brain es CC BY-NC 4.0 y se usó solo offline; verificar que el uso comercial del estudiante destilado no quede afectado por la licencia del profesor en la jurisdicción aplicable.
- No apto para uso clínico directo sin validación regulatoria; es un artefacto de investigación.
- No se documentan cuantizaciones más allá de FP32, lo que limita el despliegue en hardware de muy bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5-Clinical-iEEG
- Demo en vivo (HF Space): https://huggingface.co/spaces/TYTYZhu/NeuroFlow-Voice-v5-Demo
- Prior acústico congelado: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Whitepaper técnico 09: https://github.com/INNVATION1/NeuroFlow-Voice/blob/main/09_V5_UniversalBrain_Clinical_iEEG_Report.md
- Showcase de audio: https://innvation1.github.io/NeuroFlow-Voice/#v5-ubm-ieeg-demo
- Meta FAIR Universal Brain: https://github.com/facebookresearch/universal-brain
- Dataset LibriTTS-R: https://openslr.org/141/
