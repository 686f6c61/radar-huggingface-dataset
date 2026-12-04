# sophtang/DBTM

## Resumen

DBTM (Discrete Beckmann Transport Models) es una familia de modelos de lenguaje no autorregresivos desarrollada por Sophia Tang (Universidad de Pensilvania) y Shiyi Wang (Universidad de Harvard, Kempner Institute e IAIFI). El modelo aprende un mapa de transporte independiente del tiempo directamente a partir de los datos, lo que permite generar texto completo en una sola evaluacion de la red (1 NFE, network function evaluation), a diferencia de los transformers autorregresivos que requieren una evaluacion por token.

La propuesta central es un cambio de paradigma en la generacion: en lugar de predecir token a token, DBTM aplica un mapa de transporte que asigna ruido a secuencias completas. Con mas evaluaciones, el muestreador consolida los tokens con alta confianza, reinyecta ruido en las posiciones restantes y vuelve a aplicar el mismo mapa, refinando iterativamente la salida. Esta tecnica, denominada refinement-in-loop (RIL), mejora notablemente los resultados.

El repositorio publica checkpoints para modelado de lenguaje (LM1B, OpenWebText) y razonamiento (Sudoku en tres dificultades y GSM8K via TinyGSM), con arquitecturas DiT y atencion linear gated-delta. Es relevante por explorar una via alternativa a la generacion autorregresiva con resultados competitivos en perplejidad generativa y tareas de razonamiento estructurado, aunque con un alcance experimental limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 12 bloques; variante hibrida de 9 bloques gated-delta linear attention + 3 bloques de atencion |
| Parametros totales | no disponible (tamanos de checkpoint entre 247 MB y 1.42 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (LM1B), 1.024 tokens (OpenWebText), 180 tokens (Sudoku), 512 tokens (TinyGSM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (.ckpt) con pesos del modelo y EMA |

## Arquitectura y entrenamiento

DBTM emplea una arquitectura transformer de difusion (DiT) con 12 bloques para la mayoria de tareas. En OpenWebText se ofrece ademas una variante hibrida compuesta por 9 bloques de atencion linear gated-delta y 3 bloques de atencion estandar, que obtiene la mejor perplejidad generativa reportada (52.2 Gen-PPL). El modelo no es autorregresivo: aprende un mapa de transporte discreto que transforma ruido en secuencias de tokens en una sola pasada.

El objetivo de entrenamiento combina tres perdidas (transporte, frontera y ancla) sobre un interpolante de contexto parcial. El refinement-in-loop (RIL) se aplica como segunda fase: en lenguaje mediante autodestilacion; en Sudoku mediante rollouts de acuerdo con un oraculo que consolidan los digitos verdaderos en las celdas donde la distribucion predicha coincide mas con la solucion. Los checkpoints de OpenWebText con RIL parten de los modelos base entrenados a 52.5k (linear) y 62.5k (DiT) pasos. Los tokenizadores varian segun tarea: `bert-base-uncased` para LM1B, GPT-2 para OpenWebText, 12 tokens de puzzle para Sudoku y SmolLM-135M para TinyGSM.

## Capacidades

- Generacion de texto no autorregresiva en una o pocas evaluaciones de red (1 a 4 NFE en los resultados reportados).
- Refinamiento iterativo: consolida tokens de alta confianza y reinyecta ruido en el resto para mejorar la calidad con mas NFE.
- Razonamiento estructurado: resolucion de Sudoku con precision de hasta 99.90% (facil, 16 NFE).
- Razonamiento aritmetico basico: evaluacion en GSM8K via TinyGSM (16.76% de precision a 32 NFE).
- Modelado de lenguaje a nivel de token con perplejidad generativa competitiva en LM1B y OpenWebText.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: muestreo con umbral de refinamiento, penalizacion de repeticion y ruido fresco configurable.

## Casos de uso

- Generacion de texto de baja latencia: al requerir entre 1 y 4 evaluaciones de red para producir una secuencia completa, DBTM es adecuado para escenarios donde la latencia de decodificacion autorregresiva es un cuello de botella, como completado de texto en tiempo real o generacion por lotes de alta densidad.
- Investigacion en modelos generativos no autorregresivos: sirve como base reproducible para estudiar transporte discreto, mapas de transporte independientes del tiempo y esquemas de refinamiento iterativo, con codigo y configuraciones publicadas.
- Resolucion de Sudoku y puzzles de restricciones: los checkpoints especializados alcanzan 99.90% en Sudoku facil y 97.30% en dificil a 16 NFE, utiles como componente de solucionadores o como banco de pruebas de razonamiento.
- Razonamiento aritmetico experimental: el checkpoint TinyGSM permite evaluar la viabilidad de modelos de transporte en problemas de palabras matematicos, aunque con precision limitada (16.76% en GSM8K).
- Generacion de texto por lotes en entornos con GPU limitada: los checkpoints de 247 MB a 1.42 GB permiten ejecutar experimentos en GPUs de consumo, adecuado para prototipado e investigacion academica.
- Estudio de eficiencia computacional: la posibilidad de ajustar el numero de NFE (1, 2, 4, 16, 32) permite analizar el compromiso entre coste computacional y calidad de salida en pipelines de investigacion.
- Comparacion de arquitecturas de atencion: la variante linear gated-delta frente a la DiT pura permite evaluar el impacto de la atencion linear en modelos de difusion de texto.

## Benchmarks y rendimiento

Resultados reportados en la model card (perplejidad generativa y entropia unigrama intra-secuencia a 4 NFE para lenguaje; precision de resolucion para razonamiento):

| Checkpoint | Tarea | Arquitectura | Resultado |
|---|---|---|---|
| `lm1b_dit_dbtm.ckpt` | LM1B | DiT | 119.99 Gen-PPL (4.20 entropy) |
| `lm1b_dit_dbtm_ril.ckpt` | LM1B | DiT | 73.54 Gen-PPL (4.04 entropy) |
| `owt_dit_dbtm.ckpt` | OpenWebText | DiT | 123.1 Gen-PPL (5.18 entropy) |
| `owt_dit_dbtm_ril.ckpt` | OpenWebText | DiT | 115.5 Gen-PPL (5.42 entropy) |
| `owt_linear_dbtm.ckpt` | OpenWebText | Gated-delta linear | 52.2 Gen-PPL (5.26 entropy) |
| `owt_linear_dbtm_ril.ckpt` | OpenWebText | Gated-delta linear | 57.5 Gen-PPL (5.52 entropy) |
| `sudoku_easy_dit_dbtm_ril.ckpt` | Sudoku Easy | DiT | 99.50% / 99.90% a 4 / 16 NFE |
| `sudoku_medium_dit_dbtm_ril.ckpt` | Sudoku Medium | DiT | 97.30% / 99.35% a 4 / 16 NFE |
| `sudoku_hard_dit_dbtm_ril.ckpt` | Sudoku Hard | DiT | 85.60% / 97.30% a 4 / 16 NFE |
| `tinygsm_dit_dbtm_ril.ckpt` | TinyGSM → GSM8K | DiT | 16.76% a 32 NFE |

Nota del autor: Sudoku Hard usa el paso 142.880, posterior al paso 132.853 del paper. Las reejecuciones locales en 1, 2 y 4 NFE difirieron como maximo un 1.22% en Gen-PPL y 0.010 en entropia respecto a los valores reportados. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los checkpoints ocupan entre 247 MB (Sudoku) y 1.42 GB (OpenWebText linear), por lo que la inferencia en precision completa requiere previsiblemente unos pocos GB de VRAM.
- GPU recomendadas: no especificadas por el autor. Por tamano de checkpoint, cualquier GPU con al menos 4-8 GB de VRAM deberia poder cargar los modelos mas pequenos; los de OpenWebText (1.42 GB de pesos) caben en GPUs de consumo como RTX 3060, 4060 o superiores.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint (Sudoku 247 MB, LM1B ~1.1 GB, OpenWebText ~1.4 GB).
- Opciones de despliegue: el autor proporciona codigo propio (`python -m dbtm.evaluate`) con configuraciones Hydra y scripts especificos (`tinygsm/scripts/eval_phi_atm_tinygsm_nfe.sh`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es autorregresivo y requiere un muestreador especifico.
- Latencia y throughput: no disponibles. El coste depende del numero de NFE configurado (1, 2, 4, 16 o 32).

## Comparativa con modelos similares

No se dispone de comparaciones directas con otros modelos en la informacion proporcionada. Como referencia de categoria, DBTM se situa frente a modelos de difusion de texto no autorregresivos y frente a transformers autorregresivos pequenos, pero no hay datos publicados que permitan una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DBTM (este modelo) | no disponible | 128-1.024 tokens | Transporte discreto no autorregresivo | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance experimental: los checkpoints estan entrenados en datasets de investigacion (LM1B, OpenWebText, Sudoku, TinyGSM) y no estan disenados para uso en produccion general.
- Solo ingles: el modelo no soporta otros idiomas de forma declarada.
- Contexto corto: la ventana maxima reportada es de 1.024 tokens (OpenWebText), insuficiente para muchas aplicaciones reales.
- Precision limitada en GSM8K: 16.76% a 32 NFE, muy por debajo de modelos autorregresivos del mismo orden de tamano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo generativo de texto, es esperable.
- Sesgos: no documentados por el autor; los datasets de entrenamiento (OpenWebText, LM1B) pueden introducir sesgos propios de texto web.
- Dependencia de codigo propio: el modelo no es compatible con stacks de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su adopcion.
- Requiere configuracion especifica: el muestreo necesita parametros como umbral de refinamiento, temperatura y ruido fresco; los resultados varian con el numero de NFE.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha de publicacion: el modelo esta fechado en diciembre de 2026; verificar la vigencia de los enlaces y del paper.

## Enlaces

- Hugging Face: https://huggingface.co/sophtang/DBTM
- Project page: https://sophtang.github.io/discrete-beckmann-transport/
- Paper (arXiv): https://arxiv.org/abs/2609.15903
- PDF: https://arxiv.org/pdf/2609.15903
- Codigo: https://github.com/sophtang/DBTM
- alphaXiv: https://www.alphaxiv.org/abs/2609.15903
- Talk (YouTube): https://youtu.be/hfM0ULRC3qA
- Blog: https://sophtang.github.io/discrete-beckmann-transport/blog/
- Perfil del autor: https://sophtang.github.io/
