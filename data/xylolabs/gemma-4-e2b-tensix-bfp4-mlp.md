# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

Gemma-4-E2B-Tensix-BFP4-MLP es una versión cuantizada del modelo base google/gemma-4-E2B, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante la librería tt-metal y el stack ttnn. La desarrolla Xylolabs, que aplica una técnica propia de cuantización de punto flotante en bloque (block floating point, BFP) sobre las capas MLP y de atención, manteniendo el resto de los pesos en bf16. El resultado son dos variantes empaquetadas: BFP4 (MLP en bfloat4_b, atención en bfloat8_b) y BFP8 (atención y MLP en bfloat8_b).

El modelo conserva la arquitectura y capacidades del Gemma 4 E2B original, un modelo multimodal any-to-any, pero redistribuye la precisión numérica para encajar en la memoria DRAM de las NPU Tensix y aprovechar sus formatos nativos de bloque. El repositorio pesa 14,8 GB e incluye los pesos en safetensors junto con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) para trasladar las matrices a tensores ttnn.

Es relevante ahora porque el ecosistema de inferencia en hardware alternativo a GPU (NPU, aceleradores dedicados) gana peso, y esta ficha documenta una ruta concreta de despliegue de un modelo multimodal sobre Tensix con métricas de degradación medibles (KL medio frente a BF16). La licencia Apache 2.0 facilita su adopción comercial, aunque el modelo es de tipo base y no incluye plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 E2B (detalle no disponible) |
| Parámetros totales | 5.525.831.235 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn con formatos bfloat4_b y bfloat8_b) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 E2B de Google, un modelo multimodal any-to-any según la etiqueta de pipeline del repositorio. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de cuantización posterior: Xylolabs aplica punto flotante en bloque (BFP) sobre las capas MLP y de atención, dejando el resto de los pesos en bf16, y empaqueta cada matriz en el formato nativo de Tensix (bfloat4_b o bfloat8_b) mediante ttnn.

La innovación técnica destacable es la cuantización selectiva por capas guiada por un criterio de divergencia: la variante BFP4 reporta un KL medio de 0,03708 frente a BF16, mientras que BFP8 baja a 0,00151, medido sobre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El límite de aceptación es 1,5 veces el KL de referencia de Q4_K_M. El repositorio incluye scripts para verificar el round-trip de los tensores empaquetados y confirmar la equivalencia numérica en el dispositivo.

## Capacidades

- Generación de texto y continuación de secuencias (el modelo es de tipo base, sin plantilla de chat).
- Capacidades multimodales any-to-any heredadas del modelo base Gemma 4 E2B (pipeline declarado como any-to-any).
- Razonamiento y conocimiento general del modelo base (sin datos de benchmarks en la información disponible).
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Verificación de cuantización y empaquetado de matrices con los scripts incluidos.
- Soporte de tool calling, agentes y thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: servir el modelo sobre NPU Wormhole o Blackhole en entornos donde no hay GPU disponibles, usando los formatos nativos bfloat4_b y bfloat8_b para aprovechar la DRAM del dispositivo.
- Investigación en cuantización BFP: usar las dos variantes (BFP4 y BFP8) como referencia para estudiar la relación entre precisión de bloque y divergencia KL en modelos multimodales.
- Prototipado de inferencia multimodal en hardware alternativo: validar pipelines any-to-any sobre Tensix antes de escalar a modelos mayores.
- Evaluación de degradación numérica: emplear los scripts `pack_tensix.py` y `verify_grid.py` para auditar el round-trip de tensores y medir el impacto de la cuantización en tareas concretas.
- Docencia y experimentación: comparar BFP4 frente a BFP8 en un mismo repositorio para ilustrar el compromiso entre tamaño (6,778 GB frente a 7,556 GB empaquetados) y fidelidad.
- Integración en pipelines de transformers: cargar la variante BFP4 o BFP8 con `AutoModelForCausalLM` en bf16 y `device_map="auto"` para pruebas de continuación de texto.

## Benchmarks y rendimiento

| Variante | Formatos | Tamaño empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,778 | 0,03708 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 7,556 | 0,00151 |

La medición de KL cubre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces el KL de referencia de Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el repositorio completo pesa 14,8 GB; la variante BFP4 empaquetada ocupa 6,778 GB y la BFP8 7,556 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU consumer: no es el objetivo del modelo; la carga en transformers se hace en bf16 con `device_map="auto"`, por lo que requiere memoria suficiente para el modelo en bf16 (el dato exacto de VRAM no está disponible).
- Opciones de despliegue: ttnn/tt-metal sobre Tensix, tt-forge, y transformers para la carga en bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP | 5.525.831.235 | no disponible | BFP4 / BFP8 para Tensix | apache-2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | bf16 (original) | según model card del base | Hugging Face |
| Alternativas cuantizadas para GPU (p. ej. Q4_K_M) | no disponible | no disponible | GGUF Q4_K_M | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de tipo base: continúa texto y no incluye plantilla de chat, por lo que no está pensado para diálogo directo sin ajuste.
- La cuantización BFP4 introduce una divergencia KL media de 0,03708 frente a BF16, superior a la de BFP8 (0,00151); puede degradar tareas sensibles a la precisión numérica.
- La evaluación de KL se limita a inglés y coreano; el comportamiento en castellano no está documentado.
- El modelo está empaquetado para Tensix; su uso fuera de ese hardware requiere cargarlo en bf16 con transformers, con el coste de memoria asociado.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto específicas en la información disponible.
- La licencia es Apache 2.0 según la model card del autor, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B para uso comercial.
- El repositorio tiene 149 descargas y 0 likes, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
