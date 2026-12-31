# oneiron-dev/loyal-6gb-DFlash2-GGUF

## Resumen
`loyal-6gb-DFlash2-GGUF` es un drafter (modelo borrador) de cinco capas en formato GGUF desarrollado por oneiron-dev para acelerar la inferencia de Loyal 6GB (LoyalAI/loyal-6gb) en llama.cpp mediante decodificación especulativa. Aplica el mecanismo DFlash-2: genera hasta 7 tokens candidatos por paso desde un mapa de vocabulario reducido de 98.304 tokens, que el modelo objetivo verifica en una sola pasada. El modelo base usa pesos ternarios con rotación, lo que obliga a compilar llama.cpp con el parche TC16 v2 incluido.

El resultado declarado por el autor es un aumento de velocidad de 2,93x en RTX 4090 con decodificación greedy (79,02 tok/s en stock simple frente a 231,80 tok/s con el drafter y TC16), sobre 80 prompts de IFEval, con un pico de 14.892 MiB de VRAM. La precisión se mantiene casi idéntica: 61/80 coincidencias exactas frente a TC16 y 63/80 frente a stock.

Es relevante porque la decodificación especulativa ha dejado de limitarse a modelos densos: aquí se aplica a pesos ternarios cuantizados de grado 1 bit, un nicho donde la aceleración de memoria es crítica. El repo ocupa 1,5 GB y los pesos completos declarados en el Hub son 2.480.249.344 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, drafter DFlash-2 de cinco capas con cabeza de predicción sobre mapa reducido d2t (98.304 tokens) |
| Parametros totales | 2.480.249.344 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de servidor usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_0 (`loyal-6gb-DFlash2-Q4_0.gguf`); el modelo objetivo usa TQ1_0 ternario |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (consumo via llama.cpp con parche TC16 v2) |

## Arquitectura y entrenamiento
El modelo es un drafter especulativo de cinco capas pensado para acompañar a Loyal 6GB. No genera texto completo por sí mismo: propone hasta 7 tokens por paso y Filtrando por un mapa de vocabulario reducido (d2t) de 98.304 tokens derivado del vocabulario completo de 248.320 tokens de Loyal 6GB. El modelo objetivo comprueba los candidatos en una pasada de atención y conserva el prefijo coincidente. Los tokens raros fuera del mapa d2t son escritos directamente por Loyal 6GB, por lo que la velocidad de borrador se reduce en texto con vocabulario poco común.

El modelo base, Loyal 6GB, es un transformer con pesos ternarios rotados. Por ese motivo el drafter no funciona con llama.cpp sin parche: la ficha exige compilar con el parche `loyal-explicit-post-tc16-v2.patch` sobre llama.cpp b13171 (commit 88405c1afe4557e6e90e078650d94d61a3a568aa), que añade el soporte de atención TC16 y la gestión del post-procesado Hadamard explícito de Loyal AI. Los datos de entrenamiento, número de tokens, composición del dataset y métodos de alineación no están disponibles en la model card.

## Capacidades
- Generación de texto como drafter especulativo; no es un modelo autónomo.
- Decodificación especulativa con hasta 7 tokens por paso (`--spec-draft-n-max 7`).
- Compatible con llama.cpp (`--spec-type draft-dflash2`) y con llama-server mediante `-md`.
- Soporte de ventana de contexto de 4.096 tokens en la configuración de ejemplo.
- No se declaran capacidades de tool calling, agentes, visión o audio.
- Soporte de decodificación greedy en las pruebas declaradas.
- Un solo idioma: inglés.

## Casos de uso
- Aceleración de inferencia en GPU consumer: en una RTX 4090 con 24 GB, el drafter extendido permite sostener cerca de 232 tok/s con decodificación greedy, lo que hace viable el servicio de un usuario con calidad de respuesta interactiva.
- Investigación en decodificación especulativa con pesos ternarios: sirve para comprobar cómo se comporta DFlash-2 sobre modelos TQ1_0 y para medir el impacto de tamaños de mapa d2t en la tasa de aciertos.
- Evaluación comparativa de drafters: permite contrastar el drafter de 5 capas frente a un drafter de transferencia zero-shot como el de Qwen3.8-27B sobre el mismo runtime TC16.
- Despliegue de un único usuario en llama-server: la configuración `-c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0` junto con `--spec-draft-n-max 7` está pensada para este escenario.
- Benchmarking interno de pipelines LLM: con IFEval-80 y hasta 128 tokens se puede reproducir el entorno del autor y calibrar la ganancia sobre un modelo base propio.
- Reproducibilidad de pruebas de precisión: el autor proporciona umbrales de retaliación (margen máximo 0,0798 nat) para clasificar diferencias entre builds y validar regresiones.

## Benchmarks y rendimiento
Resultados declarados por el autor, no verificados (`verified: false`), sobre IFEval-80 en RTX 4090, greedy, hasta 128 tokens:

