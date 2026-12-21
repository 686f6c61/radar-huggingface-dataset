# ThakiCloud/ECP-SB-27B-Research

## Resumen

ECP-SB-27B-Research es un paquete de adaptadores y cabezales de decisión publicado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B, orientado a sistemas de generación aumentada por recuperación (RAG) con una "puerta de evidencia" (*evidence gate*) que decide, tras la recuperación y antes de generar, si responder, recuperar más contexto o abstenerse. El repositorio no contiene los pesos del modelo base: solo incluye cuatro ficheros de semillas LoRA (r 8, alpha 16, aplicados a los MLP de los decoders 44 a 47), una cabeza de acción de tres vías, una cabeza de suficiencia y un manifiesto con umbrales sellados.

La propuesta técnica es un *shared backbone*: una única carga de Qwen3.8-27B en una GPU sirve dos APIs, la de generación ordinaria y la de la puerta de evidencia, mediante un plugin de vLLM. Es relevante porque plantea un patrón de despliegue que evita duplicar el modelo base para tareas de abstención y control de evidencia, aunque el propio autor lo etiqueta como despliegue de investigación y no certificado para producción: la tasa de respuestas no soportadas (UAR) agrupada es del 6,5 %, por encima del objetivo del 5 %.

El paquete se publica bajo licencia Apache-2.0, con fecha de creación en octubre de 2026 y actualización en diciembre de 2026, y sin descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.8-27B) con adaptadores LoRA en MLP de decoders 44-47 y cabezales de acción y suficiencia |
| Parametros totales | No disponible (hereda los del base Qwen/Qwen3.8-27B; el repositorio solo contiene adaptadores y cabezales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el base; la puerta de evidencia rechaza entradas de más de 2.048 tokens de prompt |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA y cabezales); los pesos base se cargan desde Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El componente añadido sobre el modelo base consiste en cuatro semillas de entrenamiento (`ecp_q12_s1` a `s4`), cada una con adaptadores LoRA de rango 8 y alpha 16 sobre los MLP de los decoders 44 a 47, una cabeza de acción de tres clases (ANSWER, RETRIEVE_MORE, ABSTAIN) y una cabeza de suficiencia. La decisión de la puerta se toma con la regla `m = log P(ANSWER) - max(log P(RETRIEVE_MORE), log P(ABSTAIN))`: se responde si `m >= tau`, donde `tau` es un umbral sellado por semilla, y en caso contrario se elige la acción más probable entre las otras dos. Los umbrales sellados son -0,236 (s1), 1,507 (s2), 1,865 (s3) y 1,707 (s4).

El entrenamiento de la puerta se realizó sobre datos sintéticos en inglés de tipo multi-hop, según indica la model card; no se detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El modelo base no se reentrenó para este paquete: los bytes de los adaptadores son idénticos a los de ECP-Q12-27B-Research-Preview. La innovación de despliegue es la carga única del backbone con dos rutas de servicio (generación y puerta) mediante un plugin de vLLM, con la rama de la puerta ejecutándose para cada token programado en la versión v0.1.0 y con sus 4 capas implementadas como copia de pesos.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen/Qwen3.8-27B.
- Puerta de evidencia previa a la generación con tres acciones: responder, recuperar más o abstenerse.
- Modo de razonamiento controlable mediante `chat_template_kwargs` con `enable_thinking` (etiquetas think del base).
- Servicio dual desde una sola carga del modelo: API de generación (`/v1/chat/completions`) y API de puerta (`/v1/gate`).
- Salida estructurada de la puerta con `action`, `raw_action`, `margin`, `tau` y `probs`.
- Soporte de despliegue en vLLM 0.28.0 mediante plugin y contenedor Docker.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Control de abstención en pipelines RAG: antes de generar, la puerta evalúa los pasajes recuperados y decide si hay evidencia suficiente; es adecuado para reducir respuestas inventadas cuando la recuperación falla, aunque con la advertencia de que la UAR del 6,5 % no cumple el objetivo del 5 %.
- Enrutado de consultas hacia recuperación adicional: cuando la acción es RETRIEVE_MORE, el orquestador puede lanzar una segunda búsqueda con la misma consulta o una reformulada, usando la puerta como clasificador ligero servido en la misma GPU.
- Evaluación de calidad de recuperación en investigación: la puerta actúa como señal automática de suficiencia de evidencia sobre pasajes sintéticos multi-hop, útil para comparar estrategias de chunking o de reranking.
- Despliegue con restricciones de VRAM: al compartir un único backbone entre generación y puerta, se evita cargar dos modelos de 27B en la misma GPU, lo que resulta adecuado en entornos con una sola H200-NVL o similar.
- Prototipado de asistentes documentales con trazabilidad: la salida estructurada (`action`, `margin`, `tau`, `probs`) permite registrar por qué el sistema respondió o se abstuvo, algo útil en auditoría interna de pipelines de investigación.
- Filtrado previo en colas de atención al cliente: las consultas con evidencia insuficiente se derivan a un humano o a una segunda búsqueda en lugar de generar una respuesta, usando la puerta como primer escalón de decisión.
- Banco de pruebas de serving con vLLM: el paquete incluye criterios de verificación de despliegue (concurrencia, tráfico mixto, reinicio tras inactividad) que sirven como plantilla para validar plugins de vLLM en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la puerta de evidencia por semilla:

