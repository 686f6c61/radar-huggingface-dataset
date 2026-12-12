# oteam/rfdiffusion-inpaint-seq-fold

## Resumen

RFdiffusion (variante inpaint-seq-fold) es una implementación no oficial del modelo de difusión para generación de esqueletos proteicos publicado originalmente en Nature en 2023 por el laboratorio de David Baker. Este checkpoint concreto, `oteam/rfdiffusion-inpaint-seq-fold`, permite el diseño condicionado por pliegue (fold-conditioned inpainting) de estructuras proteicas: dado un motivo estructural y una especificación de plegamiento, genera esqueletos compatibles. La implementación corre a cargo del equipo OFoldX y se distribuye bajo licencia AGPL-3.0.

A diferencia de un modelo de lenguaje, se trata de un modelo de difusión geométrica sobre marcos de residuos proteicos con un denoiser de estilo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes. El muestreador combina difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3). El modelo cuenta con aproximadamente 60,9 millones de parámetros (59,893 M según la model card, con vocabulario de tokens propio de OFoldX) y una arquitectura de 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento.

Es relevante para investigadores en diseño computacional de proteínas que necesiten reproducir o integrar el pipeline de RFdiffusion en Python mediante la librería `ofoldx`, sin depender del repositorio original en Python/C++ de RosettaCommons. El checkpoint genera residuos con identidad desconocida (`UNK`), por lo que requiere un modelo posterior de diseño de secuencia como ProteinMPNN.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión SE(3)-equivariante sobre marcos de residuos proteicos con denoiser tipo RoseTTAFold; 32 bloques principales, 4 extra, 4 de refinamiento |
| Parámetros totales | 60.895.089 (≈60,9 M); 59,893 M según model card con vocabulario OFoldX |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (MSA de 256, pair de 128; no es contexto de texto) |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Timesteps de difusión | 50 |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo invierte un proceso de difusión sobre marcos de residuos proteicos. El denoiser sigue un diseño tipo RoseTTAFold que procesa características de secuencia, MSA (alineamiento múltiple de secuencias, tamaño 256), pares (tamaño 128), plantillas y timestep para condicionar la generación. Las actualizaciones estructurales son SE(3)-equivariantes, y el muestreador acopla difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3). Se emplea self-conditioning a lo largo de los pasos de difusión.

El entrenamiento parte de un fine-tuning de RoseTTAFold sobre estructuras proteicas del PDB, incluyendo monómeros y complejos proteicos. La tarea es recuperar esqueletos proteicos a partir de coordenadas ruidosas con condicionamiento estructural opcional. En esta variante concreta (inpaint-seq-fold) el condicionamiento combina información de secuencia y de pliegue para el relleno (inpainting) de regiones. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia al PDB.

## Capacidades

- Generación de esqueletos proteicos (backbone design) condicionada por especificaciones de contig y motivos estructurales opcionales.
- Inpainting condicionado por pliegue: rellena regiones de una estructura dado un plegamiento objetivo.
- Scaffolding de motivos estructurales (con variantes específicas del proyecto para base, complejo, sitio activo, etc.).
- Condicionamiento por secuencia, MSA, pares y plantillas.
- Generación de residuos con identidad `UNK`, pensada para encadenarse con un modelo de diseño de secuencia (p. ej. ProteinMPNN).
- Diseño de complejos y binders (en las variantes complex del proyecto).
- No soporta tool calling, agentes, razonamiento multi-step textual ni capacidades multilingües: es un modelo geométrico específico de proteínas.

## Casos de uso

- Diseño de novo de esqueletos proteicos: generar estructuras backbone de longitud controlada (p. ej. 100 residuos) mediante `GeneratedSegment`, útil para explorar el espacio conformacional antes de asignar secuencia con ProteinMPNN.
- Scaffolding de motivos funcionales: fijar un sitio activo o un motivo estructural conocido y generar el resto del esqueleto que lo soporta, empleando el condicionamiento por fold.
- Inpainting estructural: completar regiones faltantes o dañadas de una estructura proteica dada una especificación de pliegue, útil en refinamiento de modelos cristalográficos incompletos.
- Diseño de binders y complejos: en las variantes complex del proyecto, generar esqueletos compatibles con una interfaz de unión definida.
- Generación de candidatos para cribado computacional: producir lotes de esqueletos diversos con semilla controlada (`seed`) para posterior filtrado por energía y plegamiento.
- Integración en pipelines de diseño de proteínas en Python: al distribuirse como paquete `ofoldx` instalable con pip, permite incorporar el muestreo de difusión en flujos automatizados de diseño y evaluación.
- Reproducción de experimentos de RFdiffusion: al ser una reimplementación, facilita la comparación de resultados frente al repositorio original de RosettaCommons en entornos Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ≈60,9 M de parámetros y pesos en safetensors, el modelo es de tamaño reducido y probablemente quepa en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con suficiente memoria para el pipeline de difusión (incluidas RTX de gama media) sería candidata, pero no hay datos oficiales.
- Cabe en GPU de consumo: probable por el número de parámetros, no confirmado.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/rfdiffusion-inpaint-seq-fold | ≈60,9 M | MSA 256, pair 128, 50 timesteps | AGPL-3.0 | Hugging Face (ofoldx) |
| RFdiffusion original (RosettaCommons) | No disponible | Igual base metodológica | No disponible | GitHub oficial |
| oteam/rfdiffusion-base | ≈59,892 M | Generación de novo y motif scaffolding | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/rfdiffusion-complex-fold-base | ≈59,893 M | Diseño de complejos condicionado por fold | AGPL-3.0 | Hugging Face (ofoldx) |

Las variantes del propio proyecto OFoldX comparten arquitectura y número de parámetros, diferenciándose en el condicionamiento y el checkpoint. El repositorio original de RosettaCommons es la referencia metodológica, aunque no se dispone de sus cifras de parámetros en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo que publicó RFdiffusion no redactó esta model card ni validó necesariamente esta reimplementación.
- Sesgos: al entrenarse sobre estructuras del PDB, hereda el sesgo de composición y cobertura de dicho repositorio (sobrerrepresentación de ciertas familias proteicas).
- Riesgo de estructuras no realistas: como modelo generativo, puede producir esqueletos no plegables o no funcionales; requiere validación posterior (p. ej. AlphaFold) y diseño de secuencia con ProteinMPNN.
- Identidad de residuos desconocida (`UNK`): el modelo no asigna aminoácidos; su uso directo sin un modelo de secuencia es incompleto.
- Limitaciones de contexto: MSA de 256 y pair de 128; no es un modelo de lenguaje y no procesa texto ni idiomas.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integración en servicios en red requiere revisión legal cuidadosa.
- Fecha de creación del repositorio (2026-12-11) y bajo número de descargas (14): ecosistema joven y poca validación comunitaria.
- Dependencia de la librería `ofoldx`: el uso está acoplado a ese paquete y a su API de placements y pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Paper: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio original: https://github.com/RosettaCommons/RFdiffusion
- Código OFoldX (rfdiffusion): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Proyecto OFoldX: https://ofoldx.valtech.ai/
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base-epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
- PDB: https://www.rcsb.org/
