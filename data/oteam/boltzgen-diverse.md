# oteam/boltzgen-diverse

## Resumen

BoltzGen es un modelo de difusion atomico completo para el diseno de binders biomoleculares (proteinas y peptidos) mediante generacion conjunta de secuencia y estructura. La variante `oteam/boltzgen-diverse` es el generador de estructuras orientado a diversidad, publicado por el equipo OFoldX como implementacion no oficial del trabajo "BoltzGen: Toward Universal Binder Design" de Hannes Stark y colaboradores. El modelo combina un trunk Pairformer reciclado con un denoiser EDM que produce simultaneamente coordenadas atomicas y secuencia, y puede acompanarse de un modelo de inverse folding (BoltzIF o SolubleMPNN) para redisenar la secuencia sobre el backbone generado.

Con 482,2 millones de parametros, el modelo esta pensado para pipelines de diseno de binders guiados por restricciones (epitopo, region de diseno, contexto fijo de RNA/DNA) y evaluacion por refolding. Es relevante ahora porque el diseno computacional de binders proteinicos esta pasando de metodos especializados por diana a modelos universales guiados por restricciones, y esta variante "diverse" prioriza cobertura conformacional frente a adherencia estricta a la restriccion, lo que resulta util en etapas tempranas de exploracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomica completa con trunk Pairformer reciclado (64 bloques Pairformer + 4 bloques MSA) y denoiser EDM de 24 bloques de token; inverse folding opcional con encoder/decoder de grafo |
| Parametros totales | 482.212.802 (482,213 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusion atomico completo para diseno de binders biomoleculares. Un trunk Pairformer reciclado combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria antes de que un denoiser EDM genere de forma conjunta la secuencia y las coordenadas atomicas. El tamano de representacion es de 384/128, con 64 bloques Pairformer y 4 bloques MSA en el trunk, y 24 bloques de token en el denoiser. Un modelo de inverse folding separado (BoltzIF, 3,069 M de parametros, con 6 bloques de encoder de grafo y 3 de decoder) puede redisenar la secuencia sobre el backbone generado.

El entrenamiento de generacion de coordenadas usa denoising EDM, mientras que el inverse folding se entrena con un objetivo separado de secuencia condicionado a estructura. Los datos provienen de estructuras experimentales del Protein Data Bank y de estructuras predichas de AlphaFold DB y Boltz-1, incluyendo sistemas proteina-ligando, RNA y proteina-DNA. El disenador de estructura aprende a eliminar ruido de estructuras recortadas con regiones de diseno muestreadas e informacion de condicionamiento. No se indica en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens o estructuras de entrenamiento.

## Capacidades

- Generacion conjunta de secuencia y estructura de proteinas y peptidos (diseno de binders).
- Diseno guiado por restricciones: sitio de union, regiones de diseno, contexto fijo.
- Protocolos disponibles: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Inverse folding opcional con BoltzIF (`inverse_fold_model="boltzif"`) o SolubleMPNN por defecto; se puede desactivar con `inverse_fold_model=None`.
- Evaluacion por refolding y ranking de candidatos generados.
- Seleccion de candidatos por diversidad y vistas ordenadas por puntuacion.
- RNA y DNA pueden usarse como contexto fijo, pero no como segmentos a generar.
- Llamada independiente a `design_backbones()` e `inverse_fold()` para flujos parciales.
- No dispone de capacidades de texto, codigo, vision, tool calling ni razonamiento conversacional.

## Casos de uso

- Diseno de binders proteinicos contra una diana: se parte de la estructura de la diana en formato CIF y se ejecuta el protocolo `protein-anything` con una longitud total deseada y un numero de candidatos; el pipeline devuelve candidatos ordenados y seleccionados por diversidad.
- Diseno de peptidos de union: el protocolo `peptide-anything` permite generar peptidos con restricciones sobre el sitio de union, adecuado para moduladores de interacciones proteina-proteina.
- Diseno de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` cubren formatos de binder de uso terapeutico con regiones de diseno acotadas.
- Rediseno de secuencia sobre un backbone existente: `inverse_fold()` o el protocolo `protein-redesign` permiten optimizar la secuencia de una estructura dada sin regenerar el esqueleto.
- Diseno de binders para moleculas pequenas: el protocolo `protein-small_molecule` usa BoltzIF por defecto y permite generar proteinas que envuelvan un ligando.
- Exploracion temprana de espacio conformacional: la variante `diverse` prioriza cobertura de estructuras, util para generar bibliotecas de partida antes de filtrar por adherencia con la variante `adherence`.
- Integracion en pipelines de descubrimiento: el modelo es invocable desde Python via `ofoldx`, lo que permite encadenarlo con refolding, scoring y seleccion automatica de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 1,9 GB en safetensors, lo que da una cota inferior aproximada de memoria para cargar pesos en precision completa (unos 2 GB solo de pesos, mas activaciones y estado del pipeline).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del numero de candidatos, la longitud total y el protocolo.
- GPU recomendadas: no disponible; el modelo no indica GPU objetivo ni requisitos minimos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/boltzgen-diverse | 482,213 M | no disponible | no disponible | AGPL-3.0 | Hugging Face (16 descargas) |
| oteam/boltzgen-adherence | 482,213 M | no disponible | no disponible | AGPL-3.0 | Hugging Face |
| oteam/boltzgen-structure-small | 136,886 M | no disponible | no disponible | no disponible | Hugging Face |
| oteam/boltzgen-inversefolding (BoltzIF) | 3,069 M | no disponible | no disponible | no disponible | Hugging Face |

Las variantes `diverse` y `adherence` comparten arquitectura y numero de parametros y se diferencian por el objetivo de generacion (diversidad frente a adherencia a la restriccion). La variante small reduce el trunk a 12 Miniformer y 3 bloques MSA con 8 bloques de token, lo que baja el coste a 136,886 M de parametros. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo que publico BoltzGen no escribio esta model card; la ficha la redacta el equipo OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de derivados; revisar antes de integrar en productos propietarios.
- RNA y DNA solo pueden usarse como contexto fijo, no como segmentos generados.
- Cuando el inverse folding cambia la identidad de un residuo, las nuevas coordenadas de cadena lateral no estan disponibles hasta una prediccion estructural posterior.
- En rediseno de cadena unica, las puntuaciones de interfaz no describen una interfaz real.
- La evaluacion depende del refolding; los candidatos generados no equivalen a validacion experimental.
- Riesgo de sesgo hacia las distribuciones del PDB, AlphaFold DB y Boltz-1 usadas en entrenamiento.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware en la informacion disponible.
- El pipeline de diseno completo (`design()`) es el unico que ofrece analisis y ranking; `design_backbones()` e `inverse_fold()` devuelven candidatos en orden de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante structure small: https://huggingface.co/oteam/boltzgen-structure-small
- Modelo de inverse folding BoltzIF: https://huggingface.co/oteam/boltzgen-inversefolding
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial de BoltzGen: https://github.com/HannesStark/boltzgen
- Codigo de la implementacion en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
