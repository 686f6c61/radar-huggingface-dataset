# vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v2-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v2-lora` es un adaptador LoRA de tipo PEFT para el modelo base `CohereLabs/tiny-aya-global` (3,35B parametros en FP16), desarrollado por el usuario `vital-ar` dentro del proyecto Adversarial Physics Solver-Verifier (Track 1: Data-Scarce University Physics). Su proposito concreto es resolver problemas de fisica universitaria de un solo turno, siguiendo un formato de respuesta estructurado con ecuaciones, sustituciones algebraicas, unidades SI y una linea final prefijada con `ANSWER:`.

El adaptador forma parte de un experimento metodologico sobre curacion de datos: la variante "E2" aplica un pipeline de filtrado previo a la generacion (denominado filter-before-generation) mediante CuratorKIT, que incluye TextCleaner, SchemaGate, DiversityGate, MinHashDeduplicator y EmbeddingDeduplicator con umbral de similitud coseno inferior a 0,80. Los problemas sinteticos se generan con `CohereForAI/aya-expanse-8b` y se verifican con SymPy, sin jueces LLM en la fase de filtrado.

Es relevante ahora como caso de estudio negativo y reproducible: pese a la mejora limpia reportada frente a la variante E1, los resultados absolutos de evaluacion son muy bajos (2,27% en validacion y 0,00% en test), lo que lo convierte en un ejemplo util para investigadores que trabajan en destilacion de datos, LoRA de bajo rango y evaluacion de solucionadores fisicos en regimen de escasez de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `CohereLabs/tiny-aya-global` |
| Parametros totales | 3,35B en el modelo base; el adaptador LoRA es de rango bajo (r=16, alpha=32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite FP16) |
| Idiomas soportados | en (segun model card) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3,35B parametros. La adaptacion se realiza con LoRA de rango r=16 y alpha=32, mediante la libreria `aligntune==0.1.32` (que envuelve TRL). La configuracion de entrenamiento incluye LR 0,0001, 5 epocas, 275 pasos, `completion_only_loss=true` y semilla 42, con un checkpoint seleccionado en el paso 165 y una perdida final de entrenamiento de 1,1818. La estrategia v2 rebajo el LR del solver, amplio los splits held-out a 60 problemas, normalizo la variante E1 y anadio exportaciones deduplicadas v2.

El dataset de entrenamiento (`vital-ar/physics-solver-e2-curatorkit-nollm-v2`) contiene 865 ejemplos con separacion estricta (coseno MiniLM inferior a 0,80) respecto a los splits limpios held-out. Las fuentes son Crowell Open Textbooks (CC BY-SA 4.0) y semillas de `YimengChen/PhysGym` (CC0-1.0), con la siguiente composicion: `book_initial` 439, `literature_curated` 388, `physgym` 1, `physgym_seed` 5 y `synthetic_seed_subtopic` 32. Por dominio: MECHANICS 535, ELECTROMAGNETISM 174, MODERN_PHYSICS 69, OPTICS 35, RELATIVITY 31 y THERMODYNAMICS 21. La generacion y filtrado usaron exclusivamente `aya-expanse-8b`; el entrenamiento y la recoleccion de fallos usaron exclusivamente `tiny-aya-global`.

## Capacidades

- Generacion de texto y resolucion de problemas de fisica universitaria de un solo turno (mecanica, electromagnetismo, fisica moderna, optica, relatividad, termodinamica).
- Razonamiento paso a paso en un maximo de 10 pasos logicos, con ecuaciones de gobierno, sustituciones algebraicas y unidades SI.
- Salida estructurada con linea final prefijada `ANSWER:` para facilitar el parseo automatico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (disenado para un unico turno).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: thinking mode, vision o audio no disponibles.

## Casos de uso

