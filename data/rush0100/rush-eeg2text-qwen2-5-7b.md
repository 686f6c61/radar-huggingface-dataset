# RUSH0100/RUSH-EEG2Text-Qwen2.5-7B

## Resumen

RUSH-EEG2Text-Qwen2.5-7B es un adaptador LoRA sobre Qwen/Qwen2.5-7B-Instruct disenado para decodificacion de senales EEG a texto en lenguaje natural. Lo desarrolla Ratchaphon Khaemphukhiao (candidato de doctorado en KMITL, Tailandia) junto a Pattarapong Phasukkit, y se presenta como un borrador de trabajo previo a envio academico. El sistema combina un encoder neuronal con cuantizacion vectorial residual (RVQ) y geometria riemanniana sobre un conectoma cerebral jerarquico, cuyos tokens discretos se proyectan al espacio de embeddings del LLM base mediante un proyector de dos capas (768 a 3584).

El modelo aborda el problema de la decodificacion EEG-a-texto entre sujetos (cross-subject), es decir, generar frases a partir de actividad cerebral de personas no vistas durante el entrenamiento. Su aportacion principal es un protocolo de evaluacion estrictamente libre de teacher forcing (beam search con num_beams=4) y una auditoria de sanidad frente a ruido gaussiano puro, lo que permite separar la senal neural real del sesgo del decodificador. Se entrena sobre las cuatro tareas de lectura naturalista de ZuCo 1.0 y ZuCo 2.0 (18.276 ensayos, 30 sujetos) y se evalua sobre cuatro sujetos completamente no vistos (ZMG, ZPH, YTL, YSL; 2.717 ensayos de test).

Es relevante ahora porque la decodificacion neuronal a texto con LLM es un area emergente en interfaces cerebro-computadora, y este trabajo publica checkpoints intermedios (encoder, proyector y adaptador) junto con configuracion y reportes de evaluacion, lo que facilita la replicacion. El repositorio pesa 0,6 GB y la licencia es MIT, aunque el modelo solo declara soporte para ingles y se encuentra en estado de borrador pre-envio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM causal transformer (Qwen2.5-7B-Instruct) con adaptador LoRA r=16, alpha=32, BF16, mas encoder neuronal EEG con RVQ euclideo EMA de 6 libros y cuello de botella de conectoma tardio sobre 12 ROI 3D |
| Parametros totales | no disponible (adaptador LoRA sobre un modelo base de 7B; el repositorio ocupa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT LoRA); checkpoints PyTorch .pt para encoder y proyector |

## Arquitectura y entrenamiento

El sistema tiene dos etapas. La etapa 1 entrena un encoder EEG 3D sobre 12 regiones de interes con un cuello de botella de conectoma tardio y un cuantizador vectorial residual euclideo con EMA de 6 libros, que convierte la senal cerebral en tokens discretos. La etapa 2 ajusta de extremo a extremo el encoder y el RVQ, y anade un proyector de dos capas (`BrainToLLMProjector`, 768 a 3584) que mapea los tokens cerebrales al espacio de embeddings de Qwen2.5-7B-Instruct. Sobre el LLM se aplica un adaptador LoRA de rango 16 y alpha 32 en BF16, entrenado con un 50% de dropout programado sobre la palabra objetivo (target-word dropout).

El entrenamiento usa las cuatro tareas de lectura naturalista de ZuCo 1.0 y ZuCo 2.0 (`task1-SR`, `task2-NR`, `task3-TSR`, `task2-NR-2.0`), con 18.276 ensayos de 30 sujetos. La evaluacion es estrictamente independiente del sujeto: cuatro sujetos no vistos (ZMG, ZPH, YTL, YSL) con 2.717 ensayos de test, decodificacion por beam search sin teacher forcing y una auditoria de sanidad con ruido gaussiano puro N(0, I). No se especifica el numero de tokens de entrenamiento del LLM ni la composicion detallada del dataset mas alla de ZuCo.

## Capacidades

