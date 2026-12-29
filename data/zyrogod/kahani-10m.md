# ZyroGod/Kahani-10M

## Resumen

Kahani-10M es un modelo de lenguaje decoder-only de tipo Mixture-of-Experts (MoE) desarrollado por ZyroGod y publicado en Hugging Face con licencia MIT. Con 26,2 millones de parámetros totales y 10 millones activos, emplea 4 expertos con enrutamiento top-1 y fue entrenado íntegramente desde cero, incluido un tokenizador BPE byte-level de vocabulario 4096 implementado en Python puro sin dependencias. El nombre «Kahani» significa «historia» en hindi.

El modelo se entrenó con el dataset TinyStories (200 MB, 3 épocas) sobre una única GPU de portátil RTX 3050 con 4 GB de VRAM, lo que demuestra la viabilidad de entrenar arquitecturas MoE de escala reducida en hardware de consumo. El repositorio incluye dos variantes: una base preentrenada (`Kahani-10M-MoE`) y una versión alineada para instrucciones (`Kahani-10M-grpo`) obtenida mediante SFT, un modelo de recompensa basado en margen y GRPO.

Su relevancia reside en ser un caso de estudio reproducible de un pipeline completo (tokenizador, preentrenamiento MoE, alineación con RL) a escala mínima, con benchmarks detallados sobre un split de test congelado y resultados que comparan explícitamente frente a líneas base densas del mismo tamaño y frente a PPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer Mixture-of-Experts (4 expertos, top-1) |
| Parametros totales | 26,23 M (Kahani-10M-MoE); ~26,2 M en la variante grpo |
| Parametros activos | 10,01 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, PyTorch `state_dict` en punto flotante) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `state_dict` detached, compatible con `weights_only=True`) |

Especificaciones adicionales del repositorio:

| Elemento | Valor |
|---|---|
| Tokenizador | BPE byte-level en Python puro, `vocab_size=4096`, sin dependencias |
| Tamano del tokenizador | 68,7 KB (`sha256=37a22daf8ae8fb2e79bef7c88782a062ee4defff0dd5e0a9b64f58a1ecc7de5b`) |
| Tamano de cada `model.pt` | 100,1 MB |
| Tamano total del repo | 0,2 GB |
| Datasets de entrenamiento | `roneneldan/TinyStories`, `roneneldan/TinyStoriesInstruct` |
| Hardware de entrenamiento | Una RTX 3050 de portatil (4 GB VRAM) |
| Pico de VRAM en alineacion | 697 MiB |

## Arquitectura y entrenamiento

Kahani-10M es un transformer decoder-only con capas de Mixture-of-Experts: 4 expertos por capa y enrutamiento top-1, lo que da 26,23 M de parámetros totales pero solo 10,01 M activos por token. El preentrenamiento se realizó sobre TinyStories (200 MB) durante 3 épocas completas, reportando 0 de 32 expertos colapsados gracias a mecanismos de control de enrutamiento descritos en el repositorio (figuras sobre colapso MoE antes y después).

La alineación de la variante `Kahani-10M-grpo` sigue un pipeline de tres fases: SFT sobre TinyStoriesInstruct, entrenamiento de un modelo de recompensa de margen con negativos sintéticos offline (`shuffled`, `truncated`, `repetitive`, `cross_prompt`) y optimización con GRPO (`kl_coef=0.10`) con enrutamiento MoE determinista y sin descarte de tokens. El repositorio documenta un confounder en la comparación con PPO: PPO se ejecutó con `kl_coef=0.05` y antes del arreglo `configure_moe_for_rl()`, que desactivaba jitter MoE, actualizaciones de sesgo in-place y `capacity_factor=1.25` (descarte de tokens) durante pasadas de RL. Tras el arreglo, el `kl_ref` de la actualización 1 cayó de 437,0 a 0,0137.

## Capacidades

- Generación de texto en inglés orientada a historias infantiles cortas.
- Modo instructivo en la variante `Kahani-10M-grpo` con turnos de usuario y asistente (`user_id` / `assistant_id` en el tokenizador).
- Seguimiento de instrucciones léxicas: inclusión de palabras obligatorias en la respuesta (60,4 % de inclusión de palabras requeridas frente al 5,6 % de la base).
- Generación con decodificación configurable: temperatura, top-k, top-p y token de fin de secuencia.
- Carga segura de pesos (`torch.load(..., weights_only=True)`), sin código arbitrario.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Generación de cuentos infantiles de forma local: el modelo produce historias cortas con aperturas formulaicas («Once upon a time...») a partir de un prefijo, ejecutable en CPU o en una GPU de 4 GB, lo que permite prototipar generación de texto en dispositivos sin recursos.
- Investigación educativa sobre MoE a pequeña escala: sirve para estudiar colapso de expertos, enrutamiento top-1 y técnicas de estabilización con un coste de entrenamiento mínimo, dado que documenta curvas de preentrenamiento y comparativas de colapso.
- Estudio comparativo de algoritmos de RL (PPO frente a GRPO): el repositorio ofrece métricas de KL, puntuación del modelo de recompensa, longitud media y repetición para reproducir experimentos de alineación a escala de 10 M de parámetros.
- Evaluación de tokenizadores BPE propios: el tokenizador byte-level con vocabulario 4096 y hash verificable permite validar pipelines de tokenización sin dependencias externas.
- Generación condicionada por palabras clave: la variante grpo puede generar historias que incluyan palabras obligatorias en la salida, útil para pruebas de control de contenido en modelos reducidos.
- Banco de pruebas de inferencia y cuantización: con 100 MB por checkpoint, es adecuado para experimentar con cuantización post-entrenamiento, latencia y throughput en GPUs de consumo sin necesidad de infraestructura.

