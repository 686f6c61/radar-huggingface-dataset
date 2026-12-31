# oteam/odesign-ligand-rigid

## Resumen

ODesign es un modelo de diseño de interacciones biomoleculares desarrollado por Valhalla Technology y publicado por el equipo OTeam. Se trata de un modelo de difusión de coordenadas all-atom que genera estructuras tridimensionales de ligandos, proteínas y ácidos nucleicos condicionadas por el contexto de un receptor, seguido de una etapa de asignación de secuencia o elemento químico mediante modelos de inverse folding. La variante `odesign-ligand-rigid` se centra en la generación provisional de coordenadas de ligandos con contexto de receptor rígido y asignación de elementos.

El modelo resuelve el problema del diseño computacional de moléculas que interactúan con una diana biológica conocida: dado un bolsillo de unión (pocket) en una estructura proteica, genera candidatos de ligando con coordenadas ordenadas, elementos predichos, probabilidades por átomo y logits de enlace entre pares de átomos. Es relevante porque aborda el diseño de ligandos de novo dentro del pipeline ODesign, un marco unificado que cubre proteínas, ADN, ARN y ligandos con los mismos pesos de backbone en modo receptor rígido.

La arquitectura emplea un modelo de difusión con Pairformer de 48 bloques, 4 etapas de MSA, 24 bloques de denoiser de tokens y 3 bloques de encoder y decoder de átomos, con un total de 355,717 millones de parámetros para el modelo de generación de coordenadas. El repositorio ocupa 1,4 GB y se distribuye en formato safetensors bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de coordenadas all-atom con asignacion de secuencia o elemento (Pairformer + denoiser de tokens + encoder/decoder de atomos) |
| Parametros totales | 355,717 M (modelo de generacion de coordenadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre estructuras moleculares) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Single Size | 384 |
| Pair Size | 128 |
| Pairformer Blocks | 48 |
| MSA Stages | 4 |
| Token Denoiser Blocks | 24 |
| Atom Encoder Blocks | 3 |
| Atom Decoder Blocks | 3 |
| FLOPs (G) | 1.034 |
| MACs (G) | 0.516 |
| Libreria | ofoldx |
| Tamano del repo | 1.4 GB |

## Arquitectura y entrenamiento

ODesign es un modelo de difusion de coordenadas all-atom disenado para el diseno de interacciones biomoleculares. La arquitectura combina un modulo Pairformer de 48 bloques con 4 etapas de procesamiento de MSA, un denoiser de tokens de 24 bloques y un encoder y decoder de atomos de 3 bloques cada uno. El modelo genera coordenadas atomicas mediante difusion y, en una etapa posterior, asigna secuencias o elementos quimicos usando modelos de inverse folding: ProteinMPNN sin contexto de atomos de ligando, LigandMPNN cuando hay contexto de ligando, OInvFold para la ruta de ADN y gRNAde para la ruta de ARN.

La variante `odesign-ligand-rigid` utiliza la ruta provisional de ligando con OInvFold para la asignacion de elementos. El contexto del receptor permanece fijo (rigido) durante la generacion, a diferencia de la variante `flex` donde el receptor puede moverse. Los detalles completos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la seccion Training Details del paper asociado (arXiv:2510.22304).

## Capacidades

- Generacion de coordenadas atomicas de ligandos condicionada por un bolsillo de union en una estructura proteica.
- Asignacion de elementos quimicos a los atomos generados, con probabilidades por atomo y logits de enlace entre pares de atomos.
- Generacion de multiples candidatos (backbones y secuencias) mediante parametros como `num_backbones` y `num_sequences` con control de semilla.
- Diseno de novo de ligandos sin seleccion explicita de posiciones, generando todos los atomos del tipo de monomero de la ruta.
- Integracion con el pipeline de diseno de ODesign para proteinas, ADN, ARN y ligandos.
- Soporte de contexto de receptor rigido (esta variante) o flexible (variante `odesign-protein-flex`).
- Capacidad de usar el componente de backbone de forma independiente para generacion de coordenadas.
- Compatibilidad con inverse folding alternativo mediante pipelines como `ODesignOInvFoldProteinPipeline` y `ODesignOInvFoldRnaPipeline`.

## Casos de uso

