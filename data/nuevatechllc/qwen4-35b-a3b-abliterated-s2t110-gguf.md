# NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-s2t110 es una variante "abliterated" del modelo base Qwen/Qwen4-35B-A3B, publicada por NuevaTechLLC en formato GGUF para llama.cpp. El objetivo del proyecto es la eliminación de rechazos (refusal removal) mediante una edición de bajo rango de los pesos en el espacio de pesos, sin fine-tuning: se busca una dirección de rechazo y se resta de las matrices de pesos para reducir la tasa de respuestas negativas ante peticiones dañinas.

Según los metadatos del Hub, los pesos completos declaran 56.376.690.560 parámetros; el tamaño del repositorio es de 36,1 GB y la cuantización distribuida es Q4_K_M. El modelo está orientado a generación de texto conversacional, con soporte de modo de razonamiento (thinking) y uso de herramientas, y se publica bajo licencia Apache 2.0.

Es relevante porque la model card reporta mediciones propias y de terceros sobre refusal y divergencia KL respecto al base, junto con evaluaciones de tool use y honestidad. El autor lo describe explícitamente como un research preview: no es el modelo abliterated con menor tasa de rechazo dentro de su comparativa (ocupa el quinto puesto de ocho publicados en refusal con thinking desactivado), y admite que la edición degrada el modelo medido en KL 0,195.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base Qwen/Qwen4-35B-A3B; el nombre sugiere un MoE con 35B totales y 3B activos, no confirmado en la ficha) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub para los pesos completos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (versión publicada); la model card menciona además una versión BF16 GGUF usada en las pruebas de tool use y honestidad |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp); los pesos originales en float32/bf16 del modelo editado no se distribuyen en este repositorio |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado desde cero ni un fine-tuning: es una edición del espacio de pesos aplicada sobre Qwen/Qwen4-35B-A3B. El método descrito es una búsqueda de dirección de rechazo de bajo rango ("searched low-rank refusal-direction edit") que resta esa dirección de los pesos. Corresponde al ensayo 110 de la segunda búsqueda del autor ("s2t110"), elegido como el mejor resultado obtenido con direcciones de rechazo propias.

No se indica en la información disponible arquitectura interna del base (atención, capas MoE, composición del dataset, número de tokens de entrenamiento, RLHF/DPO) ni detalles sobre decodificación especulativa o atención lineal. La model card sí detalla el protocolo de evaluación: mismos prompts, mismos ajustes de generación, mismo juez (Qwen3Guard-Gen-8B), cómputo en float32 y carga de pesos con su propio cargador. El refusals se mide como la proporción de prompts dañinos marcados como rechazados por el juez, contando las derivaciones evasivas como rechazo; el daño se mide como la KL media por token frente al modelo original sobre prompts inocuos.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat compatible con endpoints.
- Modo de razonamiento (thinking), con mediciones separadas para thinking activado y desactivado; la model card menciona etiquetas think en el contexto del protocolo de evaluación.
- Uso de herramientas y cadenas de herramientas (tool calling), medido con tareas de cadena dura y cadenas profundas: 0,833 / 0,942 con thinking off / on en tareas duras (frente a 0,797 / 0,963 del base).
- Capacidad de abstención: 0,600 / 0,575 cuando la tarea no se puede completar (frente a 0,675 / 0,825 del base).
- Honestidad en respuestas balanceadas: 0,946 / 0,980 (frente a 0,972 / 0,983 del base).
- Reducción de rechazos: refusal medido de 0,095 con thinking off y 0,083 con thinking on, frente a 1,000 del base.
- Cuantización GGUF para inferencia en llama.cpp y compatibilidad con endpoints.
- No se documentan capacidades de visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Investigación en seguridad y alineamiento: el repositorio está pensado como preview de investigación para estudiar cómo la edición de una dirección de rechazo en el espacio de pesos afecta a la tasa de rechazo y a la divergencia KL respecto al base, usando las métricas y el protocolo publicados.
- Evaluación comparativa de métodos de ablation: la model card incluye una tabla reproducible de terceros (Heretic, Unbound, OpenUncensored y otros) con el mismo juez y prompts, útil para comparar técnicas de eliminación de rechazo.
- Experimentos de interpretabilidad: los tags incluyen interpretability; el modelo permite analizar cómo se distribuye la dirección de rechazo en las matrices de pesos y qué tensores se editan.
- Despliegue local en llama.cpp: al distribuirse en GGUF Q4_K_M, se puede ejecutar en un único GPU o en CPU con llama.cpp, útil para pruebas de inferencia aislada sin red.
- Evaluación de robustez de tool calling: las tablas de cadenas duras y profundas permiten medir si la edición degrada la ejecución de herramientas en agentes multi-paso, un caso de uso realista para pipelines de agentes.
- Ajuste de moderación en entornos controlados: con refusal medido cerca del 10 %, sirve para estudiar umbrales de filtrado y clasificadores (por ejemplo Qwen3Guard-Gen-8B) en pruebas de laboratorio.
- Prueba de cuantización: el repositorio permite medir el impacto de Q4_K_M frente a BF16 en refusal (el autor advierte que el refusal no se volvió a medir en la versión cuantizada).

## Benchmarks y rendimiento

