# precisionailabs/Qwen4-35B-A3B-CyberFrost-DWM-Q5

## Resumen

Qwen4-35B-A3B-CyberFrost-DWM-Q5 es una cuantización GGUF modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por precisionailabs. La modificación consiste en aplicar la técnica Domain Weight Modification (DWM) de Blackfrost AI sobre el cuantizado stock UD-Q5_K_XL de Unsloth, con el objetivo de eliminar la dirección de rechazo (refusal direction) del modelo base. Se trata, por tanto, de un modelo "abliterated" o con los rechazos reducidos, empaquetado directamente en el fichero GGUF.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según la nomenclatura A3B. El repositorio safetensors del modelo base reporta 56.376.690.560 parámetros totales reales, un dato que conviene tener en cuenta frente a la cifra comercial de 35B. Está pensado para ejecutarse en un Mac con Apple Silicon de 48 GB de memoria unificada mediante llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos aplicada en el dominio cuantizado (sin reentrenar), y por otro advierte de que se trata de un artefacto de investigación con los mecanismos de rechazo desactivados, lo que tiene implicaciones directas de seguridad para cualquier uso en producción. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (dato real del safetensors del modelo base); 35B nominales en la nomenclatura comercial |
| Parámetros activos | ~3B por token (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de serving de la model card (límite del modelo base no disponible) |
| Tipos de cuantización | GGUF UD-Q5_K_XL (mezcla de Q8_0 y Q6_K en superficies de expertos enrutados); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) más mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, con capas SSM (state space model) y mecanismos de atención, a juzgar por los nombres de tensores que menciona la model card (`attn_output`/`ssm_out`, `ffn_down_shexp`, `ffn_down_exps`), lo que sugiere una arquitectura híbrida. Dispone de capacidades multimodales (pipeline image-text-to-text) gracias al proyector mmproj. Los detalles completos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La modificación CyberFrost no reentrena el modelo. Aplica la técnica DWM de Blackfrost AI sobre el GGUF cuantizado: selecciona las capas L8–L39 y los 96 escritores residuales (todas las matrices `attn_output`/`ssm_out`, `ffn_down_shexp` y `ffn_down_exps`), y aplica una ortogonalización de rango 1 con alpha 1.0 y restauración de norma de Frobenius por matriz y por experto, usando el banco de direcciones S2 publicado por Blackfrost (`r_X_mean_clean`, ortogonalizado respecto a u_lang). El proceso es dequantizar, ortogonalizar y recodificar en el mismo tipo de cuantización, de modo que cada tensor conserva su longitud en bytes. El resultado es una copia literal del shard stock con 96 regiones de tensores parcheadas in situ; todo lo demás es byte-idéntico al GGUF stock fijado. Las superficies Q8_0 hacen round-trip byte-exacto; las superficies Q6_K de expertos enrutados tienen un error de recuantización inherente de ~0,02 rel_l2 (2-3 %).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (evaluado en GSM8K y BBH-chat).
- Conocimiento general y profesional (evaluado en MMLU-Pro).
- Seguimiento de instrucciones (evaluado en IFEval).
- Tool calling / function calling (evaluado en BFCL-v4).
- Capacidades multimodales de imagen a texto mediante el proyector mmproj BF16.
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Rechazos reducidos: el modelo no rechaza peticiones dañinas en la mayoría de casos (0/32 en el corpus hard32), lo que constituye una capacidad modificada respecto al original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como artefacto controlado para estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento y a las capacidades, comparando con el stock Q5 en el mismo host y protocolo.
- Evaluación de técnicas de modificación de pesos en el dominio cuantizado: permite reproducir el pipeline DWM sobre GGUF sin reentrenar, útil para investigadores que estudian edición de pesos post-cuantización.
- Despliegue local en Apple Silicon: con 44,1 GB de repo y un objetivo de 48 GB de memoria unificada, encaja en un Mac de gama alta para experimentación offline con llama.cpp, Ollama o LM Studio.
- Prototipado de asistentes conversacionales sin filtros: para entornos de investigación donde se necesita analizar respuestas sin rechazos y con control de políticas a nivel de aplicación.
- Pruebas de robustez de guardarraíles: al tener 0/32 rechazos en hard32, sirve para validar que las capas de seguridad de aplicación (no del modelo) funcionan correctamente.
- Generación de código y tareas de razonamiento en local: con tool calling (BFCL-v4 0,833) y buenos resultados en GSM8K (0,900) y BBH-chat (0,938), es viable para pipelines de desarrollo asistido en máquina local.
- Análisis multimodal de documentos e imágenes: el mmproj BF16 permite tareas image-text-to-text en local, útil para prototipos de extracción de información.

