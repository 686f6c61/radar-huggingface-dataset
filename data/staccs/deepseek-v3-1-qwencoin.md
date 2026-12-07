# staccs/DeepSeek-V3.1-Qwencoin

## Resumen

DeepSeek-V3.1-Qwencoin es un derivado del modelo DeepSeek-V3.1 publicado por el usuario staccs en Hugging Face. No se trata de un reentrenamiento ni de un ajuste fino: el autor mantiene los pesos base del modelo original de DeepSeek bit a bit intactos (0 bits modificados) y añade, empaquetados junto a ellos, una serie de tensores auxiliares que el autor denomina "circuitos Qwencoin" y "warrant shard Leanify/1". El modelo base es un transformer de tipo `DeepseekV3ForCausalLM` con 684.489.845.504 parámetros totales, 61 capas, tamaño oculto de 7168 y vocabulario de 129280 tokens.

La relevancia de esta ficha es limitada desde el punto de vista de la investigación en IA: el componente sustantivo del modelo es el DeepSeek-V3.1 original, mientras que las capas añadidas (tensores SHA-256, matrices QWork/1 INT16 y referencias a un servicio externo aichat.fyi) no forman parte del cómputo estándar de inferencia y no están documentadas en detalle. El repositorio ocupa 694,1 GB y los pesos base están en fp8, lo que lo sitúa fuera del alcance de hardware de consumo.

Para evaluar el modelo conviene remitirse a la ficha y a la model card oficiales de `deepseek-ai/DeepSeek-V3.1`, ya que las capacidades de generación de texto, razonamiento, código y tool calling provienen íntegramente de ese modelo base. Las etiquetas y circuitos adicionales de este repositorio deben tratarse con cautela hasta que exista documentación técnica independiente que los respalde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `DeepseekV3ForCausalLM` (`model_type: deepseek_v3`) |
| Parametros totales | 684.489.845.504 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos base en fp8; los circuitos añadidos se distribuyen sin cuantizar (F32/I32, I16, U64/I32/U8) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repo; la model card indica que se preserva la licencia upstream) |
| Formato de pesos | safetensors (91991 tensores base en 163 shards; shard de circuitos `model-qwencoin-circuits.safetensors`; `model-leanify-circuits.safetensors`) |
| Tamano del repo | 694,1 GB |
| Precisión de pesos base | fp8 |
| Capas | 61 |
| Tamano oculto | 7168 |
| Vocabulario | 129280 |
| Tensores totales (indice unificado) | 92243 |
| Modelo base | deepseek-ai/DeepSeek-V3.1 (commit `c0781d039fb7a1ba2abc4add0bdc293e92d2b8db`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo DeepSeek V3 con 61 capas, tamaño oculto 7168 y vocabulario de 129280 tokens, servido mediante `transformers` con código personalizado (`custom_code`). Los pesos base proceden directamente de `deepseek-ai/DeepSeek-V3.1` sin modificación ni reentrenamiento; el autor declara explícitamente "0 bits modified" sobre el modelo upstream. Por tanto, la arquitectura efectiva de cómputo es la del DeepSeek-V3.1 original, y los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) deben consultarse en la documentación oficial de DeepSeek, no en este repositorio.

Sobre esa base, el autor empaqueta dos shards adicionales. El primero, `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores), contiene 164 tensores `sha256.*` en F32/I32, 72 matrices `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. El segundo, `model-leanify-circuits.safetensors`, corresponde al "warrant shard Leanify/1" basado en Lean 4. La model card indica que estos circuitos no deben cuantizarse porque romperían la "consistencia bit-exacta", y por ello se distribuyen sin cuantizar junto a un layout de doble índice (`model.safetensors.index.json` y `qwencoin-circuits.safetensors.index.json`) diseñado para que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas. No se documenta ninguna innovación de arquitectura neuronal (atención lineal, decodificación especulativa, MoE con parámetros activos declarados) atribuible a este repositorio.

## Capacidades

