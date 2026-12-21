# zxAi/UPP

## Resumen

UPP (Unified Point-Level Prompting) es un metodo de adaptacion eficiente en parametros para modelos de analisis de nubes de puntos 3D, presentado en ICCV 2025 por investigadores de la Universidad de Pekin (Zixiang Ai, Zhenyu Cui, Yuxin Peng y Jiahuan Zhou). El metodo permite adaptar un backbone preentrenado de nubes de puntos a entradas ruidosas e incompletas mediante dos modulos de prompting: un Rectification Prompter que predice desplazamientos de puntos para corregir ruido y valores atipicos, y un Completion Prompter que anade puntos en regiones ausentes. Un Shape-Aware Unit incorpora la geometria actualizada al backbone congelado.

La propuesta es relevante porque las nubes de puntos capturadas por sensores reales (LiDAR, RGB-D) sufren habitualmente oclusiones, ruido de superficie y valores atipicos, y los modelos preentrenados degradan su rendimiento en esas condiciones. UPP logra mejorar la precision respecto al fine-tuning completo entrenando solo 1,4 M de parametros (frente a 22,1 M en Point-MAE, 43,6 M en ReCon o 27,4 M en Point-FEMAE), lo que reduce el coste de adaptacion a dominios corruptos.

Es importante senalar que esta ficha de Hugging Face es solo documentacion: no aloja pesos entrenados de UPP. El repositorio del proyecto enlaza los pesos de los backbones upstream (Point-MAE, ReCon, Point-FEMAE), pero los checkpoints de los prompters no estan incluidos en el checkout publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de nubes de puntos (Point-MAE, ReCon o Point-FEMAE) congelado + Rectification Prompter + Completion Prompter + Shape-Aware Unit |
| Parametros totales | No disponible (depende del backbone; se reportan 1,4 M de parametros entrenables para UPP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre nubes de puntos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card indica que no aloja pesos; libreria pytorch) |

## Arquitectura y entrenamiento

UPP es un framework de ajuste fino eficiente en parametros (PEFT) sobre backbones de nubes de puntos preentrenados. El backbone permanece congelado y se anaden tres componentes: el Rectification Prompter, que predice desplazamientos por punto para corregir ruido de superficie y valores atipicos; el Completion Prompter, que genera puntos nuevos en las regiones faltantes de la nube; y el Shape-Aware Unit, que integra la geometria rectificada y completada en el backbone congelado. El entrenamiento se realiza bajo los protocolos de corrupcion descritos en el paper y su material suplementario.

El paper evalua el metodo sobre ModelNet40, ShapeNet55, ScanObjectNN (OBJ_ONLY) y ShapeNetPart. La tabla principal reporta precision global sin test-time voting con un 25 % de puntos eliminados, 24 valores atipicos y 64 puntos de ruido de superficie. Un caveat explicito del autor: menos parametros entrenables no implica menos FLOPs de inferencia (UPP pasa de 4,8 a 6,5 GFLOPs en Point-MAE, por ejemplo). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de objetos 3D a partir de nubes de puntos, incluyendo entradas ruidosas e incompletas.
- Segmentacion de partes de objetos (part segmentation) sobre ShapeNetPart.
- Rectificacion de ruido: correccion de ruido de superficie y valores atipicos mediante desplazamientos de puntos predichos.
- Completado de nubes de puntos: generacion de puntos en regiones ausentes.
- Ajuste fino eficiente en parametros: solo 1,4 M de parametros entrenables frente a decenas de millones en fine-tuning completo.
- Compatibilidad con multiples backbones: Point-MAE, ReCon y Point-FEMAE.
- No soporta generacion de texto, tool calling, agentes, vision 2D ni capacidades multilingues: es un modelo especifico de vision 3D.

## Casos de uso

- Clasificacion de objetos en escaneos LiDAR de vehiculos autonomos: el modelo puede clasificar objetos 3D aunque la nube de puntos presente oclusiones y ruido de superficie, gracias a los modulos de rectificacion y completado que operan sobre entradas corruptas.
- Segmentacion de partes en escaneos industriales o de robotica: UPP permite segmentar partes de objetos escaneados con sensores RGB-D imperfectos, manteniendo el backbone preentrenado congelado y entrenando solo 1,4 M de parametros.
- Adaptacion rapida a nuevos dominios de sensores: al congelar el backbone y entrenar solo los prompters, un equipo puede adaptar un modelo preentrenado a las caracteristicas de corrupcion de un sensor concreto con un coste de entrenamiento reducido.
- Reconstruccion y limpieza de nubes de puntos en pipelines de vision 3D: el Rectification Prompter y el Completion Prompter pueden usarse como etapa de preprocesado para mejorar la calidad geometrica antes de otras tareas downstream.
- Investigacion en PEFT para vision 3D: el metodo sirve como referencia para experimentar con prompting a nivel de punto en backbones tipo Point-MAE, ReCon o Point-FEMAE.
- Evaluacion de robustez de modelos 3D: los protocolos de corrupcion del paper (25 % de puntos eliminados, 24 valores atipicos, 64 puntos de ruido) pueden replicarse para medir la degradacion de otros backbones bajo condiciones controladas.
- Clasificacion de objetos en entornos reales con ScanObjectNN: el modelo esta evaluado sobre ScanObjectNN OBJ_ONLY, un dataset de escaneos reales con oclusiones y ruido, adecuado para prototipos de percepcion 3D.