## Benchmarks y rendimiento

Resultados del split de test congelado en preentrenamiento (entropía cruzada pura):

| Modelo | Parametros (activos) | Test Loss | PPL | BPB | `rep3` | `distinct` | Proper End | `copy-15` | `max LCS` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Byte baseline (500 pasos) | 8,77 M (8,77 M) | 0,8597 | 2,36 | 1,2403 | 0,168 | 0,211 | 0,000 | 0,000 | 12w |
| Dense BPE 50 MB (8 ep) | 10,00 M (10,00 M) | 1,6310 | 5,11 | 0,5839 | 0,060 | 0,571 | 0,500 | 0,056 | 18w |
| Dense BPE 200 MB (3 ep) | 10,00 M (10,00 M) | 1,4415 | 4,23 | 0,5161 | 0,043 | 0,585 | 0,667 | 0,167 | 19w |
| `Kahani-10M-MoE` | 26,23 M (10,01 M) | 1,3838 | 3,99 | 0,4954 | 0,040 | 0,578 | 0,611 | 0,111 | 16w |

Resultados de alineación sobre `data/sft/test.jsonl` (32 prompts × 3 semillas):

| Etapa | Rule (media±std) | Palabras requeridas | RM Score | KL→SFT (med) | Long. media | `rep3` | Proper End | PPL (drift) | Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Base (`Kahani-10M-MoE`) | 0,4419±0,007 | 5,6 %±0,6 % | +0,07 | 0,4475 (0,0350) | 105,4 | 0,046 | 66,7 % | 4,71 (+0,57) | — |
| SFT (`TinyStoriesInstruct`) | 0,6550±0,040 | 52,1 %±4,5 % | +0,54 | 0,0000 (0,0000) | 153,8 | 0,033 | 40,6 % | 4,14 (+0,00) | — |
| PPO (`best.pt`, upd 47) | 0,6734±0,028 | 41,0 %±3,9 % | +2,75 | 0,2833 (0,0291) | 50,5 | 0,045 | 99,0 % | 4,85 (+0,71) | WARNING |
| `Kahani-10M-grpo` | 0,7815±0,020 | 60,4 %±3,6 % | +2,84 | 0,1099 (0,0065) | 99,1 | 0,025 | 94,8 % | 4,48 (+0,34) | CLEAN |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable; cada checkpoint ocupa 100,1 MB en `model.pt` y el pico de memoria durante la alineación fue de 697 MiB.
- GPU de consumo: entrenado en una RTX 3050 de 4 GB VRAM, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo con ≥4 GB.
- GPU recomendadas: no disponible (no se publican benchmarks de latencia en GPUs específicas).
- Despliegue: la model card emplea la librería `tinyllm` del propio repositorio (`tinyllm.model.TinyLLM`, `tinyllm.infer.generate`, `tinyllm.tokenizer.BPETokenizer`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el enrutamiento MoE es aproximadamente 2,1 veces más lento en inferencia que un modelo denso de 10 M equivalente en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | BPB / rendimiento | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Kahani-10M-MoE` | 26,23 M (10,01 M) | no disponible | 0,4954 BPB, PPL 3,99 | MIT | Hugging Face (ZyroGod/Kahani-10M) |
| Dense BPE 200 MB (linea base del repo) | 10,00 M (10,00 M) | no disponible | 0,5161 BPB, PPL 4,23 | no disponible | Interna al repositorio |
| Dense BPE 50 MB (linea base del repo) | 10,00 M (10,00 M) | no disponible | 0,5839 BPB, PPL 5,11 | no disponible | Interna al repositorio |
| Byte baseline (linea base del repo) | 8,77 M (8,77 M) | no disponible | 1,2403 BPB, PPL 2,36 | no disponible | Interna al repositorio |

La única comparativa documentada es frente a las líneas base densas y de bytes del propio repositorio; no hay modelos externos similares evaluados en la información disponible.

## Limitaciones y advertencias

- Dominio estrictamente limitado a historias infantiles en inglés (`TinyStories` / `TinyStoriesInstruct`); no es un modelo de propósito general.
- Errores gramaticales ocasionales propios de escala 10 M (por ejemplo, «a ugly apron», «rides ride») y aperturas formulaicas recurrentes (`Lily`, `Tim`).
- El enrutamiento MoE es aproximadamente 2,1 veces más lento que un denso equivalente de 10 M en una sola GPU.
- El modelo de recompensa se entrenó con negativos sintéticos offline (`shuffled`, `truncated`, `repetitive`, `cross_prompt`), lo que puede sesgar la optimización hacia esos tipos de fallo.
- Riesgo de alucinación y repetición presente en modelos de esta escala; el repositorio reporta métricas `rep3` de 0,025 a 0,046.
- La comparación con PPO no es limpia: el PPO se ejecutó con `kl_coef=0.05` y antes del arreglo `configure_moe_for_rl()`, lo que constituye un confounder documentado por el propio autor.
- Licencia MIT: permite uso comercial, pero no se documentan evaluaciones de seguridad ni de uso responsable.
- No hay información sobre longitud de contexto, cuantizaciones disponibles ni soporte en frameworks estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZyroGod/Kahani-10M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
