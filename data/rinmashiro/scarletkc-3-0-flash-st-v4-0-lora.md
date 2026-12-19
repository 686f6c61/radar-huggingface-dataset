# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-LoRA es un adaptador LoRA de PEFT (rango 16, `lora_alpha=32`, `lora_dropout=0.0`) publicado por RINMASHIRO sobre el modelo base ScarletKc/ScarletKc-3.0-Flash, fijado a la revisión `285da6f2bc911611fe8e7c8340108943a0381420`. El adaptador entrena 16,22 millones de parámetros repartidos en 220 matrices: proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones de atención lineal Gated DeltaNet (`in_proj_qkv`, `out_proj`) y proyecciones del experto compartido del MoE (`mlp.shared_expert.gate_proj`, `up_proj`, `down_proj`).

El objetivo declarado es el ajuste fino para rol, escritura creativa e integración con SillyTavern, con entrenamiento que incluye DPO según las etiquetas del repositorio. El modelo base emplea una arquitectura híbrida de atención completa más atención lineal Gated DeltaNet y mezcla de expertos (MoE), lo que explica que el adaptador solo toque el experto compartido y no los expertos enrutados.

Es relevante porque demuestra un patrón de adaptación de bajo coste (0,1 GB de repositorio) sobre un MoE híbrido moderno, con pesos publicados también como modelo fusionado en BF16 y como cuantizaciones GGUF con imatrix, lo que facilita su despliegue tanto en `transformers` como en `llama.cpp`. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base híbrida: atención completa + atención lineal Gated DeltaNet + MoE con experto compartido |
| Parametros totales | 16,22 M entrenables en el adaptador (220 matrices); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (el base es MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (repositorio hermano); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base multimodal con pipeline `image-text-to-text` que combina tres mecanismos: capas de atención completa clásica, capas de atención lineal Gated DeltaNet (una variante de atención con estado recurrente que reduce el coste cuadrático) y capas de mezcla de expertos con un experto compartido siempre activo. El LoRA de rango 16 con `lora_alpha=32` (escala efectiva 2) se inserta en 220 matrices: las cuatro proyecciones de atención completa, las dos proyecciones de la atención lineal y las tres proyecciones del experto compartido del MoE.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la receta de DPO más allá de la etiqueta `dpo` en el repositorio. El adaptador está estrictamente anclado a una revisión concreta del base, lo que indica que el entrenamiento se realizó contra esa instantánea y que cargarlo sobre otra revisión puede producir incompatibilidades. Existen versiones derivadas: un modelo fusionado en BF16 y cuantizaciones GGUF generadas con imatrix.

## Capacidades

- Generación de texto creativo y narrativa, con foco declarado en escritura creativa y roleplay.
- Diálogo de rol multi-turno orientado a SillyTavern.
- Procesamiento de imagen y texto (pipeline `image-text-to-text` heredado del base).
- Multilingüe limitado a chino, inglés y japonés.
- Ajuste mediante DPO para alinear respuestas de rol, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Personajes conversacionales en SillyTavern: el adaptador está entrenado específicamente para este entorno y el formato de rol, por lo que se carga sobre el base con `PeftModel.from_pretrained` y se usa directamente en el frontend de chat.
- Escritura creativa asistida: generación de ficción, diálogos y descripciones con estilo consistente, aprovechando el ajuste DPO para mantener el tono del personaje.
- Prototipado de chatbots de rol en producción: al ser un adaptador de 0,1 GB, permite mantener un único base en memoria y cambiar de personalidad cargando distintos LoRA, reduciendo el coste de almacenamiento frente a modelos fusionados.
- Despliegue en local con llama.cpp u Ollama: usando la versión GGUF con imatrix del repositorio hermano, se puede ejecutar en equipos de consumo sin GPU de datacenter.
- Evaluación comparativa de adaptadores: el tamaño reducido y la fijación a una revisión concreta del base facilitan experimentos reproducibles de ajuste fino sobre MoE híbridos.
- Generación de narrativa multilingüe en chino, inglés y japonés: útil para proyectos de ficción interactiva con audiencia en esos tres idiomas.
- Integración en pipelines de `transformers` con `trust_remote_code=True`: el código de ejemplo de la model card permite cargar base y adaptador en BF16 con `device_map="auto"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado, ya que depende del tamaño del modelo base, que no se publica. El adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: no disponible; el código de ejemplo usa `torch.bfloat16` y `device_map="auto"`, lo que sugiere GPU con soporte BF16 (A100, H100, RTX 4090 o similares).
- Cabe en GPU de consumo: no se puede confirmar sin conocer el tamaño del base; la existencia de GGUF con imatrix indica que el autor prevé despliegue en hardware limitado.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), `llama.cpp` u Ollama mediante la versión GGUF del repositorio hermano.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-LoRA | LoRA PEFT sobre MoE híbrido | 16,22 M entrenables | no disponible | Apache 2.0 | Adaptador para rol y escritura creativa; zh/en/ja |
| ScarletKc-3.0-Flash-ST-v4.0 (fusionado) | Modelo fusionado BF16 | no disponible | no disponible | Apache 2.0 | Mismo ajuste, sin necesidad de cargar PEFT |
| ScarletKc-3.0-Flash-ST-v4.0-GGUF | Cuantizaciones GGUF imatrix | no disponible | no disponible | Apache 2.0 | Orientado a llama.cpp y hardware de consumo |

No se dispone de información sobre otros adaptadores LoRA comparables del mismo autor ni de modelos de rol de referencia con los que contrastar métricas.

## Limitaciones y advertencias

- El adaptador está fijado a la revisión `285da6f2bc911611fe8e7c8340108943a0381420` del base; cargarlo sobre otra revisión puede fallar o degradar el comportamiento.
- Solo se ajustan 220 matrices (atención completa, atención lineal y experto compartido); los expertos enrutados del MoE no se modifican, por lo que el efecto del ajuste puede ser limitado en dominios que dependan de esos expertos.
- No hay benchmarks publicados, por lo que el rendimiento real frente al base no está cuantificado.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable en un modelo ajustado para rol sin datos de evaluación.
- Cobertura lingüística restringida a chino, inglés y japonés; el español no está declarado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no verificadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- El código de ejemplo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Modelo fusionado BF16: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0
- Cuantizaciones GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF
