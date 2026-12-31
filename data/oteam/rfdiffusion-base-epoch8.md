# oteam/rfdiffusion-base-epoch8

## Resumen

RFdiffusion es un modelo de difusion SE(3)-equivariante para el diseno de esqueletos proteicos (protein backbone generation) a partir de especificaciones de posicionamiento y motivos estructurales opcionales. Este repositorio, `oteam/rfdiffusion-base-epoch8`, es una implementacion no oficial publicada por el equipo OFoldX (OTeam AI4S) del checkpoint temprano `Base_epoch8_ckpt.pt` del modelo original RFdiffusion descrito por Watson, Juergens, Bennett y colaboradores en *Nature* (2023). El modelo original fue desarrollado por el laboratorio de David Baker y colaboradores, con repositorio oficial en RosettaCommons/RFdiffusion.

Tecnicamente, RFdiffusion invierte un proceso de difusion sobre marcos de residuos proteicos (frames) mediante un denoiser de estilo RoseTTAFold con actualizaciones estructurales SE(3)-equivariantes. El muestreador combina difusion gaussiana en las coordenadas C-alpha con difusion de rotaciones IGSO(3). Con aproximadamente 59,9 millones de parametros y 50 pasos de difusion, es un modelo compacto en comparacion con los LLM actuales, pero resuelve un problema especifico y dificil: generar estructuras proteicas novedosas de novo.

Su relevancia radica en que habilita diseno computacional de proteinas (generacion de novo, scaffolding de motivos, diseno de binders y sitios activos en variantes derivadas) sin necesidad de entrenar desde cero, y con un consumo de recursos moderado (repo de 0,5 GB). No obstante, es un checkpoint temprano (epoch 8) y una implementacion no oficial, por lo que conviene contrastarlo con el checkpoint base final y con el repositorio oficial antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion SE(3)-equivariante sobre frames de residuos proteicos, con denoiser de estilo RoseTTAFold (32 bloques principales, 4 bloques extra, 4 bloques de refinamiento) |
| Parametros totales | 60.893.745 (metadatos del Hub); 59,892 M segun la model card para la variante base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; entrenado con monomeros de hasta 384 residuos; MSA size 256, pair size 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia estructural, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Datos adicionales de la model card: 50 pasos de difusion, 0,849 GFLOPs y 0,421 GMACs por forward estimado sobre una entrada sintetica pequena de ejemplo.

## Arquitectura y entrenamiento

RFdiffusion es un modelo de difusion denoising sobre marcos de residuos proteicos. El denoiser tiene arquitectura de estilo RoseTTAFold, inicializado a partir de pesos de prediccion de estructura RoseTTAFold y ajustado (fine-tuning) para diseno condicional de esqueletos. Las actualizaciones estructurales son SE(3)-equivariantes y el muestreador acopla difusion gaussiana en las coordenadas C-alpha con difusion de rotaciones IGSO(3). El modelo se condiciona mediante caracteristicas de secuencia, MSA, pares, plantillas y timestep.

En entrenamiento, el proceso de ruido directo anade ruido gaussiano a las coordenadas C-alpha y movimiento browniano sobre SO(3) durante T = 200 timesteps, con self-conditioning estructural en el 50 % de los ejemplos. El modelo base se entreno con monomeros del PDB usados para entrenar RoseTTAFold (hasta 384 residuos; 20 % incondicional y 80 % scaffolding de motivos contiguos). Las variantes ajustadas anaden motivos de sitio activo enzimatico, complejos proteicos con condicionamiento por hotspot y condicionamiento por estructura secundaria DSSP y adyacencia de bloques. El checkpoint de este repositorio corresponde a la epoca 8 del modelo base, anterior al checkpoint base final.

## Capacidades