- Evaluacion de pipelines de curacion de datos: el adaptador sirve como referencia reproducible para medir el efecto de filter-before-generation con CuratorKIT frente a la variante E1, comparando ganancias limpias en validacion y test.
- Investigacion sobre destilacion de datos sinteticos: permite estudiar como problemas generados por un LLM mayor (`aya-expanse-8b`) y verificados con SymPy se transfieren a un modelo pequeno (3,35B) mediante LoRA.
- Benchmark de solucionadores fisicos en regimen data-scarce: util para cuantificar el suelo de rendimiento de un modelo de 3,35B en problemas de fisica universitaria cuando el corpus es pequeno (865 ejemplos).
- Prototipado de asistentes de fisica con formato de respuesta controlado: el prompt de uso fuerza ecuaciones, unidades SI y respuesta final parseable, adecuado para demos de extraccion automatica de respuestas.
- Analisis de fallos y sentinelas: los porcentajes de salida sentinela (88,64% en validacion, 89,80% en test) permiten estudiar modos de fallo degenerados y disenar detectores de respuestas invalidas.
- Reproducibilidad de experimentos academicos: los hashes SHA-256 de AuditKIT (`a26c87bfc992f97b` en validacion, `b279eb7b58ab69bb` en test) permiten verificar la integridad de los splits limpios en replicaciones.

## Benchmarks y rendimiento

| Split limpio (coseno < 0,80) | Precision global | Precision en textbook | Sentinel % | Degenerate % | AuditKIT SHA-256 |
|---|---|---|---|---|---|
| validation (n=44) | 2,27% (1/44) | 16,67% (1/6) | 88,64% | 4,55% | `a26c87bfc992f97b` |
| test (n=49) | 0,00% (0/49) | 0,00% (0/12) | 89,80% | 8,16% | `b279eb7b58ab69bb` |
| PhysGym held-out (n=38) | 0,00% (0/38) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 6,7 GB (3,35B parametros); el adaptador LoRA anade una cantidad marginal (repo de 0,3 GB).
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para FP16; A100 o H100 para servir en produccion con mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y modelos con 8 GB o mas en FP16; en GPUs con menos VRAM se requiere cuantizacion del base (no documentada en la model card).
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision fisica (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adversarial-physics-solver-e2-curatorkit-nollm-v2-lora (este) | 3,35B + LoRA r=16 | no disponible | 0,00% (0/49) | cc-by-nc-4.0 | Hugging Face, 64 descargas |
| Variante E1 del mismo proyecto | 3,35B + LoRA | no disponible | no disponible (referenciada como peor que E2) | cc-by-nc-4.0 | Hugging Face (coleccion del autor) |
| `CohereLabs/tiny-aya-global` (base) | 3,35B | no disponible | no disponible | no disponible | Hugging Face |
| `CohereForAI/aya-expanse-8b` (generador de datos) | 8B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Precision absoluta muy baja: 2,27% en validacion y 0,00% en test limpio, con 0/38 en el held-out de PhysGym. No es apto como solucionador fiable en produccion.
- Alto porcentaje de salidas sentinela (88,64% y 89,80%) y degeneradas (4,55% y 8,16%), lo que indica modos de fallo sistematicos en la generacion.
- Entrenado exclusivamente en ingles; el soporte multilingue no esta documentado ni validado.
- Licencia cc-by-nc-4.0: prohibido el uso comercial del adaptador.
- Disenado para un solo turno; no soporta tool calling, agentes ni razonamiento multi-paso.
- Dataset de entrenamiento pequeno (865 ejemplos) y con fuerte sesgo hacia MECHANICS (535 de 865), lo que limita la cobertura de otros dominios.
- Riesgo de alucinacion elevado dado el bajo rendimiento medido y la naturaleza sintetica de parte de los datos.
- No se documentan sesgos especificos, longitud de contexto ni cuantizaciones soportadas; cualquier uso en produccion requiere validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v2-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e2-curatorkit-nollm-v2
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos (15): https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Generador de datos sinteticos: https://huggingface.co/CohereForAI/aya-expanse-8b
- Semillas PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
