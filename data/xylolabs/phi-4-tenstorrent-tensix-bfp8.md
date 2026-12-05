# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

phi-4-Tenstorrent-Tensix-BFP8 es una versión cuantizada de microsoft/phi-4, un modelo de lenguaje de 14.659.507.200 parámetros desarrollado originalmente por Microsoft Research. Xylolabs ha adaptado los pesos para su ejecución eficiente sobre las NPU Tensix de Tenstorrent, utilizando formatos de coma flotante por bloques (block floating point) bfloat8_b y bfloat4_b, junto con herramientas del stack tt-metal, ttnn y tt-forge. El objetivo es permitir el despliegue del modelo en hardware de aceleración específico (Tenstorrent) con una pérdida de calidad mínima respecto al modelo original en BF16.

El repositorio unifica en una sola publicación los antiguos repositorios separados phi-4-Tenstorrent-Tensix-BFP4 y phi-4-Tenstorrent-Tensix-BFP8. Incluye dos carpetas de pesos: bfp4 (11,559 GB empaquetados, KL medio de 0,02224 frente a BF16) y bfp8 (16,539 GB, KL medio de 0,00071). El modelo base phi-4 es un transformer denso de 14,7 mil millones de parámetros con una ventana de contexto de 16.000 tokens, entrenado principalmente con datos en inglés y orientado a razonamiento, matemáticas y generación de código.

La relevancia actual reside en la creciente demanda de inferencia eficiente en hardware alternativo a las GPU NVIDIA. Esta ficha documenta la variante BFP8 (aunque el repositorio también aloja BFP4), con licencia MIT heredada del modelo base, lo que facilita su uso comercial y su integración en pipelines de producción sobre aceleradores Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 16.000 tokens (heredado de microsoft/phi-4) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4); también disponible en BF16 y Q4_K_M (llama.cpp) |
| Idiomas soportados | inglés (según model card; el modelo base tiene capacidades multilingües limitadas) |
| Licencia | MIT |
| Formato de pesos | safetensors (estructura ttnn/tt-metal, con carpetas bfp4/ y bfp8/) |
| Tamano del repo | 56,6 GB |
| Modelo base | microsoft/phi-4 |
| Relacion con el base | quantized |
| Hardware objetivo | Tenstorrent Tensix NPU (tt-metal v0.81.1, tt-transformers, --use_hf_rope) |
| Libreria | transformers (con soporte ttnn) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/phi-4: un transformer decoder-only denso de 14,7 mil millones de parámetros, con atención multi-cabeza estándar y sin mecanismos MoE. El modelo original fue entrenado por Microsoft Research sobre un corpus predominantemente sintético y filtrado, con énfasis en razonamiento matemático y generación de código, e incluye fases de ajuste supervisado y optimización por preferencias (DPO/RLHF) según la documentación pública de phi-4.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantización de coma flotante por bloques (block floating point) sobre los pesos originales en BF16. En la carpeta bfp8, las capas de atención y MLP usan bfloat8_b, mientras que el resto de parámetros permanece en BF16. En bfp4, las proyecciones gate y up de atención y MLP usan bfloat4_b, las down de MLP usan bfloat8_b y el resto BF16. La pérdida de calidad se mide mediante divergencia KL sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. El repositorio incluye scripts pack_tensix.py y verify_grid.py (Apache-2.0) para empaquetar y verificar los pesos en formato ttnn.

## Capacidades

