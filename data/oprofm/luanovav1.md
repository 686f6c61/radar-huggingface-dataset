# oProfM/LuaNovaV1

## Resumen

Lua Nova V1 es un modelo de texto a voz (TTS) en portugués de Brasil, de una sola voz femenina y frecuencia de muestreo de 24 kHz, desarrollado por el usuario oProfM y publicado bajo licencia Apache-2.0. El modelo se ha entrenado desde cero sobre el dataset oProfM/LuaNovaDataset (MIT, 10.916 audios, 12,61 horas), cuya voz es sintética: no se grabó ni clonó a ninguna persona real.

La arquitectura combina un front end fonético basado en eSpeak-NG (85 símbolos) con un normalizador de texto para portugués de Brasil (números, fechas y moneda), un encoder fonético con módulos generativos DurationFlow y ProsodyFlow, un decodificador acústico OT-CFM v5 (Conditional Flow Matching) sobre espacio log-mel Slaney de 100 bandas con Sway Sampling, y un vocoder BigVGAN-base con fine-tuning ligero en la voz objetivo. Se distribuye una versión destilada de 2 pasos Euler (recomendada) y una exportación ONNX para CPU sin PyTorch.

Su relevancia radica en que es un pipeline TTS completo y reproducible, entrenado en una única máquina con una RTX 4070 de 12 GB en unas 3 horas y 40 minutos efectivos de GPU, con código de entrenamiento, scripts de preparación del dataset y métricas de evaluación incluidos en el repositorio (0,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: encoder fonetico con DurationFlow/ProsodyFlow + decodificador acustico OT-CFM v5 (Conditional Flow Matching) + vocoder BigVGAN-base |
| Parametros totales | no disponible (tamanos de checkpoint: CFM 83 MB, BigVGAN 54 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por enunciado de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante y grafos ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 (BigVGAN-base: MIT) |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El pipeline parte de un front end fonético eSpeak-NG con 85 símbolos y un normalizador de texto PT-BR que convierte números, fechas y moneda a forma hablada. El encoder fonético se entrena en dos fases (Stage 1 y Stage 1 fase 2, hasta 28.000 pasos) para modelar duración, pausas y prosodia; sobre él se añaden DurationFlow y ProsodyFlow (12.000 pasos, con F0 de 1,16 semitonos, vozeamiento del 97,98 % y MAE de duración de 0,93 frames). El decodificador acústico OT-CFM v5 opera en espacio log-mel Slaney de 100 bandas con Sway Sampling y se entrena 25.000 pasos (val_cfm = 0,1457). El vocoder es BigVGAN-base (nvidia/bigvgan_base_24khz_100band, MIT) con fine-tuning de 2.000 pasos mezclando 60 % mels predichos y 40 % ground truth. Finalmente se destila el solver de 8 pasos Midpoint a 2 pasos Euler (3.000 pasos) y se exporta a ONNX con paridad verificada (CFM max |Δ| 2,7e-5; BigVGAN max |Δ| 1,3e-7).

Los datos provienen de oProfM/LuaNovaDataset (10.916 audios, 12,61 h, FLAC 48 kHz, voz femenina sintética). El filtrado elimina 2.676 audios low_utmos y 87 con CER > 0,08, reamuestrea a 24 kHz mono y aplica alineamiento forzado CTC con wav2vec2 y dos pasadas de refinamiento de fronteras, con un gate de anotación (--max-weak-phone-fraction 0.35, --min-token-probability 0.45) que deja 7.548 enunciados de entrenamiento (8,58 h), 61 de validación y 57 de test. No se documenta RLHF ni DPO; el entrenamiento es puramente supervisado sobre audio-texto alineado.

## Capacidades

- Síntesis de voz (texto a audio) en portugués de Brasil, voz femenina única, 24 kHz.
- Normalización de texto PT-BR: números, fechas, horas y moneda (por ejemplo, "Dia 22/03 às 14h30 custou R$ 45,90").
- Generación en streaming por chunks (chunk_frames configurable, ~0,5 s hasta el primer audio en CPU).
- Control de inferencia: número de pasos (2 Euler destilado o 8 Midpoint con el profesor), sway_coef y temperature.
- Ejecución en CPU mediante ONNX Runtime sin dependencia de PyTorch.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es un modelo TTS puro.
- Multilingüe: solo portugués de Brasil.

## Casos de uso

- Atención al cliente automatizada en portugués de Brasil: el modelo convierte respuestas de texto en voz femenina natural, con normalización de fechas y precios, adecuada para sistemas de respuesta por voz en call centers.
- Lectura de notificaciones y alertas: la versión ONNX permite integrar la síntesis en servicios backend sin GPU, generando avisos hablados con latencia de primer audio de ~0,5 s en CPU.
- Accesibilidad para personas con discapacidad visual: lectura de contenidos web o documentos en portugués de Brasil con una voz consistente y control de prosodia.
- Locución de contenidos breves: generación de audios para vídeos, pódcast o audiolibros de frases cortas, aprovechando la normalización de moneda y fechas.
- Sistemas de megafonía y avisos en transporte o comercio: síntesis en streaming para anuncios dinámicos (horarios, precios, incidencias) en tiempo real.
- Prototipado de asistentes de voz: el pipeline reproducible y el código incluido permiten ajustar la voz o reentrenar con nuevos datasets manteniendo la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, MMLU, etc.) en la información disponible. Los datos de evaluación incluidos en el repositorio son:

| Metrica | Valor | Contexto |
|---|---|---|
| UTMOS medio (test) | ≈ 3,75 | 64 audios de test del dataset |
| CER medio (test) | ≈ 0,15 % | 64 audios de test del dataset |
| F0 (ProsodyFlow) | 1,16 st | Etapa 2, 12.000 pasos |
| Vozeamiento | 97,98 % | Etapa 2 |
| MAE de duracion | 0,93 frames | Etapa 2 |
| val_cfm | 0,1457 | Etapa 3, OT-CFM v5 |
| Transiciones fricativa→vocal dentro de 2 frames | 96,95 % | Test tras alineamiento CTC |
| Paridad ONNX CFM | max \|Δ\| 2,7e-5 | Exportacion |
| Paridad ONNX BigVGAN | max \|Δ\| 1,3e-7 | Exportacion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints suman ~137 MB (CFM 83 MB + BigVGAN 54 MB), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 4070 de 12 GB (pico de 11,6 GB en Stage 1).
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en CPU mediante ONNX Runtime (se documenta un primer audio en ~0,5 s con streaming en CPU).
- Opciones de despliegue: PyTorch (Synthesizer.from_checkpoints) con device "cpu" o "cuda"; ONNX Runtime (OnnxSynthesizer, threads configurable); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: el repositorio incluye eval/latency.json y eval/timings.json con todas las etapas y argumentos; no se reproducen cifras concretas en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, Lua Nova V1 es un TTS single-speaker PT-BR de 24 kHz con licencia Apache-2.0, mientras que alternativas habituales de TTS multilingüe o multi-speaker no están documentadas en esta ficha; por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lua Nova V1 | no disponible (checkpoints 137 MB) | no aplica | UTMOS ≈ 3,75, CER ≈ 0,15 % | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola voz (femenina sintética) y un solo idioma (pt-BR); no hay soporte multilingüe ni cambio de hablante.
- La voz del dataset es sintética: no se grabó ni clonó a ninguna persona real, lo que limita la naturalidad frente a voces humanas.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario eSpeak-NG o en textos con formatos no cubiertos por el normalizador.
- El modelo está entrenado con 8,58 h de audio tras filtrado; la cobertura prosódica y de estilos es limitada.
- La licencia Apache-2.0 permite uso comercial, pero el vocoder BigVGAN-base tiene licencia MIT y el dataset de origen también es MIT; deben respetarse ambas.
- En producción conviene monitorizar la calidad perceptual (UTMOS) y la tasa de error de caracteres (CER) con audios propios, ya que las métricas publicadas proceden de un test de 64 audios.
- No se documentan cuantizaciones ni despliegues en motores de inferencia estándar (vLLM, TGI); la integración debe hacerse con el código incluido o con ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oProfM/LuaNovaV1
- Dataset: https://huggingface.co/datasets/oProfM/LuaNovaDataset
- Vocoder BigVGAN-base: https://huggingface.co/nvidia/bigvgan_base_24khz_100band
- Documentación de uv: https://docs.astral.sh/uv/
