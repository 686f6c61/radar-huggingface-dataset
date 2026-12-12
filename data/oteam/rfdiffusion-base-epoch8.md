# oteam/rfdiffusion-base-epoch8

## Resumen

RFdiffusion es un modelo de difusión para la generación de esqueletos proteicos (backbones) descrito originalmente en el artículo "De novo design of protein structure and function with RFdiffusion" publicado en Nature en 2023 por el grupo de David Baker. Esta ficha concreta, `oteam/rfdiffusion-base-epoch8`, es una reimplementación no oficial del checkpoint base temprano (`Base_epoch8_ckpt.pt`) distribuida por el equipo OFoldX dentro de su librería `ofoldx`. El modelo genera coordenadas de cadena principal proteica a partir de especificaciones de contigs y motivos estructurales opcionales, revirtiendo un proceso de difusión sobre marcos de residuos.

Técnicamente se trata de un modelo de difusión SE(3)-equivariante con un denoiser de estilo RoseTTAFold de 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, con un total de aproximadamente 60,9 millones de parámetros (según los pesos en safetensors del repositorio). El sampler combina difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3), y el modelo se condiciona mediante características de secuencia, MSA, pares, plantillas y timestep.

La relevancia de esta variante es doble: por un lado, permite reproducir el comportamiento del checkpoint base temprano de RFdiffusion, útil para comparaciones de ablación y estudios de evolución del entrenamiento; por otro, su empaquetado en la librería `ofoldx` facilita el uso directo en pipelines de diseño de proteínas sin depender del repositorio original de RosettaCommons. No obstante, se trata de un artefacto de investigación con licencia AGPL-3.0 y con un uso muy especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuos, con denoiser de estilo RoseTTAFold (32 bloques principales, 4 extra, 4 de refinamiento) |
| Parametros totales | 60.893.745 (según safetensors); la model card indica 59,892 M con el vocabulario de tokens de OFoldX |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (condicionado por MSA de tamaño 256 y pares de tamaño 128; no aplica una ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RFdiffusion invierte un proceso de difusión sobre marcos de residuos proteicos. El denoiser sigue la arquitectura de RoseTTAFold, con 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, y produce actualizaciones estructurales SE(3)-equivariantes. El sampler acopla difusión gaussiana sobre traslaciones de C-alfa con difusión de rotaciones IGSO(3), con 50 pasos de difusión. Las características de condicionamiento incluyen secuencia, MSA (tamaño 256), pares (tamaño 128), plantillas y timestep, lo que permite condicionar la generación a motivos estructurales y especificaciones de contigs.

El modelo se afina a partir de RoseTTAFold usando estructuras proteicas del PDB, incluyendo monómeros y complejos proteicos. El entrenamiento se basa en recuperar esqueletos proteicos a partir de coordenadas ruidosas con condicionamiento estructural opcional, empleando self-conditioning a lo largo de los pasos de difusión. Esta variante concreta corresponde al checkpoint base temprano (época 8, `Base_epoch8_ckpt.pt`), anterior al checkpoint base final; la model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia al PDB.

## Capacidades

- Generación de esqueletos proteicos de novo a partir de especificaciones de contigs (por ejemplo, segmentos generados de longitud fija como 100 residuos).
- Scaffolding de motivos estructurales: condicionamiento a motivos existentes para diseñar el resto de la cadena.
- Generación de complejos y diseño de binders (en las variantes `complex-*`, no en esta base).
- Condicionamiento por pliegue (variantes `fold`), inpainting condicionado por secuencia (variantes `inpaint-seq`) y scaffolding de sitio activo (variante `active-site`), disponibles como checkpoints separados.
- Salida de coordenadas de backbone con identidad de residuo desconocida (`UNK`), pensada para acoplarse a un modelo de diseño de secuencia como ProteinMPNN.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Diseño de novo de proteínas monoméricas: generar esqueletos de longitud controlada (por ejemplo, 100 residuos) especificando segmentos generados mediante `GeneratedSegment`, útil para explorar el espacio conformacional antes de asignar secuencia con ProteinMPNN.
- Scaffolding de motivos funcionales: fijar un motivo estructural conocido (sitio activo, epítopo) y generar el resto del esqueleto que lo soporte, empleando el condicionamiento por motivos del modelo.
- Generación de candidatos para cribado computacional: producir lotes de backbones diversos con semillas controladas (`seed`) para alimentar pipelines de plegado y scoring downstream.
- Estudio de ablación del entrenamiento: al ser el checkpoint de época 8, permite comparar el comportamiento del modelo en una fase temprana frente al checkpoint base final, útil en investigación sobre dinámica de entrenamiento de modelos de difusión estructural.
- Diseño de binders y complejos: aunque esta variante base no está especializada, el ecosistema OFoldX ofrece checkpoints `complex-base`, `complex-beta` y `complex-fold-base` para diseño de uniones proteína-proteína.
- Integración en pipelines de diseño de proteínas basados en `ofoldx`: usar la API `ofoldx.pipeline("design", ...)` para encadenar generación de backbone, diseño de secuencia y evaluación estructural en un flujo reproducible.
- Docencia e investigación metodológica: reproducir el sampler de difusión SE(3) y el denoiser RoseTTAFold en entornos controlados, dado el empaquetado ligero (0,2 GB) y la licencia AGPL-3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~60,9 M de parámetros, el peso en precisión completa ronda los 0,24 GB, aunque el consumo real depende del sampler de difusión, del tamaño de MSA (256) y de los pares (128), que dominan el uso de memoria.
- GPU recomendadas: no disponible de forma explícita; por tamaño de parámetros cabría en GPUs consumer, pero el coste de los tensores de MSA y pares y los 50 pasos de difusión pueden requerir GPUs con más memoria (A100, H100) para lotes grandes.
- ¿Cabe en GPU consumer? Probablemente sí para un único diseño de longitud moderada, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / condicionamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-base-epoch8 | ~60,9 M | MSA 256, pares 128, 50 timesteps | Difusión de backbones proteicos (checkpoint base temprano) | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-base | ~59,9 M (según model card) | MSA 256, pares 128, 50 timesteps | Difusión de backbones proteicos (checkpoint base final) | AGPL-3.0 | Hugging Face (OFoldX) |
| RosettaCommons/RFdiffusion (oficial) | no disponible en la información | MSA, pares, plantillas | Difusión de backbones proteicos | no disponible en la información | GitHub (RosettaCommons) |
| oteam/rfdiffusion-complex-base | ~59,9 M | MSA 256, pares 128, 50 timesteps | Diseño de complejos y binders | AGPL-3.0 | Hugging Face (OFoldX) |

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de RFdiffusion no escribió esta model card ni validó necesariamente este checkpoint; los resultados pueden diferir del repositorio oficial.
- Checkpoint temprano: al corresponder a la época 8, su calidad es presumiblemente inferior a la del checkpoint base final; no debe usarse como referencia de rendimiento del modelo publicado.
- Salida con identidad `UNK`: el modelo genera solo coordenadas de backbone; requiere un modelo de diseño de secuencia (por ejemplo, ProteinMPNN) para obtener secuencias aminoacídicas utilizables.
- Sesgos: no documentados en la información disponible; al entrenarse con el PDB, puede heredar los sesgos de composición y cobertura estructural de dicha base de datos.
- Riesgo de alucinación estructural: como modelo generativo, puede producir esqueletos no físicamente plausibles o no plegables; se recomienda validación con predictores de estructura y scoring energético.
- Limitaciones de contexto e idioma: no aplica ventana de contexto lingüística; el condicionamiento está limitado por los tamaños de MSA (256) y pares (128) y por la longitud de los contigs especificados.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; revisar compatibilidad antes de uso comercial o en productos propietarios.
- Dependencia de la librería `ofoldx`: el uso requiere instalar y mantener dicha librería, con el riesgo de acoplamiento a su API y a su evolución.
- Repositorio con muy baja adopción (14 descargas, 0 likes en el momento de la consulta): menor probabilidad de soporte comunitario y de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante base final: https://huggingface.co/oteam/rfdiffusion-base
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
- Paper original (Nature): https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Código de la implementación en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Proyecto OFoldX: https://ofoldx.valtech.ai/
- Repositorio OFoldX en GitHub: https://github.com/OTeam-AI4S/OFoldX
- Base de datos PDB: https://www.rcsb.org/
