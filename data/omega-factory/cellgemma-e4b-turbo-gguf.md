# Omega-Factory/CellGemma-E4B-Turbo-GGUF

## Resumen

CellGemma-E4B-Turbo-GGUF es una versión comprimida y cuantizada del modelo denso google/cellgemma-e4b, publicada por Omega-Factory. El modelo base cuenta con 7.730.531.626 parámetros y una ventana de contexto declarada de 131.072 tokens. Esta distribución en formato GGUF está pensada para su uso con llama.cpp, llama-server y Ollama, e incluye tres niveles de cuantización (Q8_0, Q4_K_M e IQ2_M) con verificación SHA-256 de cada artefacto.

La particularidad de esta build es que no se limita a cuantizar: según la model card, se aplicó una poda estructural de las capas feed-forward del modelo denso antes de cuantizar, lo que reduce el footprint de 15,48 GB (BF16) a 7,37 GB en la variante recomendada Q4_K_M (52,4% menos). Esta poda tiene un coste medible en tareas de dominio específico: la fidelidad del decodificador cae del 100% al 61,50% y la validez de grados (deg_validity) del 100% al 72,50% en la evaluación pareada de 200 ítems.

Es relevante ahora porque ofrece una vía práctica para desplegar un modelo de ~7,7B parámetros con contexto largo en hardware de consumo o en una sola GPU, a cambio de asumir una degradación documentada en tareas especializadas. La licencia Apache 2.0 (heredada del modelo base de Google) facilita su uso comercial, siempre que se respeten los términos del enlace de licencia de Gemma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense (transformer denso), 42 capas, FFN width 10240 -> 10240 |
| Parametros totales | 7.730.531.626 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), IQ2_M |
| Idiomas soportados | Inglés (en) según la model card |
| Licencia | Apache 2.0 (license_link: ai.google.dev/gemma/apache_2) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 42 capas con anchura de feed-forward de 10240, y 7.730.531.626 parámetros totales. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original google/cellgemma-e4b y no se reproduce en esta distribución.

La innovación técnica de esta build es el proceso de derivación: Omega-Factory aplicó una poda estructural de las capas feed-forward del modelo denso y después cuantizó el resultado. La model card aclara que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, ninguno de los cuales significa "pruned", por lo que se fijó como `quantized` y la derivación completa se documenta en el README. La revisión del modelo base utilizada es `6212145e0131d3744171739ea5232afc6aaa7c76`. Se incluyen parámetros de muestreo recomendados: temperatura 0,0 y semilla 42 para evaluación determinista, y temperatura 0,6-0,7 con min_p 0,01 para chat interactivo.

## Capacidades

- Generación de texto en inglés, con soporte de conversación multi-turno.
- Razonamiento y resolución de problemas de matemáticas (evaluado con GSM8K y MATH-500, aunque sin resultados numéricos publicados en la información disponible).
- Evaluación de conocimiento general tipo ARC-MC (sin resultados numéricos publicados).
- Tareas de dominio específico del modelo base: fidelidad de decodificador y validez de grados (domain_cellgemma_decoder_fidelity y domain_cellgemma_deg_validity).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Despliegue en hardware de consumo: con la variante Q4_K_M (7,37 GB en disco) el modelo puede ejecutarse en GPUs de consumo con suficiente VRAM, usando `llama-cli -hf Omega-Factory/CellGemma-E4B-Turbo-GGUF:Q4_K_M -ngl 99` para descargar y ejecutar directamente.
- Servicio de inferencia local con API HTTP: `llama-server -hf ... --port 8080` permite exponer el modelo como endpoint compatible con la API de llama.cpp para integrarlo en aplicaciones existentes.
- Prototipado rápido con Ollama: `ollama run hf.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF` facilita probar el modelo sin gestionar manualmente los ficheros GGUF.
- Evaluación de tareas de dominio con contexto largo: los 131.072 tokens de contexto permiten procesar documentos extensos, aunque la degradación en tareas especializadas debe validarse con perfilado propio antes de producción.
- Entornos con restricciones de memoria: la variante IQ2_M (6,93 GB) está etiquetada como "Constrained Edge" y es adecuada cuando el espacio es el factor limitante, asumiendo la pérdida de fidelidad documentada.
- Investigación sobre efectos de la cuantización y poda: los datos de McNemar (flips "Broke"/"Fixed") y los intervalos de confianza al 95% permiten estudiar cómo se degrada un modelo denso bajo compresión agresiva.