- Generación de texto en inglés con calidad cercana al modelo base en BF16 (KL medio de 0,00071 para bfp8).
- Razonamiento matemático y resolución de problemas de varios pasos, heredado de phi-4.
- Generación y comprensión de código, con soporte para lenguajes de programación habituales.
- Seguimiento de instrucciones y conversación multi-turno mediante plantilla de chat.
- Soporte de tool calling y function calling (capacidad del modelo base phi-4).
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque el modelo base tiene cierto rendimiento en otros idiomas.
- Ejecución sobre NPU Tenstorrent Tensix mediante ttnn, con cuantización selectiva por capa y configuración de precisión (fidelity_cfg) para decodificación y prefill.
- No se documenta modo thinking explícito ni capacidades de visión o audio en esta variante.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo sobre NPU Tensix usando tt-metal v0.81.1 y tt-transformers, aprovechando la cuantización BFP8 para reducir el uso de memoria DRAM del acelerador manteniendo una KL de 0,00071 frente a BF16.
- Generación de código en producción: integración en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, aprovechando las capacidades de código de phi-4 y el soporte de tool calling.
- Asistentes de razonamiento matemático: resolución de problemas de varios pasos en entornos educativos o de análisis, con contexto de hasta 16.000 tokens para incluir enunciados y desarrollos extensos.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con contexto largo, ejecutadas sobre aceleradores Tenstorrent para reducir coste energético frente a GPU.
- Procesamiento por lotes de documentos en inglés: resumen, extracción de entidades y clasificación sobre lotes grandes, donde el throughput del acelerador y la cuantización BFP8 reducen el coste por token.
- Evaluación comparativa de cuantización: uso del repositorio como referencia para medir el impacto de BFP8 y BFP4 frente a BF16 y Q4_K_M en tareas de generación, gracias a los scripts pack_tensix.py y verify_grid.py.
- Prototipado de agentes con tool calling: construcción de flujos de razonamiento multi-paso que invocan APIs externas, desplegados en infraestructura Tenstorrent on-premise.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL frente a BF16), no resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 | 11,559 | 0,02224 |
| bfp8 | 16,539 | 0,00071 |
| BF16 (microsoft/phi-4) | 29,32 | 0 |
| Q4_K_M (llama.cpp) | 9,059 | 0,0180 |

Las métricas KL se calculan sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: la carpeta bfp8 ocupa 16,539 GB empaquetados; la bfp4, 11,559 GB. El modelo completo en BF16 requiere 29,32 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (arquitectura Wormhole/Blackhole según despliegue), con tt-metal v0.81.1.
- No está pensado para GPU consumer convencional en su formato nativo; para GPU se recomienda usar el modelo base microsoft/phi-4 o una cuantización GGUF (Q4_K_M, 9,059 GB).
- Despliegue en Tenstorrent: tt-metal v0.81.1, tt-transformers, pytest models/tt_transformers/demo/simple_text_demo.py con --use_hf_rope y configuraciones de precisión (precision_cfg y fidelity_cfg).
- Despliegue en GPU/CPU: transformers con dtype bfloat16 y device_map="auto" (carga los pesos en BF16, sin aprovechar la cuantización BFP), o llama.cpp con Q4_K_M para entornos de bajos recursos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| phi-4-Tenstorrent-Tensix-BFP8 (este) | 14,66 B | 16.000 | MIT | safetensors ttnn, Tensix NPU | Cuantización BFP8/BFP4, KL 0,00071/0,02224 |
| microsoft/phi-4 (BF16) | 14,66 B | 16.000 | MIT | safetensors, GPU/CPU | Referencia de calidad; 29,32 GB |
| phi-4 Q4_K_M (llama.cpp) | 14,66 B | 16.000 | MIT | GGUF, CPU/GPU | 9,059 GB, KL 0,0180 |
| Qwen2.5-14B | 14,7 B | 32.768 | Apache-2.0 | safetensors, GGUF | Contexto mayor y multilingüe; no comparable en hardware Tensix |

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Contexto limitado a 16.000 tokens, inferior a alternativas contemporáneas con 32.000 o 128.000 tokens.
- Riesgo de alucinación inherente a los modelos de lenguaje; phi-4 no es una excepción y requiere verificación en dominios factuales.
- Sesgos heredados del corpus de entrenamiento de phi-4 (predominantemente sintético y en inglés), no auditados en esta variante.
- La cuantización BFP4 introduce una pérdida de calidad notable (KL 0,02224, superior incluso a Q4_K_M); BFP8 es la opción recomendada para producción.
- El formato nativo requiere hardware Tenstorrent y tt-metal v0.81.1; no es directamente ejecutable en GPU sin recargar los pesos en BF16 o convertir a GGUF.
- La licencia MIT se hereda del modelo base, pero los scripts pack_tensix.py y verify_grid.py son Apache-2.0; revisar NOTICE para los cambios.
- No se documentan evaluaciones de seguridad, alineación ni robustez frente a jailbreaks en esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia MIT del modelo: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix/blob/main/LICENSE
