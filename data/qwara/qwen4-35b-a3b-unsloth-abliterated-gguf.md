# Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF

## Resumen

Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF es una redistribución en formato GGUF del modelo Qwen/Qwen4-35B-A3B (desarrollado por Alibaba Qwen) a la que se ha aplicado una técnica de "abliteration": la proyección de un subespacio de rechazo fuera de los pesos que escriben al flujo residual, con el objetivo de eliminar la conducta de negativa del modelo ante peticiones que el modelo original rechazaría. El autor de esta ficha es Qwara, que parte de los cuantizados UD (Unsloth Dynamic) de Unsloth y del trabajo de abliteración de OrcaRouter (Mix-33G).

El modelo base es un transformer híbrido con arquitectura MoE (mezcla de expertos) de 56.376.690.560 parámetros totales según los safetensors del modelo original, con atención dispersa combinada con capas Gated DeltaNet (SSM) y un bloque MTP (multi-token prediction) para decodificación especulativa. Es multimodal (pipeline image-text-to-text) y está pensado para conversación, razonamiento y generación de código.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de modificación de pesos orientada a eliminar el alineamiento de seguridad; por otro, ilustra una técnica de "trasplante de tensores" (tensor transplant) en cuantizados GGUF que preserva los metadatos y escalas del cuantizado original en lugar de recuantizar el modelo completo. El autor advierte explícitamente de que los ficheros solo se han verificado estructural y numéricamente, no con una evaluación de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa, capas Gated DeltaNet (SSM) y bloque MTP; multimodal (vision) |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre comercial indica 35B-A3B, pero no se detalla el reparto activo en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL; proyector de vision en F16; sidecar MTP en Q8_0; tabla n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multi-shard, 2 ficheros por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: capas de atención dispersa (10 capas, según el recuento de tensores `attn_output` editados) combinadas con 30 capas Gated DeltaNet (state space model, tensores `ssm_out`), más 41 capas con expertos MoE (`ffn_down_exps`, `ffn_down_shexp`) y un bloque MTP para decodificación multi-token. Incluye además una tabla PLE (`blk.1.ple_value`) y un proyector de vision separado (`mmproj-F16.gguf`), lo que confirma la naturaleza multimodal del modelo.

El proceso de abliteración, realizado por OrcaRouter, calcula un subespacio de rechazo de rango 3 (matriz R de 2048 × 3, compartida por las 41 capas, incluido el bloque MTP y la tabla PLE de la capa 1) y aplica la proyección `W ← W − R(RᵀW)` con α ≈ 1 sobre todos los tensores que escriben al flujo residual: `attn_output` (11), `ssm_out` (30), `ffn_down_shexp` (41), `ffn_down_exps` (41) y `blk.1.ple_value` (1). No se editan hyper-connections, puertas, up-projections, normas, el indexer, el LM head, los embeddings de tokens ni la tabla n-gram. Qwara trasplanta esos tensores editados a los cuantizados UD de Unsloth mediante copia directa byte a byte cuando el tipo de cuantización y la forma coinciden, y mediante "recodificación restringida" (método MACaQ-R, noviembre de 2026, extendido de rango 1 a rango 3) cuando difieren, re-codificando sobre las escalas originales de Unsloth. En UD-Q4_K_M se copian directamente 92 tensores y se recodifican 32; en UD-IQ3_XXS se copian 81 tensores. El resto de tensores de cada shard 1, la cabecera y los metadatos permanecen idénticos al fichero original de Unsloth. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de vision F16 incluido).
- Razonamiento y generación de código (heredado del modelo base Qwen4).
- Decodificación especulativa mediante bloque MTP (sidecar Q8_0 incluido).
- Conducta de rechazo reducida o eliminada por diseño (abliterated/uncensored): el modelo no aplica la negativa aprendida del modelo original ante ciertas peticiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: comparar la conducta del modelo abliterado con el original Qwen4-35B-A3B para medir qué se pierde y qué se gana al eliminar el subespacio de rechazo, usando el sidecar MTP para acelerar la generación de grandes volúmenes de respuestas.
- Evaluación de técnicas de cuantización: el repositorio documenta con precisión el porcentaje de códigos modificados (18,0 % en Q5_K, 36,1 % en Q6_K) y el residuo de rechazo restante (0,49 % y 0,26 %), lo que lo convierte en un caso de estudio para validar métodos de recodificación restringida como MACaQ-R.
- Despliegue local en estaciones de trabajo con GPU de consumo: los cuantizados IQ3 (17,21 GB y 18,29 GB para el shard 1) permiten ejecutar un modelo de ~56B parámetros totales en GPUs con 24 GB de VRAM usando llama.cpp, a costa de cierta pérdida de calidad.
- Generación de contenido sin restricciones editoriales: para aplicaciones creativas o de ficción donde el modelo original rechazaría escenas violentas o controvertidas, el modelo abliterado responde sin negativa (con las advertencias de la sección de limitaciones).
- Procesamiento de documentos con imagen: al conservar el proyector de vision sin modificar, puede usarse para extracción de información de capturas, formularios o diagramas en pipelines locales con llama.cpp.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse tras una API compatible con OpenAI, útil para prototipado rápido de asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los ficheros solo se han verificado estructural y numéricamente, no con una evaluación de comportamiento, y recomienda medir la tasa de rechazo y la calidad (idealmente KL frente al cuantizado UD original de Unsloth) antes de confiar en ellos.

