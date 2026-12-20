# zxAi/3R-Adapter

## Resumen

3R-Adapter (Retrieval, Rewiring, and Refinement for Efficient Adaptation of 3D Reconstruction Model) es un conjunto de adaptadores de ajuste fino parametro-eficiente (PEFT) disenado para adaptar modelos de reconstruccion 3D congelados a condiciones de baja iluminacion y cambios de apariencia entre vistas. Lo desarrolla zxAi (autoria del paper: Zixiang Ai, Zhenyu Cui, Xu Zou y Jiahuan Zhou, vinculados a PKU-OV3-LAB) y se presento como Spotlight en NeurIPS 2026.

El problema que aborda es la perdida de correspondencias entre vistas cuando la apariencia cambia drasticamente (por ejemplo, escenas nocturnas): un modelo de reconstruccion congelado deja de recuperar geometria fiable. La propuesta combina tres modulos —Deformable Retrieval (busqueda de evidencia cross-view candidata), Relational Rewiring (reajuste de interacciones entre features) y Consistency Refinement (consolidacion de las correspondencias actualizadas)— que se insertan en bloques del decoder sin reentrenar el backbone.

Es relevante porque demuestra que se puede recuperar correspondencia cross-view en condiciones nocturnas con un coste de adaptacion minimo sobre modelos 3D preentrenados, lo que abre la puerta a reutilizar backbones de reconstruccion existentes en dominios de iluminacion adversa. La model card no especifica arquitectura del backbone, numero de parametros ni longitud de contexto; el repositorio de Hugging Face no aloja pesos binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (Deformable Retrieval, Relational Rewiring, Consistency Refinement) sobre un backbone de reconstruccion 3D congelado; arquitectura del backbone no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible; la model card indica que no se aloja ningun binario en el repositorio y remite a un manifiesto de pesos en GitHub |

## Arquitectura y entrenamiento

3R-Adapter es un metodo de adaptacion parametro-eficiente para modelos de reconstruccion 3D multi-vista. Sobre un backbone congelado, inserta tres componentes en bloques del decoder: Deformable Retrieval para localizar evidencia cross-view candidata cuando la apariencia cambia, Relational Rewiring para reajustar las interacciones entre features y Consistency Refinement para consolidar las correspondencias actualizadas. El objetivo es recuperar correspondencias fiables en escenas de baja iluminacion sin reentrenar el modelo base.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables en este dominio). Se indica que el modelo base y las instrucciones de entrenamiento estan disponibles en el repositorio de GitHub, y que existe un manifiesto de pesos con hashes para los ficheros seleccionados en validacion. Los resultados publicados corresponden a la Tabla 4(c) del paper, que mide recuperacion de correspondencias (Match@1 con tolerancia espacial 3x3) en escenas nocturnas, no precision de pose de camara ni Chamfer distance.

## Capacidades

- Adaptacion de modelos de reconstruccion 3D multi-vista a condiciones de baja iluminacion y cambios de apariencia entre vistas.
- Recuperacion de correspondencias cross-view (metrica Match@1) mediante los modulos de retrieval, rewiring y refinement.
- Ajuste fino parametro-eficiente sobre backbones congelados, sin reentrenar el modelo completo.
- Integracion en bloques especificos del decoder (la model card reporta resultados para los bloques 19, 21, 23 y 25).
- Evaluacion conjunta humano-escena con distancias normalizadas (segun la model card).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio o modo thinking: no aplicable / no disponible (es un modelo de reconstruccion 3D, no un LLM).

## Casos de uso

