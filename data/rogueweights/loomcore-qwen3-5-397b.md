# RogueWeights/LoomCore-Qwen3.5-397B

## Resumen

LoomCore-Qwen3.5-397B es una extracción del "núcleo operativo" del modelo Qwen/Qwen3.5-397B-A17B publicada por RogueWeights. Se obtiene eliminando el 97,5 % de los parámetros del checkpoint original (todos los expertos MoE enrutados de las FFN) mediante las herramientas `scry` y `loom`, que transmiten las capas por HTTP-206 sin descargar el checkpoint completo de 224 GB en 4 bits. El resultado es un safetensors de 5,52 GB con 2.092 tensores que conserva íntegras las 60 capas DeltaNet + Gated Attention, los expertos compartidos, el router, los embeddings y el `lm_head`.

El paquete incluye además `hermit_crab_v2`, un injerto `router_moe` de 8×512 con `top_k=2` y 3,02B de parámetros (6,04 GB en BF16, cuantizable sin pérdida a 1,70 GB en Q4 mediante `gather_qmm` en tiempo de carga), entrenado con 50,0M de tokens mediante destilación KL desde Qwen/Qwen3.5-9B. Con este injerto el conjunto ocupa 7,22 GB y alcanza entre 45 y 47 tok/s en Apple Silicon, lo que lo convierte en un chasis de cartuchos (`.loomcart`) sin modelo anfitrión.

Es relevante ahora porque propone una vía distinta para desplegar modelos de razonamiento de escala 397B en hardware de consumo: en lugar de servir el modelo completo, se conserva su "sistema operativo" congelado y se inyectan especialistas ligeros. La licencia del derivado es Apache-2.0, heredada del modelo base de Qwen, y el autor declara que no está afiliado ni respaldado por Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5 MoE: 60 capas DeltaNet + Gated Attention, expertos compartidos, router y embeddings/`lm_head`; los expertos FFN enrutados han sido eliminados |
| Parametros totales | 5,52 GB de núcleo (2.092 tensores) más 3,02B de parámetros del injerto `router_moe` Hermit Crab v2 |
| Parametros activos | `top_k=2` sobre 8 expertos de ruta (`8×512`) en el injerto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit en el núcleo extraído; BF16 (6,04 GB) con cuantización sin pérdida a Q4 (1,70 GB) en el injerto |
| Idiomas soportados | No disponible (el autor reporta evaluaciones en Linux/shell, tarot, finés y árabe sobre cartuchos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`loomcore.safetensors`, `hermit_crab_v2/graft.safetensors`), librería `mlx` |

Datos adicionales del repositorio: tamaño total 11,6 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 29 de diciembre de 2026.

## Arquitectura y entrenamiento

El núcleo es un recorte estructural del checkpoint 4-bit de Qwen3.5-397B-A17B (224 GB). Las 60 capas DeltaNet + Gated Attention, los expertos compartidos, el router, los embeddings y el `lm_head` permanecen intactos, mientras que el 97,5 % del modelo (todos los expertos FFN enrutados) se descarta. Como los parámetros restantes se congelan, los cartuchos `.loomcart` generados para el 397B original se pueden aplicar directamente con `scale=1.0`.

El injerto Hermit Crab v2 es un `router_moe` de 8 expertos y 512 de dimensión con `top_k=2`, entrenado sobre 50,0M de tokens con calentamiento mediante `scry` router-cone y cohomología de Hodge H¹, destilación KL desde Qwen/Qwen3.5-9B y un enfoque orientado a cartuchos con `rust_cpp` incluido solo como Held-in. Al cargarse en MLX, el injerto BF16 se cuantiza a Q4 con `gather_qmm`. El autor describe la técnica como interpretabilidad mecanicista aplicada a la descomposición del 397B en un núcleo operativo más especialistas externos.

## Capacidades

