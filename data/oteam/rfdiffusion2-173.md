# oteam/rfdiffusion2-173

## Resumen

RFdiffusion2 es un modelo de generacion de estructuras biomoleculares de novo basado en flow matching a nivel de atomo. La version `oteam/rfdiffusion2-173` es una implementacion no oficial distribuida por el proyecto OFoldX, centrada en diseno de proteinas (variante `RFD_173.pt`), frente a la variante hermana `rfdiffusion2-140`, que amplia la cobertura a acidos nucleicos y moleculas pequenas.

El modelo resuelve el problema del andamiaje (scaffolding) y diseno atomico de sitios activos enzimaticos y motivos estructurales: dado un motivo o condicionamiento estructural, genera coordenadas y secuencia compatibles. Combina un tronco all-atom de tres pistas (MSA latente, MSA extra y representaciones de pares) con una pista por token de estructura SE(3) y torsion, bajo un objetivo de flow matching sobre marcos rigidos de residuo.

Es relevante ahora porque la version oficial publicada en Nature Methods (2026) demuestra el andamiaje atomico de sitios activos enzimaticos, y esta implementacion en la libreria `ofoldx` facilita su uso en pipelines Python con 82,9 millones de parametros, un peso de repositorio de 0,3 GB y licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco all-atom de tres pistas (MSA latente, MSA extra, pares) con pista SE(3) por token y flow matching sobre marcos rigidos; 4 bloques extra, 32 bloques principales, 4 bloques de refinamiento |
| Parametros totales | 82.960.261 (82,897 M segun la model card) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (modelo estructural; no gestiona contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Dimensiones internas: MSA Width 256, Extra-MSA Width 64, Pair Width 192, Template Width 64, Atom Slots 36. FLOPs 1,144 G y MACs 0,567 G en una pasada forward estimada sobre una entrada sintetica pequena.

## Arquitectura y entrenamiento

RFdiffusion2 emplea un tronco all-atom de tres pistas (representaciones de MSA latente, MSA extra y pares) junto a una pista por token que modela la estructura SE(3) y los angulos de torsion. El objetivo es flow matching condicional sobre marcos SE(3) indexados, residuos atomizados y atomos de ligando. La arquitectura no emplea preentrenamiento de prediccion estructural: se entrena desde inicializacion aleatoria. Las variantes de inferencia liberadas admiten condicionamiento por motivo, estructura secundaria y ligando.

El entrenamiento usa conjuntos de estructuras de monomeros proteicos, heteromeros proteicos, complejos proteina-molecula pequena, complejos proteina-metal, ligandos multi-residuo, ensamblajes proteina-molecula pequena y modificaciones covalentes, con condicionamiento de motivo aleatorizado (atomo terminal, solo esqueleto, ligando, sin indexar y atomizado). Se optimiza con Adam (learning rate 0,001) durante 140 epocas en tres etapas con distinto tamano de batch y peso de perdida atomica. No se documenta RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Diseno de proteinas de novo a nivel de atomo, con generacion conjunta de coordenadas y secuencia.
- Condicionamiento por motivo estructural, estructura secundaria y ligando.
- Enmascarado de tokens (`motif_mask`) para fijar residuos o regiones concretas.
- Ocultacion de identidades de residuo conservando estructura (`inpaint_sequence`).
- Regeneracion de coordenadas manteniendo otros elementos (`inpaint_structure`).
- Generacion de multiples candidatos por ejecucion (`num_candidates`) con semilla controlable (`seed`).
- Puntuacion por candidato (por ejemplo `mean_plddt` en el resultado del pipeline `design`).
- La variante `rfdiffusion2-140` cubre ademas acidos nucleicos y moleculas pequenas; esta variante `173` esta orientada a proteinas.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, tool calling ni razonamiento textual.

## Casos de uso

- Andamiaje de sitios activos enzimaticos: fijar los residuos cataliticos mediante `motif_mask` y generar el resto del plegamiento y la secuencia que los soporta, aplicable al diseno de nuevas enzimas.
- Diseno de proteinas de novo con motivo estructural: especificar un motivo (algun atomo terminal o solo esqueleto) y obtener proteinas completas compatibles, util para ingenieria de proteinas sin partida de secuencia.
- Inpainting de secuencia para ingenieria dirigida: conservar la estructura de un motivo y rediseñar la secuencia circundante con `inpaint_sequence`, equivalente computacional a rediseño de regiones.
- Rediseño de regiones concretas: regenerar coordenadas via `inpaint_structure` manteniendo el resto de la estructura, util para reparar o remodelar dominios.
- Generacion de bibliotecas de candidatos: producir `num_candidates` estructuras con semilla reproducible para cribado posterior (plegado, docking o evaluacion energetica) en pipelines de diseno.
- Prototipado de diseno de proteinas en investigacion academica: ejecutable desde Python con `ofoldx.pipeline("design", model="oteam/rfdiffusion2-173")` sobre entradas generadas con `polymer_sequence`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta estimaciones de coste computacional: FLOPs 1,144 G y MACs 0,567 G para una pasada forward sobre una entrada sintetica pequena.

## Requisos de hardware

No se proporcionan requisitos de hardware en la informacion disponible. A partir del dato de tamano (82,96 millones de parametros, repositorio de 0,3 GB en safetensors), se puede estimar que los pesos en precision de 32 bits ocupan alrededor de 0,3 GB y que la inferencia es viable en GPU de consumo; no obstante, la VRAM real dependera del tamano de la estructura y del numero de candidatos generados, y no se documentan GPUs recomendadas, latencias ni throughput. El despliegue se realiza a traves de la libreria Python `ofoldx` (`pip install ofoldx`), no mediante motores de inferencia LLM como vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para otros modelos de diseno estructural (por ejemplo, RFdiffusion, ProteinMPNN o versiones oficiales): no hay tablas de rendimiento que permitan una comparativa rigurosa. La unica comparacion documentada es entre variantes del propio modelo: `rfdiffusion2-140` (all-atom: proteinas, acidos nucleicos y moleculas pequenas) frente a `rfdiffusion2-173` (centrada en proteinas). No disponible para el resto.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo de RFdiffusion2 no escribio esta ficha ni esta version; la implementacion oficial esta en RosettaCommons/RFdiffusion2.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft (publicacion del codigo derivado en caso de distribucion o uso en red), lo que limita su uso comercial propietario sin revision legal.
- Repositorio reciente (creado y actualizado el 2026-12-28) con 0 descargas y 0 likes: no hay evidencia de validacion comunitaria ni de reproducibilidad verificada.
- No es un modelo de lenguaje: no aplica el uso de licencias o evaluaciones de LLM; no hay idiomas, sesgos textuales ni riesgo de alucinacion en el sentido habitual, aunque los diseños generados deben evaluarse experimentalmente.
- No se informan benchmarks ni metricas de calidad en la ficha; los diseños deben validarse con herramientas de plegado y, en su caso, en laboratorio.
- El condicionamiento por ligando, acido nucleico y moleculas pequenas corresponde a la variante `-140`; esta variante `-173` esta restringida a proteinas.
- La dependencia de la libreria `ofoldx` y de la API del pipeline limita la portabilidad del modelo a otros entornos.
- La documentacion de requisitos de hardware y de rendimiento es insuficiente para dimensionar produccion.

## Enlaces

- [Modelo en Hugging Face: oteam/rfdiffusion2-173](https://huggingface.co/oteam/rfdiffusion2-173)
- [Variante all-atom: oteam/rfdiffusion2-140](https://huggingface.co/oteam/rfdiffusion2-140)
- [Repositorio oficial RFdiffusion2 (RosettaCommons)](https://github.com/RosettaCommons/RFdiffusion2)
- [Codigo de la implementacion en OFoldX](https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion2)
- [Repositorio OFoldX](https://github.com/OTeam-AI4S/OFoldX)
- [Libreria ofoldx](https://ofoldx.valtech.ai/)
- [Articulo: Atom-level enzyme active site scaffolding using RFdiffusion2 (Nature Methods)](https://doi.org/10.1038/s41592-025-02975-x)
- [Licencia AGPL-3.0 de OFoldX](https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md)
- [FAQ de licencia](https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md)
- [Issues de OFoldX para contacto](https://github.com/OTeam-AI4S/OFoldX/issues)
