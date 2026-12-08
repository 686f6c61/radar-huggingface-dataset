# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 12B para Tenstorrent Tensix es una distribución cuantizada del modelo base google/gemma-4-12B, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix) mediante las pilas tt-metal, ttnn y tt-forge. El modelo conserva la arquitectura y los pesos del Gemma 4 original (12.966.363.184 parámetros según los safetensors publicados) y sustituye las matrices de atención y MLP por representaciones en block floating point (bfloat4_b y bfloat8_b), un formato nativo del hardware Tensix.

El problema que resuelve es la falta de pesos empaquetados para NPUs de Tenstorrent: el repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) y ficheros de metadatos (`quant4.json`, índices de safetensors) que permiten cargar cada matriz en DRAM del dispositivo con el layout TILE y el dtype adecuado. Se ofrecen dos variantes en carpetas separadas: BFP4 (8,146 GB empaquetados, KL media 0,07334 frente a BF16) y BFP8 (13,596 GB, KL media 0,00201).

Es relevante ahora porque el ecosistema de cuantización para aceleradores alternativos a GPU (Tenstorrent, Groq, Cerebras) está creciendo y este tipo de artefactos permite desplegar un modelo de 12B parámetros en hardware de bajo consumo energético sin recurrir a formatos de GPU como GGUF o AWQ. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), pesos cuantizados a block floating point para Tensix |
| Parametros totales | 12.966.363.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice de safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 (Gemma Team, 2026), con 12.966.363.184 parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de google/gemma-4-12B, que no se incluye aquí.

La innovación de esta distribución es la cuantización a block floating point (BFP) nativa del hardware Tensix. Cada matriz de atención y MLP se convierte a bfloat4_b o bfloat8_b compartiendo un exponente por bloque, lo que reduce el tamaño y se alinea con las unidades de cómputo del NPU. El repositorio publica una métrica de fidelidad: la divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M. BFP8 alcanza 0,00201 y BFP4 0,07334, lo que sitúa a BFP8 muy cerca del original y a BFP4 con una degradación mayor pero acotada.

## Capacidades

- Generación de texto autoregresiva: el modelo es la versión preentrenada, sin plantilla de chat, por lo que continúa texto en lugar de mantener conversaciones.
- Razonamiento y conocimiento general heredados de Gemma 4 12B (no verificables con los datos proporcionados).
- Capacidad multimodal potencial: el pipeline declarado es any-to-any, aunque el ejemplo de la model card es solo texto y no se detalla el soporte de visión u otras modalidades.
- Ejecución en NPU Tenstorrent Tensix con ttnn y tt-forge.
- Carga en transformers con `AutoModelForCausalLM` y dtype bfloat16 para inferencia en GPU/CPU.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` en una NPU Tensix para servir generación de texto con bajo consumo energético, usando `pack_tensix.py` para empaquetar cada matriz en DRAM con layout TILE.
- Inferencia de texto de dominio general en inglés y coreano: el modelo conserva el conocimiento del Gemma 4 12B y la evaluación KL se hizo sobre esos dos idiomas, por lo que es adecuado para tareas de continuación y generación en esos idiomas.
- Prototipado de pipelines de cuantización: usar `verify_grid.py` y la comparación KL publicada para validar que una nueva versión de tt-metal o ttnn mantiene la fidelidad numérica esperada.
- Investigación en formatos block floating point: comparar BFP4 frente a BFP8 en tareas concretas con la métrica KL como referencia y decidir el compromiso tamaño/fidelidad.
- Servicio de generación de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 8,146 GB empaquetados, lo que permite alojar un modelo de 12B en DRAM de dispositivos Tensix de gama media.
- Evaluación comparativa de hardware: usar el mismo modelo base en GPU (BF16) y en NPU (BFP4/BFP8) para medir latencia y throughput relativos en cargas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 | Limite de referencia |
|---|---|---|---|
| BFP4 | 8,146 | 0,07334 | 1,5 x Q4_K_M |
| BFP8 | 13,596 | 0,00201 | 1,5 x Q4_K_M |

La evaluación cubre 8.184 posiciones de inglés (WikiText-2 test) y coreano (Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM: BFP4 requiere unos 8,15 GB empaquetados; BFP8 unos 13,6 GB. El repo completo ocupa 47,8 GB porque incluye ambas variantes y los pesos bf16 residuales.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (tt-metal, ttnn, tt-forge). No está pensado para GPU convencional, aunque puede cargarse en transformers con dtype bfloat16.
- GPU consumer: no aplica como destino principal; en GPU requeriría al menos 24 GB en bf16 para los 12,9B parámetros.
- Opciones de despliegue: ttnn (nativo), tt-forge; en GPU/CPU, transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tenstorrent-Tensix | 12,97B | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-12B (base) | 12,97B | no disponible | safetensors bf16 | Apache 2.0 (segun esta card) | GPU/TPU |
| Cuantizaciones GGUF Q4_K_M de Gemma 4 12B | 12,97B | no disponible | GGUF | Apache 2.0 | CPU/GPU consumer |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está alineado para conversación ni instrucciones; requiere ajuste o prompting específico para tareas de asistente.
- La cuantización BFP4 introduce una divergencia KL de 0,07334 frente a BF16, notablemente mayor que BFP8 (0,00201); para tareas sensibles a la precisión conviene usar BFP8.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en castellano no está verificado.
- No hay datos publicados sobre sesgos, tasa de alucinación ni rendimiento en benchmarks de tareas.
- El repositorio incluye ambas variantes y los pesos bf16 residuales, lo que eleva el tamaño total a 47,8 GB; descargar solo la carpeta necesaria con `--include`.
- La licencia Apache 2.0 se hereda del modelo base según la card; conviene verificar los términos del Gemma 4 original antes de uso comercial.
- Depende de versiones concretas de tt-metal/ttnn; cambios en la pila pueden romper la compatibilidad de los ficheros empaquetados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4 Technical Report: https://arxiv.org/abs/2607.02770
- Benchmarks comparativos: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