- Ejecución de cartuchos `Qwen3.5-397B` especializados sin el modelo completo: 88,9 % de media en 6 dominios frente a controles disjuntos con 0,0 % (100 % en Linux/shell, 95,8 % en tarot, 91,7 % en finés, 87,5 % en árabe).
- Modo coprocesador sin clave: con Qwen3.5-4B/9B/27B como anfitrión, comparte vocabulario de 248K tokens con el núcleo y los cartuchos; en el 27B duplica los `tok0` en sistemas no vistos (5 → 10–11 de 40) y en el 9B pasa de 9/40 a 15/40 (p=0,031, +0,02 de perplejidad neutra).
- Modo sin anfitrión (`hermit_crab_v2`): reduce la perplejidad neutra de 1.173 a 80,1 en solitario (70,4 con tres cartuchos apilados) y de 213 a 37,3 (32,1 apilado) en WT2.
- Evaluación STEM con cartuchos no vistos del 397B: 19–20 de 36 (55,6 %, 19:0, p=3,8e-6) sin LLM anfitrión.
- Chat directo: admite el prefijo no-think de Qwen3.5 (etiquetas think vacías) tras `<|im_start|>assistant\n` para respuestas sin razonamiento visible.
- Razonamiento multinivel limitado: no se reportan tool calling, function calling, visión, audio ni capacidades de agente adicionales en la información disponible.

## Casos de uso

- Generación de comandos y scripts de shell en Linux: los cartuchos de dominio alcanzan el 100 % en la evaluación de Linux/shell, por lo que el núcleo con un cartucho puede servir como asistente de línea de comandos en local con 45–47 tok/s.
- Análisis de sistemas no vistos con un anfitrión pequeño: usar Qwen3.5-9B o 27B como coprocesador junto al núcleo y los cartuchos duplica los aciertos `tok0` en sistemas no vistos, adecuado para entornos donde no se puede ejecutar el 397B completo.
- Investigación en interpretabilidad mecanicista: el paquete expone de forma aislada router, expertos compartidos y capas de atención congeladas, útil para analizar cómo se enruta y combina la información fuera de los expertos FFN.
- Despliegue en equipos Apple Silicon: con 7,22 GB en Q4 y carga del núcleo en 0,89 s, el modo Hermit Crab v2 cabe en un Mac de gama alta y sirve como chasis rápido de cartuchos sin modelo anfitrión.
- Clasificación y respuestas de dominio cerrado: dominios como tarot (95,8 %), finés (91,7 %) o árabe (87,5 %) se resuelven con cartuchos especializados sin necesidad de un modelo grande, útil para microservicios de contenido especializado.
- Evaluación de nuevas técnicas de destilación e injertos MoE: `train_metrics.jsonl` y `graft_config.json` documentan el entrenamiento con destilación KL desde Qwen3.5-9B, lo que permite reproducir o comparar con otros métodos de recorte.
- Chasis de cartuchos para tareas STEM no vistas: el 55,6 % (19–20/36) en cartuchos del 397B no vistos lo hace viable para pruebas exploratorias de razonamiento STEM en local, siempre que se tenga en cuenta la limitación aritmética.

## Benchmarks y rendimiento

| Evaluación | Modo | Resultado |
|---|---|---|
| Media en 6 dominios de cartuchos | Bare Core OS | 88,9 % (controles disjuntos 0,0 %) |
| Linux/shell | Bare Core OS | 100 % |
| Tarot | Bare Core OS | 95,8 % |
| Finés | Bare Core OS | 91,7 % |
| Árabe | Bare Core OS | 87,5 % |
| `tok0` en sistemas no vistos (27B anfitrión) | Coprocesador | 5 → 10–11 de 40 |
| `tok0` en sistemas no vistos (9B anfitrión) | Coprocesador | 9/40 → 15/40 (p=0,031) |
| Perplejidad neutra | Hermit Crab v2 en solitario | 1.173 → 80,1 |
| Perplejidad neutra | Hermit Crab v2 con 3 cartuchos | 70,4 |
| WT2 | Hermit Crab v2 en solitario / apilado | 213 → 37,3 / 32,1 |
| STEM en cartuchos 397B no vistos | Hermit Crab v2 | 19–20 de 36 (55,6 %, 19:0, p=3,8e-6) |
| Velocidad | Hermit Crab v2, M-series | 45–47 tok/s (35–38 con 3 cartuchos) |
| Velocidad | Coprocesador 4B/9B/27B | 13–48 tok/s |