- Decodificacion EEG a texto: genera frases en ingles a partir de senales cerebrales de sujetos no vistos durante el entrenamiento.
- Recuperacion zero-shot de frases: ranking de 1.313 frases candidatas a partir de EEG (R@1, R@5, R@10 y MRR).
- Generacion libre de teacher forcing: produce texto sin condicionamiento sobre la respuesta correcta, mediante beam search con 4 haces.
- Cuantizacion neuronal: representacion discreta de senales EEG mediante RVQ de 6 libros con EMA.
- Modelado geometrico: uso de geometria riemanniana y conectoma cerebral jerarquico en el encoder.
- Generacion de texto general: al estar basado en Qwen2.5-7B-Instruct, conserva las capacidades del LLM base, aunque el adaptador esta especializado en la tarea EEG-a-texto.
- Soporte de tool calling / function calling: no disponible de forma especifica en este adaptador (heredado del modelo base, no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en interfaces cerebro-computadora: el modelo sirve como linea base reproducible para decodificacion EEG-a-texto entre sujetos, con checkpoints de encoder, proyector y adaptador publicados y configuracion exacta de entrenamiento.
- Rehabilitacion y comunicacion asistida: para pacientes con movilidad reducida, el sistema podria convertir actividad cerebral durante lectura en texto, aunque su WER del 90,85% lo situa todavia en fase de investigacion y no de uso clinico.
- Evaluacion de metodos de decodificacion neuronal: la auditoria frente a ruido gaussiano permite comparar si una mejora proviene de la senal neural o del sesgo del decodificador, util para validar nuevos encoders.
- Benchmark academico de cross-subject decoding: los cuatro sujetos de test no vistos y las metricas de retrieval y generacion permiten comparar arquitecturas de RVQ, conectomas y proyectores al LLM.
- Prototipado de pipelines EEG-LLM: el proyector 768 a 3584 y el adaptador LoRA sirven como plantilla para conectar otros encoders neuronales con LLM causales de 7B.
- Estudio de cuantizacion vectorial residual en senales biologicas: los seis libros RVQ con EMA y el cuello de botella de conectoma pueden reutilizarse en otras tareas de decodificacion de series temporales biologicas.
- Docencia y divulgacion: el video explicativo y el borrador LaTeX del repositorio facilitan la ensenanza de tecnicas de decodificacion neuronal con LLM.

## Benchmarks y rendimiento

Etapa 1: recuperacion zero-shot de 1.313 frases sobre sujetos no vistos (ZMG, ZPH, YTL, YSL).

| Condicion de entrada | R@1 (%) | R@5 (%) | R@10 (%) | MRR (%) | Rango mediano (de 1.313) |
|---|---|---|---|---|---|
| EEG real de sujeto no visto | 9,90 | 35,08 | 56,09 | 23,14 | 9,0 |
| Ruido gaussiano puro N(0, I) | 0,11 | 0,55 | 1,14 | 0,77 | 647,0 |
| Diferencia de sanidad neural | +9,79 | +34,53 | +54,95 | +22,37 | — |

Etapa 2: generacion de vocabulario abierto estrictamente sin teacher forcing (LoRA sobre Qwen2.5-7B-Instruct).

| Condicion de entrada | BLEU-1 (%) | BLEU-2 (%) | BLEU-3 (%) | BLEU-4 (%) | ROUGE-1 F1 (%) | WER (%) |
|---|---|---|---|---|---|---|
| EEG real de sujeto no visto (sin teacher forcing) | 19,60 | 12,82 | 10,81 | 9,89 | 19,58 | 90,85 |
| Ruido gaussiano puro N(0, I) | 8,77 | 2,17 | 0,78 | 0,43 | 11,15 | 182,92 |
| Diferencia de sanidad neural | +10,83 | — | — | +9,46 | +8,43 | — |

No se han publicado en la informacion disponible comparaciones con otros modelos EEG-a-texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador LoRA sobre Qwen2.5-7B-Instruct, requiere cargar el modelo base de 7B (aproximadamente 14-16 GB en BF16 o FP16, y del orden de 4-6 GB en cuantizacion de 4 bits) mas el encoder y el proyector.
- GPU recomendadas: no especificadas en la informacion; por tamano del modelo base, una A100, H100 o RTX 4090 serian adecuadas, pero no se documenta.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 16-24 GB de VRAM usando cuantizacion, aunque no se confirma en la informacion.
- Opciones de despliegue: no documentadas; el adaptador es PEFT y los checkpoints del encoder y proyector son .pt, por lo que se requiere codigo propio del repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos EEG-a-texto ni de comparaciones directas. Como referencia estructural, el modelo se apoya en Qwen2.5-7B-Instruct (7B parametros, licencia Apache 2.0 en su version original, contexto de 32K segun la documentacion publica del modelo base), pero no se han publicado en esta ficha metricas comparativas con alternativas de la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUSH-EEG2Text-Qwen2.5-7B | no disponible (LoRA sobre 7B) | no disponible | EEG-a-texto cross-subject | MIT | Hugging Face y GitHub |
| Alternativas EEG-a-texto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de decodificacion limitada: WER del 90,85% y BLEU-4 del 9,89% en sujetos no vistos, lo que impide su uso en produccion o aplicaciones clinicas reales.
- Estado de borrador: el autor lo declara como "Pre-Submission Working Draft & Academic Collaboration Proposal", sin revision por pares.
- Solo ingles: el unico idioma declarado es el ingles, y el corpus ZuCo son tareas de lectura en ese idioma.
- Dependencia de senales EEG de laboratorio: los resultados se obtienen sobre datos de lectura naturalista con protocolos controlados; la generalizacion a otros paradigmas o dispositivos no esta demostrada.
- Riesgo de alucinacion: al ser un LLM generativo, puede producir texto plausible no relacionado con la senal cerebral; la auditoria frente a ruido mitiga pero no elimina este riesgo.
- Sesgos: no documentados; el corpus ZuCo procede de un numero reducido de sujetos y de un dominio concreto (resenas de cine), lo que puede sesgar el estilo y el vocabulario generado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero los datos ZuCo subyacentes pueden tener sus propias condiciones de uso que no se detallan.
- Sin cuantizaciones publicadas: no se ofrecen versiones GGUF ni cuantizadas, lo que complica el despliegue en entornos con recursos limitados.
- Dependencia de codigo propio: el uso requiere el repositorio GitHub para cargar encoder, proyector y adaptador; no hay integracion directa con pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/RUSH0100/RUSH-EEG2Text-Qwen2.5-7B
- Repositorio GitHub (codigo, preprocesamiento y borrador LaTeX): https://github.com/rush0100/RUSH-EEG2Text
- Video explicativo conceptual: https://github.com/rush0100/RUSH-EEG2Text/raw/main/assets/rush-eeg2text-explained-simply.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
