# oneiron-dev/gemma-4-E4B-it-MTP-GGUF

## Resumen

`oneiron-dev/gemma-4-E4B-it-MTP-GGUF` es un modelo borrador (drafter) para decodificación especulativa (speculative decoding) diseñado específicamente para acelerar la inferencia de `google/gemma-4-E4B-it` en llama.cpp. No es un modelo de propósito general: es un componente auxiliar que predice los siguientes tokens del modelo objetivo ("multi-token prediction", MTP) para que Gemma los verifique en un único paso y conserve únicamente los que coinciden. El autor reporta una aceleración de 1,78x (de 177,93 a 315,83 tokens/s) en una RTX 4090 con un único usuario y 80 prompts de IFEval en decodificación greedy.

El modelo se publica en formato GGUF y se integra en el ecosistema llama.cpp mediante los parámetros `--spec-type draft-mtp`, `--spec-draft-n-max` y `--spec-draft-p-min`. Su principal atractivo es el coste marginal: añade solo 96 MiB de memoria GPU, por lo que cabe en prácticamente cualquier tarjeta gráfica junto al modelo objetivo. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

Es relevante ahora porque la decodificación especulativa se ha consolidado como la técnica estándar para reducir la latencia de generación autoregresiva sin cambiar el modelo base, y este borrador está optimizado y comparado contra alternativas públicas en un benchmark reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador MTP para decodificación especulativa sobre Gemma 4 E4B) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 4096` para el servidor) |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo GGUF: `gemma-4-E4B-it-MTP-Neon-R7Mel-fresh_cov.gguf`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de predicción multi-token (MTP) que se ejecuta en paralelo al modelo objetivo `google/gemma-4-E4B-it`. En cada paso, el borrador propone hasta 5 tokens candidatos (`--spec-draft-n-max 5`), que Gemma verifica en una sola pasada; se conserva el prefijo que coincide hasta el primer desajuste. El autor indica que el borrador está entrenado específicamente para Gemma 4 E4B y no funciona con otros modelos.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El nombre del archivo (`fresh_cov`) sugiere una variante entrenada para cobertura de estados "frescos" durante el borrado, pero no se documenta su significado exacto. El benchmark de evaluación emplea 80 prompts deterministas de `google/IFEval`, excluidos de todos los datos de entrenamiento, con decodificación greedy y caché KV en `q8_0`.

## Capacidades

- Predicción multi-token (hasta 5 tokens por paso) para acelerar la decodificación de Gemma 4 E4B en llama.cpp.
- Verificación en un solo paso por parte del modelo objetivo, conservando el prefijo coincidente.
- Integración nativa con `llama-server` mediante `--spec-type draft-mtp`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- Compatibilidad con caché KV cuantizada (`q8_0`) y `--jinja`.
- No es un modelo de chat ni de generación autónoma: no tiene capacidades propias de razonamiento, código, matemáticas, visión ni tool calling.
- No soporta multilingüismo más allá del inglés declarado en la model card.
- No dispone de modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Aceleración de inferencia local en single-user: en un portátil o estación con RTX 4090, servir Gemma 4 E4B con este borrador reduce la latencia de generación de 177,93 a 315,83 tokens/s, lo que mejora la experiencia interactiva en asistentes locales.
- Servidores de desarrollo y prototipado: al añadir solo 96 MiB de VRAM, se puede desplegar en tarjetas con poca memoria libre junto al modelo objetivo sin reconfigurar el hardware.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia reproducible para comparar borradores alternativos en llama.cpp usando el mismo benchmark de IFEval con decodificación greedy.
- Generación de texto en tiempo real para aplicaciones de escritorio: con `llama-server` y `--spec-type draft-mtp`, se obtiene mayor throughput en un único flujo de conversación sin necesidad de batch decoding.
- Experimentación en investigación sobre MTP: el par objetivo-borrador permite estudiar el impacto de la verificación multi-token en la distribución de salida y en la tasa de aceptación.
- Despliegue en entornos con GPU consumer: el requisito de memoria adicional (96 MiB) lo hace viable en tarjetas de gama media que ya cargan Gemma 4 E4B en Q4_K_M.
- Benchmarking de latencia en CI: se puede integrar en pruebas automatizadas que midan tokens/s con y sin borrador sobre un conjunto fijo de prompts.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput sin borrador (Gemma 4 E4B solo) | 177,93 tokens/s |
| Throughput con borrador MTP | 315,83 tokens/s |
| Aceleración | 1,78x (1,7751x) |
| Aceleración frente al mejor competidor público | 1,1062x (IC 95%: 1,0921–1,1204) |
| Memoria GPU adicional | 96 MiB |
| Memoria GPU pico | 3654 MiB |
| Configuración | RTX 4090, un usuario, 80 prompts de IFEval, greedy, caché KV `q8_0` |
| Estabilidad A/A del baseline | 0,35% de dispersión, 0 diferencias en trazas plain |

Los resultados se obtuvieron con un benchmark simétrico de cuatro bloques emparejados sobre 80 prompts deterministas de `google/IFEval`, excluidos de todos los datos de entrenamiento, con dos baselines cold-start. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, y el autor indica explícitamente que no midió si la calidad de las respuestas mejora o empeora con el borrador.

## Requisitos de hardware

- VRAM adicional para el borrador: 96 MiB según el autor.
- VRAM pico medida en el benchmark: 3654 MiB (Gemma 4 E4B en Q4_K_M + borrador + caché KV `q8_0`).
- GPU recomendada en las pruebas: RTX 4090.
- Cabe en GPU consumer: sí, dado el bajo coste adicional de 96 MiB; el límite real lo marca el modelo objetivo Gemma 4 E4B.
- Opciones de despliegue: `llama-server` de llama.cpp con `--spec-type draft-mtp`, `--spec-draft-n-max 5`, `--spec-draft-p-min 0`, `--no-mmproj`, `-ngl 99`, `-ngld 99`, `-c 4096`, `-np 1`, `-fa on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--jinja`.
- Throughput estimado: 315,83 tokens/s con un usuario en RTX 4090; 177,93 tokens/s sin borrador.
- Latencia: no disponible de forma explícita; se deduce una reducción proporcional al throughput en single-user.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E4B-it-MTP-GGUF | Borrador MTP para Gemma 4 E4B | no disponible | no disponible | 315,83 tok/s (1,78x sobre 177,93) | Apache 2.0 | Hugging Face, GGUF |
| Borradores públicos comparados en el benchmark del autor | Borradores para Gemma 4 E4B | no disponible | no disponible | Inferior: 1,1062x más lento que este (IC 1,0921–1,1204) | no disponible | no disponible |
| Gemma 4 E4B sin borrador (baseline) | Modelo objetivo | no disponible | no disponible | 177,93 tok/s | no disponible en esta ficha | Hugging Face (`google/gemma-4-E4B-it`) |

El autor indica que probó múltiples borradores en llama.cpp y este fue el más rápido, pero no se detallan los nombres ni las métricas individuales de los competidores en la información disponible.

## Limitaciones y advertencias

- Solo funciona con `google/gemma-4-E4B-it`; no es compatible con otros modelos.
- La decodificación especulativa puede alterar el texto generado en empates cercanos entre tokens: con decodificación greedy, la redacción de Gemma cambió en 66 de 80 prompts de prueba. El autor no midió si la calidad mejora o empeora.
- Si se necesita exactamente el texto que produce Gemma sin borrador, debe evitarse el drafting.
- La aceleración está medida para un único usuario; con múltiples usuarios concurrentes, el batch decoding puede ser más rápido que el drafting.
- El modelo solo declara soporte de inglés.
- No es un modelo de propósito general: no genera respuestas por sí mismo, no tiene capacidades de razonamiento, código, visión ni tool calling.
- La licencia Apache 2.0 aplica al borrador, pero el uso del modelo objetivo Gemma 4 E4B está sujeto a su propia licencia, que no se detalla en esta ficha.
- El repositorio tiene 0 likes y 652 descargas, lo que indica una adopción todavía limitada.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF del modelo objetivo usado en los ejemplos: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF/resolve/main/oneiron-release.json
- Dataset de evaluación: `google/IFEval` (citado en la model card, sin URL directa en la información disponible)
