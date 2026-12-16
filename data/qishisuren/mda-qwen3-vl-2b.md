# qishisuren/MDA-Qwen3-VL-2B

## Resumen

MDA-Qwen3-VL-2B es un adaptador de tipo LoRA y ruta lateral (side pathway) desarrollado por el usuario qishisuren sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo vision-language de 2.000 millones de parametros. El adaptador implementa MDA (Modality-Depth Attention), una tecnica presentada en el articulo "Modality-Depth Routing for Visual Reasoning in VLM Post-Training" (NeurIPS 2026, poster), que introduce una via lateral pequena en cada frontera de bloque del transformer para que los flujos visual y textual puedan acceder a distintas profundidades del modelo.

El adaptador anade aproximadamente 1,05 millones de parametros, alrededor del 0,05% del backbone de 2B, lo que lo convierte en una intervencion de post-entrenamiento muy ligera. El repositorio contiene unicamente el adaptador (pesos LoRA en `adapter_model.safetensors` y pesos de la ruta lateral en `attnres_weights.pt`), no el modelo base, que debe descargarse por separado. Su relevancia radica en que propone una alternativa eficiente en parametros para mejorar el razonamiento visual en VLMs sin reentrenar el backbone completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA + ruta lateral MDA) sobre backbone Qwen3-VL-2B-Instruct (transformer multimodal) |
| Parametros totales | No disponible para el adaptador completo; el adaptador anade ~1,05 M de parametros (~0,05% del backbone de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y `.pt` (pesos de la ruta lateral MDA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parametros. Sobre el se aplica un adaptador PEFT que combina pesos LoRA con una ruta lateral MDA denominada "attnres" (version v5 en la configuracion de ejemplo). Esta ruta lateral se inserta en cada frontera de bloque del transformer y permite que los flujos visual y textual "dibujen" de profundidades distintas del modelo, con compuertas (gates) por bloque. La configuracion de ejemplo usa un `bottleneck_dim` de 128 y desactiva el modo `cross_modal`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El articulo asociado (Ren et al., NeurIPS 2026) describe el metodo como una tecnica de post-entrenamiento para razonamiento visual en VLMs, pero los detalles de datos de entrenamiento no aparecen en la model card.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Razonamiento visual multimodal, objetivo principal del adaptador MDA.
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidades heredadas del backbone Qwen3-VL-2B-Instruct (no detalladas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Razonamiento visual en investigacion: el adaptador permite evaluar la tecnica MDA sobre el backbone Qwen3-VL-2B-Instruct con un coste de parametros minimo (~1,05 M), ideal para reproducir experimentos del articulo NeurIPS 2026.
- Prototipado de VLMs ligeros: al anadir solo un 0,05% de parametros al backbone, se puede experimentar con routing por profundidad sin necesidad de reentrenar el modelo completo.
- Descripcion de imagenes en entornos con recursos limitados: el backbone de 2B es pequeno y el adaptador apenas incrementa el coste de inferencia, adecuado para despliegues con GPU consumer.
- Investigacion academica en post-entrenamiento de VLMs: sirve como referencia implementada de la tecnica Modality-Depth Attention para comparar con otros metodos de adaptacion (LoRA estandar, adapters, etc.).
- Evaluacion comparativa de variantes de adaptador: la configuracion permite variar `attnres_version`, `bottleneck_dim` y `cross_modal`, facilitando estudios de ablacion.
- Integracion en pipelines de vision-lenguaje experimentales: el modulo `model` es compatible con `generate` de HuggingFace, lo que facilita su uso en scripts de evaluacion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone Qwen3-VL-2B-Instruct de 2B parametros requiere aproximadamente 4-5 GB en precision FP16 y menos con cuantizacion, pero la model card no proporciona cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable por el tamano del backbone (2B), pero no confirmado en la documentacion.
- Opciones de despliegue: el codigo de inferencia esta en https://github.com/qishisuren123/mda-vlm y usa un modulo `load_eval_model` compatible con HuggingFace `generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDA-Qwen3-VL-2B (este) | ~1,05 M de adaptador sobre backbone de 2B | No disponible | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-VL-2B-Instruct | 2B | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros adaptadores LoRA sobre VLMs de ~2B | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros y licencia, ya que no hay benchmarks publicados para este adaptador.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; es imprescindible descargar el backbone Qwen/Qwen3-VL-2B-Instruct por separado para poder usar el modelo.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del backbone Qwen3-VL-2B-Instruct por separado.
- El adaptador depende de codigo de inferencia externo (repositorio GitHub) con flags especificos (`--attnres_version v5`, `--bottleneck_dim 128`, `--no_cross_modal`); una configuracion incorrecta puede degradar el rendimiento.
- Al ser un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en produccion ni validacion independiente.
- No hay informacion sobre cuantizacion, lo que limita las opciones de despliegue eficiente en hardware restringido.

## Enlaces

- Hugging Face: https://huggingface.co/qishisuren/MDA-Qwen3-VL-2B
- Repositorio de inferencia: https://github.com/qishisuren123/mda-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Articulo citado: Ren, Yiming; Xu, Yiran; Shi, Chufan; Qiao, Yu; Wang, Junjie; Yang, Yujiu. "Modality-Depth Routing for Visual Reasoning in VLM Post-Training". NeurIPS 2026 (poster).
