# zxAi/GAPrompt

## Resumen

GAPrompt (Geometry-Aware Point Cloud Prompt) es un metodo de ajuste fino eficiente en parametros (PEFT) para modelos de vision 3D que procesan nubes de puntos, desarrollado por el grupo PKU-OV3-LAB y presentado en ICML 2025. En lugar de entrenar todo el backbone, GAPrompt introduce un conjunto compartido de puntos aprendibles que aumenta cada forma, un desplazamiento condicionado por instancia que ajusta los puntos observados y un mecanismo de Prompt Propagation que traslada la geometria a la red congelada.

El metodo se evalua sobre tres backbones de transformers de nubes de puntos (Point-MAE, ReCon y Point-FEMAE) en cuatro configuraciones de clasificacion cada uno, con 12 checkpoints ajustados publicados por los autores. Entrenando solo entre el 2,19 % y el 2,71 % de los parametros, GAPrompt supera al ajuste fino completo en precision global sobre PB_T50_RS y ModelNet40, lo que lo hace relevante para escenarios con recursos de entrenamiento limitados.

La relevancia actual radica en que ofrece una alternativa ligera al ajuste completo de backbones 3D preentrenados, manteniendo o mejorando la precision en clasificacion de objetos. Esta ficha documenta la implementacion y el estado de publicacion; el repositorio de Hugging Face no aloja binarios de pesos, que se distribuyen desde el repositorio de codigo del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de transformer para nubes de puntos (Point-MAE, ReCon, Point-FEMAE) con modulo GAPrompt de prompting geometrico |
| Parametros totales | No disponible (depende del backbone; se reporta el porcentaje de parametros entrenables: 2,19 % a 2,71 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible; los checkpoints se descargan desde el repositorio de GitHub del proyecto, no desde este repositorio de Hugging Face |

## Arquitectura y entrenamiento

GAPrompt actua en la etapa temprana de agrupacion de puntos, antes del embedding. Un conjunto compartido de puntos aprendibles aumenta cada forma de entrada, un desplazamiento condicionado por instancia ajusta los puntos observados y el mecanismo de Prompt Propagation transfiere la geometria modificada a la red congelada. El backbone permanece congelado y solo se entrenan los componentes de prompting, lo que reduce los parametros entrenables al 2,19 % (Point-FEMAE) o al 2,71 % (Point-MAE) del backbone completo.

Los experimentos del paper ICML evaluan clasificacion de objetos sobre los datasets PB_T50_RS y ModelNet40, sin voting en test. Los autores publican 12 checkpoints ajustados por tarea sobre Point-MAE, ReCon y Point-FEMAE, con cuatro configuraciones de clasificacion por backbone. Los archivos de preentrenamiento upstream inicializan el entrenamiento y son independientes de estos modelos. La extension a journal incluye GSModel60, uCO3D80, un Keypoint Prompter especifico de instancia y experimentos de segmentacion, que no forman parte del paper ICML. No se dispone de datos sobre numero de tokens, composicion del dataset de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de objetos en nubes de puntos 3D con ajuste fino eficiente en parametros.
- Aumento geometrico de formas mediante puntos aprendibles compartidos.
- Ajuste condicionado por instancia de los puntos observados.
- Propagacion de geometria a traves de backbones congelados (Point-MAE, ReCon, Point-FEMAE).
- Compatibilidad con backbones de transformers para nubes de puntos preentrenados.
- Capacidades de segmentacion mencionadas solo en la extension de journal, no en el paper ICML.
- No dispone de tool calling, function calling, soporte de agentes ni capacidades multilingues (es un modelo de vision 3D, no de lenguaje).

## Casos de uso

- Clasificacion de objetos 3D en produccion con presupuesto de entrenamiento reducido: al entrenar solo entre el 2,19 % y el 2,71 % de los parametros, se puede adaptar un backbone congelado a nuevas categorias con menos GPU y menos tiempo que el ajuste completo.
- Reconocimiento de objetos en escaneos LiDAR o RGB-D: el modelo clasifica nubes de puntos de sensores 3D, util en robotica movil y vehiculos autonomos para identificar obstaculos y clases de objeto.
- Inventario y catalogo de objetos en 3D: digitalizacion de piezas o productos mediante nubes de puntos y clasificacion automatica en categorias predefinidas con precision superior al ajuste completo en ModelNet40 (94,2 % frente a 93,2 % en Point-MAE).
- Investigacion en PEFT para vision 3D: base reproducible para comparar metodos de prompting geometrico frente a ajuste completo usando los 12 checkpoints y los logs publicados.
- Aumento de datos geometricos: los puntos aprendibles compartidos y el desplazamiento condicionado por instancia pueden generar variaciones geometricas controladas de formas para aumentar datasets de entrenamiento.
- Prototipado rapido de pipelines de vision 3D: al no requerir reentrenar el backbone, se pueden evaluar multiples configuraciones de clasificacion (cuatro por backbone) en un mismo entorno de experimentacion.

## Benchmarks y rendimiento

Datos de precision global (%) sin voting en test, extraidos de la model card. Las comparaciones deben hacerse dentro de un mismo backbone.

| Backbone | Metodo | Parametros entrenables (%) | PB_T50_RS | ModelNet40 |
|---|---|---|---|---|
| Point-MAE | Full fine-tuning | 100 | 85,18 | 93,2 |
| Point-MAE | GAPrompt | 2,71 | 85,57 | 94,2 |
| Point-FEMAE | Full fine-tuning | 100 | 90,22 | 94,0 |
| Point-FEMAE | GAPrompt | 2,19 | 90,67 | 94,5 |

No se han publicado en la informacion disponible resultados para el backbone ReCon ni para otros benchmarks distintos de PB_T50_RS y ModelNet40.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del backbone (Point-MAE, ReCon o Point-FEMAE) y del tamano de la nube de puntos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al congelar el backbone y entrenar solo el 2,19 %-2,71 % de los parametros, el coste de entrenamiento es menor que el ajuste completo, pero no se especifican requisitos concretos.
- Opciones de despliegue: no disponible; la libreria declarada es PyTorch y los checkpoints se distribuyen desde el repositorio de GitHub del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | PB_T50_RS | ModelNet40 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAPrompt + Point-MAE | 2,71 % | 85,57 | 94,2 | No disponible | Checkpoints en GitHub del proyecto |
| Full fine-tuning + Point-MAE | 100 % | 85,18 | 93,2 | No disponible | Backbone upstream |
| GAPrompt + Point-FEMAE | 2,19 % | 90,67 | 94,5 | No disponible | Checkpoints en GitHub del proyecto |
| Full fine-tuning + Point-FEMAE | 100 % | 90,22 | 94,0 | No disponible | Backbone upstream |

La comparativa se limita al ajuste completo de los mismos backbones, que es la referencia del paper. No se dispone de datos de otros metodos PEFT de vision 3D en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no aloja binarios de pesos; los checkpoints deben descargarse desde el repositorio de GitHub del proyecto.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial no puede confirmarse sin consultar el repositorio de codigo.
- Los resultados del paper ICML cubren solo clasificacion de objetos; segmentacion, GSModel60, uCO3D80 y el Keypoint Prompter pertenecen a una extension de journal no incluida en esta evaluacion.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni robustez ante dominios fuera de PB_T50_RS y ModelNet40.
- El modelo trabaja exclusivamente con nubes de puntos y no ofrece capacidades de lenguaje, tool calling ni agentes.
- La comparativa entre backbones no es valida de forma directa; las cifras deben interpretarse dentro de cada backbone.
- No se especifican requisitos de hardware ni opciones de cuantizacion, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/GAPrompt
- Paper ICML 2025 (PMLR): https://proceedings.mlr.press/v267/ai25a.html
- arXiv: https://arxiv.org/abs/2505.04119
- Proyecto: https://azx030512.github.io/papers/gaprompt/
- Codigo y checkpoints: https://github.com/PKU-OV3-LAB/ICML2025-GAPrompt
- Resultados en formato legible por maquina: https://github.com/PKU-OV3-LAB/ICML2025-GAPrompt/blob/main/docs/data/results.json
