# Niermata/Qwen3.8-2.4T-A95B

## Resumen

Qwen3.8-2.4T-A95B es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) publicado por Niermata en Hugging Face, con 2,4 billones de parametros totales y 95.000 millones activos por token. Se presenta como la primera generacion de la familia Qwen que lleva al terreno abierto un modelo de clase Qwen-Max, construida sobre la base arquitectonica de Qwen3.5 y orientada a tareas de programacion, trabajo profesional, investigacion y agentes de largo horizonte. La arquitectura combina capas de atencion lineal Gated DeltaNet con capas de atencion con compuerta (Gated Attention), intercaladas con bloques MoE de 512 expertos.

El modelo se distribuye en formato Transformers (safetensors) y es compatible con motores de inferencia como vLLM, SGLang y TokenSpeed. Su longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens. La version oficial gestionada, Qwen3.8-Max, anade entrada de vision, modo no-thinking y herramientas integradas, pero no forma parte de este repositorio de pesos abiertos. El repositorio ocupa aproximadamente 4,89 TB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM MoE hibrida: 23 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)) |
| Parametros totales | 2.446.182.725.504 (2,4T) |
| Parametros activos | 95B (10 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen3.8-max (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (Transformers) |
| Dimension oculta | 8192 |
| Numero de capas | 92 |
| Vocabulario / embedding | 248.320 (padded) |
| Expertos MoE | 512 (dimension intermedia 2048) |
| Cabezas Gated DeltaNet | 128 para V, 16 para QK, dimension 128 |
| Cabezas Gated Attention | 64 para Q, 4 para KV, dimension 256, RoPE 64 |
| MTP (Multi-Token Prediction) | entrenado con multiples pasos |
| Tamano del repositorio | 4892,4 GB |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido de atencion y mezcla de expertos. Cada bloque de la red se organiza en 23 repeticiones de la secuencia: tres subcapas de Gated DeltaNet seguidas de MoE, y una subcapa de Gated Attention seguida de MoE. Las Gated DeltaNet son mecanismos de atencion lineal con 128 cabezas para V y 16 para QK (dimension 128), pensados para reducir el coste computacional en contextos muy largos. Las Gated Attention emplean atencion clasica con 64 cabezas de consulta y 4 de clave-valor (dimension 256) y RoPE de dimension 64. La mezcla de expertos cuenta con 512 expertos, de los que se activan 10 enrutados mas 1 compartido por token, con dimension intermedia de 2048.

El entrenamiento cubre las fases de preentrenamiento y postentrenamiento. El modelo incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos, lo que habilita decodificacion especulativa nativa y mejora el throughput de generacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Si se menciona un mecanismo de control flexible del razonamiento mediante el parametro `reasoning_effort` y la retencion de contexto de razonamiento historico mediante `preserve_thinking`, lo que implica un modo de pensamiento configurable en profundidad.

## Capacidades

- Generacion de texto conversacional y de proposito general en formato causal.
- Razonamiento de multiples pasos con profundidad ajustable mediante `reasoning_effort`.
- Retencion de contexto de razonamiento entre turnos mediante `preserve_thinking`.
- Programacion y tareas de agente de codigo (evaluado en Terminal Bench 2.1 y SWE-bench Pro).
- Ejecucion agentica autonoma con planificacion y manejo de retroalimentacion del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Contexto largo nativo de 262.144 tokens, extensible a 1.010.000.
- Decodificacion especulativa mediante Multi-Token Prediction.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o tool calling nativo: no disponible en los pesos abiertos (la version gestionada Qwen3.8-Max anade vision y herramientas integradas).

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar sobre terminales y repositorios resolviendo tareas de SWE-bench Pro con puntuaciones de 80,0 en la version Max, lo que lo hace adecuado para pipelines de reparacion automatica de bugs y refactorizacion guiada por tests.
- Asistentes de desarrollo integrados en IDE: con contexto extensible a 1M tokens, puede mantener en memoria repositorios completos y archivos de configuracion, respondiendo con coherencia entre multiples ficheros.
- Investigacion y analisis documental de largo alcance: la ventana de 262.144 tokens nativos permite procesar informes extensos, articulos cientificos o expedientes legales sin troceado agresivo.
- Automatizacion de tareas profesionales multi-paso: con planificacion autonoma y manejo de feedback del entorno, es adecuado para flujos que requieren consultar APIs, ejecutar comandos y verificar resultados.
- Generacion de codigo en produccion: la compatibilidad con vLLM, SGLang y TokenSpeed permite desplegarlo detras de APIs compatibles con OpenAI y con endpoints del Hub.
- Razonamiento configurable en atencion al cliente tecnica: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento segun la complejidad de la consulta, equilibrando latencia y calidad.
- Evaluacion comparativa de modelos frontera: util como referencia abierta de clase Max para benchmarking interno frente a modelos propietarios.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la version gestionada Qwen3.8-Max, no necesariamente a los pesos abiertos de este repositorio.

| Benchmark | Opus 4.8 | Fable 5 | GPT 5.6 Sol (max) | Qwen3.7-Max | Qwen3.8-Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 | 84,6 | 84,6 | 88,8 | 74,5 | 86,6 |
| SWE-bench Pro | 69,2 | 80,0 | 64,6 | 60,6 | no disponible (truncado) |

El resto de filas de la tabla de benchmarks aparece truncada en la informacion proporcionada, por lo que no se pueden reproducir. No se han publicado resultados de benchmarks especificos para los pesos abiertos de Qwen3.8-2.4T-A95B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,4T de parametros totales y pesos en safetensors (repositorio de 4,89 TB), la inferencia en precision completa requiere un cluster multi-nodo; en cuantizacion agresiva (4 bits) el peso rondaria 1,2 TB, aun fuera de cualquier GPU individual.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el despliegue realista exige nodos con multiples H100/H200 o B200 con interconnect de alta velocidad.
- Cabe en GPU consumer: no. Ni siquiera con cuantizacion extrema el modelo cabe en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed (mencionados explicitamente en la model card). No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La presencia de MTP (Multi-Token Prediction) sugiere mejoras de throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-2.4T-A95B | 2,4T totales / 95B activos | 262K nativos, hasta 1M | qwen3.8-max (other) | Pesos abiertos en HF |
| Qwen3.8-Max (gestionado) | no disponible | 1M por defecto | propietaria | API Qwen Cloud |
| Qwen3.7-Max | no disponible | no disponible | propietaria | API |
| Opus 4.8 | no disponible | no disponible | propietaria | API |
| Fable 5 | no disponible | no disponible | propietaria | API |
| GPT 5.6 Sol (max) | no disponible | no disponible | propietaria | API |

La comparativa de rendimiento disponible se limita a las dos filas de benchmarks mostradas arriba. Los modelos propietarios comparados no publican parametros ni contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "qwen3.8-max" etiquetada como "other": las condiciones exactas no se detallan en la informacion proporcionada; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- El repositorio no registra descargas ni likes, y el modelo tiene fecha de creacion 2026-12-18; no hay evidencia de validacion independiente de los pesos.
- Los benchmarks publicados corresponden a Qwen3.8-Max (version gestionada con vision y herramientas), no a los pesos abiertos; el rendimiento real de este repositorio puede diferir.
- No se especifican idiomas soportados ni datos de sesgo; el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se aportan tasas de calibracion ni evaluaciones de factualidad.
- El tamano de 4,89 TB y los 2,4T de parametros hacen inviable el despliegue fuera de infraestructura de datacenter; no hay guias de cuantizacion publicadas.
- El contexto extendido a 1M tokens requiere tecnicas adicionales de extension no detalladas en la model card.
- La model card aparece truncada en la seccion de benchmarks, por lo que faltan resultados de otras categorias (razonamiento, matematicas, conocimiento).
- No se documenta el proceso de postentrenamiento (RLHF, DPO u otros), lo que limita la evaluacion de alineacion y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Niermata/Qwen3.8-2.4T-A95B
- Blog de Qwen3.8-Max: https://qwen.ai/blog?id=qwen3.8
- Qwen Studio: https://chat.qwen.ai/?models=qwen3.8-max
- Qwen Cloud: https://www.qwencloud.com
- Qwen3.8-Max Overview: https://www.qwencloud.com/models/qwen3.8-max
