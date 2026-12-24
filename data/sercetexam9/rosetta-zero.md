# sercetexam9/rosetta-zero

## Resumen

ROSETTA-ZERO es un framework teorico y algoritmico, publicado por el usuario sercetexam9, para el descifrado no supervisado con cero anclas de escrituras antiguas perdidas y para el diagnostico estructural de sistemas de comunicacion no humanos. No es un modelo de lenguaje neuronal con pesos entrenados: el repositorio contiene formalizacion en Lean 4, implementaciones en Python y C, resultados experimentales y un manuscrito. Combina transporte optimo (Gromov-Wasserstein y Fused Unbalanced Gromov-Wasserstein, FUGW), ruptura de simetria de orden superior mediante tensores de tercer orden y verificacion formal de sus garantias estadisticas.

Su relevancia radica en tres aportaciones verificables: 29 teoremas compilados en Lean 4.37.0 con Mathlib sin errores, avisos ni `sorry`; una media macro de 82,97 % en siete benchmarks de escrituras antiguas (frente a 79,61 % de CSA_OptMatcher y 69,57 % de NeuroCipher) en modo estrictamente sin anclas y sin fuga de datos; y un diagnostico desconfundido del script del valle del Indo (N = 2.125, |V| = 641) y de los codas de cachalotes de Dominica (8.119 codas). El repositorio ocupa 0,0 GB porque no incluye pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework algoritmico: alineamiento por transporte optimo (FUGW, Gromov-Wasserstein) con ruptura de simetria de orden superior (tensores de tercer orden) y programacion dinamica semi-Markov en C; sin red neuronal |
| Parametros totales | no disponible (no es un modelo con parametros entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio distribuye codigo fuente (.py, .c), pruebas formales (.lean), resultados (.json), figuras (.pdf/.png) y manuscrito (.tex/.pdf) |

## Arquitectura y entrenamiento

ROSETTA-ZERO no se entrena en el sentido habitual: opera sobre corpus simbolicos sin etiquetas (inscripciones antiguas, secuencias de codas de cachalote) mediante algoritmos de alineamiento por transporte optimo. La pieza central es FUGW de tercer orden: demuestra que la invariancia de doble orbita del alineamiento Gromov-Wasserstein por pares impide distinguir ciertas estructuras, y construye un grafo dirigido asimetrico de 4 estados (D_asym) con un tensor puro de tercer orden (T_pure3) cuyos marginales por pares son uniformes pero que rompe el grupo de automorfismos de D_asym. La separacion linguistica se cuantifica con una divergencia KL exacta de orden tres igual a log 2 > 0 entre bigramas indistinguibles por pares.

La parte estadistica se formaliza en `SampleComplexity.lean`: desigualdad de Pinsker exacta para alfabeto finito mediante el teorema del valor medio, desigualdad de procesamiento de datos, tensorizacion de la KL para muestras i.i.d., cota de Le Cam minimax incondicional N >= 2(1-alpha)^2 / D_KL y cotas de masa de valores atipicos para transporte optimo desbalanceado. Toda la formalizacion (29 teoremas, 6 lemas) compila en Lean 4.37.0 con Mathlib usando solo los axiomas estandar `[propext, Classical.choice, Quot.sound]`. El nucleo de programacion dinamica semi-Markov esta acelerado en C (`fast_ed_kernel.c`), lo que permite ejecutar los siete benchmarks con 4 semillas fijas (42-45) en aproximadamente 5,5 minutos sobre 2 nucleos de CPU.

## Capacidades

- Descifrado no supervisado con cero anclas y cero fuga de datos (anonimizacion aleatoria por semilla) de escrituras antiguas, con alineamiento simbolico mediante FUGW de tercer orden.
- Ruptura de simetria de orden superior verificada formalmente: separacion de orbitas que los metodos de pares no distinguen.
- Cotas de complejidad de muestras (Le Cam minimax) y garantias de redondeo excato de Sinkhorn para el alineamiento.
- Diagnostico biosemiotico desconfundido: contraste de hipotesis con nulidades posicionales exactas (`ExactLenPosNull`), informacion mutua condicional estratificada por niveles de inscripcion y ablaciones cruzadas.
- Analisis de dialectos de cachalotes: informacion mutua por bloques `(Date, Unit)`, entropia residual ritmo-tempo desconfundida y recuperacion de etiquetas acusticas a partir de sintaxis de transiciones discretas.
- Ejecucion reproducible en CPU mediante kernel C acelerado y scripts Python independientes (descifrado, ablacion y biosemiotica).
- No incluye generacion de texto, razonamiento en lenguaje natural, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Descifrado de escrituras no descifradas: aplicar `rosetta_zero_decipher_v3.py` a un corpus de simbolos sin transcripcion fonetica conocida; el pipeline alinea el inventario con una lengua candidata mediante FUGW de tercer orden y devuelve un mapeo simbolico susceptible de validacion filologica.
- Evaluacion comparativa de metodos de descifrado: reproducir los siete benchmarks (U/OH sin ruido y con ruido, Ph/Ug, Luv/Hit, CS/AG, LB/MG y LB/MG-names) contra CSA_OptMatcher y NeuroCipher con las cuatro semillas fijas para obtener cifras comparables.
- Auditoria de sesgo de duplicados en corpus arqueologicos: el modulo biosemiotico detecta la inflacion de Delta H_2 causada por sellos duplicados en el valle del Indo (N = 2.125, |V| = 641) y recalibra el exceso de orden 2 respecto a una nulidad posicional exacta.
- Bioacustica de cetaceos: analizar 8.119 codas del proyecto CETI en Dominica para estimar informacion mutua de dialectos por bloques `(Date, Unit)` y medir el acoplamiento de dialogos por `(REC, Whale)` a distintos valores de K.
- Control de circularidad en etiquetado acustico: la ablacion cruzada de los 10 pares de unidades expone etiquetas acusticas circulares al 100 % y recupera un 25,82 % de Top-1 (48,28 % ponderado por frecuencia) solo con sintaxis de transiciones, unas 3 veces el azar empirico.
- Verificacion formal de garantias estadisticas: reutilizar `SampleComplexity.lean` y `LinguisticSeparation.lean` como base para demostrar cotas de error de nuevos metodos de descifrado en Lean 4 con Mathlib.
- Docencia e investigacion en linguistica computacional historica: el repositorio incluye figuras del pipeline y del SOTA, resultados JSON y un manuscrito en LaTeX que permiten reproducir el flujo completo en unos minutos de CPU.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los siete benchmarks de escrituras antiguas, en modo sin anclas, con 4 semillas fijas y comparados con CSA_OptMatcher y NeuroCipher.

| Benchmark | ROSETTA-ZERO | CSA_OptMatcher | NeuroCipher | Diferencia frente a CSA |
|---|---|---|---|---|
| U/OH sin ruido | 97,46 ± 0,15 % | no disponible | no disponible | +1,96 pp |
| U/OH con ruido | 90,89 ± 0,09 % | no disponible | no disponible | +16,19 pp |
| Ph/Ug | 84,76 ± 0,00 % | no disponible | no disponible | +4,26 pp |
| Luv/Hit | 49,15 ± 0,00 % | no disponible | no disponible | +1,65 pp |
| CS/AG | 85,06 ± 0,12 % | 86,30 % | no disponible | -1,24 pp (2.º puesto) |
| LB/MG | 95,05 ± 0,71 % | no disponible | no disponible | +5,65 pp |
| LB/MG-names | 78,41 ± 2,93 % | 83,40 % | no disponible | -4,99 pp (2.º puesto) |
| Media macro | 82,97 % | 79,61 % | 69,57 % | +3,36 pp |

Resultados biosemioticos destacados, tal como se publican en la model card:

| Analisis | Metrica | Valor |
|---|---|---|
| Valle del Indo, exceso de orden 2 calibrado | Delta^2 H_cal | +0,2311 bits/token sobre ExactLenPosNull |
| Valle del Indo, CMI estratificada por inscripcion | z, p | z = +9,15, p = 0,005 (acoplamiento artefacto-funcion) |
| Valle del Indo, control geografico | z, p | z = +0,18, p = 0,453 (nulo) |
| Cachalotes Dominica, MI de dialecto de clan | z, p | z = +9,29, p = 0,005 |
| Cachalotes, entropia residual ritmo-tempo | porcentaje | 77,26 % |
| Cachalotes, acoplamiento de dialogo por (REC, Whale) | z, p | z = +3,12, p = 0,010 en K = 8; nulo en K = 12 y K = 16 |
| Cachalotes, recuperacion por sintaxis de transiciones | Top-1 | 25,82 % (48,28 % ponderado por frecuencia), 3,0x el azar empirico |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje, al no tratarse de un modelo linguistico neuronal.

## Requisitos de hardware

- No requiere GPU: el diseno es de CPU. La ejecucion de los siete benchmarks se completa en aproximadamente 5,5 minutos sobre 2 nucleos de CPU.
- El kernel de programacion dinamica semi-Markov se compila con `gcc -O3 -shared -fPIC src/fast_ed_kernel.c -o src/libfast_ed.so -lm`.
- Requiere toolchain de Lean 4.37.0 con Mathlib para recompilar y verificar los 29 teoremas; esto es el paso mas exigente en memoria, aunque su huella no se especifica en la documentacion.
- Dependencias de ejecucion: Python 3 para los scripts `rosetta_zero_decipher_v3.py`, `run_ablation_v3.py`, `rosetta_zero_biosemio_v3.py` y `make_figures.py`.
- No hay pesos que cargar, por lo que no aplica el uso de vLLM, llama.cpp, Ollama ni TGI.
- Latencia, throughput, VRAM y GPUs recomendadas: no disponibles; el unico dato temporal publicado es la duracion de la ejecucion de los siete benchmarks en 2 nucleos de CPU.

## Comparativa con modelos similares

| Criterio | ROSETTA-ZERO | CSA_OptMatcher | NeuroCipher |
|---|---|---|---|
| Categoria | Framework de descifrado sin anclas con verificacion formal | Alineador simbolico por pares de la literatura | Descifrado neuronal no supervisado |
| Parametros | no disponible (sin parametros entrenados) | no disponible | no disponible |
| Media macro en 7 benchmarks | 82,97 % | 79,61 % | 69,57 % |
| Victorias en los 7 benchmarks | 5/7 frente a CSA; 7/7 frente a NeuroCipher | 2/7 | 0/7 |
| Verificacion formal (Lean 4) | 29 teoremas, 0 errores, 0 `sorry` | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | Repositorio en Hugging Face con codigo, resultados, figuras y manuscrito | no disponible | no disponible |

## Limitaciones y advertencias

- Tal como se indica en las especificaciones, no hay datos sobre sesgos, longitud de contexto, idiomas ni cuantizacion porque no es un modelo neuronal; cualquier uso que lo trate como tal es erroneo.
- Los benchmarks proceden de escrituras antiguas y corpus concretos (Indo, cachalotes de Dominica, etc.); la generalizacion a otras lenguas o alfabetos no esta documentada.
- El rendimiento de descifrado no es uniforme: en CS/AG (85,06 % frente a 86,30 %) y LB/MG-names (78,41 % frente a 83,40 %) queda por detras de CSA_OptMatcher.
- Varios resultados biosemioticos se declaran explicitamente nulos en condiciones especificadas (control geografico del Indo, K = 12 y K = 16 en dialogo de cachalotes), lo que debe respetarse al citar conclusiones.
- El 100 % de circularidad detectada en las etiquetas acusticas de la ablation implica que cualquier analisis que reutilice esas etiquetas sin control puede sobreestimar resultados.
- La licencia MIT es permisiva y permite uso comercial, pero el repositorio no incluye pesos ni modelos entrenados desplegables; la reproducion depende de recompilar el kernel C y, para la parte formal, de Lean 4.37.0 con Mathlib.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y se creo y actualizo el 24 de diciembre de 2026; no existe aun revisacion externa o replicacion independiente documentada.
- La ficha se basa unicamente en la model card y los metadatos del repositorio; los datos no publicados se han marcado como no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sercetexam9/rosetta-zero
- Manuscrito: `paper/ROSETTA_ZERO_Nature_Manuscript.pdf` (en el repositorio) y fuente `paper/rosetta_zero_nature.tex`
- Pruebas formales: `lean/SymmetryBreaking.lean`, `lean/LinguisticSeparation.lean`, `lean/SampleComplexity.lean`
- Codigo de descifrado y biosemiotica: `src/rosetta_zero_decipher_v3.py`, `src/run_ablation_v3.py`, `src/rosetta_zero_biosemio_v3.py`, `src/fast_ed_kernel.c`
- Resultados: `results/decipher_v3_results.json`, `results/ablation_v3_results.json`, `results/biosemio_v3_results.json`
- Figuras: `figures/fig1_pipeline`, `figures/fig2_ancient_sota`, `figures/fig3_indus_biosemio`, `figures/fig4_sperm_whale`
- No se han encontrado otros enlaces externos (papers, blogs, demos) en la informacion proporcionada.
