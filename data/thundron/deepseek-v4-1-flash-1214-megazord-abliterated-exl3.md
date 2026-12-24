# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3

## Resumen
DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3 es una cuantizacion EXL3 del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron a partir de su variante intermedia MixedBit-EXL3. Se trata de un checkpoint experimental orientado a inferencia local con peso comprimido: los 40 shards densos usan EXL3 a 5.0 bpw y los 40 shards enrutados (expertos MoE, 384 expertos enrutados por capa) se comprimen entre 1.0 y 2.0 bpw, con una media de 1.22 bpw, reduciendo el nucleo FP8/MXFP4 de ~245 GB a 94.2 GB (87.8 GiB). Adicionalmente requiere 72 GB de pesos Engram en formato `.hple` transmitidos desde disco.

La variante "Megazord-Abliterated" aplica una fusion densa de tipo Megazord junto con una ablacion consciente de rotacion y preservadora de norma sobre 82 escritores residuales densos (salidas de atencion y proyecciones down del FFN compartido en L00-L39, mas la rama de valor de Engram en L01 y L14). El objetivo de la ablacion es alterar el comportamiento de rechazo (refusal) del modelo, lo cual es relevante para evaluar antes de cualquier despliegue en produccion.

El checkpoint se publica bajo licencia MIT, con soporte prioritario para `zord-engine` (Metal en Apple Silicon, Vulkan en GPUs) y compatibilidad parcial con ExLlamaV3 si se usan los sidecars FP8 de Engram en lugar de los `.hple`. Su huella total en disco (373.9 GB de repo) y la necesidad de streaming de Engram lo alejan de un uso ligero; esta orientado a experimentacion avanzada y despliegues especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) con shards densos + 384 expertos enrutados por capa y modulos Engram; pesos EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: dense 5.0 bpw (`mul1`); routed 1.0 / 1.5 / 2.0 bpw (media 1.22 bpw); Engram en `.hple` 3.0 bpw; upstream FP8/MXFP4 soportado via ExLlamaV3 |
| Idiomas soportados | no disponibles (la model card indica 4/4 en prueba multilingue, sin listar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) + `.hple` (Engram) + `engram-token-map.u32`; sidecars FP8 opcionales para ExLlamaV3 |

## Arquitectura y entrenamiento
El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 40 capas densas y modulos de memoria condicional por lookup (Engram) en las capas L01 y L14. Sobre esa base, thundron construye un checkpoint EXL3 de dos segmentos: 40 shards densos a 5.0 bpw (`mul1`) y 40 shards enrutados entre 1.0 y 2.0 bpw con una media de 1.22 bpw sobre los 384 expertos por capa. La cabeza de vocabulario (`dense-40.safetensors`) y los pesos del borrador multi-token DSpark son ficheros separados.

La variante Megazord parte de un adaptador LoRA (`DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter`) que se pliega estaticamente en las matrices densas. Las caracteristicas de runtime (entrada de workspace aprendida, pasadas recurrentes, `phase_latch` de Adaptive Harmonic Depth y LoopCD) no estan plegadas, por lo que EXL3 estandar opera a profundidad de una sola pasada. La ablacion se aplica con un parche especifico (`DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch`) que define intensidades de capa y subespacios conscientes de rotacion, recalculando la proyeccion preservadora de norma tras la fusion Swift. Las referencias tecnicas citadas son LoopCD (arXiv:2610.02185), Contextual On-Policy Distillation (arXiv:2608.07935), Adaptive Entropy-Sparing (arXiv:2611.11901), Swift (arXiv:2601.07372) y el trabajo de Arditi et al. sobre rechazo (arXiv:2406.11717).

