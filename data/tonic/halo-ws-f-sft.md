# Tonic/halo-ws-f-sft

## Resumen

halo-ws-f-sft es un adaptador LoRA de ajuste supervisado (SFT) construido sobre Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario Tonic en el marco de la White Circle Halo Competition (track `ft-hf`), con fecha de corte el 10 de diciembre de 2026 y liderazgo de equipo de @Josephrp. El objetivo declarado es que el modelo emita cargas útiles de pesos cuantizados (códigos int4 por bloque de 64 valores) correspondientes a bloques reservados de un checkpoint real de 4B parámetros.

El modelo es, por tanto, un artefacto de investigación dentro de un pipeline de competición sobre "weight space": no es un modelo de propósito general, sino un emisor de payloads binarios entrenado con trayectorias de cuantización generadas por una rutina determinista de referencia (wsgen.py). Su relevancia es acotada y experimental: la propia model card reconoce que el emisor todavía no produce payloads decodificables.

Según la evaluación A/B publicada sobre 24 bloques reservados del modelo de 4B (semilla 9917), tanto el checkpoint-100 como el checkpoint-300 obtienen una tasa de payload válido de 0.0. El adaptador se conserva como artefacto de entrenamiento detrás del pipeline de demostración, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible para el adaptador; el payload objetivo son codigos int4 por bloque de 64 valores |
| Idiomas soportados | en |
| Licencia | apache-2.0 (el adaptador; los pesos base se rigen por la licencia de Qwen3-4B-Instruct-2507) |
| Formato de pesos | safetensors (adaptador PEFT; tamano del repo 0.2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros de la familia Qwen3 en su variante Instruct de julio de 2025. El entrenamiento es un SFT (supervised fine-tuning) con LoRA cuyo objetivo es generar payloads de pesos cuantizados: el modelo debe emitir códigos int4 agrupados en bloques de 64 valores para bloques reservados de un checkpoint real.

Los datos de entrenamiento son trayectorias de payload cuantizadas a partir de bloques reales del modelo, generadas con el esquema de referencia determinista `wsgen.py`; la calibración se publica en el dataset Tonic/halo-ws-data-ws3. El adaptador se produjo con el script `competition/modal_f_sft.py` del repositorio `Josephrp/halo-1` (rama `submission`), en el commit `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Emisión de payloads de pesos cuantizados: el objetivo declarado es generar códigos int4 por bloque de 64 valores para bloques reservados de un checkpoint de 4B.
- Generación de texto: capacidad heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y código: capacidades del modelo base, no evaluadas específicamente en este adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada para el adaptador.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio en el adaptador.

## Casos de uso

- Investigación en "weight space": el adaptador sirve como artefacto de estudio para analizar si un modelo de lenguaje puede reconstruir representaciones cuantizadas de pesos de otro modelo, un problema de compresión y generación estructurada de datos binarios.
- Reproducción de experimentos de competición: permite replicar el pipeline A/B de la White Circle Halo Competition ejecutando `modal run competition/modal_f_ab.py::f_ab --tag final --adapter-subfolder checkpoint-300` sobre los 24 bloques reservados con semilla 9917.
- Línea base negativa en evaluación de emisores de payloads: dado que su tasa de payload válido es 0.0, resulta útil como referencia de partida frente a futuros adaptadores que sí produzcan payloads decodificables.
- Estudio de esquemas de cuantización int4 por bloques: el adaptador y su dataset de calibración permiten analizar el esquema determinista de referencia (bloques de 64 valores) y su reproducibilidad.
- Docencia y divulgación sobre PEFT: el repositorio de 0.2 GB y la configuración LoRA facilitan demostraciones prácticas de SFT sobre modelos de 4B en entornos con recursos limitados.
- Integración en pipelines de investigación con Modal: el flujo de evaluación publicado usa Modal, lo que facilita su ejecución en infraestructura cloud efímera sin aprovisionamiento local.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la evaluación A/B sobre 24 bloques reservados del modelo de 4B (semilla 9917):

| Arm | Valid-payload rate | Rel err | Demo ppl (orig -> demo) |
|---|---|---|---|
| base | 0.0 | 0.0 | 2.2779 -> 2.2779 (ckpt100) |
| adapter checkpoint-300 | 0.0 | 0.043 | 2.2779 -> 2.2773 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; al cargarse sobre Qwen3-4B-Instruct-2507 en precisión completa se requieren del orden de 8-10 GB, y menos con cuantización del modelo base.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base de 4B es ejecutable en GPUs de consumo.
- ¿Cabe en GPU de consumo? Sí, el modelo base de 4B cabe en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090) en cuantizaciones de 8 o 4 bits; el adaptador en sí ocupa 0.2 GB.
- Opciones de despliegue: PEFT sobre transformers; el flujo de evaluación publicado usa Modal (`competition/modal_f_ab.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables de emisión de payloads de pesos cuantizados ni resultados de benchmarks que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El emisor no produce payloads decodificables: la tasa de payload válido es 0.0 tanto en checkpoint-100 como en checkpoint-300, según la evaluación A/B publicada.
- Es un artefacto de entrenamiento, no un modelo listo para producción; la model card lo describe explícitamente como conservado detrás del pipeline de demostración.
- El error relativo del adaptador (0.043) no implica utilidad práctica mientras la tasa de payload válido sea nula.
- Idiomas: solo inglés según la model card.
- Licencia: el adaptador es Apache-2.0, pero los pesos base Qwen3-4B-Instruct-2507 se rigen por sus propios términos, que deben respetarse en uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un SFT sobre un modelo instruct, hereda los sesgos del modelo base.
- Contexto: la longitud de contexto efectiva para la tarea de emisión de payloads no está documentada.
- Fecha de corte de la competición (10 de diciembre de 2026): los resultados pueden quedar obsoletos rápidamente si el equipo publica versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de calibración: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Resultados A/B: https://huggingface.co/Tonic/halo-ws-f-ab
- Repositorio del pipeline: https://github.com/Josephrp/halo-1 (rama `submission`)
