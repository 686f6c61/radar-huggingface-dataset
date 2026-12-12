# oteam/rfdiffusion-base

## Resumen

RFdiffusion es un modelo de difusión sobre estructuras de proteínas disenado para la generación de novo de esqueletos proteicos (backbones) y el andamiaje de motivos estructurales. Esta ficha corresponde a `oteam/rfdiffusion-base`, una implementación no oficial publicada por el equipo OFoldX (OTeam-AI4S) del trabajo original de Watson et al. (Nature, 2023) desarrollado en el laboratorio de David Baker. El modelo resuelve el problema de diseñar estructuras proteicas nuevas condicionadas por especificaciones de contig y motivos estructurales opcionales.

La arquitectura es un denoiser estilo RoseTTAFold con actualizaciones estructurales SE(3)-equivariantes, que combina difusión gaussiana sobre traslaciones de C-alpha con difusión rotacional IGSO(3). El checkpoint base contiene 60.893.745 parámetros (59,892 M según la model card) repartidos en 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, con tamaños de MSA de 256 y de pares de 128, y 50 pasos de difusión.

Es relevante porque permite generar esqueletos proteicos sin identidad de secuencia (residuos `UNK`), que después se asignan con modelos de diseño de secuencia como ProteinMPNN. Esta implementación requiere la librería `ofoldx` y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser estilo RoseTTAFold con difusión SE(3)-equivariante sobre frames de residuos |
| Parametros totales | 60.893.745 (59,892 M según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionada por tamaño de MSA 256 y pares 128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RFdiffusion invierte un proceso de difusión sobre frames de residuos proteicos. El denoiser sigue un diseño tipo RoseTTAFold con 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, y aplica actualizaciones estructurales SE(3)-equivariantes. El muestreador acopla difusión gaussiana sobre traslaciones de C-alpha con difusión rotacional IGSO(3). Las características de secuencia, MSA, pares, plantilla y paso de difusión (timestep) proporcionan el condicionamiento específico del modelo. El proceso de difusión emplea 50 pasos y self-conditioning entre pasos.

El modelo se afina (fine-tuning) a partir de RoseTTAFold usando estructuras proteicas del PDB, incluyendo monómeros y complejos proteicos. La tarea de entrenamiento consiste en recuperar esqueletos proteicos a partir de coordenadas ruidosas con condicionamiento estructural opcional. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni indica si se empleó RLHF o DPO (no aplica en este dominio).

## Capacidades

- Generación de novo de esqueletos proteicos a partir de especificaciones de contig (por ejemplo, segmentos generados de longitud fija).
- Andamiaje de motivos estructurales (motif scaffolding) preservando geometrías locales.
- Condicionamiento por secuencia, MSA, pares y plantilla estructural.
- Difusión rotacional IGSO(3) además de traslación de C-alpha, lo que permite generar orientaciones de residuos coherentes.
- Salida de residuos con identidad desconocida (`UNK`), pensada para encadenarse con modelos de diseño de secuencia como ProteinMPNN.
- Variantes específicas para complejos, binders, inpainting condicionado por secuencia o fold, y andamiaje de sitios activos (publicadas como checkpoints separados).
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- Diseño de novo de proteínas monoméricas: se especifica una longitud de contig (por ejemplo, 100 residuos) y el modelo genera un esqueleto compatible, que luego se secuencia con ProteinMPNN y se valida con AlphaFold.
- Andamiaje de motivos funcionales: se fija un motivo estructural conocido (sitio activo, epítopo) y el modelo genera el resto del esqueleto alrededor, útil para trasplantar funciones a andamios nuevos.
- Diseño de binders proteicos: usando la variante `rfdiffusion-complex-base`, se condiciona la generación a una diana y se obtienen esqueletos candidatos de unión para cribado posterior.
- Inpainting condicionado por secuencia: la variante `rfdiffusion-inpaint-seq` permite completar regiones de una estructura dada manteniendo la secuencia especificada, útil para rediseño parcial.
- Andamiaje de sitios activos: la variante `rfdiffusion-active-site` está orientada a generar esqueletos que soporten motivos catalíticos concretos en enzimas de diseño.
- Diseño condicionado por fold: la variante `rfdiffusion-complex-fold-base` permite generar esqueletos que adopten un plegamiento diana, útil en pipelines de diseño inverso.
- Generación de librerías de candidatos para cribado experimental: al ser un modelo generativo, produce múltiples esqueletos por semilla, alimentando pipelines de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 60,9 M de parámetros el peso en precisión completa ocupa aproximadamente 0,24 GB, aunque el consumo real depende del tamaño de MSA, pares y del número de pasos de difusión.
- GPU recomendadas: no disponible de forma explícita; por tamaño de parámetros, una GPU consumer con 8-16 GB de VRAM debería ser suficiente, aunque no se confirma en la documentación.
- Cabe en GPU consumer: probablemente sí, dado el reducido número de parámetros, pero no está confirmado.
- Opciones de despliegue: la model card indica exclusivamente la librería `ofoldx` (`pip install ofoldx`) con el pipeline `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/rfdiffusion-base | 60,9 M | MSA 256, pares 128, 50 pasos de difusión | AGPL-3.0 | Hugging Face (ofoldx) |
| RFdiffusion oficial (RosettaCommons) | No disponible en la información | Mismo planteamiento (implementación original) | No disponible en la información | GitHub RosettaCommons |
| ProteinMPNN | No disponible en la información | Diseño de secuencia sobre esqueleto fijo | No disponible en la información | Repositorio original |
| AlphaFold | No disponible en la información | Predicción de estructura desde secuencia | No disponible en la información | Repositorio original |

Nota: ProteinMPNN y AlphaFold no son alternativas directas (resuelven tareas complementarias de diseño de secuencia y predicción de estructura), pero se incluyen por formar parte del pipeline habitual con RFdiffusion. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que es una implementación no oficial del trabajo de Watson et al. y que el equipo original no escribió la tarjeta; los resultados pueden diferir del repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de servicios basados en el modelo; conviene revisar con asesoría legal antes de producción.
- Salida con identidad `UNK`: el modelo no asigna secuencia de aminoácidos; requiere un paso posterior con ProteinMPNN u otro modelo de diseño de secuencia.
- Dependencia de la librería `ofoldx`: no se distribuyen pesos en formatos estándar alternativos (GGUF, etc.) y el uso queda ligado al ecosistema OFoldX.
- Riesgo de esqueletos no plegables o no funcionales: como todo modelo generativo de estructuras, requiere validación con predictores (AlphaFold, RoseTTAFold) y cribado experimental.
- Idiomas: no aplica; el modelo no procesa texto.
- Sesgos: no documentados en la información disponible; el sesgo vendría del PDB, que está sesgado hacia familias proteicas sobrerrepresentadas.
- No se documentan límites de longitud máxima de contig ni de número de motivos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion-base
- Variante epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
- Código OFoldX (modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentación OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- PDB: https://www.rcsb.org/
