# oteam/rfdiffusion-complex-fold-base

## Resumen

RFdiffusion (variante complex-fold-base) es un modelo de difusión sobre estructuras proteicas que genera esqueletos (backbones) de proteínas condicionados por especificaciones de contig, motivos estructurales opcionales y una condición de plegamiento. Esta ficha corresponde a la implementación no oficial distribuida por el equipo OFoldX dentro del repositorio `oteam/rfdiffusion-complex-fold-base`, derivada del trabajo original de Watson et al. publicado en Nature en 2023.

El modelo revierte un proceso de difusión sobre marcos de residuos proteicos (frames) utilizando un denoiser con arquitectura tipo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes. El muestreador combina difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3), y admite condicionamiento mediante características de secuencia, MSA, pares, plantillas y timestep.

Con 60.895.089 parámetros totales (según los pesos safetensors) y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a diseño computacional de proteínas, no a generación de texto. Su relevancia radica en que permite diseñar complejos proteicos con plegamiento especificado, una tarea central en biología sintética, diseño de binders y desarrollo de terapias basadas en proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión sobre frames de residuos con denoiser tipo RoseTTAFold y actualizaciones SE(3)-equivariantes |
| Parametros totales | 60.895.089 (aproximadamente 59,893 M según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por tamaño de MSA de 256 y pares de 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de estructura proteica, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Bloques principales | 32 |
| Bloques extra | 4 |
| Bloques de refinamiento | 4 |
| Pasos de difusión | 50 |
| Tamaño de MSA | 256 |
| Tamaño de pares | 128 |
| Librería | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

La arquitectura es un modelo de difusión generativo que opera sobre marcos de residuos proteicos. El denoiser sigue el diseño de RoseTTAFold, con 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento. Las actualizaciones estructurales son SE(3)-equivariantes, lo que garantiza que las predicciones respeten las simetrías de rotación y traslación del espacio tridimensional. El muestreador acopla difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3), y utiliza 50 pasos de difusión. El condicionamiento se realiza mediante características de secuencia, MSA (tamaño 256), pares (tamaño 128), plantillas y timestep.

El entrenamiento parte de un ajuste fino sobre RoseTTAFold, utilizando estructuras proteicas del PDB, incluyendo monómeros y complejos proteicos. El modelo aprende a recuperar esqueletos proteicos a partir de coordenadas ruidosas con condicionamiento estructural opcional, empleando self-conditioning a lo largo de los pasos de difusión. La variante complex-fold-base está específicamente orientada al diseño de complejos condicionado por plegamiento. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de esqueletos proteicos (backbones) a partir de especificaciones de contig.
- Scaffolding de motivos estructurales: permite fijar regiones con estructura conocida y generar el resto.
- Diseño de complejos proteicos condicionado por plegamiento (variante fold-conditioned).
- Difusión sobre traslaciones de C-alfa y rotaciones IGSO(3) con 50 pasos.
- Condicionamiento mediante secuencia, MSA, pares, plantillas y timestep.
- Generación de residuos con identidad desconocida (`UNK`), que requieren un modelo posterior de diseño de secuencia como ProteinMPNN.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües ni de visión, audio o texto.

## Casos de uso

- Diseño de novo de esqueletos proteicos: el modelo genera backbones de longitud especificada (por ejemplo, 100 residuos) mediante una especificación de contig, adecuado para explorar el espacio conformacional de proteínas artificiales.
- Scaffolding de motivos funcionales: fijando un sitio activo o un epítopo conocido, el modelo genera el resto del esqueleto que lo soporta, útil en ingeniería de enzimas y diseño de vacunas.
- Diseño de binders condicionado por plegamiento: la variante complex-fold-base permite generar complejos proteicos donde la topología del compañero de unión está especificada, aplicable al diseño de anticuerpos o péptidos de unión.
- Diseño de complejos proteína-proteína: útil para estudiar interfaces de interacción y proponer variantes estabilizantes en investigación básica.
- Generación de candidatos para cribado computacional: los backbones generados se pasan a ProteinMPNN para asignar secuencias y posteriormente a herramientas de plegamiento como AlphaFold para validación.
- Prototipado en biología sintética: generación rápida de esqueletos candidatos para circuitos genéticos o proteínas de fusión, reduciendo el número de diseños experimentales a sintetizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 60,9 M de parámetros y pesos en safetensors de 0,2 GB, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para el modelo en precisión completa; se recomienda una RTX 3060 o superior para mayor comodidad.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) con su pipeline `design`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-complex-fold-base | 60,9 M | no aplica | Difusión de backbones condicionada por plegamiento | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-complex-base | aproximadamente 59,9 M | no aplica | Diseño de complejos y binders | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-base | aproximadamente 59,9 M | no aplica | Generación de novo y scaffolding de motivos | AGPL-3.0 | Hugging Face (OFoldX) |
| RosettaCommons/RFdiffusion (original) | no disponible | no aplica | Difusión de backbones (implementación oficial) | no disponible en la informacion | GitHub |

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de RFdiffusion no escribió esta ficha ni necesariamente validó esta implementación; los artefactos pertenecen al proyecto OFoldX.
- Los residuos generados tienen identidad desconocida (`UNK`); es obligatorio usar un modelo de diseño de secuencia como ProteinMPNN para obtener secuencias utilizables.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de esqueletos no plegables o inestables: los backbones generados requieren validación con predictores de estructura y, en última instancia, caracterización experimental.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; es necesario revisar su compatibilidad con el uso comercial previsto.
- Dependencia de la librería `ofoldx` y de su ecosistema para la inferencia.
- No se dispone de información sobre sesgos, datos de entrenamiento exactos ni evaluación de rendimiento en benchmarks.
- El condicionamiento por plegamiento puede no generalizar a topologías poco representadas en el PDB.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial de RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
- PDB: https://www.rcsb.org/