No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible; los números anteriores proceden de la model card del autor.

## Requisitos de hardware

- Núcleo solo (`loomcore.safetensors`): 5,54 GB de huella en disco, carga de 0,89 s en Apple Silicon; no genera prosa fluida por sí mismo (perplejidad neutra 1.173).
- Hermit Crab v2 completo en Q4: 7,22 GB (5,52 GB de núcleo + 1,70 GB de injerto) y 45–47 tok/s en Apple Silicon de la serie M.
- Modo coprocesador con anfitrión Qwen3.5: 11,5–38 GB según se use 4B, 9B o 27B, con 13–48 tok/s.
- Descarga del injerto en BF16: 6,04 GB extra si no se excluye `hermit_crab_v2/*`; el repositorio completo ocupa 11,6 GB.
- Despliegue: librería `mlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Cabe en GPU de consumo con memoria unificada de Apple Silicon (7,22 GB en Q4); no hay datos sobre GPU NVIDIA.
- Latencia y throughput: 45–47 tok/s en modo Hermit Crab v2 y 13–48 tok/s con coprocesador, según el fabricante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomCore-Qwen3.5-397B + Hermit Crab v2 | Núcleo 5,52 GB + 3,02B injerto | No disponible | 88,9 % en 6 dominios con cartuchos; 55,6 % STEM no visto; 45–47 tok/s | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-397B-A17B (original) | 397B totales, 17B activos | No disponible | Modelo completo; no comparable en este hardware | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (anfitrión de destilación) | 9B | No disponible | 9/40 `tok0` en sistemas no vistos; 15/40 con coprocesador | No disponible | Hugging Face |

No hay datos de benchmarks en la información disponible que permitan comparar con otros modelos de igual tamaño o tarea.

## Limitaciones y advertencias

- El núcleo desnudo no produce prosa fluida: al eliminar el 97,5 % de los expertos FFN enrutados, su perplejidad neutra es de 1.173; necesita un injerto, cartuchos `.loomcart` o un anfitrión Qwen3.5.
- Pared de razonamiento por congelación: al mantener congeladas las 60 capas DeltaNet, atención, embeddings y `lm_head` para que los cartuchos del 397B entren con `scale=1.0`, Hermit Crab v2 rinde como chasis rápido y no como cerebro aritmético de 9B; la aritmética de varios dígitos falla sin un anfitrión íntegro.
- Requiere el prefijo no-think de Qwen3.5 (etiquetas think vacías) tras `<|im_start|>assistant\n` para respuestas directas limpias, al haberse destilado de un modelo de razonamiento.
- Idiomas y contexto no documentados en la model card; las evaluaciones multilingües son acotadas (finés, árabe) y no constituyen una cobertura multilingüe general.
- Licencia Apache-2.0 del derivado heredada del modelo base; el autor indica que no tiene afiliación ni respaldo de Alibaba Cloud o Qwen, y conviene verificar la licencia y condiciones del modelo base antes de uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; los resultados de STEM y `tok0` son de muestras pequeñas (36 y 40 ítems), lo que limita la extrapolación estadística.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente sin validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/LoomCore-Qwen3.5-397B
- Herramienta `scry`: https://github.com/rogueweights/scry
- Herramienta `loom`: https://github.com/rogueweights/loom
- Sitio del autor: https://rogueweights.com/
- Paper #2, The Hidden Operating System Inside Large Language Models: https://doi.org/10.5281/zenodo.25676413
- Modelo base: Qwen/Qwen3.5-397B-A17B (no se proporciona URL directa en la información disponible)