## Benchmarks y rendimiento

Resultados reportados en la Tabla 1 del paper (precision global sin test-time voting, con 25 % de puntos eliminados, 24 valores atipicos y 64 puntos de ruido de superficie):

| Backbone | Metodo | Entrenables (M) | GFLOPs | ModelNet40 ruidoso (OA %) | ShapeNet55 ruidoso (OA %) |
|---|---|---:|---:|---:|---:|
| Point-MAE | fine-tuning completo | 22,1 | 4,8 | 89,42 | 88,13 |
| Point-MAE | UPP | 1,4 | 6,5 | 92,95 | 90,40 |
| ReCon | fine-tuning completo | 43,6 | 5,3 | 89,67 | 89,01 |
| ReCon | UPP | 1,4 | 6,5 | 91,69 | 89,68 |
| Point-FEMAE | fine-tuning completo | 27,4 | 5,0 | 89,59 | 88,63 |
| Point-FEMAE | UPP | 1,4 | 6,5 | 91,94 | 90,08 |

En segmentacion (ShapeNetPart corrupto), el material suplementario (Tabla 5) indica que el fine-tuning completo mantiene un mIoU de clase e instancia superior al de UPP.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del backbone (Point-MAE, ReCon o Point-FEMAE) y del tamano de la nube de puntos de entrada.
- GPU recomendadas: no disponible. El coste computacional reportado es de 6,5 GFLOPs por inferencia con UPP, frente a 4,8-5,3 GFLOPs con fine-tuning completo, lo que sugiere que el modelo es ligero y cabe en GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible. La libreria indicada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables (M) | GFLOPs | ModelNet40 ruidoso (OA %) | ShapeNet55 ruidoso (OA %) | Licencia |
|---|---:|---:|---:|---:|---|
| Point-MAE + fine-tuning completo | 22,1 | 4,8 | 89,42 | 88,13 | No disponible |
| Point-MAE + UPP | 1,4 | 6,5 | 92,95 | 90,40 | No disponible |
| ReCon + fine-tuning completo | 43,6 | 5,3 | 89,67 | 89,01 | No disponible |
| ReCon + UPP | 1,4 | 6,5 | 91,69 | 89,68 | No disponible |
| Point-FEMAE + fine-tuning completo | 27,4 | 5,0 | 89,59 | 88,63 | No disponible |
| Point-FEMAE + UPP | 1,4 | 6,5 | 91,94 | 90,08 | No disponible |

La comparativa relevante es frente al fine-tuning completo de los mismos backbones: UPP reduce los parametros entrenables en mas de un orden de magnitud (1,4 M frente a 22,1-43,6 M) y mejora la precision en ModelNet40 y ShapeNet55 ruidosos, a costa de un aumento moderado de GFLOPs (6,5 frente a 4,8-5,3).

## Limitaciones y advertencias

- Esta ficha de Hugging Face no contiene pesos entrenados de UPP: es solo documentacion. Los checkpoints de los prompters no estan en el checkout publicado del repositorio.
- En segmentacion de ShapeNetPart corrupto, el fine-tuning completo obtiene mayor mIoU de clase e instancia que UPP (segun la Tabla 5 del suplemento).
- Menos parametros entrenables no implica menos FLOPs de inferencia: UPP incrementa los GFLOPs de 4,8 a 6,5 en Point-MAE.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del proyecto.
- El modelo esta evaluado en ingles como etiqueta de idioma, pero no procesa texto: es un modelo de vision 3D, no un modelo de lenguaje.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la documentacion proporcionada.
- Las tareas reportadas se limitan a clasificacion de objetos y segmentacion de partes bajo los protocolos de corrupcion del paper; no se documentan otras capacidades.
- No se dispone de informacion sobre requisitos de hardware, latencia ni opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/UPP
- Paper (CVF): https://openaccess.thecvf.com/content/ICCV2025/html/Ai_UPP_Unified_Point-Level_Prompting_for_Robust_Point_Cloud_Analysis_ICCV_2025_paper.html
- arXiv: https://arxiv.org/abs/2507.18997
- Pagina del proyecto: https://azx030512.github.io/papers/upp/
- Codigo: https://github.com/PKU-OV3-LAB/ICCV2025-UPP
- Inventario de pesos: https://github.com/PKU-OV3-LAB/ICCV2025-UPP#checkpoint-release
- Quick start: https://github.com/PKU-OV3-LAB/ICCV2025-UPP#quick-start
- Resultados en formato legible por maquina: https://azx030512.github.io/papers/upp/data/results.json
- Metadatos del paper: https://github.com/PKU-OV3-LAB/ICCV2025-UPP/blob/main/research.json
