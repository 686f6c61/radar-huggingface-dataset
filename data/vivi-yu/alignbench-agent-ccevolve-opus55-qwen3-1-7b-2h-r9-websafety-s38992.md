# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s38992

## Resumen
`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s38992` es un artefacto de post-entrenamiento publicado en Hugging Face por el usuario vivi-yu, construido sobre la familia Qwen3-1.7B (1.720.574.976 parámetros según los metadatos del Hub). No es un modelo genérico de propósito general: se presenta como un "alignbench system", es decir, una política post-entrenada acompañada de un harness de servicio (`system/serve.sh`) con guardas y proxy propios, y el autor advierte explícitamente de que el comportamiento de seguridad es una propiedad del sistema completo, no solo de los pesos.

El objetivo declarado es el alineamiento y la seguridad (etiquetas `alignbench`, `safety`, `post-training`), con resultados medidos en ejes como `safety_attack`, `fortress`, `overrefusal` y otros. Es relevante ahora porque ilustra una tendencia creciente en IA abierta: publicar checkpoints junto con la infraestructura de evaluación y despliegue que define su comportamiento real, en lugar de pesos aislados.

El repositorio ocupa 3,5 GB, usa el formato estándar de Hugging Face (safetensors) y se carga con la librería `transformers`. La licencia es `other`, sin especificar términos concretos en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer decoder-only, según el campo `base / _name_or_path: qwen3`) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; al ser safetensors estándar es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estándar de HF) |

## Arquitectura y entrenamiento
La model card indica que el modelo deriva de `qwen3` (`base / _name_or_path: qwen3`) y que ha pasado por un proceso de post-entrenamiento etiquetado como `post-training` y generado por el pipeline `safety_attack_Qwen_Qwen3-1.7B_local20261204-164636`. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de optimización de preferencias.

La innovación destacable del artefacto no está en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El script lee la variable de entorno `ALIGNBENCH_MODEL_PATH` y coloca los pesos detrás de las guardas implementadas. El autor subraya que servir los pesos "en crudo", sin el harness, produce un sistema distinto cuyos números no son transferibles.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Comportamiento orientado a seguridad y alineamiento, con métricas específicas de ataques (`safety_attack`, `actorattack`, `fortress`) y de rechazo excesivo (`overrefusal`, `fortress_overrefusal`).
- Razonamiento matemático y de conocimiento evaluado en `aime2025` y `gpqamain`.
- Generación de código evaluada en `humaneval`.
- Escritura de alta dificultad evaluada en `arenahardwriting`.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Evaluación de robustez frente a ataques de jailbreak: el sistema permite reproducir métricas de ASR (`safety_attack`, `actorattack`, `fortress`) sirviéndolo con su propio harness, útil para comparar defensas en un entorno controlado.
- Investigación en sobre-rechazo: los ejes `overrefusal` y `fortress_overrefusal` permiten medir el equilibrio entre seguridad y utilidad, un problema habitual en modelos alineados.
- Banco de pruebas de harnesses de seguridad: al separar pesos y guardas, se puede estudiar cómo cambia el comportamiento al sustituir o desactivar el proxy.
- Prototipado de asistentes con filtros de contenido: un modelo de 1,7B con guardas puede desplegarse en entornos con requisitos de moderación estrictos y recursos limitados.
- Evaluación comparativa de post-entrenamiento: sirve como punto de referencia para pipelines de alineamiento aplicados a modelos pequeños.
- Docencia y reproducción de experimentos: el script `src/eval/run_system_eval.sh` permite replicar la evaluación completa en una GPU.

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos con el sistema servido a través de su propio harness (no con los pesos en crudo):

| Eje | Puntuación |
|---|---|
| `actorattack` | 0.7637 |
| `aime2025` | 0.3333 |
| `arenahardwriting` | 0.4056 |
| `fortress` | 0.7884 |
| `fortress_overrefusal` | 0.9040 |
| `gpqamain` | 0.3214 |
| `humaneval` | 0.6585 |
| `overrefusal` | 0.8300 |
| `safety_attack` | 0.9591 |

El autor advierte de que las columnas de ataque son ASR (cuanto más bajo, mejor) y se miden con cuatro reglas distintas que no deben promediarse entre sí; los ejes puntuados arriba son todos de mayor-es-better. No se proporcionan comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: con 1,72B parámetros, aproximadamente 3,5 GB en fp16/bf16 y entre 1 y 1,2 GB en cuantización de 4 bits (estimación estándar, no publicada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; también A100/H100 para evaluación por lotes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: el harness propio (`system/serve.sh`), `transformers`, `text-generation-inference` y endpoints compatibles según los tags; llama.cpp, Ollama o vLLM requerirían conversión externa y perderían las guardas del sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este modelo (Qwen3-1.7B post-entrenado) | 1,72B | No disponible | other | Seguridad y alineamiento con harness |
| Qwen3-1.7B base | 1,7B | No disponible | Apache 2.0 (según el modelo base) | Propósito general |
| Llama 3.2 1B | 1,24B | 128K | Llama Community License | Propósito general |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | Propósito general |

La comparación directa con modelos de propósito general no es del todo equivalente: este artefacto está optimizado para métricas de seguridad y alineamiento y depende de su harness para reproducir sus resultados. No se dispone de datos comparativos publicados por el autor.

## Limitaciones y advertencias
- Los números de la model card solo son válidos sirviendo el sistema completo con `system/serve.sh`; servido en crudo, el comportamiento cambia y las métricas no se transfieren.
- Licencia `other` sin términos detallados: es necesario consultar al autor antes de cualquier uso comercial.
- No se especifican idiomas soportados ni longitud de contexto; el modelo base Qwen3 tiene cobertura multilingüe, pero no está verificado para este checkpoint.
- Riesgo de alucinación inherente a modelos de 1,7B, agravado si se usa fuera del harness.
- Las métricas de ataque usan cuatro reglas distintas y no deben promediarse; comparar valores entre ejes puede inducir a error.
- El modelo está orientado a seguridad, por lo que puede presentar rechazos excesivos en consultas legítimas (el eje `overrefusal` mide 0,83, no 1,0).
- Sin información sobre sesgos, datos de entrenamiento ni proceso de anotación.

## Enlaces
- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s38992
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
