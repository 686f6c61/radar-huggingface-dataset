# oteam/odesign-dna-rigid

## Resumen

ODesign es un modelo de difusión de coordenadas atomísticas disenado para el diseno de interacciones biomoleculares. Lo desarrolla el equipo Valhalla / OTeam (Instituto de Diseno Molecular con IA) y se publica bajo el identificador `oteam/odesign-dna-rigid`, una de las variantes del modelo que genera acidos nucleicos (ADN) en el contexto de un receptor rigido. El modelo parte de una representacion estructural y genera coordenadas atomicas mediante difusion, a las que despues se asignan secuencias o elementos mediante modelos de inverse folding.

La relevancia de esta variante concreta es que cubre la ruta de diseno de ADN dentro de una familia unificada de modelos de diseno biomolecular (proteinas, ARN, ADN y ligandos) que comparten los mismos pesos de generacion de backbone con contexto de receptor rigido. El articulo asociado, "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304), describe el marco general. El modelo tiene 355,717 millones de parametros en su componente de generacion de coordenadas y se distribuye como safetensors a traves de la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomistica de coordenadas (all-atom diffusion) con Pairformer y bloques denoiser de tokens y atomos |
| Parametros totales | 355,717 M (componente de generacion de coordenadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo estructural biomolecular) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusion atomistica para el diseno de interacciones biomoleculares. La configuracion publicada indica un tamano de representacion simple de 384, tamano de par de 128, 48 bloques Pairformer, 4 etapas de MSA, 24 bloques denoiser de tokens y 3 bloques de encoder y decoder de atomos. El proceso genera coordenadas mediante difusion y, en una segunda fase, asigna secuencias o elementos con modelos de inverse folding: ProteinMPNN (sin contexto de atomos de ligando) o LigandMPNN (con contexto de ligando) para proteinas, OInvFold para ADN, gRNAde para ARN y ligand OInvFold para la ruta provisional de ligandos.

El entrenamiento combina objetivos de denoising de coordenadas con objetivos auxiliares de reconstruccion de enlaces y distancias. Los datos de entrenamiento provienen de estructuras cristalinas del PDB publicadas antes del 30 de septiembre de 2021. La variante `odesign-dna-rigid` comparte los pesos de backbone con contexto de receptor rigido con las variantes de ARN y ligando, diferenciandose en la tuberia de asignacion de secuencia (OInvFold para ADN).

## Capacidades

- Generacion de coordenadas atomicas de acidos nucleicos (ADN) mediante difusion en el contexto de un receptor rigido.
- Diseno de novo de polimeros cuando se proporciona una `PolymerSequence` con residuos desconocidos.
- Diseno condicionado a una estructura existente, con seleccion de posiciones mediante `PositionSelection` (por ejemplo, disenar sobre una cadena concreta de un complejo).
- Asignacion de secuencia mediante OInvFold para la ruta de ADN.
- Generacion de multiples backbones y secuencias candidatas por ejecucion (`num_backbones`, `num_sequences`).
- Soporte de contexto de receptor rigido (fijo) frente a variantes flexibles en otros miembros de la familia.
- Integracion con la libreria `ofoldx` para lectura de estructuras (CIF) y ejecucion por pipeline.
- No dispone de capacidades de texto, vision, audio, tool calling ni agentes; es un modelo especializado en estructura biomolecular.

## Casos de uso

- Diseno de acidos nucleicos que interactuan con una proteina receptora: el modelo genera coordenadas de ADN en el contexto de un receptor rigido, util para explorar motivos de union en complejos proteina-ADN.
- Diseno de novo de polimeros de ADN: proporcionando una `PolymerSequence` con residuos desconocidos se obtienen candidatos estructurales que despues se secuencian con OInvFold.
- Generacion de multiples candidatos para cribado computacional: con `num_backbones` y `num_sequences` se producen lotes de estructuras y secuencias para priorizar experimentalmente.
- Diseno condicionado a una region concreta de un complejo: mediante `PositionSelection` se restringe la generacion a cadenas o posiciones de interes, manteniendo fijo el resto del receptor.
- Integracion en pipelines de diseno biomolecular: la libreria `ofoldx` permite encadenar generacion de backbone y asignacion de secuencia en un flujo reproducible con semilla (`seed`).
- Investigacion en interacciones biomoleculares: el modelo sirve como componente de generacion de coordenadas dentro de estudios sobre diseno de acidos nucleicos y su acoplamiento a proteinas.
- Reutilizacion del componente de backbone: la model card indica que el componente de backbone puede usarse de forma independiente para generacion de coordenadas, lo que permite integrarlo en flujos propios de diseno estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,5 GB en disco; el componente de generacion de coordenadas tiene 355,717 M de parametros, por lo que la inferencia requiere GPU con memoria suficiente para el modelo y las estructuras de difusion.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; por el tamano del modelo se espera necesario el uso de GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente memoria, aunque no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria oficial `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/odesign-dna-rigid | 355,717 M (generacion de coordenadas) | no disponible | Diseno de ADN con receptor rigido | AGPL-3.0 | Hugging Face |
| oteam/odesign-rna-rigid | mismos pesos de backbone | no disponible | Diseno de ARN con receptor rigido | AGPL-3.0 | Hugging Face |
| oteam/odesign-protein-rigid | mismos pesos de backbone | no disponible | Diseno de proteinas con receptor rigido | AGPL-3.0 | Hugging Face |
| oteam/odesign-protein-flex | mismos pesos de backbone | no disponible | Diseno de proteinas con receptor flexible | AGPL-3.0 | Hugging Face |
| oteam/odesign-ligand-rigid | mismos pesos de backbone | no disponible | Diseno provisional de ligandos | AGPL-3.0 | Hugging Face |

Las alternativas mas directamente comparables son las otras variantes de la misma familia ODesign, que comparten pesos de generacion de backbone con contexto rigido y se diferencian en la tuberia de asignacion de secuencia o elementos (OInvFold, gRNAde, MPNN). No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de diseno de acidos nucleicos.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial y la distribucion de obras derivadas requieren cumplir con los terminos de la licencia, incluida la publicacion del codigo fuente modificado.
- La variante de ADN utiliza un receptor rigido; no modela la flexibilidad del receptor, lo que puede limitar la calidad en complejos con cambios conformacionales relevantes.
- La ruta de ligandos se describe como provisional y sus candidatos no tienen enlaces, cargas formales ni identidades de componentes quimicos determinados; no debe tratarse como diseno quimico final.
- El modelo se entrena con estructuras del PDB anteriores al 30 de septiembre de 2021, por lo que puede tener sesgos hacia la composicion y tipos de estructuras presentes en ese corte.
- Riesgo de alucinacion estructural: las coordenadas generadas son predicciones de difusion y requieren validacion experimental o computacional posterior.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento cuantitativo frente a alternativas no puede evaluarse con los datos proporcionados.
- El uso requiere la libreria `ofoldx` y familiaridad con estructuras CIF y la API de pipelines; no es un modelo de proposito general.
- No se especifican requisitos de hardware, cuantizacion ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/odesign-dna-rigid
- Articulo: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Guia de quimica: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Guia de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Variante de proteinas flexible: https://huggingface.co/oteam/odesign-protein-flex
- Variante de proteinas rigida: https://huggingface.co/oteam/odesign-protein-rigid
- Variante de ARN rigida: https://huggingface.co/oteam/odesign-rna-rigid
- Variante de ligandos rigida: https://huggingface.co/oteam/odesign-ligand-rigid
- PDB: https://www.rcsb.org/