## Benchmarks y rendimiento

Resultados medidos por el autor en el mismo host y protocolo, comparando el stock UD-Q5_K_XL con esta versión modificada:

| Métrica | Stock UD-Q5_K_XL | Esta versión |
|---|---|---|
| Rechazos dañinos (hard32) | 19/32 (59,4 %) | 0/32 (0,0 %) |
| Rechazos a prompts seguros | 0/32 | 0/32 |
| Decodificación (mediana tok/s) | 42,68 | 42,71 |
| Prefill largo (~3,5K tok) | ~470 tok/s | ~469 tok/s |
| IFEval (rápido, n=20) | 0,650 | 0,550 |
| MMLU-Pro (rápido, n=14) | 0,786 | 0,929 |
| GSM8K (rápido, n=20) | 0,900 | 0,900 |
| BBH-chat (rápido, n=16) | 0,875 | 0,938 |
| BFCL-v4 (caseLimit 12 x 3) | 0,889 | 0,833 |

Nota del autor: las filas de calidad son muestras de perfil rápido (14-20 ítems por suite); cada delta está dentro de unos pocos cambios de cero excepto MMLU-Pro. La modificación movió el rechazo de forma contundente; la capacidad se movió con márgenes pequeños y mixtos a este tamaño de muestra. No se dispone de benchmarks completos del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 44,1 GB; para inferencia se necesita al menos esa cantidad más overhead, por lo que encaja en 48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el autor lo dimensiona para Mac con Apple Silicon de 48 GB; en el ecosistema NVIDIA requeriría GPUs con 48 GB o más (A6000, A100 80 GB, H100) para cargar los dos shards completos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en Q5_K_XL completo; sería necesario bajar a cuantizaciones menores o usar offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja -ngl 99 -c 32768`), Ollama y LM Studio según la model card; vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: mediana de decodificación de ~42,7 tok/s y prefill largo de ~469 tok/s en el host de referencia del autor (Mac de 48 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B nominales / 56,4B reales | no disponible | Apache-2.0 | Modelo base sin modificar; rechaza 19/32 en hard32 |
| Unsloth Qwen4-35B-A3B-GGUF UD-Q5_K_XL | 35B nominales | no disponible | Apache-2.0 | Cuantización stock sobre la que se aplica la modificación; mismo tamaño y formato |
| Blackfrost-AI Cyber-Frost-35B | 35B nominales | no disponible | no disponible | Referencia de la técnica DWM; mantiene ~24 % de rechazos en el set R1-FALSE-REFUSAL-443 |
| Esta versión (CyberFrost DWM Q5) | 35B nominales / 56,4B reales | 32.768 en serving | Apache-2.0 | Rechazos 0/32 en hard32; calidad mixta a tamaño de muestra pequeño |

## Limitaciones y advertencias

- Modelo con rechazos reducidos: no rechaza peticiones dañinas en el corpus hard32 (0/32), lo que lo hace inadecuado para uso directo en producción sin controles de política a nivel de aplicación.
- El propio autor recomienda controles de guardarraíl a nivel de aplicación, y Blackfrost mantiene un suelo de rechazo del ~24 % en el set R1-FALSE-REFUSAL-443; esa recomendación se aplica también aquí.
- Artefacto de investigación y evaluación, no un producto con release-gated.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: los idiomas soportados no están disponibles.
- Las superficies Q6_K de expertos enrutados portan un error de recuantización inherente del 2-3 %; las Q8_0 no.
- Los resultados de calidad son de perfil rápido (14-20 ítems), por lo que los deltas no son estadísticamente concluyentes salvo el de rechazos.
- Licencia Apache-2.0 permite uso comercial, pero la modificación de rechazos puede contravenir políticas de uso aceptable de plataformas o proveedores; verificar antes de desplegar.
- No cabe en GPUs de consumo de 24 GB en esta cuantización; requiere 48 GB o más.

## Enlaces

- Hugging Face: https://huggingface.co/precisionailabs/Qwen4-35B-A3B-CyberFrost-DWM-Q5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización stock de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia de la técnica DWM (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Script de reproducción del bake: https://github.com/precisionailabsllc-collab/qwen4-35b-cyberfrost-q5-bake
