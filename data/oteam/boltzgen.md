# oteam/boltzgen

## Resumen

BoltzGen es un modelo de difusión atomística completa (*all-atom*) para el diseño de binders biomoleculares (proteinas y peptidos) mediante generación conjunta de secuencia y estructura, con rediseño opcional de secuencia y evaluación basada en refolding. Ha sido desarrollado por Hannes Stark, Felix Faltings y colaboradores (MIT, entre otros), y esta ficha corresponde a la implementación no oficial publicada por el equipo OFoldX en Hugging Face bajo el identificador `oteam/boltzgen`.

La arquitectura combina un Pairformer con reciclaje que integra características de átomos, tokens, MSA, plantillas, contactos, sitio de unión y estructura secundaria, seguido de un denoiser EDM que genera simultáneamente secuencia y coordenadas atómicas. Un modelo separado de *inverse folding* (BoltzIF) puede rediseñar la secuencia sobre el backbone generado. El modelo principal tiene 482,2 millones de parámetros, con variantes más pequeñas de 136,9 M y un módulo de inverse folding de 3,07 M.

Su relevancia radica en que unifica en un único pipeline la generación de estructura y secuencia para diseño de binders, algo que tradicionalmente requería combinar generadores de backbone con modelos de inverse folding independientes. Se publica con licencia AGPL-3.0 y depende de la librería `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión atomística con Pairformer reciclado + denoiser EDM; inverse folding basado en graph encoder/decoder |
| Parametros totales | 482,213 M (Diverse/Adherence); 136,886 M (Structure-trained small); 3,069 M (Inverse folding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre estructuras biomoleculares) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusión de biomoléculas de tipo *all-atom*. Un Pairformer con reciclaje combina características de átomos, tokens, MSA, plantillas, contactos, sitio de unión y estructura secundaria antes de que un denoiser EDM genere de forma conjunta la secuencia y las coordenadas atómicas. Adicionalmente, un modelo de inverse folding independiente (BoltzIF) permite rediseñar la secuencia sobre el backbone generado. La variante principal (Diverse/Adherence) usa 64 bloques Pairformer y 4 bloques MSA con 24 bloques de tokens; la variante *Structure-trained small* reduce a 12 Miniformer y 3 bloques MSA con 8 bloques de tokens; el módulo de inverse folding emplea 6 bloques de graph encoder con 30 vecinos y 3 bloques de graph decoder.

El entrenamiento utiliza estructuras experimentales del Protein Data Bank y estructuras predichas de AlphaFold DB y Boltz-1, incluyendo sistemas proteína-ligando, ARN y proteína-ADN. El diseñador de estructura aprende a eliminar ruido de estructuras recortadas con regiones de diseño muestreadas e información de condicionamiento, mientras que el modelo de inverse folding aprende a asignar secuencias condicionadas a estructuras moleculares. No se dispone de información sobre número total de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Generación conjunta de secuencia y estructura para diseño de binders de proteínas y péptidos.
- Protocolos específicos: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Inverse folding opcional con BoltzIF o SolubleMPNN (por defecto SolubleMPNN, salvo en `protein-small_molecule` que usa BoltzIF).
- Evaluación de candidatos mediante refolding y ranking con selección por diversidad.
- Operaciones parciales independientes: `design_backbones()` para generación conjunta y `inverse_fold()` para rediseño sin evaluación.
- Condicionamiento con ARN y ADN como contexto fijo (no generables como segmentos).
- Soporte de múltiples candidatos por ejecución (`num_candidates`) con semilla configurable.
- No dispone de capacidades de lenguaje natural, tool calling ni agentes; es un modelo específicamente biológico.

## Casos de uso

- Diseño de binders proteicos contra una diana: usando el protocolo `protein-anything` sobre una estructura en formato CIF, se generan candidatos con secuencia y estructura coordinadas y se selecciona el mejor mediante ranking y refolding.
- Diseño de péptidos bioactivos: el protocolo `peptide-anything` permite generar péptidos con longitud controlada (`total_len`) frente a una diana definida, útil en desarrollo de fármacos peptídicos.
- Diseño de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` permiten generar candidatos con las restricciones estructurales propias de estas arquitecturas.
- Rediseño de secuencia sobre un backbone existente: `inverse_fold()` permite optimizar la secuencia de una estructura dada sin volver a generar el esqueleto, útil para humanización o mejora de solubilidad.
- Diseño de binders proteína-molécula pequeña: el protocolo `protein-small_molecule` con BoltzIF como inverse folder por defecto está orientado a interfaces con ligandos.
- Cribado computacional de candidatos: la evaluación por refolding y el ranking con selección por diversidad permiten priorizar experimentalmente un subconjunto de candidatos antes de validación en laboratorio.
- Integración en pipelines de diseño de proteínas: las operaciones parciales (`design_backbones`, `inverse_fold`) permiten construir flujos personalizados sin la evaluación completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 8,9 GB, lo que refleja los pesos en safetensors de las variantes publicadas.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos (482,2 M en la variante principal) sugiere que podría ejecutarse en GPU de gama alta de consumo, pero no hay confirmación en la documentación.
- Opciones de despliegue: la librería oficial es `ofoldx` (`pip install ofoldx`), que expone el pipeline `ofoldx.pipeline("design", model="oteam/boltzgen")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoltzGen (oteam/boltzgen) | 482,2 M (principal); 136,9 M (small); 3,07 M (IF) | No aplica | Difusión all-atom + inverse folding | AGPL-3.0 | Hugging Face (implementación no oficial OFoldX) |
| BoltzGen official (HannesStark/boltzgen) | No disponible | No aplica | Implementación oficial del paper | No disponible | GitHub |
| oteam/boltzgen-diverse | 482,2 M | No aplica | Variante generador de estructura diverso | AGPL-3.0 | Hugging Face |
| oteam/boltzgen-adherence | 482,2 M | No aplica | Variante generador de estructura con adherencia | AGPL-3.0 | Hugging Face |

## Limitaciones y advertencias

- Implementación no oficial: el equipo OFoldX escribió esta model card; el equipo original de BoltzGen no la ha revisado.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos cerrados requiere evaluación legal cuidadosa.
- ARN y ADN solo pueden usarse como contexto fijo, no como segmentos generables.
- Cuando el inverse folding cambia la identidad de un residuo, las coordenadas de la cadena lateral no están disponibles hasta una predicción estructural posterior.
- En rediseño de cadena única, las puntuaciones de interfaz no describen una interfaz real.
- El cribado utiliza los átomos presentes en cada estructura; estructuras incompletas pueden afectar a la evaluación.
- Riesgo de sesgo hacia las distribuciones del PDB y de AlphaFold DB/Boltz-1 usadas en entrenamiento.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento relativo frente a alternativas no puede verificarse con datos.
- Dependencia obligatoria de la librería `ofoldx`; no hay formatos alternativos de despliegue documentados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltzgen
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante structure small: https://huggingface.co/oteam/boltzgen-structure-small
- Módulo inverse folding: https://huggingface.co/oteam/boltzgen-inversefolding
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Librería ofoldx: https://ofoldx.valtech.ai/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
