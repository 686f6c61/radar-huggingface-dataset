# thestashthai/En-Sane-Qwen4-35B-A3B-GGUF

## Resumen

En-Sane-Qwen4-35B-A3B-GGUF es una publicacion experimental del autor thestashthai que consiste en un conjunto de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, modificadas con un adaptador de bucle ("loop adapter") entrenado para ejecutar dos veces las 16 capas centrales de las 40 totales. El objetivo declarado no es mejorar la capacidad del modelo, sino estudiar si un segundo paso por un subconjunto de capas puede reparar parte del error introducido por la cuantizacion en los niveles de compresion mas agresivos.

El modelo base es un transformer MoE de Qwen con 55.534.908.544 parametros totales segun los safetensors publicados, aunque el nombre comercial indica 35B-A3B (35.000 millones totales, 3.000 millones activos). La discrepancia entre ambas cifras no se explica en la informacion disponible. El adaptador anadido tiene 16,84 millones de parametros (~67 MB) con puertas de rango 64, y todos los pesos base permanecen congelados.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion, no de un modelo listo para produccion. El propio autor advierte que las mediciones se limitan a divergencia KL y acuerdo top-1 sobre textos cortos de wiki y codigo, ademas de 8 tareas locales de manipulacion de ficheros, y que el contexto largo y el uso real no se han medido. Ademas, experimentos de control en un modelo hibrido distinto sugieren que un adaptador equivalente de un solo paso iguala al bucle con ~1,66 veces menos computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con bucle de profundidad en 16 de 40 capas; nombre de arquitectura GGUF `qwen4exp_loop` |
| Parametros totales | 55.534.908.544 (safetensors del repo); el nombre indica 35B-A3B |
| Parametros activos | no disponible con precision (el nombre sugiere ~3B) |
| Longitud de contexto | no disponible (las pruebas usan contexto 512 y `-c 16384` en el ejemplo de rendimiento) |
| Tipos de cuantizacion | GGUF por niveles: XXS (21,2 GiB), XS (22,2 GiB), XS-Exp (23,9 GiB), Small (24,8 GiB), Medium (27,6 GiB), Large (33,2 GiB); mezcla por capa derivada de un escaneo de sensibilidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere `llama.cpp` parcheado con `llama-loop-archs-vs-b12969.patch` sobre el tag b12969) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, del que no se detallan en la informacion disponible ni la composicion del dataset ni el numero de tokens de entrenamiento. Sobre el se aplica una modificacion de "looped depth": las 16 capas centrales de las 40 se ejecutan dos veces, y un conjunto de puertas de rango 64 permite que la segunda pasada ajuste la salida de la primera. El adaptador tiene 16,84 millones de parametros (~67 MB) y se entrena contra los pesos desquantizados de cada nivel concreto ("healed"), de modo que cada adaptador solo encaja en el fichero exacto en el que se distribuye.

El entrenamiento del adaptador de la etapa 1 uso 22,06 millones de tokens etiquetados procedentes de trazas del propio modelo base a precision completa, y termino empatado con el base en perdida de validacion (0,3225 frente a 0,3211), lo que indica que el bucle no anade capacidad medible. El "healing" posterior es un ajuste de 200 pasos (900 en el nivel Small) contra los pesos cuantizados; en el nivel Large los 200 pasos no superaron al adaptador de etapa 1 y se distribuye este ultimo. La tercera pasada sobre Small saneado resulto estable sin reentrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repo.
- Razonamiento y generacion de codigo, evaluados solo mediante divergencia KL y acuerdo top-1 frente al modelo BF16 en pasajes de wiki y codigo.
- Manipulacion de ficheros mediante herramientas: el autor reporta una suite local de 8 tareas de tool calling, sin detallar resultados.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), aunque requiere el parche de arquitectura para `llama.cpp`.
- Capacidades multilingues: no disponibles.
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre cuantizacion: comparar la receta por capas de cada nivel con las cuantizaciones dinamicas de Unsloth sobre el mismo arnes de divergencia KL, para estudiar la asignacion de bits por tensor.
- Estudio de tecnicas de bucle de profundidad: reproducir el experimento de ejecutar dos veces las capas centrales y medir el efecto sobre la distribucion de siguiente token en textos de wiki y codigo.
- Analisis de reparacion de cuantizacion: evaluar si el adaptador saneado acerca los niveles XXS a Small a la salida BF16 (reducciones de KLD del 8 % al 17 %) y en que regimen deja de aportar.
- Pruebas de integracion de `llama.cpp` parcheado: validar el parche `llama-loop-archs-vs-b12969.patch` y la variable `LLAMA_LOOP_COUNT` en pipelines de evaluacion propios.
- Despliegue local en GPU de consumo para experimentacion: el nivel Small corre a ~117 tok/s con una pasada y ~81 tok/s con dos en una GPU de 16 GB con `-c 16384` y `-ngl 99`, suficiente para pruebas interactivas acotadas.
- Benchmarking de tool calling en local: usar la suite de 8 tareas de manipulacion de ficheros como base para comparar el comportamiento con una y dos pasadas.
- Docencia o divulgacion: ilustrar como un adaptador pequeno (67 MB) puede modificar el comportamiento de un MoE grande sin tocar los pesos base.

## Benchmarks y rendimiento

