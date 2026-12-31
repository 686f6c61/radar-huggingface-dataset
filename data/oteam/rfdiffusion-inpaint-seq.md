# oteam/rfdiffusion-inpaint-seq

## Resumen

RFdiffusion (variante `inpaint-seq`, publicada por el equipo OFoldX como `oteam/rfdiffusion-inpaint-seq`) es una implementación no oficial del modelo de difusión para diseño de esqueletos de proteínas descrito en el artículo *De novo design of protein structure and function with RFdiffusion* (Watson et al., Nature 2023). El modelo genera y reconstruye estructuras de proteínas condicionadas por especificaciones de colocación y motivos estructurales, aplicando difusión sobre marcos de residuos con un denoiser estilo RoseTTAFold y actualizaciones SE(3)-equivariantes.

Esta variante concreta corresponde al checkpoint `InpaintSeq_ckpt.pt`, orientada a *inpainting* condicionado por secuencia: reconstruye las regiones del esqueleto proteico que faltan manteniendo fijas las posiciones y la identidad de secuencia conocidas. Es relevante para flujos de diseño de proteínas que combinan generación de esqueleto y asignación de secuencia (por ejemplo, con ProteinMPNN), y para escenarios de *scaffolding* donde parte de la estructura y su secuencia deben conservarse.

