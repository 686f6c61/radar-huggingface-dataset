# oteam/esmfold2-experimental

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel de todos los atomos desarrollado originalmente por Biohub (antiguo EvolutionaryScale) y reimplementado de forma no oficial por el equipo OFoldX bajo el identificador `oteam/esmfold2-experimental`. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 48 bloques y una cabeza de difusion que genera coordenadas atomicas, acompanado de cabezas de distograma y confianza para puntuar la prediccion.

La variante experimental anade inversion diferenciable para el diseno de secuencias de binder proteico mediante optimizacion por gradientes, lo que la convierte en una herramienta relevante tanto para prediccion estructural como para diseno computacional de proteinas. El repositorio ocupa 133,3 GB y los pesos se distribuyen en formato safetensors bajo la libreria `ofoldx`.

Es relevante ahora porque reproduce, en abierto y con licencia AGPL-3.0, un sistema de prediccion all-atom con condicionamiento MSA opcional y diseno de binders, capacidades que hasta hace poco solo estaban disponibles en implementaciones propietarias o parcialmente cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente condicionado por ESMC con cabeza de difusion para coordenadas atomicas |
| Parametros totales | 6577,468 M (variante experimental, incluye el codificador ESMC-6B congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre secuencias de proteinas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la variante experimental: 48 bloques de plegamiento, condicionamiento MSA activado, ESMC-6B, single size 384, pair size 256, atom size 128, token size 768, 4 pasadas de tronco (trunk passes) y 14 pasos de muestreo.

## Arquitectura y entrenamiento

ESMFold2 utiliza un codificador de lenguaje de proteinas congelado (ESMC-6B, checkpoint `multimolecule/esmc-6b`) que aporta representaciones de secuencia a un tronco de plegamiento recurrente. Sobre ese tronco, una cabeza de difusion genera las coordenadas atomicas, mientras que cabezas de distograma y de confianza puntuan la prediccion. Los checkpoints soportados aceptan evidencia MSA de proteinas; la variante experimental expone ademas inversion diferenciable para el diseno de secuencias de binder.

El entrenamiento, segun Biohub, se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB) con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. ESMC se preentreno por separado. El procedimiento combina objetivos de difusion, distograma y confianza para prediccion all-atom, y se desarrolla en tres etapas con tamano de contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan las cabezas de difusion y confianza.

## Capacidades

- Prediccion de estructura de proteinas a nivel de todos los atomos.
- Generacion de coordenadas atomicas mediante muestreo por difusion (14 pasos de muestreo).
- Puntuacion de confianza de las predicciones mediante cabezas dedicadas.
- Condicionamiento opcional por evidencia MSA (activado en la variante experimental).
- Diseno de secuencias de binder proteico mediante optimizacion por gradientes e inversion diferenciable.
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR (requiere ANARCI y el ejecutable `hmmscan` de HMMER en el PATH).
- Acepta tanto estructuras de entrada (por ejemplo, ficheros `.cif`) como secuencias de proteinas directamente.
- No dispone de capacidades linguisticas, de codigo, de vision ni de tool calling.

## Casos de uso

- Prediccion estructural de proteinas: el modelo genera estructuras all-atom a partir de una secuencia o de una estructura de entrada, util para caracterizar proteinas sin estructura experimental resuelta.
- Diseno de binders proteicos: la variante experimental optimiza secuencias de binder por gradientes y ordena candidatos segun las predicciones de plegamiento, lo que permite cribar disenos in silico antes de validacion experimental.
- Ingenieria de anticuerpos: la deteccion automatica de anticuerpos y la puntuacion de CDR permiten evaluar y refinar regiones determinantes de complementariedad en disenos de anticuerpos.
- Analisis con evidencia MSA: al aceptar MSA, el modelo puede aprovechar informacion de homologos para mejorar la prediccion en proteinas con familias bien representadas.
- Priorizacion de candidatos en pipelines de descubrimiento: las cabezas de confianza permiten filtrar automaticamente predicciones de baja calidad antes de costosos pasos experimentales.
- Investigacion academica en biologia estructural: la disponibilidad abierta del modelo y del codigo permite reproducir y extender experimentos de prediccion y diseno sin depender de servicios propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 133,3 GB, por lo que el almacenamiento necesario para los pesos completos es elevado.
- Los parametros totales de la variante experimental son 6577,468 M, incluyendo el codificador ESMC-6B congelado; la VRAM estimada para inferencia en precision completa no esta disponible en la informacion proporcionada.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se indica si el modelo cabe en GPU de consumo; dado el tamano del repositorio y el numero de parametros, es previsible que requiera aceleradores de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: la libreria oficial de uso es `ofoldx` (instalable con `pip install ofoldx`), que expone pipelines `"fold"` y `"design"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental (este) | 6577,468 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (`oteam/esmfold2-experimental`) |
| ESMFold2 (oficial, Biohub) | No disponible | No aplica | No disponible | No disponible | Repositorio `Biohub/esm` |
| ESMFold2 Fast (`oteam/esmfold2-fast`) | 6533,862 M | No aplica | No disponible | AGPL-3.0 | Hugging Face |
| Experimental Fast (`oteam/esmfold2-experimental-fast`) | 6531,003 M | No aplica | No disponible | AGPL-3.0 | Hugging Face |

La diferencia principal entre la variante experimental y la estandar es la exposicion de inversion diferenciable para diseno de binders; frente a las variantes Fast, la experimental usa 48 bloques de plegamiento y condicionamiento MSA, mientras que las Fast emplean 24 bloques y no usan MSA.

## Limitaciones y advertencias

- Es una implementacion no oficial: la model card la redacta el equipo OFoldX, no el equipo que desarrollo ESMFold2, por lo que puede haber discrepancias con el comportamiento del modelo original.
- La fecha de corte de los datos de entrenamiento es septiembre de 2021 (PDB y AFDB), lo que limita el conocimiento de estructuras depositadas con posterioridad.
- La licencia AGPL-3.0 impone obligaciones de copyleft que pueden restringir el uso comercial y la integracion en productos propietarios; conviene revisar las implicaciones antes de desplegar en produccion.
- El diseno de binders requiere el repositorio experimental completo, incluso cuando se desactivan los criticos de escalado.
- La deteccion de anticuerpos y la puntuacion de CDR dependen de ANARCI y de HMMER (`hmmscan` en el PATH), lo que anade dependencias externas.
- No hay datos publicados de benchmarks en la informacion disponible, por lo que no es posible comparar su rendimiento con otros predictores estructurales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion estructural ni limites de longitud de secuencia.
- El modelo no es linguistico: no soporta idiomas, generacion de texto ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante Experimental Fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial Biohub: https://github.com/Biohub/esm
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
