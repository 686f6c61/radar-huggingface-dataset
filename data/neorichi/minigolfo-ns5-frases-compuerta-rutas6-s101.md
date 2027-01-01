# neorichi/minigolfo-ns5-frases-compuerta-rutas6-s101

## Resumen

minigolfo-ns5-frases-compuerta-rutas6-s101 es un checkpoint experimental del proyecto Parámetro Minigolfo, mantenido por el usuario neorichi dentro del repositorio cervanteslabs/parametro-golfo. Deriva por finetuning de neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101 (revisión `e730d98`) y su unico cambio respecto a la version base consiste en mezclar seis rutas de expertos en el checkpoint `ck_100` siguiendo la receta «todas@0,5» del piloto de VictorUceda. No se reentrena ningun parametro.

El modelo es un MoE (mixture of experts) de tipo `parametro-golfo` orientado a las lenguas ibericas: castellano (es), catalan (ca), gallego (gl) y euskera (eu). Incluye modulos propios de recuperacion: memoria de n-gramas, indice de frases y compuerta, ademas de un tokenizador BPE con pares. El identificador del checkpoint indica una arquitectura `moe128g`, aunque el numero exacto de parametros no esta detallado en la informacion disponible.

Su relevancia es metodologica: documenta de forma reproducible una tecnica de inferencia (mezcla de rutas de enrutamiento de expertos en probabilidad antes de renormalizar) aplicada sobre un modelo ya entrenado, con evidencia de que practicamente no altera las metricas respecto a la ruta unica. El repositorio ocupa 25,1 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con red `parametro-golfo`, memoria de n-gramas, indice de frases, compuerta y pares BPE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `modeling_w7ngj.py` de codigo personalizado) |

Notas adicionales: el repo pesa 25,1 GB, la libreria es `transformers` con `custom_code` y el modelo base es `neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101`.

## Arquitectura y entrenamiento

El modelo parte del checkpoint `neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101` y no aplica ningun reentrenamiento: los checkpoints `ck_010` a `ck_075` son identicos byte a byte a los de la version #296. La unica modificacion esta en `ck_100`: `modeling_w7ngj.py` incorpora un parche de dos lineas en `_route_moe` (de la PR #304) y un bloque final que envuelve `forward`; `config.json` anade las claves `mezcla_rutas`, `mezcla_rutas_receta` y `origen_red_compuerta`. Los pesos `model.safetensors`, `tokenizer.json`, `tokenizer_config.json` e `interpolacion.json` de `ck_100` son tambien los de la #296 byte a byte.

La mezcla aplica, sobre cada pasada de enrutamiento, 0,5 de peso a la ruta normal (top-6) y 0,1 a cada una de otras cinco rutas: sustitucion del 6.º experto por el 7.º; la misma sustitucion solo si el margen 6.º-7.º es menor que 0,5; top-7; top-8; y top-5. Cada ruta ejecuta una pasada completa (red, memoria de n-gramas, frases, compuerta y pares BPE) y las seis se combinan en probabilidad antes de renormalizar. El entrenamiento se realizo sobre el dataset `rubenfb23/parametro-golfo-train` (revision `afaac33`); no se indica el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en castellano, catalan, gallego y euskera.
- Recuperacion asistida mediante memoria de n-gramas e indice de frases construido a partir de la particion oficial de entrenamiento.
- Enrutamiento MoE con mezcla configurable de rutas de expertos en inferencia (top-5, top-6, top-7, top-8 y sustituciones condicionales).
- Codigo personalizado de inferencia (`modeling_w7ngj.py`) con compuerta y pares BPE.
- Integracion con la libreria `transformers`.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion experimental de tecnicas de mezcla de rutas MoE: el checkpoint permite reproducir la comparacion entre ruta unica y 6 rutas usando el protocolo del repositorio `cervanteslabs/parametro-golfo`, seccion `experimentos/ns5-frases-compuerta-rutas6`.
- Investigacion sobre modelos linguisticos para lenguas ibericas: cobertura conjunta de es, ca, gl y eu con un unico modelo y pesos Apache-2.0.
- Reproducibilidad de experimentos: los checkpoints `ck_010` a `ck_075` son identicos byte a byte a la revision #296, lo que permite usarlos como linea base controlada en comparaciones.
- Estudio de recuperacion de texto de entrenamiento: el autor advierte de que el modelo puede reproducir fragmentos del corpus, lo que lo hace util para auditar memorizacion en modelos con modulos de recuperacion.
- Prototipado en entornos con GPU de consumo: con 24 GB de VRAM recomendados, el checkpoint cabe en una RTX 4090 para tareas de evaluacion acotadas.
- Evaluacion comparativa en benchmarks multilingues internos: la model card reporta metricas ponderadas por idioma que permiten medir el impacto de la mezcla de rutas frente a la ruta unica.
- Base para experimentos de destilacion o ajuste posterior en lenguas minoritarias (ca, gl, eu) partiendo de pesos ya adaptados al dominio iberico.

