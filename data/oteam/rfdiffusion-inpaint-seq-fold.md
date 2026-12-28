# oteam/rfdiffusion-inpaint-seq-fold

## Resumen

RFdiffusion-inpaint-seq-fold es una variante del modelo de difusion RFdiffusion para el diseno de esqueletos proteicos condicionada por pliegue (fold-conditioned inpainting), distribuida en el Hub por el equipo OFoldX bajo el identificador `oteam/rfdiffusion-inpaint-seq-fold`. No es una implementacion oficial del equipo original de RFdiffusion, sino una reimplementacion no oficial del modelo descrito en el articulo "De novo design of protein structure and function with RFdiffusion" (Watson et al., Nature, 2023), que el equipo OFoldX ha portado a su libreria `ofoldx`.

El modelo revierte un proceso de difusion sobre marcos de residuos proteicos (frames SE(3)) mediante un denoiser de estilo RoseTTAFold, combinando difusion gaussiana en la traslacion de los C-alfa con difusion de rotacion IGSO(3). Esta variante concreta permite generar o rellenar (inpaint) esqueletos proteicos condicionados por una especificacion de pliegue, lo que resulta util para scaffolding de motivos estructurales y diseno condicionado por topologia.

Con 60,9 millones de parametros, 50 pasos de difusion y pesos en safetensors (0,5 GB de repositorio), es un modelo ligero para su categoria que se integra en el ecosistema `ofoldx` y se complementa con modelos de diseno de secuencia como ProteinMPNN. Su licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion SE(3)-equivariante sobre marcos de residuos proteicos con denoiser estilo RoseTTAFold (32 bloques principales, 4 bloques extra, 4 bloques de refinamiento) |
| Parametros totales | 60.895.089 (segun metadatos del Hub); 59.893 M segun la tabla de especificaciones de la model card para la variante fold-conditioned |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion estructural, no de texto; MSA de tamano 256 y pair de tamano 128, 50 pasos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia estructural, no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

RFdiffusion es un modelo de difusion sobre marcos de residuos proteicos. Su denoiser sigue un diseno de tipo RoseTTAFold y realiza actualizaciones estructurales SE(3)-equivariantes. El sampler acopla difusion gaussiana en la traslacion de los C-alfa con difusion de rotacion IGSO(3). La condicion del modelo se construye a partir de caracteristicas de secuencia, MSA, pares, plantillas y paso temporal. Segun la model card, el modelo base se inicializa a partir de pesos de prediccion de estructura RoseTTAFold y se ajusta finamente para diseno condicional de esqueleto.

El entrenamiento utiliza estructuras monomericas del conjunto PDB usado para entrenar RoseTTAFold (hasta 384 residuos; 20 % incondicional y 80 % scaffolding de motivos contiguos). Las variantes afinadas anaden motivos de sitio activo enzimatico, complejos proteicos con condicionamiento por hotspot y condicionamiento por estructura secundaria DSSP y adyacencia de bloques. El proceso de ruido directo anade ruido gaussiano a las coordenadas C-alfa y movimiento browniano en SO(3) durante T = 200 pasos de entrenamiento, con self-conditioning estructural en el 50 % de los ejemplos. En inferencia la model card fija 50 pasos de difusion. La variante `inpaint-seq-fold` corresponde al checkpoint `InpaintSeq_Fold_ckpt.pt`, es decir, inpainting condicionado por secuencia y pliegue.

## Capacidades

- Generacion de esqueletos proteicos de novo condicionada por una especificacion de colocacion (placement) y por pliegue.
- Inpainting estructural: relleno de regiones de la estructura proteica manteniendo fijas las zonas condicionadas, con condicionamiento adicional de secuencia y pliegue.
- Scaffolding de motivos estructurales y diseno condicionado por topologia.
- Generacion de cadenas con identidad de residuo desconocida (`UNK`); el diseno de secuencia debe realizarse con un modelo aparte como ProteinMPNN.
- Condicionamiento por caracteristicas de secuencia, MSA, pares, plantillas y paso temporal.
- Soporte de semilla aleatoria (por ejemplo, `seed=1016` en el ejemplo de la model card) para reproducibilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (modelo no linguistico).
- Capacidades especiales: muestreo por difusion con 50 pasos, actualizaciones SE(3)-equivariantes y diffusions acopladas de traslacion y rotacion.

## Casos de uso

