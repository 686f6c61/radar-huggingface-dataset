# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo meta-llama/Llama-3.2-3B realizada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Llama 3.2 de 3.212.749.824 parámetros, pero sustituye los pesos de las capas de atención y MLP por formatos de coma flotante por bloques (block floating point, BFP) propietarios de Tensix: bfloat4_b para la variante BFP4 y bfloat8_b para la variante BFP8, manteniendo el resto de tensores en bf16.

El objetivo es doble: reducir el espacio en memoria y el ancho de banda necesario para servir el modelo en hardware Tenstorrent, y ofrecer una alternativa de cuantización de 4 y 8 bits validada específicamente contra el backend tt-metal/ttnn. El repositorio incluye dos carpetas (`bfp4/` y `bfp8/`) con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) para el round-trip de los pesos empaquetados en el dispositivo.

Es relevante ahora porque el ecosistema de NPUs abiertas de Tenstorrent está creciendo y faltan checkpoints optimizados para sus formatos nativos; este modelo cubre ese hueco para un modelo base de 3B con licencia Llama 3.2. No es un modelo afinado ni con plantilla de chat: es un modelo preentrenado que continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantización block floating point (BFP) para Tensix |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Llama-3.2-3B, sin confirmar en la model card) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados para Tensix; scripts `pack_tensix.py` y `verify_grid.py` (Apache 2.0) |

## Arquitectura y entrenamiento

El checkpoint deriva directamente de meta-llama/Llama-3.2-3B, un transformer decoder-only denso con normalización RMSNorm, RoPE y atención causal estándar. No se ha reentrenado: la model card indica explícitamente que es un modelo preentrenado que continúa texto y carece de plantilla de chat. La contribución de Xylolabs es la cuantización post-entrenamiento a formatos block floating point nativos de Tensix (bfloat4_b y bfloat8_b), aplicada a las capas de atención y MLP mientras el resto de tensores permanece en bf16.

La metodología de cuantización se apoya en el repositorio tensix-bfp-gptq v0.1.0, que sugiere una variante de GPTQ adaptada a BFP. La model card reporta la divergencia respecto al modelo BF16 mediante la KL media: 0,0440 para BFP4 y 0,0009 para BFP8, lo que cuantifica la pérdida de fidelidad de cada variante. Los tamaños empaquetados son 2,374 GB (BFP4) y 3,783 GB (BFP8), frente a los 12,1 GB del repositorio completo. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset original, que corresponden al modelo base de Meta.

## Capacidades

- Generación de texto autoregresiva (modelo preentrenado, sin plantilla de chat).
- Continuación de texto y completado de secuencias.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Carga estándar vía transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Empaquetado y verificación en dispositivo con los scripts incluidos.
- No dispone de tool calling, function calling, agentes, visión ni modo de razonamiento explícito (no documentados).

## Casos de uso

- Inferencia en NPUs Tenstorrent: desplegar Llama-3.2-3B en Wormhole o Blackhole usando la carpeta `bfp4/` para minimizar el uso de memoria (2,374 GB empaquetados) y aprovechar los formatos nativos Tensix.
- Prototipado de pipelines de cuantización BFP: usar `pack_tensix.py` y `verify_grid.py` para validar el round-trip de pesos empaquetados antes de integrarlos en producción.
- Evaluación de fidelidad de cuantización: comparar la KL media de BFP4 (0,0440) y BFP8 (0,0009) contra BF16 para decidir qué variante usar según tolerancia a la degradación.
- Generación de texto en inglés y coreano en entornos con recursos limitados: el modelo base de 3B y la variante BFP4 permiten servir generación de texto en hardware de borde con NPU.
- Investigación en hardware abierto: servir como referencia para estudiar el impacto de formatos block floating point en modelos Llama de 3B.
- Integración en pipelines de transformers existentes: la carga mediante `AutoModelForCausalLM` permite reutilizar código de inferencia estándar antes de portar a Tensix.
- Benchmarking de NPUs: usar el checkpoint como carga de trabajo representativa para medir throughput y latencia en Wormhole/Blackhole.

## Benchmarks y rendimiento

La model card solo reporta la divergencia KL media respecto a BF16 y el tamaño empaquetado. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 | bfloat4_b en atención y MLP, resto bf16 | 2,374 | 0,0440 |
| BFP8 | bfloat8_b en atención y MLP, resto bf16 | 3,783 | 0,0009 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en bf16 para el modelo completo; la variante BFP4 empaquetada ocupa 2,374 GB y la BFP8 3,783 GB, aunque la carga en transformers se realiza en bfloat16.
- GPU recomendadas: no especificadas; el destino principal son NPUs Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: el modelo de 3B en bf16 cabe en GPUs con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, etc.), aunque la cuantización BFP no aporta ventaja fuera de Tensix.
- Opciones de despliegue: transformers con `device_map="auto"`; tt-metal/ttnn para Tensix mediante los scripts incluidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Tenstorrent-Tensix-BFP4 | 3,21B | no disponible | BFP4 / BFP8 | Llama 3.2 | Tenstorrent Tensix |
| meta-llama/Llama-3.2-3B | 3,21B | 128K (según model card de Meta, no confirmado aquí) | bf16 | Llama 3.2 | GPU/CPU genéricas |
| Llama-3.2-3B-Instruct (cuantizaciones GGUF/AWQ) | 3,21B | 128K | GGUF, AWQ, GPTQ | Llama 3.2 | GPU/CPU genéricas |

La comparativa con cuantizaciones estándar (GGUF, AWQ) no está disponible en la información proporcionada; solo se confirma el modelo base y las dos variantes BFP del propio repositorio.

## Limitaciones y advertencias

- Es un modelo preentrenado, no afinado para instrucciones: no tiene plantilla de chat y no debe usarse directamente como asistente conversacional.
- La cuantización BFP4 introduce una divergencia KL media de 0,0440 respecto a BF16, lo que puede degradar la calidad en tareas sensibles.
- El soporte de idiomas declarado es solo inglés y coreano; el rendimiento en castellano no está garantizado.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y una Acceptable Use Policy que deben revisarse antes de producción.
- El hardware objetivo es Tenstorrent Tensix; fuera de esa plataforma la cuantización BFP no ofrece ventajas de rendimiento y la carga se realiza en bf16.
- Riesgo de alucinación y sesgos heredados del modelo base de Meta, no evaluados en esta ficha.
- Los scripts `pack_tensix.py` y `verify_grid.py` están bajo Apache 2.0, distinta de la licencia del modelo.
- No se documentan resultados de benchmarks de tareas, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/LICENSE
