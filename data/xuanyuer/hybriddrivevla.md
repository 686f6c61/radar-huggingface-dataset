# XuanYuer/HybridDriveVLA

## Resumen

HybridDriveVLA es un conjunto de pesos (checkpoints) publicado por el usuario XuanYuer en Hugging Face como material complementario del articulo "From Representational Complementarity to Dual Systems: Synergizing VLM and Vision-Only Backbones for End-to-End Driving", aceptado en NeurIPS 2026 (arXiv:2602.10719). No se trata de un modelo de lenguaje generativo al uso, sino de politicas de conduccion autonoma extremo a extremo entrenadas sobre el benchmark NAVSIM, empaquetadas en un repositorio de 7,7 GB.

El release incluye checkpoints de politica solo-vision en dos regimenes de entrenamiento (imitation learning, IL, y reinforcement learning, RL) sobre cinco backbones distintos: ResNet-50, ResNet-101, EVA-CLIP Base/16, ViT-B/16 y ViT-L/16. Ademas se incluyen pesos archivados para analisis con autoencoders dispersos (SAE). La propuesta del paper es combinar un backbone VLM con un backbone puramente visual ("dual systems") para explotar la complementariedad representacional en conduccion end-to-end.

Es relevante ahora porque la conduccion autonoma end-to-end esta migrando de arquitecturas puramente visuales hacia sistemas hibridos que incorporan conocimiento semantico de VLMs, y este release pone a disposicion de la comunidad los pesos de las politicas visuales necesarios para reproducir y comparar ese componente del sistema. El modelo no es autosuficiente: requiere el codigo del repositorio y los datos de NAVSIM para su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de conduccion end-to-end solo-vision sobre backbones ResNet-50, ResNet-101, EVA-CLIP Base/16, ViT-B/16 y ViT-L/16; sistema dual VLM + vision-only descrito en el paper |
| Parametros totales | no disponible (depende del backbone; no se especifica en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a politica de conduccion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo pesa 7,7 GB; la model card no detalla safetensors, PyTorch u otro) |

## Arquitectura y entrenamiento

El sistema descrito en el paper es un esquema dual que combina un backbone VLM (planificador VLM original, con pesos publicados en el repositorio ReCogDrive de Xiaomi Research) con backbones puramente visuales. Los checkpoints liberados en este repositorio corresponden exclusivamente a las politicas solo-vision, es decir, el componente visual del sistema dual. Se ofrecen dos variantes de entrenamiento por backbone: imitation learning (IL) y reinforcement learning (RL).

Los backbones cubiertos son ResNet-50 y ResNet-101 (CNN clasicas), EVA-CLIP Base/16 (ViT preentrenado con alineamiento vision-lenguaje) y ViT-B/16 y ViT-L/16 (transformers visuales). Ademas se incluyen pesos archivados para analisis con sparse autoencoders (SAE), que requieren exportaciones de caracteristicas o cache alineado. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset mas alla del uso de NAVSIM, ni si hubo etapas de RLHF o DPO; el entrenamiento RL se menciona solo como regimen de politica.

La innovacion tecnica central del paper es la explotacion de la complementariedad representacional entre el VLM y el backbone visual para construir un sistema dual de conduccion, aunque la model card no aporta detalles adicionales sobre el mecanismo de fusion ni sobre innovaciones de decodificacion o atencion.

## Capacidades

- Conduccion autonoma end-to-end en el benchmark NAVSIM: las politicas generan acciones de conduccion a partir de observaciones visuales.
- Politicas solo-vision entrenadas con imitation learning (IL) y reinforcement learning (RL) sobre cinco backbones distintos.
- Analisis de representaciones internas mediante pesos de sparse autoencoders (SAE).
- Evaluacion comparativa de backbones CNN (ResNet) frente a transformers visuales (ViT, EVA-CLIP) en la misma tarea de conduccion.
- No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, agentes ni multilingues; el alcance es exclusivamente la politica de conduccion.
- El componente VLM del sistema dual no se incluye en este repositorio; debe obtenerse del proyecto ReCogDrive.