- **Descubrimiento de ligandos de novo en bolsillos proteicos**: dado un archivo `pocket.cif` con la estructura del receptor, el modelo genera candidatos de ligando con coordenadas ordenadas y elementos predichos, adecuado para explorar el espacio quimico de un sitio de union antes de sintesis experimental.
- **Generacion de candidatos para cribado virtual**: el pipeline permite generar multiples ligandos por ejecucion (con control de semilla) que pueden alimentar pipelines de docking y scoring posteriores, reduciendo la dependencia de librerias quimicas preexistentes.
- **Diseno de interacciones biomoleculares en contexto de receptor rigido**: cuando la estructura del receptor es fiable y se asume que no sufre cambios conformacionales relevantes, esta variante evita el coste computacional de modelar la flexibilidad del receptor.
- **Integracion en pipelines de diseno molecular automatizados**: la libreria `ofoldx` expone el modelo como pipeline (`ofoldx.pipeline("design", model="oteam/odesign-ligand-rigid")`), lo que permite encadenarlo con etapas de inverse folding, scoring y filtrado en flujos de trabajo de diseno computacional.
- **Prototipado de nuevas rutas quimicas**: al asignar elementos y logits de enlace por atomo, el modelo sirve para explorar combinaciones de elementos en un bolsillo concreto, aunque los enlaces, cargas formales e identidades de componentes quimicos quedan sin determinar.
- **Investigacion en modelos de difusion aplicados a biologia estructural**: el modelo y su codigo asociado (`ofoldx.models.odesign`) permiten reproducir y extender experimentos de difusion de coordenadas all-atom en diseno de interacciones biomoleculares.
- **Generacion de estructuras candidatas para validacion experimental**: los candidatos generados contienen predicciones de `Structure` canonicas y scores del inverse folder, utiles como punto de partida para validacion in silico o experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. El modelo tiene 355,717 M de parametros en el modelo de generacion de coordenadas y el repositorio ocupa 1,4 GB, lo que sugiere que los pesos en safetensors estan almacenados en precision reducida; la VRAM necesaria para inferencia no se especifica en la informacion proporcionada.
- **GPU recomendadas**: no disponible. No se indican modelos concretos de GPU en la documentacion.
- **Cabe en consumer GPU**: no disponible. No se confirma ni descarta compatibilidad con GPUs de consumo.
- **Opciones de despliegue**: la libreria oficial es `ofoldx` (instalable con `pip install ofoldx`), que expone el modelo mediante `ofoldx.pipeline("design", model="oteam/odesign-ligand-rigid")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponible. Se reportan FLOPs (1.034 G) y MACs (0.516 G) para un forward simple sobre una entrada sintetica pequena, pero no cifras de latencia o throughput en produccion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La model card menciona variantes del mismo marco ODesign que podrian considerarse alternativas funcionales:

| Modelo | Tipo de diseno | Contexto de receptor | Asignacion | Licencia |
|---|---|---|---|---|
| oteam/odesign-ligand-rigid | Ligando (provisional) | Rigido | OInvFold (ligando) | AGPL-3.0 |
| oteam/odesign-protein-flex | Backbone de proteina | Flexible | MPNN | AGPL-3.0 |
| oteam/odesign-protein-rigid | Backbone de proteina | Rigido | MPNN | AGPL-3.0 |
| oteam/odesign-dna-rigid | Acido nucleico (ADN) | Rigido | OInvFold | AGPL-3.0 |
| oteam/odesign-rna-rigid | Acido nucleico (ARN) | Rigido | gRNAde | AGPL-3.0 |

No se dispone de comparativas con modelos externos al marco ODesign en la informacion proporcionada.

## Limitaciones y advertencias

- **Diseno provisional de ligandos**: los candidatos de ligando contienen coordenadas ordenadas, elementos predichos, probabilidades por atomo y logits de enlace, pero los enlaces, cargas formales e identidades de componentes quimicos permanecen sin determinar. No son moleculas quimicamente validadas.
- **Contexto de receptor rigido**: esta variante asume que el receptor no cambia de conformacion; para casos con flexibilidad relevante debe usarse la variante `flex` (disponible para proteinas).
- **Riesgo de alucinacion estructural**: como modelo generativo de difusion, puede producir geometrias o combinaciones de elementos no fisicamente plausibles; se requiere validacion posterior con herramientas de quimica computacional.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft para uso en red y distribucion; debe revisarse antes de uso comercial o en productos propietarios.
- **Dependencia de la libreria `ofoldx`**: el modelo no es autonomo; requiere la libreria oficial y sus dependencias para su ejecucion.
- **Datos de entrenamiento no disponibles**: no se detalla la composicion del dataset, el numero de tokens ni el uso de tecnicas de alineacion, lo que limita la evaluacion de sesgos y cobertura.
- **Sin benchmarks publicados**: no hay resultados de evaluacion en la informacion disponible, por lo que el rendimiento relativo frente a alternativas no puede verificarse.
- **Uso biologico experimental**: los candidatos generados requieren validacion in silico y experimental antes de cualquier aplicacion real en descubrimiento de farmacos.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/odesign-ligand-rigid
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Guia de quimica de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Variante protein-flex: https://huggingface.co/oteam/odesign-protein-flex
- Variante protein-rigid: https://huggingface.co/oteam/odesign-protein-rigid
- Variante dna-rigid: https://huggingface.co/oteam/odesign-dna-rigid
- Variante rna-rigid: https://huggingface.co/oteam/odesign-rna-rigid