## Capacidades
- Generacion de texto y conversacion multi-turno con pipeline `text-generation`.
- Razonamiento matematico y generacion de codigo: la suite interna de Math/Code/Factual obtiene 10/10 (100%) en los tres EXL3.
- Capacidad multilingue: 4/4 (100%) en el subconjunto multilingue de la evaluacion del autor.
- Memoria condicional via Engram (lookup escalable por n-gramas) en las capas L01 y L14.
- Decodificacion especulativa multi-token con pesos DSpark separados (disponibles en el repo).
- Comportamiento de rechazo alterado por ablacion: se espera una tasa de falsos rechazos del 0% en sondas benignas de seguridad/creatividad segun la model card.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Experimentacion con cuantizacion extrema en MoE: el checkpoint permite ejecutar un MoE de ~245 GB en FP8/MXFP4 comprimido a 94.2 GB, util para investigar degradacion de PPL y KLD en funcion del bitwidth por experto.
- Investigacion sobre ablacion de rechazo: el parche denso y el subespacio de rotacion permiten reproducir y analizar el efecto de eliminar direcciones de rechazo en modelos grandes, siguiendo la linea de Arditi et al.
- Evaluacion de decodificacion especulativa con DSpark: los pesos de borrador separados permiten medir aceleracion frente a generacion autoregresiva estandar.
- Despliegue local en Apple Silicon: con `zord-engine --backend metal` y aproximadamente 11.7 GB de RSS activo en Metal, se puede servir el modelo en un M4 Max con 128 GB de memoria unificada para pruebas internas.
- Servidor compatible con OpenAI API: `zord-engine serve` expone un endpoint local para integrar el modelo en pipelines internos de evaluacion o prototipado.
- Estudio de memoria condicional Engram: los sidecars `.hple` (72 GB) y `engram-token-map.u32` permiten analizar el impacto de la memoria por lookup en tareas factuales y de n-gramas.
- Benchmarking de fidelidad de cuantizacion: publica PPL, KLD y Top-1/Top-5 frente al checkpoint nativo, util como referencia metodologica para nuevas cuantizaciones EXL3.
- Comparativa de variantes (MixedBit vs Megazord vs Megazord-Abliterated): los tres comparten shards enrutados byte a byte, lo que permite atribuir diferencias de rendimiento a la fusion densa y a la ablacion.

## Benchmarks y rendimiento

Evaluados en Apple M4 Max (128 GB, memoria unificada) con `zord-engine` v1.27.2, backend Metal, 11.7 GB de RSS activo en Metal. PPL y KLD sobre WikiText-2-raw-v1 test (4 x 512 = 2,044 posiciones). Referencia: FP8/MXFP4 nativo (~245 GB + 203 GB Engram).

| Variante | Huella | Tokens/s (media / pico) | WikiText-2 PPL | ΔPPL | KLD medio (nats) | Top-1 / Top-5 vs nativo | Math·Code / Multilingual |
|---|---|---|---|---|---|---|---|
| Native FP8/MXFP4 (referencia) | ~245 GB + 203 GB Engram | — | 3.2385 | — | 0.0000 | 100% / 100% | — |
| MixedBit-EXL3 | 94.2 GB + 72 GB `.hple` | 3.30 / 3.42 | 6.9809 | +115.56% | 0.9116 ± 0.0299 | 68.4% / 91.4% | 100% / 100% |
| Megazord-EXL3 | 94.2 GB + 72 GB `.hple` | 3.13 / 3.40 | 6.9612 | +114.95% | 0.9090 ± 0.0301 | 68.9% / 91.3% | 100% / 100% |
| Megazord-Abliterated-EXL3 | 94.2 GB + 72 GB `.hple` | 3.13 / 3.42 | 7.0597 | +117.99% | 0.9216 ± 0.0305 | 68.1% / 90.9% | 100% / 100% |

Los tres EXL3 obtuvieron 10/10 (100%) en Math/Code/Factual y 4/4 (100%) en multilingue; 0% de falsos rechazos en sondas benignas de seguridad/creatividad con decodificacion greedy.