## Requisitos de hardware

- VRAM estimada para inferencia (sumando shard 1 + shard 2 + proyector + sidecar MTP):
  - UD-IQ3_XXS: ~17,21 GB + 11,52 GB + 0,90 GB + 2,01 GB ≈ 31,6 GB en total; con offload parcial de capas puede ajustarse a 24 GB.
  - UD-IQ3_S: ~18,29 GB + 11,52 GB + 0,90 GB + 2,01 GB ≈ 32,7 GB.
  - UD-Q3_K_XL: ~19,36 GB + 11,52 GB + 0,90 GB + 2,01 GB ≈ 33,8 GB.
  - UD-Q4_K_M: ~23,66 GB + 11,52 GB + 0,90 GB + 2,01 GB ≈ 38,1 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para carga completa en VRAM; RTX 4090 (24 GB) solo con offload parcial a RAM o con los cuantizados IQ3 más agresivos.
- Cabe en GPU de consumo: parcialmente; una RTX 4090 de 24 GB puede ejecutar IQ3_XXS con offload de algunas capas, pero no el Q4_K_M completo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (previa importación del Modelfile), y servidores compatibles con la API de OpenAI mediante la etiqueta `endpoints_compatible`. vLLM y TGI no soportan GGUF de forma nativa en su configuración estándar.
- Latencia y throughput: no disponible en la información proporcionada; el bloque MTP incluido está pensado para decodificación especulativa y debería mejorar el throughput frente a la decodificación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 56.376.690.560 | no disponible | apache-2.0 | GGUF (4 cuantizaciones) | Abliterado, multimodal, MTP incluido |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | no disponible | apache-2.0 | safetensors | Modelo original con alineamiento intacto |
| unsloth/Qwen4-35B-A3B-GGUF | 56.376.690.560 | no disponible | apache-2.0 | GGUF (UD) | Cuantizados UD originales, sin abliterar |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 56.376.690.560 | no disponible | apache-2.0 | GGUF (Mix-33G) | Fuente de la abliteración, cuantización propia |

## Limitaciones y advertencias

- Eliminación deliberada del alineamiento de seguridad: el modelo ha sido modificado para reducir o eliminar la conducta de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático sin filtro.
- Sin evaluación de comportamiento: el autor advierte que los ficheros solo se han verificado estructural y numéricamente; no hay medición de tasa de rechazo, calidad ni divergencia KL frente al original.
- Riesgo de degradación por recodificación: en UD-Q4_K_M se modificaron aproximadamente el 18,0 % de los códigos en capas Q5_K y el 36,1 % en capas Q6_K; aunque el residuo de rechazo restante es bajo (0,49 % y 0,26 %), la recodificación puede introducir artefactos de calidad no medidos.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos abliterados pueden mostrar mayor propensión a inventar contenido al haberse alterado el subespacio de rechazo.
- Idiomas y contexto: no se especifican en la información proporcionada; no se puede confirmar el soporte multilingüe ni la ventana de contexto efectiva.
- Licencia apache-2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y ética derivada del contenido generado por un modelo sin alineamiento.
- Cuantizaciones limitadas: Q5, Q6, Q8 y BF16 quedan fuera del alcance del repositorio; solo hay cuatro cuantizaciones UD de Q4 hacia abajo.
- Compatibilidad de shards: el shard 2 (tabla n-gram IQ4_NL) es idéntico entre cuantizaciones y puede sustituirse por el original de Unsloth, pero mezclar shards de distintas fuentes sin verificar el SHA-256 puede romper la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados UD de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la abliteración (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
