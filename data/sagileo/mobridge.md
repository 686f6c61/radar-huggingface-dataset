# sagileo/MoBridge

## Resumen

MoBridge es un modelo de generación de vídeo y modelado de mundo (world model) orientado a robótica, desarrollado por Henglei Lv, Bailin Deng, Xiaoqiang Liu, Yan Zhou, Pengfei Wan y Lin Gao. Su propuesta central es aprender acciones latentes transferibles entre distintas morfologías de robot (cross-embodiment) para predecir y generar secuencias de vídeo en primera persona (egocéntricas) de 61 fotogramas a resolución 832×480, incluyendo manipulación de objetos y movimiento de cámara.

El modelo se distribuye como un único fichero de pesos portable (`mobridge.pt`, variante `mobridge_weights_v1`) que no funciona de forma autónoma: requiere los backbones preentrenados Wan2.1-I2V-14B-480P y Wan2.2-TI2V-5B (con su VAE), además de los extractores de características `dino_video` y `vjepa2_1_vitG_384.pt`. Es decir, MoBridge actúa como una capa de adaptación sobre modelos generativos de vídeo de gran tamaño ya existentes.

Es relevante porque aborda uno de los cuellos de botella clásicos del aprendizaje robótico: la escasez de datos por plataforma. Al aprender acciones latentes compartidas entre embodimentos, permite entrenar y evaluar políticas o modelos predictivos que generalizan entre robots distintos sin necesidad de datos pareados masivos. El repositorio ocupa 77,2 GB y la licencia es Apache 2.0, aunque los backbones externos conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo generativo de vídeo con acciones latentes transferibles, construido sobre backbones Wan2.1-I2V-14B-480P y Wan2.2-TI2V-5B (no se detalla la topología interna en la información disponible) |
| Parametros totales | no disponible (los pesos distribuidos son un componente portable; el cómputo depende de los backbones externos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica en el sentido de LLM; ventana temporal de 61 fotogramas por secuencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre vídeo e instrucciones de acción, no sobre texto multilingüe) |
| Licencia | Apache 2.0 (backbones externos sujetos a sus licencias originales) |
| Formato de pesos | `.pt` (PyTorch, fichero `mobridge.pt`) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna del modelo más allá de su dependencia de backbones de difusión para vídeo (Wan2.1-I2V-14B-480P para image-to-video y Wan2.2-TI2V-5B con su VAE). MoBridge añade una representación de acciones latentes que se pretende transferible entre distintos embodimentos, combinando características visuales extraídas con DINOv2 (`dino_video`) y V-JEPA 2 (`vjepa2_1_vitG_384.pt`). El pipeline declarado en Hugging Face es `robotics`.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El título del paper indica aprendizaje de acciones latentes para modelado de mundo cross-embodiment, pero los detalles cuantitativos de entrenamiento no están publicados en la información proporcionada.

## Capacidades

- Generación de vídeo egocéntrico de 61 fotogramas a 832×480 píxeles.
- Transferencia de movimiento de cámara y de manipulación entre embodimentos.
- Modelado de mundo: predicción de la evolución visual de una escena bajo acciones dadas.
- Aprendizaje de acciones latentes compartidas entre morfologías de robot distintas.
- Extracción de características visuales mediante backbones DINOv2 y V-JEPA 2.
- Condicionamiento image-to-video a través de Wan2.1-I2V-14B-480P.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en lenguaje: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación robótica con modelo de mundo: usar MoBridge para simular visualmente las consecuencias de acciones candidatas antes de ejecutarlas en un robot real, reduciendo el coste de ensayo y error en entornos físicos.
- Entrenamiento cross-embodiment: aprovechar las acciones latentes transferibles para entrenar políticas en un robot y desplegarlas en otro con morfología distinta, mitigando la escasez de datos por plataforma.
- Aumento de datos para manipulación: generar secuencias egocéntricas sintéticas de manipulación de objetos para ampliar datasets de entrenamiento de políticas de agarre y desplazamiento.
- Evaluación de políticas en simulación visual: sustituir parte del renderizado físico por predicciones del modelo de mundo para acelerar la validación de controladores.
- Investigación en representaciones de acción: estudiar si las acciones latentes aprendidas son realmente invariantes a la morfología, comparando transferencia entre brazos, manos y bases móviles.
- Generación de vídeo condicionado por movimiento de cámara: producir clips egocéntricos con trayectorias de cámara controladas para datasets de navegación o inspección.
- Prototipado de interfaces de teleoperación: previsualizar el resultado esperado de comandos de movimiento antes de enviarlos a un robot remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 77,2 GB; a ello se suman los backbones externos (Wan2.1-I2V-14B-480P, Wan2.2-TI2V-5B y VAE), por lo que el espacio en disco total supera ampliamente esa cifra.
- El backbone Wan2.1-I2V-14B implica un modelo de 14 000 millones de parámetros solo en la parte image-to-video, lo que exige VRAM elevada para inferencia en precisión nativa.
- GPU recomendadas: no disponible de forma explícita; por el tamaño de los backbones, se requiere al menos una GPU de数据中心 (A100 80 GB, H100) para ejecución cómoda, y probablemente varias para el pipeline completo.
- Viabilidad en GPU de consumo (RTX 4090, 24 GB): no confirmada; requeriría cuantización o descarga parcial de componentes, no documentada.
- El script de demo (`scripts/demo.sh`) fija `CUDA_VISIBLE_DEVICES=0`, lo que sugiere una ejecución de referencia en una sola GPU, aunque sin datos de latencia.
- Opciones de despliegue: el repositorio oficial de GitHub con el script de demo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vídeo de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoBridge | no disponible (depende de backbones Wan de 14B y 5B) | 61 fotogramas a 832×480 | Modelo de mundo de vídeo egocéntrico cross-embodiment | Apache 2.0 | Pesos en HF, código en GitHub |
| Wan2.1-I2V-14B-480P | 14 000 M | image-to-video | Generación de vídeo image-to-video | Sujeta a licencia upstream | Backbone externo requerido por MoBridge |
| Wan2.2-TI2V-5B | 5 000 M | text/image-to-video | Generación de vídeo | Sujeta a licencia upstream | Backbone externo requerido por MoBridge |
| Alternativas de world models robóticos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre MoBridge y otros modelos de mundo robóticos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y configurar backbones externos (Wan2.1-I2V-14B-480P, Wan2.2-TI2V-5B, VAE, DINOv2, V-JEPA 2) con sus propias licencias y restricciones.
- La model card no documenta sesgos, tasas de alucinación visual ni límites de generalización entre embodimentos más allá de la afirmación del título.
- Ventana temporal fija de 61 fotogramas: no se documenta soporte para secuencias más largas ni mecanismos de extensión.
- Resolución fija de 832×480: no se indican variantes de mayor resolución.
- Sin información sobre idiomas ni instrucciones en lenguaje natural; el condicionamiento es visual y de acción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El enlace de arXiv está vacío en la model card; la referencia al paper es un preprint sin identificador confirmado.
- Uso comercial: la licencia Apache 2.0 cubre los pesos de MoBridge, pero los backbones upstream pueden imponer restricciones adicionales que deben verificarse por separado.
- No se documentan requisitos de VRAM, latencia ni procedimientos de cuantización, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sagileo/MoBridge
- Página del proyecto: https://sagileo.github.io/MoBridge/
- Paper (PDF): https://sagileo.github.io/MoBridge/assets/paper/MoBridge.pdf
- Repositorio GitHub: https://github.com/sagileo/MoBridge
- arXiv: no disponible (enlace vacío en la model card)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