| Escenario | Valor | Notas |
|---|---|---|
| Decode ponderado con Q4-mix d2t-96K + TC16 | 231,80 tok/s | Runtime TC16 sobre RTX 4090 |
| Speedup frente a Loyal 6GB TQ1_0 stock | 2,9335x | 79,02 tok/s baseline |
| Speedup frente a Loyal 6GB TC16 sin drafter | 2,5842x | 89,70 tok/s baseline TC16 |
| Comparativa drafter Qwen3.8-27B DFlash-2 | 1,01x | 230,14 tok/s el alternativo |
| Coincidencias exactas IFEval vs TC16 | 61/80 | 122/160 en ambas pasadas |
| Coincidencias exactas IFEval vs stock | 63/80 | 126/160 en ambas pasadas |
| Pico de VRAM | 14.892 MiB | Frente a 6.570 MiB stock simple |

## Requisitos de hardware
- VRAM medida: 14.892 MiB de pico en RTX 4090 (24 GB), frente a 6.570 MiB para Loyal 6GB stock sin drafter. Hay que dejar espacio para ambos modelos y la caché KV.
- GPU recomendada: RTX 4090, que fue la plataforma de medición; no se declaran datos para A100, H100 ni otras tarjetas.
- Cabe en GPU consumer (RTX 4090). Para GPUs de 12-16 GB la combinación de modelo objetivo, drafter y caché KV puede no entrar; no hay datos experimentales.
- Opciones de despliegue: llama.cpp / llama-server compilado con el parche `loyal-explicit-post-tc16-v2.patch` sobre b13171; no se declaran soportes para vLLM, TGI ni Ollama.
- Latencia y throughput declarados: 231,80 tok/s frente a 79,02 tok/s stock, con un usuario y prompt greedy.
- Comando de referencia: `llama-server -hf LoyalAI/loyal-6gb:loyal-6gb -hfd oneiron-dev/loyal-6gb-DFlash2-GGUF -md loyal-6gb-DFlash2-Q4_0.gguf --spec-type draft-dflash2 --spec-draft-n-max 7 --spec-draft-p-min 0 --spec-draft-sampling greedy -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0`. El autor advierte que las 2,93x se midieron con ficheros locales y flags de benchmark, no con este atajo del Hub.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| oneiron-dev/loyal-6gb-DFlash2-GGUF | Drafter DFlash-2 de 5 capas para Loyal 6GB | 2,48B / GGUF Q4_0 con mapa d2t de 98.304 tokens | No disponible (ejemplo 4.096) | 231,80 tok/s en RTX 4090 greedy IFEval-80 | Apache 2.0 |
| oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF | Drafter de transferencia zero-shot para Qwen3.8-27B | No disponible | No disponible | 230,14 tok/s en el mismo runtime | No disponible |
| Loyal 6GB (baseline TC16) | Modelo objetivo sin drafter | No disponible (repo del modelo base) | No disponible | 89,70 tok/s | Apache 2.0 |
| Loyal 6GB stock TQ1_0 | Modelo objetivo sin drafter en build unpatched | No disponible | No disponible | 79,02 tok/s | Apache 2.0 |

## Limitaciones y advertencias
- Es un drafter específico para `LoyalAI/loyal-6gb`: no funciona con otros modelos, según la propia ficha.
- Requiere compilar llama.cpp con el parche `loyal-explicit-post-tc16-v2.patch` sobre b13171; el llama.cpp stock no carga `loyal-6gb.gguf`.
- Aumenta el consumo de memoria: 14.892 MiB de pico frente a 6.570 MiB stock.
- La decodificación especulativa acelera la generación de un solo usuario; en servicio multi-usuario, el batch simple puede ser más rápido.
- El mapa d2t de 98.304 tokens no cubre todo el vocabulario (248.320); en texto con vocabulario raro la ganancia se reduce.
- Las coincidencias IFEval son 61/80 y 63/80, no 1,0: hay divergencias respecto a stock.
- La asignación en TC16 v2 usa BF16 en tensor cores frente a FP32 escalar en stock; puede haber empates greedy diferentes.
- El rendimiento declarado (2,93x en IFEval-80 greedy; 2,72x sobre stock en panel T=1,0 de 20 prompts) es no verificado (`verified: false`).
- El modelo está declarado en inglés únicamente.
- No se dispone de datos de sesgos, alucinación ni entrenamiento (tokens, dataset, RLHF/DPO).

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/loyal-6gb-DFlash2-GGUF
- Datos de release: https://huggingface.co/oneiron-dev/loyal-6gb-DFlash2-GGUF/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Drafter comparativo: https://huggingface.co/oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF
- Ficheros del repo (GGUF + parche TC16 v2): https://huggingface.co/oneiron-dev/loyal-6gb-DFlash2-GGUF/tree/main