La implementación pertenece a OFoldX y se distribuye en formato `safetensors` bajo librería `ofoldx`, con unos 60,9 millones de parámetros y un repo de 0,5 GB. No es un modelo de lenguaje: no procesa texto ni idiomas, y su salida son coordenadas de esqueleto con residuos de identidad desconocida (`UNK`) que requieren un modelo de diseño de secuencia posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuos proteicos, con denoiser estilo RoseTTAFold |
| Parametros totales | ~60,89 M (60.894.129 según metadatos del Hub; 59,892 M según la tabla de especificación del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de tokens; entrenado con estructuras de hasta 384 residuos (modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entrada/salida estructural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura declarados por el autor: 32 bloques principales (*main blocks*), 4 bloques extra y 4 bloques de refinamiento; tamaño de MSA 256, tamaño de pares (*pair*) 128 y 50 pasos de difusión. Estimación de cómputo por forward: 0,849 GFLOPs y 0,421 GMACs sobre la entrada sintética pequeña del ejemplo de la API.

## Arquitectura y entrenamiento

RFdiffusion invierte un proceso de difusión sobre marcos de residuos proteicos. El *sampler* combina difusión gaussiana en la traslación de los carbonos alfa (Cα) con difusión de rotación sobre IGSO(3). El denoiser tiene arquitectura estilo RoseTTAFold y aplica actualizaciones estructurales SE(3)-equivariantes. Las características de entrada incluyen secuencia, MSA, pares, plantillas y el paso temporal (*timestep*), que actúan como condicionamiento específico del modelo.

El modelo se inicializa a partir de pesos de predicción de estructura de RoseTTAFold y se afina para diseño condicional de esqueleto. En el entrenamiento se añade ruido gaussiano a las coordenadas Cα y movimiento browniano sobre SO(3) durante T = 200 pasos de entrenamiento, con *self-conditioning* estructural en el 50 % de los ejemplos. El modelo base se entrenó con monómeros del conjunto PDB usado para RoseTTAFold (como máximo 384 residuos; 20 % incondicional y 80 % *motif scaffolding* contiguo). Las variantes afinadas añaden motivos de sitio activo enzimático, complejos proteicos con condicionamiento por *hotspots* y condicionamiento por estructura secundaria DSSP y adyacencia de bloques.

La variante `inpaint-seq` está orientada a reconstrucción condicionada por secuencia: fija las regiones conocidas (estructura y secuencia) y difunde únicamente las zonas a completar. La información disponible no detalla la composición exacta del dataset de afinado para esta variante ni si se empleó RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Generación *de novo* de esqueletos de proteínas a partir de especificaciones de colocación (*placements*).
- *Inpainting* de esqueleto condicionado por secuencia: reconstruye regiones faltantes preservando residuos conocidos.
- *Motif scaffolding*: incorporación de motivos estructurales definidos dentro de un esqueleto generado.
- Condicionamiento por plantillas, MSA y pares, además del paso de difusión.
- Salida de coordenadas de esqueleto con residuos marcados como `UNK`, pensada para encadenarse a un modelo de diseño de secuencia como ProteinMPNN.
- Control reproducible mediante semilla (`seed`) en el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- **Diseño *de novo* de binders y proteínas monoméricas**: definir un `placement` con un segmento generado (por ejemplo, 100 residuos) y ejecutar el pipeline de diseño para obtener esqueletos candidatos que después se secuencian con ProteinMPNN y se validan con predicción de estructura.
- **Reconstrucción de bucles o regiones faltantes en estructuras cristalográficas**: usar el modo *inpainting* condicionado por secuencia para completar zonas con densidad electrónica ausente manteniendo fijas las coordenadas y secuencias resueltas.
- **Ingeniería de proteínas con regiones conservadas**: conservar un dominio funcional o epítopo conocido (estructura y secuencia fijas) y rediseñar el resto del esqueleto para mejorar estabilidad o solubilidad.
- **Scaffolding de motivos catalíticos**: incorporar un motivo de sitio activo (variante relacionada `rfdiffusion-active-site`) o un motivo estructural en un esqueleto generado, útil en diseño de enzimas.
- **Generación de candidatos para cribado experimental**: producir lotes de esqueletos diversos con semillas distintas para priorizar candidatos en un pipeline de expresión y ensayo in vitro.
- **Punto de partida para diseño de complejos y binders**: combinado con las variantes `complex-base` o `complex-fold-base` del mismo repositorio para condicionar por *hotspots* o por pliegue objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~60,9 M de parámetros en `safetensors`, el peso del modelo ocupa del orden de cientos de MB en precisión completa, pero el consumo real depende del tamaño de la proteína, del tamaño de MSA (256) y de los 50 pasos de difusión.
- GPU recomendadas: no disponible. Por el perfil de cómputo declarado (0,849 GFLOPs por forward sobre entrada sintética pequeña), el modelo es ligero en parámetros, pero el coste escalable está en la longitud de la proteína y el número de pasos.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repo (0,5 GB) sugiere que el peso cabe holgadamente en GPUs de consumo, aunque no se especifica VRAM mínima.
- Opciones de despliegue: el modelo depende de la librería `ofoldx` (`pip install ofoldx`) y se invoca mediante `ofoldx.pipeline("design", model=...)`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / longitud | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oteam/rfdiffusion-inpaint-seq` | ~60,9 M | Hasta 384 residuos (base) | Inpainting de esqueleto condicionado por secuencia | AGPL-3.0 | Hugging Face (repo `oteam`) |
| `oteam/rfdiffusion-base` | ~60,9 M | Hasta 384 residuos | Generación *de novo* y *motif scaffolding* | AGPL-3.0 | Hugging Face |
| `oteam/rfdiffusion-complex-base` | ~60,9 M | No disponible | Diseño de complejos y binders | AGPL-3.0 | Hugging Face |
| `oteam/rfdiffusion-active-site` | ~60,9 M | No disponible | Scaffolding de sitio activo | AGPL-3.0 | Hugging Face |
| RFdiffusion oficial (RosettaCommons) | No disponible | No disponible | Diseño de esqueleto | No disponible en la información | GitHub `RosettaCommons/RFdiffusion` |

Las variantes del repositorio OFoldX comparten arquitectura y número de parámetros, diferenciándose por el checkpoint de afinado y el tipo de condicionamiento. No se dispone de datos comparativos de rendimiento con otros modelos de diseño de proteínas.

## Limitaciones y advertencias

- Implementación **no oficial**: el equipo que desarrolló RFdiffusion no escribió esta model card; la mantiene el equipo OFoldX. Conviene contrastar resultados con el repositorio oficial `RosettaCommons/RFdiffusion`.
- Los residuos generados tienen identidad desconocida (`UNK`): es obligatorio un paso posterior de diseño de secuencia (por ejemplo, ProteinMPNN) antes de obtener secuencias utilizables.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y distribución de código; puede ser restrictiva para integración en productos propietarios.
- Riesgo de alucinación estructural: los esqueletos generados pueden ser no plegables o inestables; es necesario validarlos con predicción de estructura y, en última instancia, experimentalmente.
- Sesgos del dataset: entrenado con estructuras del PDB usado para RoseTTAFold, con sesgo hacia proteínas bien representadas en el PDB y límite de 384 residuos en el modelo base.
- Longitud máxima: no se especifica soporte para proteínas de más de 384 residuos en esta variante.
- No soporta texto ni idiomas: no debe usarse como modelo de lenguaje.
- No se dispone de información sobre cuantización, VRAM mínima ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Repositorio de código OFoldX (RFdiffusion): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Librería OFoldX: https://ofoldx.valtech.ai/
- Artículo original (Nature): https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial de RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Variantes relacionadas: https://huggingface.co/oteam/rfdiffusion-base · https://huggingface.co/oteam/rfdiffusion-base-epoch8 · https://huggingface.co/oteam/rfdiffusion-complex-base · https://huggingface.co/oteam/rfdiffusion-complex-beta · https://huggingface.co/oteam/rfdiffusion-complex-fold-base · https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold · https://huggingface.co/oteam/rfdiffusion-active-site