## Benchmarks y rendimiento

La model card incluye metricas por idioma en `ck_100` comparando la ruta unica (#296/#317) con la mezcla de 6 rutas:

| ck_100 | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| #296/#317 (una ruta) | 0,857549 | 0,930174 | 0,985597 | 1,060155 | 0,938205 |
| Estos pesos (6 rutas) | 0,857237 | 0,929723 | 0,985028 | 1,059621 | 0,937769 |

La diferencia ponderada es de 0,000436 a favor de la ruta unica; el autor no detalla el nombre del benchmark ni la metrica empleada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. En cuanto a coste computacional, `ck_100` tarda 6 veces mas que la revision #296 porque ejecuta 6 pasadas por documento; en una RTX 4090 el examen completo tardo 33 minutos.

## Requisitos de hardware

- VRAM recomendada por el autor: 24 GB.
- RAM recomendada: 32 GB (por la reconstruccion del indice de frases en la primera pasada).
- GPU compatibles: el autor cita explicitamente la RTX 4090; no se especifican A100, H100 ni otras.
- Cabe en GPU de consumo: si, en RTX 4090 segun el autor.
- Tamano del repo: 25,1 GB en safetensors; no se documentan variantes GGUF ni cuantizaciones disponibles.
- Opciones de despliegue: carga mediante `transformers` con `custom_code` y la carpeta local del corte; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el unico dato es el tiempo de examen de 33 minutos en RTX 4090 con 6 pasadas por documento.
- Carga: en la primera pasada el cargador descarga `rubenfb23/parametro-golfo-train` (revision `afaac33`) si no esta en cache, reconstruye el indice de frases y verifica su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ponderado, ck_100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-ns5-frases-compuerta-rutas6-s101 | no disponible | no disponible | 0,937769 | Apache-2.0 | Hugging Face |
| minigolfo-moe128g-ns5-frases-compuerta-s101 | no disponible | no disponible | 0,938205 | Apache-2.0 | Hugging Face |
| Otros modelos MoE para lenguas ibericas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base `minigolfo-moe128g-ns5-frases-compuerta-s101`, del que difiere unicamente en la mezcla de rutas de `ck_100`. No se dispone de datos sobre alternativas externas con arquitecturas o tareas equivalentes.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede reproducir fragmentos textuales del corpus de entrenamiento, riesgo relevante en entornos de produccion.
- Las metricas empeoran ligeramente respecto a la ruta unica (0,937769 frente a 0,938205 ponderado), por lo que la mezcla de 6 rutas no aporta mejoras medibles en el benchmark reportado.
- El coste de inferencia en `ck_100` es 6 veces mayor que en la revision #296.
- Requiere codigo personalizado (`modeling_w7ngj.py`), lo que limita su portabilidad a runtimes de inferencia estandar.
- La primera carga necesita descargar el dataset de entrenamiento y reconstruir el indice de frases, con verificacion SHA-256; fallos en esa ruta rompen la carga.
- Idiomas cubiertos limitados a es, ca, gl y eu; no se documenta cobertura de otros idiomas.
- Longitud de contexto, cuantizaciones y consumo de memoria exacto no estan documentados.
- No se han publicado sesgos conocidos, pero el riesgo de alucinacion y de memorizacion debe asumirse en produccion.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar `NOTICE` y atribuir los creditos listados (VictorUceda, CalvoSeko, pablosanchezcontento-afk, fj-blanco, Iznardo y Neorichi).
- No se recomienda su uso en produccion sin evaluacion previa propia, dado su caracter experimental y su dependencia de un corpus de recuperacion concreto.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-ns5-frases-compuerta-rutas6-s101
- Modelo base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-frases-compuerta-s101
- Repositorio del proyecto: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Evidencia y codigo del experimento: `experimentos/ns5-frases-compuerta-rutas6` en https://github.com/cervanteslabs/parametro-golfo