- Diseno de esqueletos proteicos condicionados por pliegue: usar el modelo para generar esqueletos con una topologia objetivo especificada en el placement, adecuado porque accepta condicionamiento por fold y produce coordenadas de backbone listas para refinamiento.
- Inpainting estructural en ingenieria de proteinas: rellenar regiones de una estructura existente manteniendo fijas las zonas estructuralmente relevantes, aprovechando la capacidad de inpainting condicionada por secuencia y pliegue.
- Scaffolding de motivos funcionales: fijar un motivo estructural de interes y generar el resto del esqueleto alrededor, util porque la variante mantiene los motivos condicionados y genera el resto por difusion.
- Diseno de bibliotecas de proteinas de novo: generar un conjunto de candidatos con `seed` distintas para cribado computacional posterior, aprovechando que el modelo es ligero (60,9 M de parametros) y admite cambios de semilla.
- Modelado de complejos y binder design: aunque la model card derive esos usos a las variantes `rfdiffusion-complex-base` y afines, el condicionamiento por placement y fold permite explorar disenos condicionados dentro de pipelines de OFoldX.
- Integracion en pipelines de diseno de proteinas: encadenar el modelo con ProteinMPNN para asignar secuencias a los esqueletos generados (`UNK`) y luego con modelos de prediccion de estructura para validar el diseno.
- Investigacion en diseno de enzimas y sitios activos: la variante de sitio activo (`rfdiffusion-active-site`) y el Condicionamiento por fold de este modelo permiten explorar scaffolding de sitios activos en un flujo de trabajo computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo informa de medidas de eficiencia computacional por reenvio unico para la variante fold-conditioned: 0,849 G FLOPs y 0,421 G MACs (medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre una entrada sintetica pequena). No se proporcionan metricas de calidad estructural ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 60,9 M de parametros y pesos en safetensors de 0,5 GB, la huella de pesos es de aproximadamente 0,24 GB en FP32/FP16; el consumo adicional dependera de la longitud del esqueleto, del MSA y de los mapas de pares.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano de parametros cabe en GPUs de consumo (por ejemplo, RTX 3090/4090) para esqueletos de hasta unos cientos de residuos.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 8 GB o mas, aunque no se confirma en la model card.
- Opciones de despliegue: libreria `ofoldx` (pipeline `design`) via `pip install ofoldx`; vLLM, llama.cpp, Ollama o TGI no son aplicables (libreria no compatible con esos motores) y no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-inpaint-seq-fold | 60,9 M | 50 pasos de difusion; MSA 256, pair 128 | FLOPs/MACs de reenvio informados; sin metricas de calidad | AGPL-3.0 | Hugging Face, via ofoldx |
| oteam/rfdiffusion-inpaint-seq | no disponible en la informacion | 50 pasos de difusion | no disponible | AGPL-3.0 (inferida por ser variantes de la misma familia; no confirmada) | Hugging Face, via ofoldx |
| oteam/rfdiffusion-complex-fold-base | 59,893 M segun variante fold-conditioned | 50 pasos de difusion | no disponible | AGPL-3.0 (inferida) | Hugging Face, via ofoldx |
| RosettaCommons/RFdiffusion (oficial) | no disponible | no disponible | no disponible | no disponible en la informacion | GitHub |

Las variantes listadas son de la misma familia y no se dispone de datos comparativos de rendimiento con alternativas externas (por ejemplo, Chroma o ProteinGenerator), por lo que la comparativa se limita a la oferta interna de OFoldX.

## Limitaciones y advertencias

- Es una reimplementacion NO oficial: la model card indica explicitamente que el equipo original de RFdiffusion no escribio esta model card y que el codigo oficial esta en `RosettaCommons/RFdiffusion`; el comportamiento puede diferir del modelo original.
- Los residuos generados tienen identidad desconocida (`UNK`); es obligatorio disenar la secuencia con un modelo como ProteinMPNN antes de obtener una proteina expresable.
- No se han publicado benchmarks de calidad estructural (metricas como scTM, scRMSD, pLDDT) en la informacion disponible, por lo que no hay evidencia numerica de rendimiento.
- Documentacion escasa: no se informan tipos de cuantizacion, requisitos de VRAM, latencia ni idiomas, y la deontologia de una licencia AGPL-3.0 puede ser restrictiva para uso comercial (obliga a distribuir el codigo fuente bajo la misma licencia).
- Riesgo de salidas no fisicamente plausibles o de esqueletos fallidos en generaciones aleatorias, inherente a los modelos de difusion estructural; se recomienda filtrado y validacion por prediccion de estructura.
- El limite de 384 residuos del entrenamiento del modelo base acota el rango razonable de longitudes; no se documenta el comportamiento mas alla de ese limite.
- Dependencia de la libreria `ofoldx` y de su pipeline `design`; no hay integracion documentada con otros ecosistemas de biologa estructural.
- Numero de descargas muy bajo (19) y 0 likes en el momento de la consulta: el modelo es reciente (creado el 2026-12-11) y su madurez en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante inpainting por secuencia: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base epoch 8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex fold base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante active site: https://huggingface.co/oteam/rfdiffusion-active-site
- Codigo de ofoldx.models.rfdiffusion: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio oficial de RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Articulo: https://doi.org/10.1038/s41586-023-06415-8
- Web de la libreria ofoldx: https://ofoldx.valtech.ai/