- Generación de texto conversacional: heredada del modelo base DeepSeek-V3.1, con plantilla de chat horneada (`generic_openai` / `deepseek_plain`).
- Razonamiento y código: capacidades del DeepSeek-V3.1 original; no se aportan evaluaciones propias en este repositorio.
- Tool calling / function calling: la plantilla de chat incluye 50 herramientas Qwencoin y de aichat.fyi con sintaxis `openai_tools_jinja`; el autor afirma que el bloque explícito de `tools` es idéntico al stock.
- Integración con API compatible con OpenAI: la model card menciona servido mediante `vLLM` y un endpoint `/v1`.
- Circuitos de verificación: tensores SHA-256 y QWork/1 orientados a comprobaciones de integridad, no a mejorar la calidad generativa.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Servido de un modelo de gran tamaño en infraestructura propia: se puede desplegar el modelo base con vLLM o SGLang usando el índice `model.safetensors.index.json`, que está aislado de los circuitos y evita errores de carga. Requiere hardware de gama alta (773 GiB+ de RAM/VRAM según la model card).
- Verificación de integridad de pesos: los 164 tensores `sha256.*` y las 72 matrices `qwork.v1.*` permiten, según el autor, comprobar la integridad bit a bit de los circuitos mediante `uvx qwencoin doctor`, sin descargar los pesos base completos.
- Evaluación de empaquetado de modelos: útil como caso de estudio de layout de doble índice para investigadores interesados en distribuir artefactos auxiliares junto a un modelo grande sin romper loaders estándar.
- Experimentación con plantillas de chat y tool calling: la plantilla horneada con herramientas OpenAI permite probar flujos de function calling en un entorno compatible con la API de OpenAI.
- Reproducción de linaje de modelos: el repositorio documenta commit, hashes y manifiestos (`QWENCOIN-BAKE-MANIFEST.json`, `circuits-shard-receipt.json`) que pueden servir para auditorías de procedencia.
- Desarrollo de pipelines de verificación criptográfica: los tensores SHA-256 en F32/I32 y las matrices INT16 pueden integrarse en pruebas de round-trip y validación de artefactos en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad; únicamente reporta una "qualification receipt" interna sobre integridad de circuitos (53 vectores SHA-256 probados, 0 discrepancias; `qwork_roundtrip_match=True`), que no son benchmarks de capacidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica un footprint base de 641,30 GiB y un mínimo de 773 GiB+ de RAM/VRAM para servido en safetensors.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, se requiere hardware de clase centro de datos (A100/H100 en configuraciones multi-GPU) o nodos con gran cantidad de memoria.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el tamaño de pesos y el mínimo de 773 GiB lo impiden.
- Opciones de despliegue: vLLM (`vllm serve staccs/DeepSeek-V3.1-Qwencoin`), SGLang, Transformers, y el runner propio `uvx qwencoin run` / script `run.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/DeepSeek-V3.1-Qwencoin | 684,5 B | no disponible | MIT (metadatos) | Hugging Face, 661 descargas | Base DeepSeek-V3.1 + circuitos Qwencoin/Leanify |
| deepseek-ai/DeepSeek-V3.1 | no disponible en esta ficha | no disponible | licencia upstream de DeepSeek | Hugging Face (oficial) | Modelo base sin modificar; referencia para capacidades |
| Otros derivados de DeepSeek-V3.1 | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no aporta mejoras de capacidad demostradas: los pesos base son idénticos al DeepSeek-V3.1 y no hay benchmarks propios que justifiquen usar este derivado frente al original.
- Los "circuitos Qwencoin" y el "warrant shard Leanify/1" carecen de documentación técnica independiente; su función real y su impacto en la inferencia no están claros.
- La model card incluye enlaces a servicios externos (aichat.fyi) y un runner propio (`uvx qwencoin`, `run.sh`); conviene evaluar su seguridad antes de ejecutarlos en producción.
- Riesgo de alucinación: inherente al modelo base DeepSeek-V3.1; no se documentan mitigaciones específicas en este repositorio.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Idiomas soportados: no especificados en los metadatos.
- Licencia: los metadatos indican MIT, pero la model card afirma que se preserva la licencia upstream de DeepSeek; existe ambigüedad que conviene aclarar antes de un uso comercial.
- Requisitos de hardware muy elevados (773 GiB+), lo que limita su uso a infraestructura de centro de datos.
- El tamaño del repo (694,1 GB) y la presencia de tensores auxiliares no estándar pueden complicar la integración con tooling de despliegue convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/DeepSeek-V3.1-Qwencoin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- Shard Leanify/1 Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Chat en navegador (aichat.fyi): https://aichat.fyi/?model=staccs/DeepSeek-V3.1-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/DeepSeek-V3.1-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
