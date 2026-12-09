# webmp3/Unofficial-Qwen4-19B-A3B-GGUF

## Resumen

Unofficial-Qwen4-19B-A3B es una derivación comunitaria y no oficial del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario webmp3 en Hugging Face. Se trata de una reducción selectiva de capacidad del backbone MoE original que rebaja el peso del primer shard de 24,72 GB a 13,39 GB (aproximadamente un 46 % menos), manteniendo el presupuesto de unos 3B de parámetros activos por token y la arquitectura de atención híbrida lineal/completa (etiquetada como qwen4exp) del modelo base.

El modelo se distribuye exclusivamente en formato GGUF, dividido en dos shards, y conserva la tabla de n-gramas por capa del modelo original (segundo shard, IQ4_NL, 11,52 GB) así como el proyector de visión mmproj-F16.gguf. Está pensado para ejecutarse en GPUs de consumo mediante llama.cpp, con ediciones específicas para tarjetas de 8, 12, 16 y 24 GB o superiores.

La relevancia de esta ficha radica en que permite evaluar un modelo MoE de gran tamaño en hardware asequible, aunque con caveats importantes: es una modificación no oficial, el autor indica explícitamente que no se ha probado en una GPU real, y las afirmaciones de calidad deben tomarse con cautela. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/completa (qwen4exp) |
| Parametros totales | 39.401.452.672 (dato de safetensors del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (no re-testada en esta derivación) |
| Tipos de cuantizacion | Q4_K_XL (mezcla dinámica Unsloth), Q3_K_M, GSQ-IQ2_S |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards por edición) + mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina capas de atención lineal y atención completa, identificada en la model card como qwen4exp. El tronco tiene 40 capas y 128 expertos. Esta derivación reduce selectivamente la capacidad del backbone y aplica una calibración ligera de pesos tras la compresión, manteniendo intacto el presupuesto de ~3B parámetros activos por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card de esta derivación no los detalla. La innovación técnica destacable es la reducción de huella (~46 % en el primer shard) sin alterar la tabla de n-gramas por capa ni el proyector de visión, lo que preserva la compatibilidad con el ecosistema llama.cpp. La edición GSQ-IQ2_S se basa en la cuantización GSQ-RCO de ISTA-DASLab y no fue recuantizada por el autor de esta ficha.

## Capacidades

- Generación de texto conversacional en inglés, alemán y chino.
- Razonamiento numérico y matemático (según la model card, ajustado para numerical reasoning).
- Generación de código (tuned for coding).
- Tool calling / function calling (tuned for tool-calling).
- Soporte de visión mediante el proyector mmproj-F16.gguf heredado del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta modo thinking explícito ni capacidades de audio.

## Casos de uso

- Asistente conversacional multilingüe (EN/DE/ZH): el modelo puede gestionar diálogos multi-turno en los tres idiomas declarados, adecuado para productos dirigidos a mercados centroeuropeos y chinos.
- Generación de código en local: al ejecutarse en GGUF sobre llama.cpp con tool calling, puede integrarse en editores o pipelines de desarrollo que requieran privacidad de datos sin depender de la nube.
- Automatización de tareas con function calling: su soporte de tool calling permite orquestar llamadas a APIs en agentes ligeros desplegados en estaciones de trabajo con GPU de 12-16 GB.
- Razonamiento numérico en entornos con recursos limitados: útil para cálculo y análisis de datos donde no se dispone de GPUs de datacenter.
- Procesamiento de documentos con imágenes: gracias al proyector de visión heredado, puede emplearse en tareas de descripción o extracción de información de capturas y figuras.
- Prototipado e investigación en hardware de consumo: permite a investigadores experimentar con un MoE de ~39B parámetros totales en tarjetas de 8-24 GB, algo inviable con el modelo completo en BF16.
- Despliegue en edge o air-gapped: al caber en GPUs de consumo y ejecutarse con llama.cpp, es apto para entornos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una métrica de divergencia KL (KLD 0.102) para la edición de 25B del repositorio hermano, pero no se aportan resultados de MMLU, HumanEval, GSM8K ni similares para esta derivación de 19B.

## Requisitos de hardware

- VRAM estimada (solo pesos en GPU, según la model card):
  - Q4_K_XL: 13,09 GB en GPU (12,2 GiB); requiere tarjeta de 16 GB, quedan ~3,8 GiB para contexto y buffers.
  - Q3_K_M: 10,01 GB en GPU (9,3 GiB); requiere tarjeta de 12 GB, quedan ~2,7 GiB.
  - GSQ-IQ2_S (8GB): 6,79 GB en GPU (6,3 GiB); el autor indica 12 GB por su margen de seguridad, y 8 GB solo con contexto corto (-c 4096); no probado en tarjeta de 8 GB.
- El segundo shard (tabla de n-gramas, 11,52 GB) no se carga en GPU ni en RAM: llama.cpp lo lee desde disco mediante memory-mapped file (--lazy-mode auto). El token embedding permanece en CPU (~0,29 GB en Q4/Q3, ~1,02 GB en GSQ).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_XL con holgura; RTX 4080/4070 Ti (16 GB) para Q4_K_XL justo; RTX 3060 12 GB o similares para Q3_K_M; A100/H100 no son necesarias pero permitirían contexto amplio.
- Cabe en GPU de consumo: sí, en 12, 16 y 24 GB según cuantización.
- Opciones de despliegue: llama.cpp (b12973 y posteriores, con soporte Vulkan/CPU); el autor menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles; el autor indica que nada fue probado en una GPU real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unofficial-Qwen4-19B-A3B (esta ficha) | ~39,4B totales / ~3B activos | no disponible | GGUF (Q4_K_XL, Q3_K_M, GSQ-IQ2_S) | Apache 2.0 | Hugging Face (webmp3) |
| Qwen/Qwen4-35B-A3B (base) | ~39,4B totales / ~3B activos | no disponible | BF16 y GGUF (unsloth) | Apache 2.0 | Hugging Face (oficial) |
| webmp3/Unofficial-Qwen4-25B-A3B | no disponible | no disponible | GGUF (Q4_K_XL) | Apache 2.0 | Hugging Face (webmp3) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~39,4B totales | no disponible | GGUF GSQ-RCO | Apache 2.0 | Hugging Face (ISTA-DASLab) |

La ventaja de esta derivación frente al modelo base es la reducción de huella (~46 % en el primer shard) que permite ejecución en GPUs de 12-16 GB; frente a la variante de 25B del mismo autor, ofrece menor tamaño a costa de algo de calidad (el autor sitúa la de 25B como la más cercana al original, con KLD 0.102).

## Limitaciones y advertencias

- Modelo no oficial: no es una release del equipo Qwen; la calidad y fidelidad al original no están garantizadas por el desarrollador original.
- El autor declara explícitamente que nada fue probado en una GPU real; los requisitos de VRAM son estimaciones.
- La reducción de capacidad puede degradar el rendimiento respecto al modelo base; no se aportan benchmarks que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas limitados a en, de, zh; no se declara soporte de español.
- El comportamiento en contexto largo no fue re-testado en esta derivación.
- La edición GSQ-IQ2_S usa tipos de tensor muy agresivos (mayoría IQ1-IQ3 en expertos) y el autor no verificó las afirmaciones de benchmark de ISTA-DASLab.
- Licencia Apache 2.0 permite uso comercial, pero al ser una derivación no oficial conviene revisar las condiciones del modelo base.
- Requiere llama.cpp b12973 o superior; versiones anteriores pueden necesitar --override-kv para el tokenizer (tokenizer.ggml.pre = "qwen35").

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantización GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante hermana de 25B: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
