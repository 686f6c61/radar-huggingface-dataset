# nokkela-ai/o11y-1-flash-fp8

## Resumen

O11y-1 Flash FP8 es una cuantización en FP8 E4M3 del modelo O11y-1 Flash, un modelo de visión y lenguaje de 27.000 millones de parámetros desarrollado por Grafana Labs y especializado en tareas de observabilidad: construcción de dashboards, escritura de consultas y análisis de incidentes sobre infraestructura propia. Esta versión, publicada por nokkela-ai, reduce el checkpoint BF16 original a 30,9 GB (el 55,6 % del tamaño original) mediante cuantización por bloques de 128 × 128 sin datos de calibración, lo que permite ejecutarlo en una única GPU.

El modelo parte de Qwen3.8-27B y fue ajustado con LoRA sobre 11.976 ejemplos de turnos de asistente procedentes de sesiones completas de agente generadas con Grafana Assistant. Está diseñado para funcionar junto al servidor MCP de Grafana y conserva tanto la torre de visión como la capacidad de decodificación especulativa por predicción de múltiples tokens (MTP).

Su relevancia actual radica en que el modelo BF16 de origen obtiene un 81,3 % de Pass^3 en o11y-bench 1.1 (52 de 64 tareas resueltas en los tres intentos), frente al 64,1 % de la configuración publicada de mayor rendimiento de Qwen3.8-27B, y mantiene el rendimiento de instrucciones y razonamiento del modelo base (79 en IFBench y 30,2 en HLE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 48 capas de atención lineal Gated DeltaNet y 16 capas de atención completa, más capa MTP; torre de visión |
| Parametros totales | 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 (`float8_e4m3fn`) por bloques de 128 × 128, activaciones FP8 dinámicas, tensores no cuantizados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.606 tensores: 407 pesos FP8, 407 tensores de escala por bloque y 792 sin cuantizar) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de visión y lenguaje construido sobre Qwen3.8-27B. La pila de decodificación combina 48 capas de atención lineal con proyecciones Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 16 capas de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), más una capa de predicción de múltiples tokens (MTP) que habilita decodificación especulativa. Las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) se distribuyen en 64 capas de decodificador y en la capa MTP. La torre de visión, los embeddings de tokens, el `lm_head`, las RMSNorm y los parámetros de estado, convolución y compuertas de Gated DeltaNet permanecen en BF16, idénticos byte a byte a la versión completa.

El ajuste fino se realizó con LoRA (fusionado en los pesos BF16 antes de cuantizar) usando Axolotl y DeepSpeed sobre 11.976 ejemplos de turnos de asistente extraídos de sesiones de agente completas y funcionales generadas ejecutando Grafana Assistant sobre tareas de evaluación internas con datos sintéticos. La cuantización es determinista y sin datos: cada peso se divide en bloques de 128 × 128, se calcula `scale = max(abs(block)) / 448` en FP32, se divide, se recorta a `[-448, 448]` y se convierte a `float8_e4m3fn` con redondeo al par más cercano. El error de reconstrucción medio por peso, medido como norma de Frobenius relativa, fue del 2,65 % (máximo 2,65 %) en los 407 pesos FP8. El procedimiento se validó reproduciendo bit a bit el checkpoint oficial Qwen3.8-27B-FP8 en los 26 tensores comprobados.

## Capacidades

- Generación de texto, razonamiento e instrucciones generales heredadas de Qwen3.8-27B (79 en IFBench y 30,2 en HLE en la versión BF16).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante la torre de visión conservada en BF16.
- Escritura de consultas y construcción de dashboards de observabilidad en el ecosistema Grafana.
- Investigación de incidentes sobre infraestructura propia en sesiones de agente de múltiples pasos.
- Uso de herramientas mediante el servidor MCP de Grafana (`mcp-grafana`).
- Decodificación especulativa por predicción de múltiples tokens (MTP), que acelera la generación.
- Conversación multi-turno con plantilla de chat y valores de generación idénticos a la versión BF16.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación de incidentes en producción: un agente conectado al servidor MCP de Grafana puede consultar métricas, logs y trazas, correlacionar señales entre fuentes y proponer una causa raíz dentro de una sesión multi-paso, aprovechando el ajuste sobre sesiones reales de agente.
- Generación y revisión de consultas PromQL o LogQL: el modelo escribe consultas correctas para el esquema de la infraestructura y puede iterar sobre errores de sintaxis o resultados inesperados en conversación multi-turno.
- Construcción asistida de dashboards: a partir de una descripción textual o de una captura de pantalla, el modelo propone paneles, métricas y umbrales de alerta; la torre de visión permite interpretar imágenes de dashboards existentes.
- Análisis de capturas de paneles y alertas: la capacidad de visión permite adjuntar una imagen de un gráfico o de una alerta y pedir diagnóstico o explicación del comportamiento observado.
- Automatización de guardias (on-call): integrado en un agente MCP, el modelo resume alertas entrantes, consulta el estado de los servicios afectados y redacta un informe inicial para el ingeniero de guardia.
- Despliegue en una sola GPU para equipos de plataforma: al ocupar 30,9 GB en FP8, cabe en una GPU de 40 GB o en una RTX PRO 6000 Blackwell, lo que permite ejecutar el agente de observabilidad en infraestructura propia sin depender de APIs externas.
- Evaluación comparativa de configuraciones de observabilidad: el modelo puede servir como base para experimentos de agentes sobre tareas de o11y-bench, ya que su formato FP8 es idéntico al de Qwen3.8-27B-FP8 y simplifica el intercambio de checkpoints.

## Benchmarks y rendimiento

Los resultados de o11y-bench, IFBench y HLE se midieron sobre el modelo BF16 de origen, no sobre este checkpoint FP8. No se ha realizado una ejecución completa de benchmarks sobre FP8.

| Benchmark | O11y-1 Flash (BF16) | Qwen3.8-27B | Notas |
|---|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3 % (52/64) | 64,1 % (41/64) | Medido en BF16; el resultado situaría al modelo en el puesto 24 global y 2 entre configuraciones de pesos abiertos en la instantánea del leaderboard del 4 de diciembre de 2026 |
| IFBench | 79 | 79,5 | Diferencia dentro del ruido de evaluación |
| HLE | 30,2 | 30,8 | Diferencia dentro del ruido de evaluación |

Fidelidad de la cuantización FP8: error de reconstrucción medio del 2,65 % (máximo 2,65 %) por peso, medido como norma de Frobenius relativa entre el peso desconectado y el peso BF16, en los 407 pesos FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 30,9 GB en disco; en GPU se necesita espacio para los pesos FP8, los tensores BF16 no cuantizados (torre de visión, embeddings, `lm_head`, normas) y la caché KV. No se proporciona una cifra exacta de VRAM pico.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (utilizada para la cuantización); cualquier GPU con soporte FP8 y al menos 40 GB de memoria, como A100 40 GB o H100.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización adicional, ya que el checkpoint supera ese tamaño.
- Opciones de despliegue: vLLM (la cuantización se validó con vLLM 0.34.0 y el formato es compatible con `vllm/vllm-openai`); el formato FP8 E4M3 por bloques con `quantization_config` es el mismo que el de Qwen3.8-27B-FP8. Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles. Se conserva la decodificación especulativa MTP, que reduce la latencia de generación respecto a la decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O11y-1 Flash FP8 (este) | 27B | No disponible | 81,3 % Pass^3 en o11y-bench 1.1 (BF16) | Apache 2.0 | Hugging Face, 30,9 GB |
| O11y-1 Flash BF16 | 27B | No disponible | 81,3 % Pass^3 en o11y-bench 1.1 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 64,1 % Pass^3 en o11y-bench 1.1; 79,5 IFBench; 30,8 HLE | No disponible en la información | Hugging Face |
| Qwen3.8-27B-FP8 | 27B | No disponible | No disponible | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks de o11y-bench, IFBench y HLE corresponden al modelo BF16 de origen; no se ha ejecutado una evaluación completa sobre este checkpoint FP8.
- La cuantización introduce un error de reconstrucción del 2,65 % por peso; el impacto funcional en tareas de agente no está cuantificado en la información disponible.
- El modelo está especializado en observabilidad y en el ecosistema Grafana; su rendimiento fuera de ese dominio depende del modelo base Qwen3.8-27B y no está evaluado en esta ficha.
- Riesgo de alucinación en consultas, métricas o diagnósticos de incidentes: no se proporcionan datos específicos sobre tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Longitud de contexto: no disponible; conviene verificarla antes de diseñar flujos con historiales largos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de la licencia.
- El checkpoint está pensado para ejecutarse con vLLM y el formato FP8 por bloques; otros motores de inferencia pueden no soportar este `quantization_config`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nokkela-ai/o11y-1-flash-fp8
- Modelo base BF16: https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo upstream Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint oficial Qwen3.8-27B-FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