| Semilla | tau sellado | UAR final |
|---|---|---|
| s1 (usada en el despliegue) | -0,236 | 0,055 |
| s2 | 1,507 | 0,061 |
| s3 | 1,865 | 0,093 |
| s4 | 1,707 | 0,047 |
| Agrupado | — | 0,065 |

Resultados de la comprobación de despliegue (1× H200-NVL, vLLM 0.28.0, semilla s1, referencia: vLLM sin modificar con los mismos flags):

| Comprobación | Resultado |
|---|---|
| Pesos base cargados una vez, un proceso GPU | PASS |
| API de generación y API de puerta responden | PASS |
| Tráfico concurrente solo de generación frente a vLLM estándar (64 prompts) | PASS: 2/64 divergentes frente a 1/64 en la comparación estándar contra estándar; p99 de diferencia de logprob 0,18749142 ≤ cota 0,18749428 (margen 0,00000286) |
| Alternancia de generación y puerta frente a vLLM estándar (16 prompts) | PASS: 0/16 divergentes |
| Decisiones de la puerta con tráfico mixto (256 elementos) | PASS: 0/256 cambios frente a la referencia offline |
| Inactividad de 600 s y reinicio con la misma configuración | PASS |
| Generación con tráfico mixto idéntica a la estándar | No demostrado: 6/64 prompts difieren de vLLM estándar (p99 de diferencia 0,25); causa no atribuida |
| Seguridad en producción | No certificada (UAR 6,5 % frente al 5 %) |
| Throughput, carga sostenida y coste | No medidos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de los pesos de Qwen/Qwen3.8-27B y de la cuantización elegida, que no se documenta.
- GPU recomendadas: la comprobación de despliegue se realizó en una H200-NVL; no se reportan otras GPU validadas.
- GPU de consumo: no disponible; no hay datos de ejecución en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM 0.28.0 con el plugin del repositorio `ecp-shared-backbone-vllm` (etiqueta v0.1.0), script `serve_sb.sh` y `docker/Dockerfile`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos según la model card.
- Restricción operativa: la puerta rechaza entradas de más de 2.048 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECP-SB-27B-Research | Base Qwen/Qwen3.8-27B + LoRA r8/alpha16 en decoders 44-47 | No disponible (puerta limitada a 2.048 tokens de prompt) | UAR agrupada 0,065; sin benchmarks públicos | Apache-2.0 | Hugging Face, repo de 0,0 GB (solo adaptadores) |
| ECP-Q12-27B-Research-Preview | Mismo base y adaptadores idénticos en bytes | No disponible | UAR por semilla 0,047-0,093; misma puerta | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (según nombre del modelo) | No disponible | No disponible | Apache-2.0 (según la model card) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de Qwen/Qwen3.8-27B en la información proporcionada, por lo que la comparación se limita a parámetros declarados, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de investigación: el paquete no está certificado para producción; la UAR agrupada del 6,5 % no alcanza el objetivo del 5 % y el autor indica explícitamente que no debe usarse la puerta como control de seguridad.
- Verificación de versión: solo verificado en vLLM 0.28.0; el port a vLLM 0.31 está planificado y no verificado.
- Coste de la rama de puerta: en v0.1.0 se ejecuta para cada token programado y sus 4 capas son una copia de pesos.
- Dominio de entrenamiento: la puerta se entrenó y evaluó con datos sintéticos en inglés multi-hop; la transferencia a documentos reales no está medida.
- Evidencia parcial: los estados de evidencia parcial se responden entre un 4 % y un 10 % de las veces según la semilla.
- Tráfico mixto: la generación con tráfico mixto no es bit-idéntica al modelo base (6/64 prompts difieren, p99 de diferencia 0,25, causa no atribuida).
- Margen estrecho en la comprobación de concurrencia: el criterio p99 se superó por 0,00000286; dos ejecuciones anteriores con versiones previas de los criterios fallaron y constan en el registro.
- Cobertura de la comprobación: un único conjunto fijo de 64 prompts de generación, 16 prompts alternos y 256 elementos de puerta; sin medición de throughput, carga sostenida ni coste.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Licencia: Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales indicadas, pero sujeta a las condiciones del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakiCloud/ECP-SB-27B-Research
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paquete previo con los mismos adaptadores: https://huggingface.co/ThakiCloud/ECP-Q12-27B-Research-Preview
- Código de servicio (plugin de vLLM, gate front, Docker, ejemplos): https://github.com/ThakiCloud/ecp-shared-backbone-vllm (etiqueta v0.1.0)
- Tarjeta en coreano: [MODEL_CARD.ko.md](./MODEL_CARD.ko.md) (referenciada en la model card)
