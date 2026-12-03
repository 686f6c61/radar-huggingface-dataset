# singhabhishekkk/Qwen3.5-4B-OptiQ-matched-GGUF

## Resumen

Qwen3.5-4B-OptiQ-matched-GGUF es una conversión a formato GGUF de Qwen/Qwen3.5-4B, publicada por el usuario singhabhishekkk bajo licencia Apache-2.0. No se trata de un modelo nuevo ni de un fine-tune: es una reconstrucción del modelo base a partir del modelo MLX cuantizado a 4 bits `mlx-community/Qwen3.5-4B-OptiQ-4bit`, de modo que los adaptadores LoRA entrenados por Apprentice sobre esa versión MLX produzcan las mismas respuestas al ejecutarse en llama.cpp. El problema que resuelve es, por tanto, de paridad de inferencia entre backends: un adaptador entrenado en MLX no da los mismos resultados si se aplica sobre una cuantización GGUF estándar del modelo base.

La construcción es inusual y técnicamente relevante: cada matriz cuantizada del modelo MLX se deconstruye exactamente a bf16, mientras que el resto de tensores se toman del Qwen3.5-4B oficial. El resultado se convierte con `convert_hf_to_gguf.py` de llama.cpp, manteniendo `attn_qkv`/`attn_gate` y `ssm_beta`/`ssm_alpha` como tensores separados para que los adaptadores carguen correctamente, y se almacena en Q8_0. El autor reporta que, sobre 653 filas de extracción de recibos, un adaptador sobre este fichero produce el mismo JSON que MLX en el 97,7% de las filas, frente al 87,9% de un Q4_K_M estándar.

El modelo base Qwen3.5-4B tiene 4.326.350.848 parámetros (~4,3B) y una arquitectura híbrida que combina atención con componentes de estado recurrente (SSM), a juzgar por los tensores `ssm_beta`/`ssm_alpha` mencionados en la model card. El repositorio ocupa 4,6 GB y acumula 285 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes de estado recurrente (SSM), según los tensores `ssm_beta`/`ssm_alpha` y `attn_qkv`/`attn_gate` del proceso de conversión; detalles completos del modelo base no disponibles |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El fichero no incorpora entrenamiento propio: es una reconstrucción del modelo base Qwen/Qwen3.5-4B. La model card indica que se partió del modelo MLX `mlx-community/Qwen3.5-4B-OptiQ-4bit` (revisión 4d4b423e71999777417dd587f429c9ad06e15dc0), se deconstruyó exactamente cada matriz cuantizada con `mlx.core.dequantize` a bf16, y el resto de tensores se tomó del Qwen3.5-4B oficial. Posteriormente se convirtió con `convert_hf_to_gguf.py` de llama.cpp y se almacenó como Q8_0.

La decisión de diseño clave es mantener sin fusionar los tensores `attn_qkv`/`attn_gate` y `ssm_beta`/`ssm_alpha`, de modo que los adaptadores LoRA entrenados por Apprentice puedan cargarse sobre este fichero GGUF. Los scripts de construcción están en el repositorio Apprentice (`spike3/matched_base.py` y `spike3/cloud/convert_unfused.py`). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del repositorio.
- Extracción de datos estructurados (JSON) en dominios específicos: la model card reporta una evaluación sobre 653 filas de extracción de recibos, lo que evidencia soporte práctico para tareas de extracción de campos.
- Carga de adaptadores LoRA entrenados en MLX sobre el fichero GGUF, con paridad de comportamiento entre backends (97,7% de coincidencia JSON en la evaluación del autor).
- Ejecución en llama.cpp, con compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de recibos y documentos financieros: el caso evaluado explícitamente por el autor (653 filas de extracción de recibos). El modelo, con un adaptador LoRA, genera JSON estructurado con un 97,7% de coincidencia respecto a la inferencia en MLX, lo que lo hace adecuado para pipelines de digitalización de tickets y facturas.
- Despliegue de adaptadores entrenados en MLX sobre infraestructura llama.cpp: permite entrenar en Apple Silicon con MLX y servir en producción sobre CPU o GPU con llama.cpp sin reentrenar ni degradar el comportamiento del adaptador.
- Conversación local en equipos de consumo: con 4,3B parámetros en Q8_0 (4,6 GB), cabe en GPUs de consumo con 8 GB o más de VRAM, lo que permite asistentes conversacionales en local.
- Prototipado de agentes de extracción de datos: la paridad entre backends facilita iterar el adaptador en MLX y validar el mismo comportamiento en llama.cpp antes de desplegar.
- Servicio de inferencia en CPU: al ser GGUF para llama.cpp, puede ejecutarse en servidores sin GPU para cargas de extracción de baja concurrencia.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de un Q4_K_M estándar frente a esta reconstrucción Q8_0 en tareas de salida estructurada.
- Integración en pipelines de CI/CD para validar adaptadores: el hash sha256 fijado en el export de Apprentice (`_gguf_bundle.BASE_GGUF`) permite verificar la integridad del fichero base en pruebas automatizadas.

