# SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16

## Resumen

Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 es un modelo multimodal de tipo image-text-to-text resultado de una fusión por "delta-transplant" entre `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0) y `SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16` (v1.1-rc1), ambos derivados del modelo base `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. El autor de la ficha es SharkQuant y el checkpoint se publica en Hugging Face con licencia Apache 2.0.

La operación consiste en extraer el delta completo de 130 tensores de Mako Pro respecto al Qwen4 stock (90 proyecciones Gated DeltaNet y 40 proyecciones de atención dispersa) y aplicarlo en FP32 sobre Unbound v2.0 con un único redondeo a BF16. El resultado conserva el layout limpio de 33 shards de Unbound, incluyendo visión, MTP, embeddings por capa y pesos de expertos enrutados.

El modelo tiene 56.823.261.843 parámetros en BF16 y una arquitectura MoE (`Qwen4MoeForConditionalGeneration`) con atención híbrida Gated DeltaNet + atención dispersa. Es relevante para quienes buscan un checkpoint que combine el comportamiento "uncensored" de Unbound con las mejoras de código de Mako Pro, aunque el propio autor advierte que no se han ejecutado inferencias ni benchmarks end-to-end sobre esta fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (MoE híbrida: Gated DeltaNet + atención dispersa) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado en BF16; no se listan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 1.466 tensores, 113.646.523.896 bytes de tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen4MoeForConditionalGeneration` de Qwen4, una mezcla de expertos con atención híbrida que combina 90 proyecciones Gated DeltaNet (`linear_attn`) y 40 proyecciones de atención dispersa (`self_attn`). Incluye además módulos de visión, MTP (multi-token prediction) y embeddings por capa, según la descripción del merge.

El entrenamiento no es directo: la ficha describe una cadena de derivaciones. Mako Pro se construye sobre `ukisai/Swift-Qwen4-35B-A3B` (que modifica 90 proyecciones Gated DeltaNet y 40 de atención dispersa respecto al Qwen4 stock) más una mezcla de rango 64 con pesos iguales de tres adaptadores de código (⅓ Fable 5, ⅓ DeepSeek V4.1 Flash, ⅓ Kimi K3) aplicada sobre esas 90 proyecciones GDN. Sobre esa base, este checkpoint aplica el delta de 130 tensores de Mako Pro sobre Unbound v2.0 mediante la fórmula `W_merged = (W_unbound.float() + (W_mako_pro.float() - W_stock.float())).to(torch.bfloat16)`. Los 28 shards no modificados y los tensores no objetivo de los 5 shards reconstruidos (`model-00019`, `00027`, `00031`, `00032`, `00033`) permanecen bit-exactos respecto a Unbound v2.0. No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagen y texto combinados, con soporte de visión heredado de la arquitectura Qwen4.
- Generación de código, reforzada por los adaptadores de código destilados (Fable 5, DeepSeek V4.1 Flash, Kimi K3) integrados en Mako Pro.
- Predicción multi-token (MTP) presente en el checkpoint.
- Comportamiento "uncensored" heredado de Unbound v2.0, según la model card.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el autor advierte de evaluar con cuidado antes de desplegar en flujos autónomos de ejecución de herramientas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código multimodal: el modelo puede recibir capturas de pantalla de errores o diagramas junto con el código fuente y generar parches o explicaciones, aprovechando la combinación de visión y los adaptadores de código destilados.
- Revisión de código en pipelines de CI/CD: integrado como paso de análisis que procesa diff y descripciones de PR para señalar problemas, aunque el autor recomienda evaluar antes de usarlo en producción por el comportamiento uncensored.
- Análisis de documentación técnica con imágenes: extracción de información de diagramas de arquitectura, tablas escaneadas o capturas de consola para generar resúmenes estructurados.
- Generación de código asistida en IDE: uso como modelo de autocompletado o chat con contexto de imagen (por ejemplo, un wireframe o un mockup) para generar componentes de interfaz.
- Prototipado de agentes multimodales: base para experimentos de razonamiento multi-paso con entrada visual, dado el soporte de MTP y visión, con la cautela de no desplegarlo en ejecución autónoma de herramientas sin evaluación previa.
- Investigación sobre fusiones de modelos: caso de estudio reproducible de delta-transplant con auditoría de procedencia (`PROVENANCE.json`, `SHA256SUMS`), útil para validar metodologías de merge en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han ejecutado inferencias ni benchmarks end-to-end sobre este checkpoint fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos (tamaño del repo), por lo que se requiere al menos ~120 GB de VRAM para cargar el checkpoint completo en BF16 sin cuantizar.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 2× H100 80 GB o 2× A100 80 GB; una sola H100 80 GB no es suficiente para el checkpoint completo en BF16.
- Cabe en GPU consumer: no en BF16; requeriría cuantización (no se publican versiones cuantizadas en la información disponible).
- Opciones de despliegue: la librería indicada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 | 56,8 B (BF16) | no disponible | Apache 2.0 | Fusión delta-transplant; sin benchmarks publicados |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | no disponible | Base objetivo del merge; comportamiento uncensored |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 | no disponible | no disponible | no disponible | Fuente del delta de 130 tensores; adaptadores de código |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Modelo stock de Alibaba Cloud |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Referencia intermedia con modificaciones en GDN y atención dispersa |

## Limitaciones y advertencias

- No se han ejecutado inferencias ni benchmarks end-to-end sobre este checkpoint fusionado; el rendimiento real es desconocido.
- Hereda el comportamiento "uncensored" de Unbound v2.0, lo que el autor señala como motivo para evaluar con cuidado antes de desplegar en producción o en flujos autónomos de ejecución de herramientas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben retener los avisos de atribución (`NOTICE`, `NOTICE.md`, `provenance/`), incluida la cláusula de atribución de nokeep.
- El checkpoint ocupa 113,7 GB en BF16, lo que limita su despliegue a infraestructura multi-GPU o requiere cuantización no publicada.
- La fusión solo modifica 130 tensores; el resto del comportamiento proviene íntegramente de Unbound v2.0.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16
- Modelo base (Unbound v2.0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Fuente del delta (Mako Pro): https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Modelo stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia intermedia (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
