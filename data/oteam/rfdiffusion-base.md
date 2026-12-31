# oteam/rfdiffusion-base

## Resumen

RFdiffusion-base es una implementación no oficial del modelo RFdiffusion, un modelo de difusión SE(3)-equivariante para la generación de *backbones* proteicos (*de novo* y *scaffolding* de motivos). Lo publica el equipo OFoldX (oteam) en Hugging Face bajo el identificador `oteam/rfdiffusion-base`, empaquetado para la librería `ofoldx`, y se basa en el trabajo original de Watson et al. publicado en *Nature* (2023) y en el repositorio oficial RosettaCommons/RFdiffusion.

El modelo revierte un proceso de difusión sobre marcos de residuos proteicos usando un denoiser de estilo RoseTTAFold con actualizaciones estructurales SE(3)-equivariantes, combinando difusión gaussiana de translación sobre Cα con difusión de rotación IGSO(3). Con aproximadamente 60 millones de parámetros, 32 bloques principales, 4 bloques extra y 4 de refinamiento, es una herramienta especializada de diseño estructural, no un modelo de lenguaje: genera coordenadas de esqueleto proteico (residuos con identidad `UNK`) que después requieren un modelo de diseño de secuencia como ProteinMPNN.

Su relevancia radica en que permite diseño de proteínas *de novo*, *scaffolding* de motivos y diseño de complejos/binders con condicionamiento por *hotspots*, tareas de gran interés en biología computacional y diseño de fármacos, con una licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuos proteicos, con denoiser estilo RoseTTAFold |
| Parametros totales | 60.893.745 (metadatos Hub); ~59,892 M según la model card (variante base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre estructuras de hasta ~384 residuos en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de estructura proteica, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`); tamaño del repo 0,5 GB |

Especificaciones adicionales de la model card:

| Parametro | Valor |
|---|---|
| Bloques principales / extra / refinamiento | 32 / 4 / 4 |
| MSA size | 256 |
| Pair size | 128 |
| Timesteps de difusión | 50 |
| FLOPs (forward, entrada sintética) | 0,849 G |
| MACs (forward, entrada sintética) | 0,421 G |
| Pipeline | other |

## Arquitectura y entrenamiento

RFdiffusion es un modelo de difusión denoising sobre marcos de residuos proteicos. El denoiser tiene arquitectura de estilo RoseTTAFold y aplica actualizaciones estructurales SE(3)-equivariantes. El sampler acopla difusión gaussiana de translación sobre las coordenadas Cα con difusión de rotación IGSO(3). La condicionalidad se aporta mediante características de secuencia, MSA, pares, plantillas y timestep.

El modelo se inicializa a partir de pesos de predicción estructural de RoseTTAFold y se afina para diseño condicional de *backbone*. El ruido directo añade ruido gaussiano a las coordenadas Cα y movimiento browniano sobre SO(3) durante `T = 200` timesteps de entrenamiento, con *self-conditioning* estructural en el 50 % de los ejemplos. Los datos de entrenamiento de la variante base son estructuras monoméricas del PDB usado para entrenar RoseTTAFold (como máximo 384 residuos; 20 % incondicional y 80 % *scaffolding* de motivos contiguos). Las variantes afinadas añaden motivos de sitio activo de enzimas, complejos proteicos con condicionamiento por *hotspots* y condicionamiento por estructura secundaria DSSP y adyacencia de bloques.

## Capacidades

- Generación *de novo* de *backbones* proteicos a partir de especificaciones de colocación (*placements*).
- *Scaffolding* de motivos estructurales contiguos (motif scaffolding).
- Condicionamiento por estructura secundaria (DSSP) y adyacencia de bloques en variantes afinadas.
- Diseño de complejos y *binders* con condicionamiento por *hotspots* (variantes `complex-*`).
- *Inpainting* condicionado por secuencia y por fold (variantes `inpaint-seq*`).
- *Scaffolding* de motivos de sitio activo (variante `active-site`).
- Generación de residuos con identidad desconocida (`UNK`), pensada para acoplarse a un modelo de diseño de secuencia como ProteinMPNN.
- No soporta tool calling, agentes, capacidades multilingües ni modos de razonamiento textual: es un modelo específico de estructura proteica.

## Casos de uso

- Diseño *de novo* de proteínas monoméricas: generar *backbones* de una longitud objetivo (por ejemplo, 100 residuos) mediante `RfDiffusionPlacements` y una `GeneratedSegment`, y después asignar secuencia con ProteinMPNN antes de validación estructural.
- *Scaffolding* de motivos funcionales: fijar un motivo estructural conocido (sitio catalítico, epítopo) y generar el resto del esqueleto que lo soporta, útil para ingeniería de enzimas.
- Diseño de *binders* y complejos: usar las variantes `complex-base` o `complex-beta` con condicionamiento por *hotspots* para generar esqueletos de unión a una diana proteica.
- Ingeniería de sitios activos: emplear `rfdiffusion-active-site` para andamiar motivos catalíticos en nuevas arquitecturas y explorar variantes enzimáticas.
- *Inpainting* estructural condicionado: con `inpaint-seq` o `inpaint-seq-fold`, rediseñar regiones de una proteína manteniendo el resto del esqueleto o el fold, útil para estabilización o rediseño de bucles.
- Generación de librerías para cribado: producir lotes de *backbones* diversos con semillas controladas (`seed`) como entrada a pipelines de diseño de secuencia y filtrado computacional (pLDDT, energía, solubilidad).
- Investigación metodológica en difusión estructural: servir como referencia reproducible para comparar samplers, timesteps o condicionamientos dentro del ecosistema `ofoldx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta estimaciones de coste computacional por forward (0,849 GFLOPs y 0,421 GMACs sobre una entrada sintética pequeña), no métricas de calidad de diseño (por ejemplo, éxito de diseño, diversidad o novedad).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~60 M de parámetros en safetensors y un repo de 0,5 GB, el peso en memoria es reducido (del orden de cientos de MB en fp32), pero el coste real depende del sampler de difusión (50 timesteps) y de la longitud del *backbone* generado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de parámetros, el modelo cabe con holgura en GPU de consumo, aunque no se especifica VRAM mínima ni GPU validadas.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación en la documentación disponible.
- Opciones de despliegue: librería `ofoldx` (`pip install ofoldx`) con pipeline `design`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-base | ~60 M | Estructuras de hasta ~384 residuos en entrenamiento | Difusión de *backbone* proteico | AGPL-3.0 | Hugging Face (`ofoldx`) |
| RFdiffusion oficial (RosettaCommons) | No disponible en la información | No disponible | Difusión de *backbone* proteico | No disponible en la información | GitHub RosettaCommons/RFdiffusion |
| oteam/rfdiffusion-complex-base | ~60 M (misma arquitectura) | Igual que base | Diseño de complejos y *binders* | AGPL-3.0 | Hugging Face (`ofoldx`) |
| oteam/rfdiffusion-inpaint-seq | ~60 M (misma arquitectura) | Igual que base | *Inpainting* condicionado por secuencia | AGPL-3.0 | Hugging Face (`ofoldx`) |

Las alternativas dentro del mismo ecosistema `ofoldx` comparten arquitectura y tamaño, y se diferencian por la tarea de condicionamiento (complejos, *inpainting*, sitio activo). No se dispone de datos comparativos de rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de RFdiffusion no escribió esta ficha ni necesariamente respalda esta implementación.
- Los residuos generados tienen identidad `UNK`; el modelo no produce secuencia de aminoácidos y requiere un modelo de diseño de secuencia (por ejemplo, ProteinMPNN) para obtener proteínas completas.
- Riesgo de alucinación estructural: como modelo generativo, puede producir *backbones* no plegables o no físicos; se requiere validación posterior (predicción de estructura, filtros energéticos).
- Sesgos de datos: entrenado con estructuras del PDB usado para RoseTTAFold, con sesgo hacia pliegues y familias sobrerrepresentadas en el PDB; la generalización a arquitecturas novedosas no está garantizada.
- Límite de longitud: el entrenamiento base usa estructuras de como máximo 384 residuos, lo que condiciona la fiabilidad en proteínas más largas.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede restringir el uso comercial cerrado; revisar implicaciones antes de integrarlo en productos propietarios.
- Dependencia de la librería `ofoldx` y de su API (`RfDiffusionPlacements`, `GeneratedSegment`); no hay formatos alternativos documentados.
- No se han publicado métricas de calidad ni benchmarks en la información disponible, por lo que no es posible evaluar su rendimiento frente al RFdiffusion oficial sin pruebas propias.
- Advertencia de la model card: el contenido citado proviene de datos del autor y debe tratarse como referencia, no como instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion-base
- Variante `rfdiffusion-base-epoch8`: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante `rfdiffusion-complex-base`: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante `rfdiffusion-complex-beta`: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante `rfdiffusion-complex-fold-base`: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante `rfdiffusion-inpaint-seq`: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante `rfdiffusion-inpaint-seq-fold`: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante `rfdiffusion-active-site`: https://huggingface.co/oteam/rfdiffusion-active-site
- Código de la implementación (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Librería `ofoldx`: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial de RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