- Reconstruccion 3D en escenas nocturnas o con iluminacion adversa: adaptar un backbone de reconstruccion congelado para recuperar correspondencias entre vistas cuando la apariencia cambia, usando los adaptadores en lugar de reentrenar el modelo completo.
- Robotica y navegacion en entornos de baja luz: mejorar la correspondencia multi-vista en pipelines de SLAM o localizacion visual donde el modelo base pierde features por cambios de iluminacion.
- Fotogrametria y captura 3D en interiores con luz variable: aplicar los adaptadores a un backbone preentrenado para mantener la calidad de reconstruccion en secuencias capturadas con condiciones de luz cambiantes.
- Aumento de datos y benchmarking de correspondencia cross-view: usar la metrica Match@1 reportada (Tabla 4(c)) como referencia para evaluar adaptaciones en escenas nocturnas.
- Investigacion en PEFT para vision 3D: reutilizar el diseno de los tres modulos (retrieval, rewiring, refinement) como plantilla para adaptar otros backbones de reconstruccion a dominios nuevos.
- Integracion en pipelines de reconstruccion existentes: al no requerir reentrenar el backbone, los adaptadores se pueden insertar en bloques del decoder (19, 21, 23, 25) segun el compromiso entre coste y mejora reportado.
- Evaluacion de reconstruccion conjunta humano-escena: aplicar el modelo en escenarios donde se requiere medir distancias normalizadas entre reconstrucciones de personas y entorno.

## Benchmarks y rendimiento

Resultados publicados en la model card (Tabla 4(c) del paper): Night cross-view Match@1 (%) con tolerancia espacial fija 3x3. Miden recuperacion de correspondencias, no precision de pose de camara ni Chamfer distance.

| Bloque del decoder | Congelado (Frozen) | Adaptado (Adapted) |
|---|---|---|
| 19 | 2.86 | 3.85 |
| 21 | 14.38 | 19.21 |
| 23 | 26.47 | 33.19 |
| 25 | 36.02 | 44.41 |

La model card advierte que la variante del modelo, la inicializacion, los bloques del decoder y el regimen de datos influyen en los resultados, y que no debe extrapolarse el recuento de parametros ni la mejora en baja luz de una configuracion a todos los backbones. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la model card no publica el tamano del backbone ni de los adaptadores).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card remite al repositorio de GitHub para instrucciones de inicio rapido y configuracion, y a un manifiesto de pesos con hashes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de adaptacion PEFT para reconstruccion 3D multi-vista en condiciones de baja iluminacion. La model card no incluye comparativas con alternativas; los unicos datos comparativos son los resultados Frozen vs. Adapted de la Tabla 4(c) mostrados arriba.

## Limitaciones y advertencias

- La model card indica explicitamente que no se aloja ningun binario de modelo en el repositorio de Hugging Face; los pesos deben obtenerse a traves del manifiesto y del repositorio de GitHub.
- Los resultados reportados miden recuperacion de correspondencias (Match@1), no precision de pose de camara ni Chamfer distance; no deben interpretarse como metricas de reconstruccion geometrica completa.
- La mejora depende de la variante del modelo, la inicializacion, los bloques del decoder elegidos y el regimen de datos; no es extrapolable a todos los backbones.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El modelo esta etiquetado solo para ingles en los metadatos; no hay informacion sobre otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica en el sentido de LLM) ni sobre el dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad y adopcion muy limitadas.
- La fecha de creacion del repositorio (2026-12-20) y el identificador arXiv (2611.11964) deben verificarse antes de citar el trabajo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zxAi/3R-Adapter
- Paper en arXiv: https://arxiv.org/abs/2611.11964
- Pagina del proyecto: https://pku-ov3-lab.github.io/3R-Adapter/
- Codigo en GitHub: https://github.com/PKU-OV3-LAB/3R-Adapter
- Manifiesto de pesos: https://github.com/PKU-OV3-LAB/3R-Adapter/blob/main/results/release_weights.json
- Pesos base e instrucciones de entrenamiento: https://github.com/PKU-OV3-LAB/3R-Adapter#pretrained-weights
- Inicio rapido y configuracion: https://github.com/PKU-OV3-LAB/3R-Adapter#quick-start
- Resultados en formato legible por maquina: https://github.com/PKU-OV3-LAB/3R-Adapter/blob/main/results/public_results.json
