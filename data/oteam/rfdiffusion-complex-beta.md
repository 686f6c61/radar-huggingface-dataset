# oteam/rfdiffusion-complex-beta

## Resumen

RFdiffusion (variante complex-beta) es un modelo de difusión para la generación de esqueletos proteicos (*protein backbone generation*), implementado por el equipo OFoldX como una reimplementación no oficial del trabajo original de Watson et al. publicado en *Nature* (2023). Este checkpoint concreto, `oteam/rfdiffusion-complex-beta`, corresponde a la variante `Complex_beta_ckpt.pt` del repositorio original y está especializado en el diseño de binders con topología diversa y rica en láminas beta, orientado a problemas de diseño de complejos proteína-proteína.

El modelo revierte un proceso de difusión sobre marcos de residuos proteicos (*residue frames*) empleando un denoiser con arquitectura tipo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes. El muestreador combina difusión gaussiana sobre traslaciones de C-alfa con difusión rotacional IGSO(3). Con aproximadamente 60,9 millones de parámetros, es un modelo compacto cuyo coste computacional reside principalmente en el proceso iterativo de difusión (50 pasos) y en la gestión de las features de condicionamiento (MSA, pares, plantillas).

La relevancia de esta variante radica en su especialización: frente al checkpoint base, el modelo complex-beta está ajustado para generar topologías beta diversas, lo que resulta útil en el diseño de binders donde las soluciones convencionales tienden a colapsar en un espacio conformacional limitado. Es una pieza dentro de un ecosistema más amplio de variantes (base, complex-base, inpaint-seq, active-site, entre otras) que cubren distintos regímenes de diseño proteico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuos, con denoiser tipo RoseTTAFold (32 bloques principales, 4 extra, 4 de refinamiento) |
| Parametros totales | 60.894.129 (según safetensors); ~59,892 M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (MSA de 256, pares de 128; no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Pasos de difusión | 50 |
| Libreria | ofoldx |
| Pipeline | other (diseño de estructura proteica) |

## Arquitectura y entrenamiento

RFdiffusion opera mediante un proceso de difusión inversa sobre marcos de residuos proteicos. El denoiser sigue una arquitectura inspirada en RoseTTAFold con 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, procesando features de secuencia, MSA (tamaño 256), pares (tamaño 128), plantillas y timestep. Las actualizaciones estructurales son SE(3)-equivariantes, y el muestreador acopla difusión gaussiana sobre traslaciones de C-alfa con difusión rotacional IGSO(3). El modelo emplea *self-conditioning* a lo largo de los pasos de difusión.

El modelo se obtiene por *fine-tuning* a partir de RoseTTAFold sobre estructuras proteicas del PDB, incluyendo monómeros y complejos proteína-proteína. La variante complex-beta está específicamente ajustada para generar topologías diversas ricas en láminas beta, lo que la diferencia del checkpoint complex-base. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Generación *de novo* de esqueletos proteicos a partir de especificaciones de contig y motivos estructurales opcionales.
- Diseño de complejos proteína-proteína y binders con topología beta diversa.
- *Motif scaffolding*: incorporación de motivos estructurales conocidos dentro de esqueletos generados.
- Condicionamiento por pliegue (*fold-conditioned*) en variantes asociadas del mismo ecosistema.
- Condicionamiento por secuencia mediante *inpainting* (variantes inpaint-seq e inpaint-seq-fold).
- Generación de residuos con identidad desconocida (`UNK`), que requiere un modelo posterior de diseño de secuencia (p. ej. ProteinMPNN) para asignar aminoácidos.
- No soporta *tool calling*, agentes, razonamiento multi-paso textual ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- Diseño de binders ricos en láminas beta: la variante complex-beta está ajustada para explorar topologías beta diversas, útil cuando se buscan binders con motivos estructurales distintos a los de las soluciones convencionales en hélice alfa.
- *Motif scaffolding* en ingeniería de proteínas: se puede especificar un motivo funcional (por ejemplo, un sitio activo) y generar esqueletos que lo contengan, facilitando el rediseño de enzimas o proteínas de unión.
- Diseño de complejos proteína-proteína: el modelo genera esqueletos compatibles con una interfaz de complejo, adecuado para pipelines de diseño de anticuerpos o péptidos de unión.
- Generación de candidatos para cribado computacional: al producir esqueletos en formato de coordenadas, se integra en flujos que después aplican ProteinMPNN para secuencia y AlphaFold para validación estructural.
- Investigación en biología estructural: permite generar hipótesis estructurales para proteínas sin homólogos conocidos, acelerando la exploración de espacio conformacional.
- Diseño de proteínas de novo con topología controlada: útil en proyectos que requieren diversidad topológica (no solo hélices) para explorar funciones novedosas.
- *Benchmarking* de métodos de diseño proteico: al ser una reimplementación, sirve para comparar implementaciones y reproducir resultados del trabajo original en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~60,9 M de parámetros, el peso del modelo es reducido (repo de 0,2 GB), pero el coste real proviene de las features de MSA/pares y del bucle de 50 pasos de difusión.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo, una GPU consumer moderna (p. ej. RTX 3090/4090) sería suficiente en principio, aunque no se confirma.
- Cabida en GPU consumer: probablemente sí, dado el tamaño del checkpoint, pero sin datos oficiales de consumo de memoria.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) con pipeline `design`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/rfdiffusion-complex-beta | ~60,9 M | Difusión sobre marcos, MSA 256, pares 128, 50 pasos | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-complex-base | ~59,9 M | Igual arquitectura, ajuste para complejos y binders generales | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-base | ~59,9 M | Generación de novo y motif scaffolding | AGPL-3.0 | Hugging Face (OFoldX) |
| RFdiffusion original (RosettaCommons) | No disponible en la información | Misma familia, checkpoints originales | No disponible | GitHub RosettaCommons/RFdiffusion |

## Limitaciones y advertencias

- Es una implementación no oficial: la model card indica explícitamente que el equipo original de RFdiffusion no escribió esta ficha y que los artefactos pertenecen al proyecto OFoldX.
- Los residuos generados tienen identidad `UNK`; es obligatorio un modelo de diseño de secuencia (p. ej. ProteinMPNN) para obtener secuencias utilizables.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de software derivado; conviene revisar con detalle antes de integrar en productos propietarios.
- No se documentan sesgos en el sentido lingüístico, pero el modelo hereda los sesgos del PDB (sobrerrepresentación de ciertas familias proteicas), lo que puede limitar la diversidad real de las estructuras generadas.
- Riesgo de generar esqueletos no físicamente plausibles o no plegables; se recomienda validación con predictores de estructura (AlphaFold, ESMFold) y filtros geométricos.
- No hay datos publicados de benchmarks en la información disponible, por lo que el rendimiento relativo frente a otras variantes no está cuantificado aquí.
- El modelo no procesa texto ni lenguaje natural: no admite prompts conversacionales, tool calling ni agentes.
- Dependencia de la librería `ofoldx`, cuyo mantenimiento y compatibilidad futura no están garantizados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Repositorio OFoldX (código del modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio OFoldX principal: https://github.com/OTeam-AI4S/OFoldX
- Documentación OFoldX: https://ofoldx.valtech.ai/
- Paper original (Nature): https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- PDB: https://www.rcsb.org/
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base-epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
