# oteam/boltzgen-structure-small

## Resumen

BoltzGen es un modelo de difusión atomística para el diseño de binders biomoleculares (proteinas y peptidos) que genera de forma conjunta secuencia y estructura. Lo desarrolla el equipo original de BoltzGen (Hannes Stark, Gabriele Corso, Regina Barzilay, Tommi Jaakkola y colaboradores) y esta variante concreta, `oteam/boltzgen-structure-small`, es una implementacion no oficial publicada por el equipo de OFoldX dentro de la libreria `ofoldx`.

La variante "structure-small" es el generador de estructura mas ligero de la familia: emplea un trunk de 12 Miniformer mas 3 bloques MSA y un denoiser de 8 bloques de token, con 136.885.760 parametros totales frente a los 482.213.000 de las variantes `diverse` y `adherence`. Pensada para generar esqueletos y secuencias de binders condicionados por caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria.

Es relevante ahora porque BoltzGen propone un enfoque "universal" de diseno de binders que combina generacion conjunta de secuencia y estructura, rediseno opcional mediante un modelo de inverse folding independiente (BoltzIF) y evaluacion por refolding, todo bajo una unica API de ejecucion local. El modelo se publico en diciembre de 2026 y el repositorio ocupa 1,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomistica de biomoleculas con trunk tipo Miniformer (Pairformer reducido) y denoiser EDM |
| Parametros totales | 136.885.760 (metadata del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en sentido textual; tamano de representacion 384 / 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de biologia estructural; datos de idioma "no disponibles") |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 1,1 GB |
| FLOPs / MACs | no disponibles para esta variante (las variantes diverse/adherence reportan 3,481 G FLOPs y 1,736 G MACs por forward en la entrada sintetica por defecto) |
| Pipeline | other (diseno de binders) |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusion atomistica que genera simultaneamente secuencia y coordenadas atomicas. Un Pairformer reciclado combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria antes de que un denoiser EDM produzca tanto las identidades de residuo como las coordenadas. La variante `structure-small` sustituye el trunk completo por 12 bloques Miniformer y 3 bloques MSA, y reduce el denoiser a 8 bloques de token; las variantes grande usan 64 bloques Pairformer + 4 MSA y 24 bloques de token. El modelo de inverse folding (BoltzIF) es independiente, con representacion 128/128, 6 bloques de encoder de grafo (30 vecinos) y 3 bloques de decoder de grafo, y solo 3.069.000 parametros.

El entrenamiento usa un objetivo de difusion EDM para el generador de estructura atomistica y un objetivo aparte para el modelo de inverse folding condicionado por estructura. La model card menciona una mezcla de datos de entrenamiento construida a partir de Boltz, aunque el detalle completo del dataset queda truncado en la informacion disponible (no se indica el numero total de tokens, la composicion exacta ni si hubo RLHF o DPO, datos que no disponibles). Tampoco se describen innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Diseño conjunto de secuencia y estructura de proteinas y peptidos binders mediante protocolo `protein-anything`.
- Protocolos adicionales: `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Rediseno de secuencia sobre un esqueleto generado mediante inverse folding (por defecto SolubleMPNN, o BoltzIF para `protein-small_molecule`).
- Seleccion de modelo de inverse folding: `inverse_fold_model="boltzif"` o `inverse_fold_model=None` para conservar la secuencia y coordenadas generadas.
- Evaluacion por refolding y ranking de candidatos (`result.ranked_candidates`, vistas de diversidad).
- Uso de RNA y DNA como contexto fijo (no como segmentos generables).
- Operaciones parciales independientes: `design_backbones()` e `inverse_fold()`, y pipelines separadas para el generador de estructura y BoltzIF.
- Compatibilidad con estructuras en formato `.cif` mediante `ofoldx.io.read_structure`.

## Casos de uso

- Diseno de binders proteicos contra una diana: se carga la estructura de la diana en `.cif` y se ejecuta el pipeline con `protocol="protein-anything"`, `total_len` y `num_candidates` para obtener candidatos rankeados por evaluacion de refolding.
- Diseno de peptidos bioactivos: el protocolo `peptide-anything` genera candidatos con longitud controlable, util para peptidos de union a receptores con estructura conocida.
- Ingenieria de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` permiten generar regiones variables condicionadas por la diana.
- Rediseno de secuencias sobre esqueletos existentes: con `inverse_fold()` se cambia la secuencia manteniendo la estructura generada, por ejemplo para optimizar solubilidad o expresion.
- Diseno de proteinas de union a ligandos pequenos: el protocolo `protein-small_molecule` usa BoltzIF como inverse folder por defecto y permite fijar moleculas pequenas como contexto.
- Rediseno de proteinas naturales (`protein-redesign`): util para adaptar una proteina existente a nuevas condiciones o interfaces sin generar un esqueleto desde cero.
- Trabajo con acidos nucleicos como contexto fijo: se pueden fijar segmentos de RNA o DNA mientras el modelo disena el binder proteico que los rodea.
- Experimentacion academica reproducible: la implementacion OFoldX permite ejecutar generacion de backbones e inverse folding en local, devolviendo candidatos en orden de generacion para analisis propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 136.885.760 parametros (unos 137 M), en precision completa se situa en el orden de los ~0,55 GB solo de pesos, mas activaciones y memoria del pipeline de difusion y refolding.
- GPU recomendadas: no disponibles en la informacion; por tamano de modelo, una GPU consumer moderna (por ejemplo RTX 3090/4090) deberia ser suficiente para la variante small, aunque no se aportan mediciones.
- CABE en GPU consumer: muy probablemente si, pero no confirmado por el autor.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`), con API `ofoldx.pipeline("design", model="oteam/boltzgen")`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Trunk | Denoiser | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/boltzgen-structure-small | 136,886 | 12 Miniformer + 3 MSA | 8 bloques token | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/boltzgen-diverse | 482,213 | 64 Pairformer + 4 MSA | 24 bloques token | no disponible | Hugging Face (OFoldX) |
| oteam/boltzgen-adherence | 482,213 | 64 Pairformer + 4 MSA | 24 bloques token | no disponible | Hugging Face (OFoldX) |
| oteam/boltzgen-inversefolding (BoltzIF) | 3,069 | 6 bloques encoder grafo, 30 vecinos | 3 bloques decoder grafo | no disponible | Hugging Face (OFoldX) |

No se dispone de comparativas frente a otros modelos de diseno de binders (por ejemplo RFdiffusion o ProteinMPNN) en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de BoltzGen no escribio esta model card ni esta implementacion; el repositorio oficial es `HannesStark/boltzgen`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuertes; para uso comercial o integracion en productos cerrados conviene revisar la compatibilidad legal.
- Riesgo de alucinacion aplicable en el sentido de generacion de candidatos no validos biologicamente: no hay garantia de que los disenos funcionen en laboratorio; se recomienda validacion experimental.
- RNA y DNA solo pueden usarse como contexto fijo; no se pueden generar segmentos nuevos de acidos nucleicos.
- Cuando el inverse folding cambia la identidad de un residuo, las coordenadas de la cadena lateral quedan no disponibles hasta una prediccion estructural posterior.
- En rediseno de cadena unica, los scores de interfaz no describen una interfaz real.
- No se reportan datos de sesgos, cobertura idiomatica (no aplica) ni resultados de benchmarks en la informacion disponible.
- Dependencia fuerte de la libreria `ofoldx`, con API propia y sin exportacion documentada a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltzgen-structure-small
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Implementacion OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante inverse folding: https://huggingface.co/oteam/boltzgen-inversefolding