Divergencia KL media frente al modelo BF16 (`llama-perplexity`, contexto 512, 64 fragmentos; ruido de redondeo ~0,017; menor es mejor):

| Nivel | Tamano | Pasos de saneado | KLD wiki (1 pasada → bucle) | KLD codigo (1 pasada → bucle) | Top-1 wiki | Top-1 codigo |
|---|---:|---:|---|---|---|---|
| XXS | 21,2 GiB | 200 | 0,793 → 0,661 (−17 %) | 0,781 → 0,666 (−15 %) | 66,3 % → 69,1 % | 76,0 % → 78,4 % |
| XS | 22,2 GiB | 200 | 0,543 → 0,467 (−14 %) | 0,557 → 0,493 (−11 %) | 72,1 % → 74,1 % | 80,0 % → 81,4 % |
| XS-Exp | 23,9 GiB | 200 | 0,386 → 0,345 (−11 %) | 0,448 → 0,401 (−11 %) | 76,2 % → 77,6 % | 82,7 % → 83,7 % |
| Small | 24,8 GiB | 900 | 0,317 → 0,284 (−10 %) | 0,369 → 0,340 (−8 %) | 78,6 % → 79,5 % | 84,2 % → 85,1 % |
| Medium | 27,6 GiB | 200 | 0,194 → 0,189 (ruido) | 0,235 → 0,231 (ruido) | 83,3 % → 83,2 % | 88,2 % → 88,1 % |
| Large | 33,2 GiB | Etapa 1 | 0,087 → 0,094 (+8 %) | 0,105 → 0,114 (+8 %) | 88,5 % → 87,3 % | 92,0 % → 91,6 % |

Referencias del mismo arnes con cuantizaciones estandar de `llama.cpp`: `Q4_K_M` (33,1 GiB) da 0,104 wiki / 0,127 codigo (86,7 % / 91,1 % top-1); `Q3_K_M` (26,6 GiB) da 0,570 / 0,672 (72,0 % / 80,9 %). La cuantizacion `UD-IQ2_M` de Unsloth, a ~26,6 GB, logra 0,138 / 0,167 (84,8 % / 89,5 %), menos de la mitad del error del nivel Small. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 11 GiB menos que el tamano de fichero, porque la tabla de embeddings n-gram (PLE) de ~11 GiB se mantiene en RAM del sistema. Small (24,8 GiB) requiere ~14 GiB de VRAM; Large (33,2 GiB), ~22 GiB.
- GPU de consumo: el autor reporta Small funcionando en una GPU de 16 GB con `-c 16384` y `-ngl 99`.
- GPU profesionales: A100 y H100 pueden alojar los niveles mayores en VRAM sin descarga de la tabla PLE; no se aportan cifras medidas.
- Despliegue: exclusivamente `llama.cpp` con el parche `llama-loop-archs-vs-b12969.patch` aplicado al tag b12969. No es compatible con vLLM, TGI ni Ollama en configuracion estandar.
- Rendimiento medido (Small, 16 GB, `-c 16384`): ~117 tok/s con una pasada (`LLAMA_LOOP_COUNT=1`) y ~81 tok/s con dos pasadas, es decir, ~40 % mas de computo por token.
- El bucle se puede desactivar en cualquier momento con `LLAMA_LOOP_COUNT=1`, obteniendo el modelo cuantizado plano bit a bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD wiki / codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| En-Sane Small (este repo) | 55,5B totales (nombre 35B-A3B) | no disponible | 0,317 / 0,369 (1 pasada); 0,284 / 0,340 (bucle) | Apache 2.0 | GGUF con parche |
| En-Sane Large (este repo) | idem | no disponible | 0,087 / 0,105 (1 pasada); 0,094 / 0,114 (bucle) | Apache 2.0 | GGUF con parche |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ2_M | ~26,6 GB | no disponible | 0,138 / 0,167 | Apache 2.0 (heredada) | GGUF estandar |
| llama.cpp Q4_K_M del base | 33,1 GiB | no disponible | 0,104 / 0,127 | Apache 2.0 (heredada) | GGUF estandar |

## Limitaciones y advertencias

- Artefacto experimental: el autor lo publica "para estudio" y advierte que el contexto largo y el uso real no se han medido.
- No hay ganancia de capacidad a precision completa: la etapa 1 empato con el base en perdida de validacion (0,3225 frente a 0,3211); el efecto medido es reparacion de cuantizacion.
- En los niveles Medium y Large el bucle no mejora o empeora la KLD; en Large el adaptador de etapa 1 queda ~8 % mas lejos del BF16.
- Experimentos de control en otro modelo hibrido MoE (`Ling-3.0-tiny`) indican que un adaptador equivalente de una pasada iguala al bucle con ~1,66 veces menos computo, lo que cuestiona la eficiencia del enfoque.
- La receta de cuantizacion propia queda muy por detras de Unsloth: a igual tamano, UD-IQ2_M tiene menos de la mitad del error que el nivel Small; el propio autor recomienda usar los GGUF de Unsloth si se busca el menor error.
- Requiere `llama.cpp` parcheado; no funciona en herramientas estandar, lo que complica el despliegue en produccion.
- El adaptador solo encaja en el fichero exacto en el que se distribuye; no es transferible entre niveles.
- Idiomas soportados no documentados; sesgos y riesgo de alucinacion no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion sin evaluacion de calidad en tareas reales, no es recomendable para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thestashthai/En-Sane-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
