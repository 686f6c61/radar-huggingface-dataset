# peycke/neural-ghidra-v8-5-universal-gpt-oss-20b

## Resumen

Halftone v8.5 (identificador `peycke/neural-ghidra-v8-5-universal-gpt-oss-20b`) es un ajuste fino del modelo GPT-OSS-20B de OpenAI, desarrollado por el usuario Zane Peycke (peycke) en el marco de la competicion "White Circle Halo". El modelo esta especializado en una tarea muy concreta de interpretabilidad mecanicista: escribir funciones cortas en Python que predicen senales internas (activaciones) de otros modelos neuronales. Esta version anade ejemplos de atencion y memoria al conjunto de entrenamiento respecto a su predecesor v8.

Tecnicamente parte de GPT-OSS-20B en BF16, un transformer denso de aproximadamente 20.900 millones de parametros, y se ha entrenado con GRPO offline usando la perdida DAPO durante 360 pasos sobre dos GPU B200 en la plataforma Modal. No es un modelo de proposito general: es una herramienta de investigacion para el estudio de circuitos internos y representaciones.

Su relevancia es acotada pero especifica: sirve como punto de partida para Halftone v10 y como artefacto reproducible de un pipeline de RL aplicado a interpretabilidad. No dispone de descargas ni likes en el Hub y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (GPT-OSS), ajuste fino con LoRA fusionado |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo base GPT-OSS-20B admite cuantizacion, pero no se especifica para este ajuste) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GPT-OSS-20B, un transformer denso de unos 20,9 mil millones de parametros, y se obtiene mediante ajuste fino supervisado por refuerzo sobre la version v8 del mismo autor. El entrenamiento emplea GRPO offline con la perdida DAPO durante 360 pasos, con semilla 8585, sobre dos GPU B200 en Modal. Los pesos publicados incluyen el adaptador LoRA ya fusionado en el modelo base.

El conjunto de datos de entrenamiento, alojado en `peycke/neural-ghidra-v2-datasets`, contiene el fichero `halo_train_v85/grpo_universal_v8_5.jsonl` con 2.493 grupos de ocho completaciones cada uno junto con sus recompensas. Esta version incorpora ejemplos de atencion y memoria. La tarea de entrenamiento es generar funciones cortas en Python que predigan senales internas de otros modelos, lo que constituye una innovacion de nicho dentro de la interpretabilidad mecanicista mas que una mejora de capacidades generales.

## Capacidades

- Generacion de codigo Python de funcionalidad acotada: funciones cortas orientadas a predecir senales internas de modelos.
- Razonamiento aplicado a interpretabilidad mecanicista: analisis de activaciones, atencion y memoria en redes neuronales.
- Generacion de texto conversacional heredada del modelo base GPT-OSS-20B.
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este ajuste.

## Casos de uso

- Prediccion de activaciones internas: generar funciones Python que estimen senales de capas intermedias de un modelo dado, util para validar hipotesis sobre representaciones.
- Estudio de mecanismos de atencion: usar los ejemplos de atencion incorporados en v8.5 para construir predictores de patrones de atencion en cabezas concretas.
- Analisis de memoria en modelos: generar codigo que prediga estados de memoria o representaciones persistentes, apoyando estudios de circuitos.
- Reproduccion de experimentos de RL: servir como punto de partida documentado (guia REPRODUCE.md) para replicar el pipeline GRPO/DAPO sobre otros objetivos de interpretabilidad.
- Investigacion comparativa de versiones: contrastar v8.5 con v8 y v10 para medir el efecto de anadir ejemplos de atencion y memoria en el entrenamiento.
- Generacion asistida de sondas (probes): producir candidatos de funciones de sondeo que luego se validan y refinan manualmente en un entorno aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 42 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 41,9 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o B200; tambien configuraciones multi-GPU.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; requeriria cuantizacion (por ejemplo, 4 bits) para intentar encajar en una RTX 4090, aunque no se documenta soporte de cuantizacion para este ajuste.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halftone v8.5 (este) | ~20,9 mil M | No disponible | Interpretabilidad mecanicista (prediccion de senales) | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-OSS-20B (base) | ~20,9 mil M | No disponible en la informacion | Proposito general | Apache 2.0 | Hugging Face (unsloth/gpt-oss-20b-BF16) |
| Halftone v8 (predecesor) | ~20,9 mil M | No disponible | Interpretabilidad, sin ejemplos de atencion/memoria | Apache 2.0 | Hugging Face |
| Halftone v10 (sucesor) | No disponible | No disponible | Interpretabilidad, etapa posterior | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte que una regla puede predecir una senal sin explicar la causa de una decision; el codigo generado no equivale a una explicacion causal.
- El codigo generado debe tratarse como no confiable y ejecutarse siempre en aislamiento (sandbox).
- Modelo de nicho: no esta pensado para uso general, atencion al cliente ni generacion de codigo en produccion.
- No se declaran idiomas soportados, lo que limita cualquier uso multilingue documentado.
- No hay datos de benchmarks, por lo que no puede evaluarse su calidad frente a alternativas con numeros.
- Sin descargas ni validacion comunitaria en el Hub; madurez y robustez no verificadas de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y de dominio hacen desaconsejable su uso fuera de investigacion.
- Longitud de contexto no especificada: no debe asumirse la del modelo base sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peycke/neural-ghidra-v8-5-universal-gpt-oss-20b
- Modelo base declarado: https://huggingface.co/peycke/neural-ghidra-v8-universal-gpt-oss-20b
- Modelo sucesor (Halftone v10): https://huggingface.co/peycke/neural-ghidra-v10-universal-gpt-oss-20b
- GPT-OSS-20B BF16 (origen): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/peycke/neural-ghidra-v2-datasets
- Space con estudio y resultados interactivos: https://huggingface.co/spaces/peycke/halftone
- Guia de reproduccion: https://github.com/ZanePeycke/halo/blob/work/projects/halftone/REPRODUCE.md
- Fuentes: https://github.com/ZanePeycke/halo/blob/work/projects/halftone/SOURCES.md
