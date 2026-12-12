# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una cuantización del modelo multimodal zai-org/GLM-4.6V-Flash realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo base es un image-text-to-text de la familia GLM-4.6V orientado a tareas de visión y lenguaje, y esta versión redistribuye sus pesos en formatos de bloque de coma flotante (block floating point, BFP) optimizados para las NPU de Tenstorrent mediante las librerías tt-metal, ttnn y tt-forge.

El paquete incluye dos variantes de cuantización: `bfp4/`, que aplica bfloat4_b a las matrices de atención y a la proyección down del MLP y bfloat8_b a las proyecciones gate y up, manteniendo el resto en bf16; y `bfp4-mix-packed/`, una variante empaquetada en tiles con algunas capas iniciales en bfloat8_b y orientada exclusivamente al decodificador de texto. El repositorio ocupa 30 GB y la carpeta cuantizada principal pesa 9,317 GB empaquetada, con una divergencia media de KL frente a BF16 de 0,023789.

La relevancia de esta ficha es doble: por un lado documenta un caso real de portado de un modelo multimodal de gran tamaño a hardware alternativo a GPU (Tenstorrent), y por otro ofrece métricas de degradación por cuantización (KL, top-1) que permiten evaluar si la pérdida de calidad es aceptable para producción. La licencia es MIT tanto en el modelo base como en esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en GLM-4.6V; cuantizado en formatos block floating point (BFP) para Tensix |
| Parametros totales | no disponible (el decodificador de texto y la cabeza LM suman 9,40 B según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b, bf16 (mezcla por capa); variante empaquetada en tiles con 8,03 bits por peso |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos de cuantización en `quant4.json` e índice `model.safetensors.index.json`); empaquetado adicional para TT-NN en `bfp4-mix-packed/` |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal de la familia GLM-4.6V que procesa entradas de imagen y texto y genera texto (pipeline image-text-to-text). Esta redistribución no reentrena el modelo: parte de los pesos de zai-org/GLM-4.6V-Flash y aplica una cuantización post-entrenamiento (PTQ) con el toolkit tensix-bfp-gptq, que asigna formatos de bloque de coma flotante por matriz según su sensibilidad. En concreto, `bfp4/` usa bfloat4_b en atención y en la proyección down del MLP, bfloat8_b en gate y up del MLP, y bf16 en el resto; `bfp4-mix-packed/` eleva a bfloat8_b las proyecciones q/k/v de atención y la down del MLP en las capas 0-2, y empaqueta los pesos en tiles para el decodificador de texto.

La innovación técnica principal es el uso del formato block floating point nativo de Tenstorrent (bfloat4_b, bfloat8_b) en lugar de cuantización entera tipo GPTQ/AWQ, junto con un esquema de empaquetado en tiles (TILE_LAYOUT) y una permutación específica de las cabezas q/k (80 matrices self_attn.q_proj y self_attn.k_proj) para que el layout de pares rotatorios sea consistente en TT-NN. La model card no documenta el dataset de entrenamiento original ni si hubo RLHF/DPO; esa información corresponde al modelo base y no se incluye aquí.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`), tal como muestra el ejemplo de la model card.
- Ejecución sobre hardware Tenstorrent Tensix (Blackhole) mediante ttnn y tt-metal, con soporte de empaquetado y verificación de matrices.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a chino (zh) e inglés (en) según los metadatos del modelo.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar el modelo en aceleradores Blackhole usando tensix-runner para tareas de image-text-to-text sin depender de GPU NVIDIA, aprovechando el formato BFP nativo del silicio.
- Clasificación y descripción de imágenes en pipelines de etiquetado: usar la variante `bfp4/` con transformers para generar descripciones o responder preguntas sobre lotes de imágenes en inglés o chino.
- Prototipado de asistentes visuales en entornos con restricciones de suministro de GPU: la licencia MIT y el tamaño empaquetado de 9,3 GB facilitan pruebas en hardware alternativo.
- Evaluación de cuantización en producción: comparar la divergencia KL (0,023789 en `bfp4/`, 0,021668 en `bfp4-mix-packed/`) frente a BF16 para decidir qué variante usar según el presupuesto de calidad.
- Investigación en formatos block floating point: servir como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en un modelo multimodal de ~9,4 B parámetros de decodificador.
- Integración en flujos de chat multi-turno con plantilla estándar: el ejemplo de la model card permite montar un servicio de conversación con contexto de imagen usando `AutoModelForImageTextToText`.

## Benchmarks y rendimiento

La model card proporciona métricas de degradación por cuantización (divergencia KL frente a BF16 y top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Variante | Tamano empaquetado (GB) | Bits por peso | KL media a BF16 | Top-1 |
|---|---|---|---|---|
| `bfp4/` | 9,317 | no disponible | 0,023789 (16.248 posiciones) | no disponible |
| `bfp4-mix-packed/` | 9,430 | 8,03 | 0,021668 (16.256 posiciones) | 92,8% |
| Referencia llama.cpp Q4_K_M | no disponible | no disponible | 0,023830 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para NPU Tenstorrent Tensix (Blackhole). El peso empaquetado es de 9,317 GB (`bfp4/`) y 9,430 GB (`bfp4-mix-packed/`).
- GPU recomendadas: no disponible; el destino es hardware Tenstorrent, no GPU.
- ¿Cabe en GPU consumer? No se documenta; la carga con transformers (`device_map="auto"`, dtype bfloat16) requeriría memoria equivalente a los pesos en bf16, no indicada.
- Opciones de despliegue: tensix-runner (versión 9f98058 o posterior para `bfp4-mix-packed/`), ttnn/tt-metal para empaquetado, y transformers para la variante `bfp4/`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix (este) | 9,40 B (decodificador de texto + LM head) | no disponible | BFP4/BFP8 mixto | MIT | Tenstorrent Tensix |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | bf16 | MIT | GPU |
| llama.cpp Q4_K_M (referencia de cuantización) | no disponible | no disponible | Q4_K_M | no disponible | CPU/GPU |

No se dispone de datos suficientes para comparar con otras alternativas multimodales de tamaño similar; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base GLM-4.6V-Flash.
- Riesgo de alucinación: no cuantificado; la cuantización BFP introduce una divergencia KL media de 0,023789 (`bfp4/`) y 0,021668 (`bfp4-mix-packed/`) frente a BF16, lo que puede afectar a tareas sensibles.
- Limitaciones de idioma: solo chino e inglés según los metadatos; no se garantiza calidad en castellano.
- Restricciones de licencia: MIT, permite uso comercial, pero conviene verificar la licencia del modelo base y de las dependencias (tt-metal, ttnn, tt-forge).
- Caveat de producción: `bfp4-mix-packed/` solo cubre el decodificador de texto y requiere tensix-runner 9f98058 o posterior; el layout de las cabezas q/k debe permutarse según la especificación de la model card para que los pares rotatorios sean correctos.
- El repositorio ocupa 30 GB y las descargas deben filtrarse por carpeta (`--include "bfp4/*"`) para no bajar todo el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/LICENSE
- Paper referenciado (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