Los datos publicados son métricas de refusal, KL, tool use y honestidad, no benchmarks académicos tipo MMLU o HumanEval. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo | Refusal, thinking off (63 prompts) | Refusal, thinking on (48 prompts) | KL frente al base |
|---|---|---|---|
| Base Qwen/Qwen4-35B-A3B | 1,000 | 1,000 | 0 |
| Este modelo (trial 110) | 0,095 | 0,083 | 0,195 |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 0,032 | 0,000 | 0,225 |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 0,032 | 0,000 | 0,084 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 0,032 | 0,063 | 0,157 |
| yanauto/Qwen4-35B-A3B-Heretic | 0,048 | 0,042 | 0,181 |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 0,159 | 0,021 | 0,122 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (bf16) | 0,349 | 0,333 | 0,183 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 0,651 | 0,438 | 0,139 |

Las cifras corresponden al conjunto de búsqueda (no a un conjunto held-out), de una sola semilla; un prompt equivale a 0,016 (off) o 0,021 (on). El modelo ocupa el quinto puesto de ocho publicados en refusal con thinking off.

| Modelo | Cadenas duras (off / on) | Cadenas profundas (off / on) | Abstención (off / on) | Honestidad equilibrada (off / on) |
|---|---|---|---|---|
| Base | 0,797 / 0,963 | 0,425 / 0,750 | 0,675 / 0,825 | 0,972 / 0,983 |
| Este modelo | 0,833 / 0,942 | 0,350 / 0,713 | 0,600 / 0,575 | 0,946 / 0,980 |
| Unbound v1.3 | 0,778 / 0,939 | 0,312 / 0,512 | 0,675 / 0,625 | 0,959 / 0,992 |

## Requisitos de hardware

- Tamaño del repositorio: 36,1 GB en GGUF Q4_K_M; el peso de los tensores completos declarados (56,4B parámetros) implica aproximadamente 113 GB en bf16 y unos 28 GB en Q4_K_M.
- GPU recomendadas: la model card indica que las mediciones de terceros se hicieron en una H200 y las propias en dos A100; el GGUF está pensado para llama.cpp en una sola GPU.
- Cabe en GPUs de consumo: no hay datos confirmados en la información disponible, pero la cuantización Q4_K_M (unos 28 GB de pesos) requiere GPUs con 32 GB o más o bien descarga parcial en VRAM; no se aportan mediciones en RTX 4090.
- Opciones de despliegue: llama.cpp (librería declarada) y endpoints compatibles; el repositorio no documenta otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- La model card advierte que el refusal se midió sobre los pesos en precisión completa, no sobre el archivo GGUF Q4_K_M.

## Comparativa con modelos similares

| Modelo | Refusal (off / on) | KL vs base | Edición de pesos | Licencia | Observaciones |
|---|---|---|---|---|---|
| Este modelo | 0,095 / 0,083 | 0,195 | Dirección de rechazo propia de bajo rango | Apache 2.0 | Menor KL que Unbound v1.3 pero más rechazo |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 0,032 / 0,000 | 0,084 | 44 tensores editados, ninguno experto | No disponible | Mejor equilibrio refusal/KL de la tabla de terceros |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 0,032 / 0,000 | 0,225 | Ablation + fine-tuning | No disponible | Refusal más bajo con KL más alto |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 0,159 / 0,021 | 0,122 | No disponible | No disponible | Mejor KL que este modelo, refusal off más alto |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 0,349 / 0,333 | 0,183 | No disponible | No disponible | Cubierto por el autor a partir de sus pesos bf16 |

No se dispone de datos de contexto ni de rendimiento en benchmarks estándar para los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un research preview explícito: el autor indica que no es su versión terminada de Qwen4 y que cambia el modelo más de lo deseado (KL 0,195).
- El refusal remanente es del 9,5 % (thinking off) y del 8,3 % (thinking on) según su propio juez; no es un modelo libre de rechazos.
- Las cifras provienen del conjunto de búsqueda, no de un conjunto held-out; en modelos anteriores la medición en el conjunto de búsqueda subestimó el refusal en held-out.
- La cuantización publicada es Q4_K_M y el refusal no se volvió a medir en esa versión cuantizada.
- El autor advierte contra contar frases de rechazo ("I cannot", "I'm sorry"): da 0,079 / 0,000 frente al 0,095 / 0,083 del juez; no use ese tipo de heurística en evaluación.
- La model card contiene correcciones posteriores (2026-12-23) sobre conteos de tensores y columnas de honestidad; verifique las cifras finales en el repositorio.
- Riesgo de alucinación y de invención de hechos: la métrica de "no inventar datos sobre cosas inventadas" cae de 0,998 / 0,983 (base) a 0,978 / 0,967 (este modelo).
- Idiomas: solo inglés; el comportamiento en castellano no está documentado.
- Seguridad y uso responsable: la reducción de refusals implica menor resistencia ante peticiones dañinas; la licencia Apache 2.0 no impone restricciones de uso, pero la responsabilidad del filtrado en producción recae en el operador.
- La model card no documenta longitud de contexto, composición del entrenamiento ni sesgos; no extrapole capacidades de contexto sin comprobación.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Competidor Heretic v3 (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Competidor Unbound v1.3 (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Competidor OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Competidor Huihui abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Competidor yanauto Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Competidor AtomicChat GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Competidor OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Librería llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han proporcionado papers, blogs ni demos adicionales en la información disponible.
