# tudor-iustin22/LFM3-1.7B-PrismMLX

## Resumen

LFM3-1.7B-PrismMLX es un checkpoint cuantizado a 4 bits en formato nativo de MLX del modelo LiquidAI/LFM3-1.7B, empaquetado por el usuario tudor-iustin22 para el motor de inferencia PrismMLX. No es una versión oficial de Liquid AI: se trata de una conversión de la arquitectura LFM3 (un modelo de lenguaje causal de 24 capas y tamaño oculto 2048) que preserva la estructura original pero reduce los pesos lineales y de embedding a almacenamiento afín de 4 bits con grupo de cuantización de 64.

El checkpoint está diseñado específicamente para Apple Silicon, aprovechando el backend MLX y el runtime PrismMLX, que incluye optimizaciones como atención optimizada, compilación de convoluciones y decodificación especulativa con un modelo borrador. La configuración del checkpoint declara una longitud de contexto de 262.144 tokens, aunque el ejemplo de despliegue limita el máximo a 4096 tokens.

Su relevancia radica en que permite ejecutar un modelo de 1,7 mil millones de parámetros en equipos con memoria unificada reducida (el autor reporta pruebas en un MacBook Neo con Apple A18 Pro y 8 GiB), alcanzando hasta 199,43 tokens/s en decodificación pura con especulación por búsqueda. Es, por tanto, una opción orientada a inferencia local en hardware Apple más que a despliegue en servidores GPU convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 causal language model (transformer causal) |
| Parámetros totales | 1,7B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en la configuración del checkpoint; 4096 en el ejemplo de despliegue |
| Tipos de cuantización | 4-bit afín nativa de MLX, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (13 shards, cuantización MLX nativa) |

Datos adicionales del checkpoint: 24 capas, hidden size 2048, payload de tensores empaquetados de 973.008.384 bytes, tamaño en disco aproximado de 945 MiB, tamaño del repo 1,0 GB. Las revisiones del modelo base y del checkpoint están fijadas en el manifest (base revision `f382538cba9c99c6706a608e91c567c7b530b751`).

## Arquitectura y entrenamiento

El modelo subyacente es LFM3, un modelo de lenguaje causal de la familia LiquidAI/LFM3-1.7B con 24 capas y dimensión oculta 2048. La conversión a PrismMLX preserva la arquitectura y solo cambia el layout de los tensores, reduciendo pesos lineales y de embedding a 4 bits afín con grupo de 64; los tensores de normalización y convolución permanecen en su precisión original. El checkpoint incluye configuraciones de generación, tokenizador y plantilla de chat (`chat_template.jinja`).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento específicas. La innovación relevante de este paquete es de inferencia: el runtime PrismMLX soporta decodificación especulativa con un modelo borrador (`Lottolabs/LFM3-1.7B-DFlash-Drafter`), atención optimizada, compilación de convoluciones y RoPE en tabla.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Formato de chat mediante plantilla Jinja incluida en el repositorio.
- Inferencia local en Apple Silicon mediante MLX y el runtime PrismMLX.
- Decodificación especulativa con modelo borrador para acelerar la generación.
- Soporte de API compatible con OpenAI en el servidor PrismMLX (`/v1/chat/completions`).
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Tool calling, function calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servir un endpoint compatible con OpenAI mediante `prism-mlx serve`, gestionando conversaciones multi-turno con la plantilla de chat incluida y sin depender de la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que quieran integrar un LLM de 1,7B en apps macOS o iOS con MLX pueden usar este checkpoint como base con un consumo de disco de ~945 MiB.
- Evaluación de decodificación especulativa: el paquete está pensado para combinarse con el drafter `Lottolabs/LFM3-1.7B-DFlash-Drafter`, lo que lo hace útil para medir ganancias de throughput en hardware Apple con memoria unificada limitada.
- Generación de texto en entornos con 8 GiB de memoria unificada: el autor reporta ejecución en un MacBook Neo con A18 Pro, por lo que encaja en equipos de gama de entrada Apple.
- Servicio local de chat para desarrollo: con `--api-key local` y `--served-model-name`, se puede exponer en `127.0.0.1:8000` para pruebas de integración de clientes OpenAI-compatible.
- Experimentación con cuantización afín de 4 bits: útil para investigadores que quieran comparar calidad y latencia frente al modelo base sin cuantizar en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es de inferencia:

| Métrica | Valor | Contexto |
|---|---|---|
| Throughput máximo de decodificación (solo decode) | 199,43 tokens/s | MacBook Neo, Apple A18 Pro, 8 GiB, con especulación por búsqueda |
| Throughput end-to-end | ~104,06 tokens/s | Misma prueba, 96 tokens generados |
| Benchmark | PrismMLX real-world 10-task benchmark | 10 tareas |

El propio autor advierte de que el pico de decodificación depende del prompt, la ruta de decodificación y el texto generado, y no debe interpretarse como la tasa end-to-end de todas las peticiones.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa aproximadamente 945 MiB en disco y el repo 1,0 GB; el autor lo ejecuta en 8 GiB de memoria unificada. No se proporciona una estimación de VRAM para GPU discretas.
- GPU recomendadas: no disponible. El paquete está orientado a Apple Silicon (tag `apple-silicon`) y al backend MLX, no a CUDA.
- Compatibilidad con GPU de consumo: no hay datos para RTX 4090 u otras GPU NVIDIA; el formato MLX no es directamente ejecutable en CUDA.
- Opciones de despliegue: PrismMLX (`prism-mlx serve`), con flags como `--compile-conv`, `--optimized-attention`, `--table-rope`, `--upstream-long` y `--draft-model`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta 199,43 tokens/s en decodificación pura y ~104,06 tokens/s end-to-end en la prueba citada sobre Apple A18 Pro con 8 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-PrismMLX (este) | 1,7B (sin verificar) | 262.144 en config; 4096 en ejemplo | safetensors MLX 4-bit / PrismMLX | LFM Open License v1.0 | Hugging Face, 141 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible en esta ficha | pesos originales / runtime de Liquid AI | LFM Open License v1.0 | Hugging Face (modelo oficial) |
| Lottolabs/LFM3-1.7B-DFlash-Drafter | no disponible | no disponible | modelo borrador para especulación | no disponible | Hugging Face |

La comparación con alternativas de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es la versión oficial de Liquid AI: el autor lo indica explícitamente; para producción conviene evaluar el modelo base oficial.
- El repositorio contiene solo pesos cuantizados; no incluye el runtime PrismMLX, que debe instalarse por separado desde GitHub.
- La licencia LFM Open License v1.0 es "other": hay que revisar sus términos antes de uso comercial o redistribución.
- El contexto declarado en la configuración (262.144 tokens) no coincide con el límite de 4096 usado en el ejemplo de despliegue; el rendimiento real con contextos largos no está verificado.
- El rendimiento reportado (199,43 tokens/s) es un pico de decodificación en hardware Apple concreto y con especulación; no es representativo de todas las peticiones ni de otros equipos.
- No hay datos sobre idiomas soportados, sesgos, tasas de alucinación ni evaluaciones de calidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir del nombre.
- El formato MLX limita el despliegue a ecosistema Apple; no hay soporte documentado para GPU NVIDIA ni para servidores estándar.
- El número de descargas (141) y likes (0) es bajo, lo que reduce la evidencia comunitaria sobre su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tudor-iustin22/LFM3-1.7B-PrismMLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio PrismMLX: https://github.com/tudor-22/PrismMLX
- Herramientas de cuantización: https://github.com/tudor-22/PrismMLX/tree/main/quantization
- Modelo borrador: https://huggingface.co/Lottolabs/LFM3-1.7B-DFlash-Drafter
- Licencia: https://huggingface.co/tudor-iustin22/LFM3-1.7B-PrismMLX/blob/main/LICENSE
