# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo multimodal Muse-Glimmer-30B (meta-models), adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante la pila de software tt-metal y TTNN. La cuantización la ha desarrollado Xylolabs y emplea block floating point (BFP4 y BFP8), un formato nativo de los NPUs Tensix, en lugar de los esquemas de cuantización habituales orientados a GPU.

El modelo base es un transformer de aproximadamente 29.780 millones de parámetros con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Esta versión publica dos carpetas de pesos: `bfp4/` (atención y MLP en bfloat4_b, el resto en bf16) y `bfp8/` (atención y MLP en bfloat8_b, el resto en bf16), lo que permite elegir entre menor huella de memoria y mayor fidelidad numérica.

La relevancia de esta ficha radica en que demuestra un flujo completo de cuantización block-floating-point para hardware no-GPU, con métricas de divergencia KL frente a BF16 y frente a una referencia Q4_K_M de llama.cpp. El modelo se distribuye bajo licencia Apache 2.0 y está integrado de forma nativa en transformers 5.x a través de `AutoModelForImageTextToText`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (modelo base Muse-Glimmer-30B); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 29.776.626.688 (≈29,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (con `quant4.json`, `model.safetensors.index.json`, scripts `pack_tensix.py` y `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer multimodal de unos 29,78 mil millones de parámetros orientado a tareas agénticas on-device, según el título del paper asociado (arXiv:2610.24628). Esta publicación no entrena el modelo desde cero: parte de los pesos del modelo base y aplica cuantización post-entrenamiento con un esquema de block floating point (BFP), en el que bloques de valores comparten un exponente y conservan mantisas de 4 u 8 bits. La cuantización se aplica a las capas de atención y MLP; el resto de componentes permanece en bf16.

El pipeline de Xylolabs (repositorio `tensix-bfp-gptq`) genera dos variantes. La carpeta `bfp4/` ocupa 19,537 GB empaquetada y presenta una KL media de 0,03407 frente a BF16; la carpeta `bfp8/` ocupa 32,119 GB y baja la KL media a 0,00089. La evaluación de divergencia cubre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M de llama.cpp (que registra 0,0283). El repo incluye utilidades para empaquetar matrices en tensores TTNN (`pack_tensix.py`) y verificar la rejilla (`verify_grid.py`), además de un demo de pytest sobre tt-metal v0.81.1.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno mediante plantilla de chat.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con soporte de `AutoModelForImageTextToText` y `MuseGlimmerForConditionalGeneration`.
- Ejecución nativa en transformers 5.x sin código remoto (integrado desde transformers 5.22.1 para prompts de solo texto).
- Cuantización block floating point compatible con NPUs Tenstorrent Tensix (Wormhole, Blackhole) a través de TTNN y tt-metal.
- Dos niveles de fidelidad numérica seleccionables (BFP4 y BFP8) según restricciones de memoria.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación KL menciona inglés y coreano.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: usar la carpeta `bfp4/` para servir el modelo en NPUs Wormhole o Blackhole con la pila tt-metal, aprovechando el formato nativo bfloat4_b y reduciendo la huella a 19,5 GB empaquetados.
- Prototipado de asistentes multimodales on-device: el pipeline image-text-to-text permite construir interfaces que reciben una imagen y una pregunta en lenguaje natural, con la plantilla de chat integrada en transformers.
- Investigación en cuantización block-floating-point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad de cada matriz frente a los pesos originales.
- Evaluación comparativa de fidelidad numérica: la tabla de KL media frente a BF16 y Q4_K_M sirve para decidir entre BFP4 y BFP8 en función del presupuesto de error aceptable en producción.
- Integración en pipelines de transformers existentes: al estar soportado de forma nativa en transformers 5.x, se puede cargar con `AutoModelForImageTextToText` y reutilizar el ecosistema de tokenizadores y utilidades de generación.
- Benchmarking de hardware Tensix: el demo de pytest `models/demos/muse_glimmer_30b/demo/text_demo.py` con configuración `dp1-tp4-b1-greedy` permite medir latencia y throughput en configuraciones de paralelismo de datos y tensor.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Notas |
|---|---|---|---|
| bfp4/ | 19,537 | 0,03407 | Atención y MLP en bfloat4_b; resto bf16 |
| bfp8/ | 32,119 | 0,00089 | Atención y MLP en bfloat8_b; resto bf16 |
| BF16 (base) | 55,71 | 0 | Referencia |
| Q4_K_M (llama.cpp) | 16,935 | 0,0283 | Referencia de comparación |

La KL se calcula sobre 15.880 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria del acelerador: 19,5 GB empaquetados para BFP4 y 32,1 GB para BFP8; el modelo base en BF16 ocupa 55,71 GB.
- GPU recomendadas: no aplica de forma nativa; el formato está pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole). Para ejecución en GPU habría que recurrir a la versión BF16 del modelo base o a una cuantización GGUF aparte.
- ¿Cabe en GPU de consumo? No se indica compatibilidad con GPU de consumo; el formato bfloat4_b/bfloat8_b es específico de TTNN.
- Opciones de despliegue: tt-metal v0.81.1 con TTNN, tt-forge y transformers 5.22.1 o superior; el repo incluye demo de pytest para `muse_glimmer_30b`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 (esta ficha) | ≈29,78 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (160 descargas) |
| Muse-Glimmer-30B (base, BF16) | ≈29,78 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-30B Q4_K_M (llama.cpp) | ≈29,78 B | no disponible | GGUF Q4_K_M | Apache 2.0 (presumible) | Referencia citada en la model card |

No se dispone de datos de rendimiento en tareas que permitan comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03407 frente a BF16, superior a la de Q4_K_M (0,0283) y muy por encima de BFP8 (0,00089); puede degradar tareas sensibles a la precisión numérica.
- El formato está ligado a Tenstorrent Tensix; no es portable a GPU convencionales sin reconvertir los pesos.
- La licencia Apache 2.0 del modelo base incluye un `USAGE_POLICY.md` adicional que debe revisarse antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base.
- Idiomas soportados formalmente: no disponible; la evaluación KL solo cubre inglés y coreano.
- Longitud de contexto máxima: no disponible; conviene verificarla en la documentación del modelo base antes de diseñar aplicaciones de contexto largo.
- Requiere transformers 5.22.1 o superior y tt-metal v0.81.1; versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper (arXiv:2610.24628): https://arxiv.org/abs/2610.24628
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix/blob/main/LICENSE