## Benchmarks y rendimiento

La model card incluye una matriz de precisión y exactitud con evaluación pareada sobre 200 ítems. No se publican resultados numéricos de ARC-MC, GSM8K ni MATH-500 (aparecen como "—").

| Variante | Tamano disco | Compresion | decoder_fidelity | deg_validity | Estado |
|---|---:|---|---:|---:|---|
| Base-BF16 | 15,48 GB | 1,00x | 100,00% | 100,00% | Baseline |
| Q8_0 | 8,93 GB | 1,73x | 66,00% (-34,00 pp) | 72,00% (-28,00 pp) | Near-Lossless |
| Q4_K_M | 7,37 GB | 2,10x | 61,50% (-38,50 pp) | 72,50% (-27,50 pp) | Recomendada |
| IQ2_M | 6,93 GB | 2,23x | 63,50% (-36,50 pp) | 89,50% (-10,50 pp) | Constrained Edge |

Detalle de flips McNemar para Q4_K_M: decoder_fidelity 123/200 correctos (77 rotos, 0 arreglados, -38,50 pp, IC 95% [-45,26, -31,74]); deg_validity 145/200 correctos (55 rotos, 0 arreglados, -27,50 pp, IC 95% [-33,70, -21,30]). En todos los niveles de cuantización el número de ítems "Fixed" es 0, lo que indica que la compresión no recupera aciertos perdidos.

## Requisitos de hardware

- VRAM estimada: la model card advierte que el tamaño del artefacto es uso de disco, no VRAM medida; el consumo real depende de arquitectura, backend, batch y longitud de contexto. Como referencia, Q4_K_M ocupa 7,37 GB en disco y Q8_0 8,93 GB.
- GPU recomendadas: la build fue evaluada en una NVIDIA H200 según la descripción del repo. Para Q4_K_M se necesita una GPU con al menos ~8 GB de VRAM libre más el KV cache del contexto usado.
- GPU de consumo: Q4_K_M e IQ2_M son candidatos para GPUs de consumo con 8-12 GB de VRAM, siempre validando el perfilado de memoria pico real.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier backend compatible con GGUF.
- Parámetros de ejecución sugeridos: `-ngl 99 -fa on` para offload completo a GPU con Flash Attention.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CellGemma-E4B-Turbo-GGUF (Q4_K_M) | 7,73B (podado) | 131.072 | Apache 2.0 | GGUF | Poda FFN + cuantización, degradación documentada en dominio |
| google/cellgemma-e4b (base BF16) | 7,73B | 131.072 | Apache 2.0 | safetensors (presumible) | Referencia de fidelidad 100% en tareas de dominio |
| Alternativas de ~7-8B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación significativa en tareas de dominio: la fidelidad del decodificador cae 38,50 pp y la validez de grados 27,50 pp en Q4_K_M respecto a BF16, con 0 ítems arreglados y decenas de ítems rotos.
- La poda estructural de capas feed-forward no está representada correctamente en el campo `base_model_relation` del Hub; la derivación real solo se documenta en el README.
- El modelo solo declara soporte de inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de este tamaño.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 se hereda del modelo base, pero el enlace de licencia apunta a los términos específicos de Gemma (ai.google.dev/gemma/apache_2); conviene revisarlos antes de uso comercial.
- El tamaño del artefacto no equivale a VRAM requerida: es imprescindible perfilar la memoria pico en el entorno de despliegue real.
- Los benchmarks se basan en 200 ítems; los intervalos de confianza deben interpretarse con esa muestra limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Página de release y benchmarks: https://omega-factory.ai/models/cellgemma-e4b-turbo-gguf-v1
- Licencia Gemma Apache 2.0: https://ai.google.dev/gemma/apache_2