## Benchmarks y rendimiento

La única métrica publicada es la evaluación de paridad de extracción de recibos reportada por el autor:

| Metrica | Este fichero (Q8_0 matched) | Q4_K_M estandar |
|---|---|---|
| Coincidencia exacta de JSON con MLX (653 filas de recibos) | 97,7% | 87,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,6 GB para los pesos en Q8_0, más overhead de contexto y de la KV cache; en la práctica, entre 5 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100 y H100 son válidas, aunque para un modelo de 4,3B las GPU de gama alta quedan sobredimensionadas salvo por concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM (RTX 3060 Ti/4060 Ti en adelante). En GPUs de 6 GB requeriría reducir contexto o usar una cuantización menor, no publicada en este repositorio.
- Opciones de despliegue: llama.cpp es el backend objetivo; también es compatible con servidores que acepten GGUF (Ollama, llama-cpp-python) y con endpoints compatibles según el tag del repositorio. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-OptiQ-matched-GGUF (este) | 4,3B | No disponible | GGUF Q8_0 | Apache-2.0 | Reconstrucción para paridad de adaptadores MLX en llama.cpp |
| Qwen/Qwen3.5-4B (base) | 4,3B | No disponible | Safetensors | Apache-2.0 | Modelo original; sin paridad garantizada con adaptadores MLX |
| mlx-community/Qwen3.5-4B-OptiQ-4bit | 4,3B | No disponible | MLX 4-bit | Apache-2.0 (heredada) | Versión MLX de referencia para el entrenamiento de adaptadores |
| Qwen3.5-4B en Q4_K_M estándar | 4,3B | No disponible | GGUF Q4_K_M | Apache-2.0 | Menor tamaño (~2,5 GB), pero 87,9% de paridad frente al 97,7% de este fichero |

No se dispone de datos de rendimiento comparativo en benchmarks estándar para ninguno de los modelos de la tabla en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 likes y 285 descargas; es un artefacto de un flujo de trabajo concreto (Apprentice), no un modelo de propósito general validado por la comunidad.
- La única evaluación publicada es de paridad de salida JSON en extracción de recibos (653 filas); no hay evidencia de rendimiento en otras tareas.
- El fichero está pensado para cargar adaptadores LoRA entrenados sobre la versión MLX concreta indicada; usar otros adaptadores o el modelo sin adaptador no garantiza ningún comportamiento específico.
- Es una reconstrucción a partir de una cuantización 4-bit deconstruida a bf16 y re-cuantizada a Q8_0: no es idéntico bit a bit al Qwen3.5-4B original en las matrices cuantizadas.
- Riesgo de alucinación inherente a modelos de 4,3B; no se han publicado evaluaciones de fidelidad fuera del dominio de recibos.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe concreto.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar el sha256 contra el pin de Apprentice antes de usarlo en producción.
- No se documentan sesgos conocidos ni limitaciones de contexto en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/singhabhishekkk/Qwen3.5-4B-OptiQ-matched-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo MLX de referencia: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Repositorio Apprentice (scripts `spike3/matched_base.py`, `spike3/cloud/convert_unfused.py`): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