## Casos de uso

- Reproduccion de resultados del paper: descargar los checkpoints en las rutas esperadas del repositorio de codigo y ejecutar la evaluacion sobre NAVSIM para replicar las cifras publicadas de las politicas IL y RL.
- Investigacion en conduccion end-to-end: usar las politicas solo-vision como linea base frente a las que incorporan el VLM, aislando la contribucion del componente visual.
- Estudio de complementariedad representacional: comparar las representaciones de ResNet-50/101, EVA-CLIP Base/16, ViT-B/16 y ViT-L/16 sobre la misma tarea y dataset para analizar que informacion captura cada familia de backbone.
- Analisis de interpretabilidad con SAE: cargar los pesos SAE archivados junto con las exportaciones de caracteristicas correspondientes para diseccionar las representaciones aprendidas por las politicas.
- Benchmarking de backbones para conduccion: emplear los checkpoints como referencia cuantitativa al evaluar nuevos backbones visuales sobre NAVSIM, manteniendo constante el resto del pipeline.
- Desarrollo de sistemas duales: integrar las politicas visuales liberadas con el planificador VLM de ReCogDrive para reconstruir el sistema dual completo y experimentar con variantes de fusion.
- Formacion y docencia: utilizar el conjunto de checkpoints y el codigo asociado como material practico en cursos de conduccion autonoma o de aprendizaje por refuerzo aplicado a robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2602.10719) y al repositorio de codigo para las cifras de evaluacion, pero no incluye tablas de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (7,7 GB) agrega todos los checkpoints de los cinco backbones y las dos variantes de entrenamiento, no el peso de un unico modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por la naturaleza de los backbones (ResNet-50/101, ViT-B/16, ViT-L/16) es razonable esperar que quepan en GPU de consumo, pero no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado; depende del backbone y del pipeline de evaluacion de NAVSIM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere el repositorio de codigo y los datos de NAVSIM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbones | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridDriveVLA (este) | Politicas de conduccion end-to-end solo-vision + sistema dual VLM | ResNet-50/101, EVA-CLIP Base/16, ViT-B/16, ViT-L/16 | IL y RL sobre NAVSIM | no disponible | Pesos en HF, codigo en GitHub |
| ReCogDrive (Xiaomi Research) | Planificador VLM para conduccion | VLM (no detallado) | no disponible | no disponible | Codigo y pesos en GitHub |
| Otros modelos de conduccion end-to-end | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas; la unica referencia directa es ReCogDrive, del que este release depende para el componente VLM.

## Limitaciones y advertencias

- Los checkpoints no son autonomos: requieren el repositorio de codigo y los datos de NAVSIM para su evaluacion; no pueden usarse como modelo aislado.
- El componente VLM del sistema dual no se incluye; debe obtenerse por separado de ReCogDrive.
- La licencia no esta declarada en la model card, lo que impide determinar si el uso comercial esta permitido.
- El release se describe como incremental: el autor indica que organizara y publicara el resto de materiales mas adelante, por lo que la cobertura actual puede ser parcial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; al ser una politica de conduccion, los riesgos relevantes son de seguridad en el dominio de conduccion y de generalizacion fuera de la distribucion de NAVSIM.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad en el momento de la consulta.
- Los pesos SAE requieren exportaciones de caracteristicas o cache alineado, lo que anade complejidad de reproduccion.
- No se especifican formatos de pesos ni cuantizaciones, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/XuanYuer/HybridDriveVLA
- Paper (arXiv): https://arxiv.org/abs/2602.10719
- Repositorio de codigo: https://github.com/WilliamXuanYu/HybridDriveVLA
- ReCogDrive (planificador VLM original): https://github.com/xiaomi-research/recogdrive