- Generacion de novo de esqueletos proteicos a partir de especificaciones de posicionamiento (placements).
- Scaffolding de motivos estructurales contiguos (motif scaffolding).
- Generacion condicionada por tamano de segmento (por ejemplo, cadenas de 100 residuos) y por semilla reproducible.
- Condicionamiento por caracteristicas de secuencia, MSA, pares, plantillas y timestep.
- Generacion de residuos con identidad desconocida (`UNK`), pensada para acoplarse a un modelo de diseno de secuencia como ProteinMPNN.
- Variantes de la familia que amplian capacidades: diseno de complejos y binders, condicionamiento por fold, inpainting condicionado por secuencia, scaffolding de sitios activos y diseno de binders ricos en hoja beta.
- No es un modelo de lenguaje: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de esqueletos de novo para proteinas monomericas: se define un placement con un segmento generado (por ejemplo, 100 residuos) y se muestrea con una semilla fija; el resultado son coordenadas C-alpha que sirven como andamiaje para el diseno de secuencia posterior con ProteinMPNN.
- Scaffolding de motivos funcionales: se fija un motivo estructural conocido (sitio de union, bucle catalitico) y el modelo genera el resto del esqueleto que lo soporta, util para redisenar enzimas o peptidos de union.
- Diseno de binders y complejos (variante `rfdiffusion-complex-base`): condicionando por hotspots en la superficie de una diana se generan esqueletos de binder candidatos para cribado experimental.
- Diseno de sitios activos enzimaticos (variante `rfdiffusion-active-site`): se especifica la geometria del sitio activo y el modelo construye el entorno proteico compatible.
- Inpainting condicionado por secuencia (variante `rfdiffusion-inpaint-seq`): se rellena una region de una estructura existente respetando la secuencia o el fold dado, util para ingenieria de proteinas y optimizacion de estabilidad.
- Generacion de librerias diversas para cribado: con distintas semillas y placements se producen lotes de candidatos estructuralmente diversos que alimentan pipelines de diseno de proteinas y validacion in silico (AlphaFold, Rosetta).
- Investigacion en metodos de difusion para biologia estructural: el modelo sirve como referencia reproducible para comparar esquemas de difusion sobre SE(3) y estrategias de condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estimaciones de coste computacional por forward (0,849 GFLOPs, 0,421 GMACs) y el numero de parametros (59,892 M), sin metricas de calidad de diseno (por ejemplo, scRMSD, diversidad o tasa de exito experimental).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~60 M de parametros y un repo de 0,5 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque el coste real depende del numero de pasos de difusion (50) y del tamano de la proteina generada.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060/4090, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: la libreria `ofoldx` (`pip install ofoldx`) con su pipeline `design`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/rfdiffusion-base-epoch8 (este) | ~60 M | Monomeros hasta 384 residuos; 50 pasos de difusion | AGPL-3.0 | Hugging Face (implementacion no oficial OFoldX) |
| oteam/rfdiffusion-base | ~60 M | Igual, checkpoint base final (`Base_ckpt.pt`) | AGPL-3.0 | Hugging Face |
| RFdiffusion oficial (RosettaCommons) | no disponible | Base, complejos, inpainting, sitios activos | no disponible en la informacion | GitHub RosettaCommons/RFdiffusion |
| Variantes OFoldX (complex, inpaint, active-site, fold) | ~60 M | Complejos, inpainting, sitios activos, fold | AGPL-3.0 | Hugging Face |

La comparativa principal es con el checkpoint base final de la misma familia (`oteam/rfdiffusion-base`), que sustituye a este checkpoint temprano de epoca 8, y con la implementacion oficial de RosettaCommons, que es la referencia canonica del metodo.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo original de RFdiffusion no escribio esta model card ni esta implementacion; para resultados reproducibles conviene contrastar con el repositorio oficial.
- Checkpoint temprano: corresponde a la epoca 8 (`Base_epoch8_ckpt.pt`), anterior al checkpoint base final; puede ofrecer menor calidad que `oteam/rfdiffusion-base`.
- Residuos `UNK`: el modelo genera esqueletos sin identidad de aminoacido; requiere un modelo de diseno de secuencia (por ejemplo, ProteinMPNN) para obtener secuencias utilizables.
- Alcance estructural: entrenado con monomeros de hasta 384 residuos; no esta pensado para proteinas muy grandes ni para diseno de complejos sin usar las variantes especificas.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y distribucion; revisar implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinacion estructural: como todo modelo generativo, puede producir esqueletos no fisicamente plausibles; se recomienda validacion in silico (AlphaFold, Rosetta) y, en su caso, experimental.
- Sesgos de datos: entrenado con estructuras del PDB, por lo que hereda el sesgo de la base de datos hacia familias proteicas sobrerrepresentadas.
- Sin datos de benchmarks publicados en la informacion disponible; no hay evidencia cuantitativa de calidad en este repositorio concreto.
- Sin soporte linguistico ni de texto: no es un modelo de lenguaje y no debe evaluarse con metricas de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante base final: https://huggingface.co/oteam/rfdiffusion-base
- Variante complex base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex fold base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint seq fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active site: https://huggingface.co/oteam/rfdiffusion-active-site
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper RFdiffusion: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial: https://github.com/RosettaCommons/RFdiffusion
