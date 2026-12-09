# smallyanuchi/latentqa-qwen3-8b-rerun

## Resumen

LatentQA decoder para Qwen3-8B es un adaptador LoRA (PEFT) entrenado por el usuario smallyanuchi que implementa el método LatentQA descrito por Pan et al. (arXiv 2412.08686). No es un modelo de lenguaje generativo al uso, sino una sonda entrenada para leer las activaciones internas de Qwen3-8B y responder preguntas sobre ellas: el decodificador recibe la activación de una capa intermedia del modelo base y produce una respuesta en lenguaje natural sobre el contenido latente de esa activación. El objetivo es la interpretabilidad mecanicista, no la generación de texto convencional.

Este repositorio concreto es un reentrenamiento de verificación ("rerun") del adaptador original `smallyanuchi/latentqa-qwen3-8b`, ejecutado el 5 de diciembre de 2026 con el comando exacto del README del paper (commit de código a2dcb6f). Se trata, por tanto, de un artefacto de investigación de un autor individual, sin licencia declarada, sin pipeline definido y sin métricas de benchmarks publicadas. Su interés es acotado: sirve como referencia reproducible del método LatentQA aplicado a una familia de modelos distinta de la del paper original (Llama-3-8B).

La relevancia es metodológica. El autor documenta una discrepancia importante: la receta del paper (5 épocas) produce una pérdida en held-out de 2.19, mientras que el checkpoint de la época 3, usado en el decodificador original, alcanza 1.53, con un mínimo en la primera época (1.22). Además, en pruebas sobre un "model organism" de consejos arriesgados, ninguno de los dos checkpoints responde "Yes" a la pregunta de riesgo, lo que sugiere limitaciones prácticas del decodificador en ese escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B; decodificador LatentQA con activaciones parcheadas en la capa 0 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 2.9 GB |
| Capa de activacion leida | 18 de 36 del Qwen3-8B base |
| Configuracion LoRA | r 16, alpha 32, dropout 0.05, modulos de atencion, MLP y lm_head |
| Datos de entrenamiento | 64.840 ejemplos (stimulus_completion, stimulus, control, qa.json) |
| Checkpoints incluidos | final/ (epoca 5), epoch2/ (epoca 3) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema LatentQA: se extraen activaciones del modelo base Qwen3-8B en la capa 18 de 36 (el paper usa la capa 15 de 32 para Llama-3-8B) y se inyectan en la capa 0 de un decodificador, que se entrena con LoRA para responder preguntas sobre esas activaciones. La configuración LoRA es r=16, alpha=32, dropout=0.05, aplicada a atención, MLP y lm_head. El entrenamiento usó batch 4 con acumulación de gradiente 8, 5 épocas, learning rate 3e-5 y una única GPU H200.

Los datos provienen de los ficheros del paper `stimulus_completion`, `stimulus` y `control` junto con `qa.json`, totalizando 64.840 ejemplos; el fichero `system.json` no se utilizó. La pérdida en held-out registrada en `heldout_loss.jsonl` es 1.22, 1.31, 1.53, 1.81 y 2.19 para las épocas 1 a 5, lo que indica sobreajuste a partir de la primera época. El autor incluye dos checkpoints: `final/` (época 5, receta del paper) y `epoch2/` (época 3, el usado en el decodificador original).

## Capacidades

- Lectura de activaciones latentes: responde preguntas en lenguaje natural sobre el contenido de la activación de la capa 18 de Qwen3-8B.
- Interpretabilidad mecanicista: permite inspeccionar qué información codifica una representación interna concreta.
- No es un modelo generativo autónomo: requiere el modelo base Qwen3-8B y el pipeline de extracción e inyección de activaciones.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponibles (no declaradas).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: analizar qué conceptos codifica la capa 18 de Qwen3-8B mediante preguntas dirigidas al decodificador, comparando con los resultados del paper en Llama-3-8B.
- Reproducibilidad de LatentQA: el repositorio sirve como referencia para replicar el método con el comando exacto del README del paper y verificar la pérdida en held-out.
- Auditoría de "model organisms": el autor lo probó sobre un modelo con consejos arriesgados para comprobar si el decodificador detecta la intención de riesgo; útil como caso negativo documentado.
- Estudio de sobreajuste en sondas: comparar `final/` (época 5) y `epoch2/` (época 3) permite analizar cómo degrada la pérdida en held-out con más épocas.
- Base para experimentos con otras capas: el pipeline de extracción e inyección puede adaptarse para leer capas distintas de la 18 y estudiar la distribución de información.
- Docencia y divulgación: ejemplo práctico y reproducible de un decodificador de activaciones entrenado con LoRA sobre un modelo de 8 mil millones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida en held-out por época:

| Checkpoint | Epoca | Held-out loss |
|---|---|---|
| (epoca 1) | 1 | 1.22 |
| (epoca 2) | 2 | 1.31 |
| `epoch2/` | 3 | 1.53 |
| (epoca 4) | 4 | 1.81 |
| `final/` | 5 | 2.19 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 2.9 GB y requiere cargar además Qwen3-8B en precisión completa o cuantizada, por lo que el consumo vendrá dominado por el modelo base.
- GPU de entrenamiento documentada: una H200 (el autor indica "one GPU (H200)").
- GPU recomendadas para inferencia: no disponibles; dependerán del modelo base Qwen3-8B y del pipeline de extracción de activaciones.
- Viabilidad en GPU de consumo: no confirmada; el modelo base de 8 mil millones en cuantización de 4 bits podría caber en GPUs de 16-24 GB, pero no se documenta.
- Opciones de despliegue: PEFT sobre transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el flujo de parcheo de activaciones no encaja directamente con esos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentqa-qwen3-8b-rerun | LoRA LatentQA sobre Qwen3-8B | adaptador (base 8B) | no disponible | no disponible | Hugging Face |
| smallyanuchi/latentqa-qwen3-8b | LoRA LatentQA sobre Qwen3-8B (original) | adaptador (base 8B) | no disponible | no disponible | Hugging Face |
| LatentQA del paper (Pan et al.) | Decodificador LatentQA sobre Llama-3-8B | adaptador (base 8B) | no disponible | no disponible | Código del paper (commit a2dcb6f) |

No se dispone de datos de rendimiento comparables entre estas variantes más allá de la pérdida en held-out reportada para este reentrenamiento.

## Limitaciones y advertencias

- No es un modelo de propósito general: sin el pipeline de extracción e inyección de activaciones no produce respuestas útiles.
- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-8B, puede reflejar sus sesgos.
- Riesgo de alucinación: el decodificador genera respuestas en lenguaje natural sobre activaciones, por lo que puede producir interpretaciones incorrectas de la representación interna.
- Sobreajuste documentado: la pérdida en held-out sube desde la primera época (1.22 a 2.19 en la quinta), lo que sugiere que `final/` no es el mejor checkpoint.
- Resultado negativo en el caso de riesgo: en el model organism de consejos arriesgados, ninguno de los dos checkpoints responde "Yes" a la pregunta de riesgo, lo que limita su utilidad como sonda de intención.
- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Artefacto de investigación de un autor individual, con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smallyanuchi/latentqa-qwen3-8b-rerun
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador original: https://huggingface.co/smallyanuchi/latentqa-qwen3-8b
- Paper LatentQA (Pan et al.): https://arxiv.org/abs/2412.08686