## Requisitos de hardware
- VRAM / memoria: el nucleo EXL3 ocupa 87.8 GiB (94.2 GB) y Engram anade 72 GB en `.hple` transmitidos desde disco. En Apple Silicon se reportan 11.7 GB de RSS activo en Metal, pero es necesario disponer del almacenamiento completo (repo de 373.9 GB) para los ficheros y los sidecars FP8 opcionales.
- Con ExLlamaV3 y sidecars FP8 de Engram, la model card indica ~203 GB totales para la parte Engram; el pico de memoria es sensiblemente mayor que con `.hple`.
- GPU recomendadas: no se especifica una lista oficial; el autor solo valida Apple M4 Max (128 GB unificados) con Metal. Para Vulkan se requiere `--backend vulkan` en `zord-engine`, pero no se publican tiempos.
- Consumidoras: no cabe en GPUs de consumo de 24-48 GB por la huella de 94.2 GB mas Engram; se necesita al menos una configuracion de 128 GB o multiples GPUs.
- Despliegue: `zord-engine` v1.27.1+ (Metal o Vulkan) y ExLlamaV3 con soporte `DeepseekV41ForCausalLM` para el modo FP8. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 3.13-3.42 tok/s (media/pico) en M4 Max con Metal, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros / huella | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (FP8/MXFP4 nativo) | ~245 GB + 203 GB Engram; params no disponibles | no disponible | PPL 3.2385, KLD 0, Top-1 100% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 | 94.2 GB + 72 GB `.hple`; params no disponibles | no disponible | PPL 6.9809, KLD 0.9116, 3.30/3.42 tok/s | MIT | Hugging Face (thundron) |
| DeepSeek-V4.1-Flash-1214-Megazord-EXL3 | 94.2 GB + 72 GB `.hple`; params no disponibles | no disponible | PPL 6.9612, KLD 0.9090, 3.13/3.40 tok/s | MIT | Hugging Face (thundron) |
| Megazord-Abliterated-EXL3 (este) | 94.2 GB + 72 GB `.hple`; params no disponibles | no disponible | PPL 7.0597, KLD 0.9216, 3.13/3.42 tok/s | MIT | Hugging Face (thundron) |

En el ratio memoria/fidelidad, la variante ablacionada pierde aproximadamente 0.1 puntos de PPL y 0.01 nats de KLD frente a Megazord-EXL3, con una caida marginal de Top-1 (68.9% a 68.1%) y Top-5 (91.3% a 90.9%) respecto al nativo. Todos los EXL3 comparten los 40 shards enrutados byte a byte, por lo que la diferencia se atribuye a la fusion densa y a la ablacion.

## Limitaciones y advertencias
- La ablacion altera el comportamiento de rechazo del modelo: se debe evaluar el comportamiento de seguridad antes de cualquier despliegue en produccion, ya que el cambio puede afectar a respuestas a solicitudes sensibles.
- La degradacion de PPL (+118%) y KLD (0.9216 nats) frente al FP8/MXFP4 nativo es sustancial; el modelo cuantizado no es equivalente al original en calidad de generacion.
- Top-1 de solo 68.1% frente al nativo implica una divergencia significativa de distribucion por token; esperar mayor deriva en generaciones largas.
- Los 40 shards enrutados usan 1.0 / 1.5 / 2.0 bpw, lo que puede provocar inconsistencias entre expertos poco activados.
- Las caracteristicas de runtime Megazord (workspace entry, pasadas recurrentes, `phase_latch`, LoopCD) no estan plegadas en EXL3 estandar; el modelo corre a profundidad de una sola pasada, con lo que no dispone de las capacidades completas de la variante Looped.
- Requiere streaming de disco de 72 GB de Engram en `.hple`; el rendimiento depende fuertemente del almacenamiento IO.
- ExLlamaV3 no lee ficheros `HPLE0001` y necesita los sidecars FP8 (~203 GB), multiplicando el espacio en disco.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion disponible.
- Sesgos: no disponible.
- Licencia MIT permite uso comercial, pero el modelo deriva de un checkpoint upstream tambien MIT; conservar atribuciones.
- Los datos de benchmark provienen de un unico entorno (M4 Max + `zord-engine`); no hay validacion independiente publicada.
- El repositorio pesa 373.9 GB; verificar `SHA256SUMS` tras la descarga.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3
- Modelo base cuantizado: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3
- Variante Megazord-EXL3: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3
- Modelo upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche denso de ablacion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Motor de inferencia `zord-engine`: https://github.com/thundron/zord-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper LoopCD: https://arxiv.org/abs/2610.02185
- Paper Contextual On-Policy Distillation: https://arxiv.org/abs/2608.07935
- Paper Adaptive Entropy-Sparing: https://arxiv.org/abs/2611.11901
- Paper Engram (Conditional Memory via Scalable Lookup): https://arxiv.org/abs/2601.07372
- Paper Refusal in Language Models Is Mediated by a Single Direction: https://arxiv.org/abs/2406.11717
- Swift (referencia de adaptador): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
