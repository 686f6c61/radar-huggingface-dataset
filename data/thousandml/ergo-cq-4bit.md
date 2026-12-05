# thousandml/Ergo-CQ-4bit

## Resumen

Ergo-CQ-4bit es una cuantización a 4 bits del modelo Ergo de Amazon-FMR, un mixture of experts (MoE) de gran escala con 1,1 billones de parámetros totales y 256 expertos enrutados en cada una de sus 63 capas MoE. La cuantización la ha desarrollado thousandml mediante su método CQ, una técnica que no requiere datos de calibración y que aplica una verificación estricta de calidad por matriz. El checkpoint resultante ocupa aproximadamente 645 GB (601 GiB), frente a los aproximadamente 2,2 TB de los pesos BF16 originales.

La relevancia de esta versión no reside en la reducción de tamaño, ya que la release oficial de Amazon ya se distribuye en 4 bits MXFP4 con unos 626 GB, sino en dos características diferenciales: un control de error de cuantización por matriz que revierte a BF16 las matrices que superan un umbral de -22 dB de error cuadrático medio normalizado (en este checkpoint, 1.445 de los 32.256 expertos enrutados, un 4,5%), y el soporte para fine-tuning con adaptadores GCMP sobre la base cuantizada a 4 bits.

El modelo está pensado para despliegues de investigación e inferencia a gran escala en clústeres de GPU de gama alta. Requiere aproximadamente 601 GiB de memoria GPU más espacio para activaciones, lo que en la práctica implica 8× H200 o 8× B200. No es un modelo apto para hardware de consumo ni para producción sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer; 63 capas MoE con 256 expertos enrutados por capa |
| Parametros totales | 53.049.065.216 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (sin calibración) en proyecciones de atención, expertos compartidos, MLP denso y expertos enrutados; BF16 en embeddings, norms, routers y capa de salida |
| Idiomas soportados | no disponible |
| Licencia | ergo (licencia personalizada, ver enlace en el modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture of experts con 63 capas MoE y 256 expertos enrutados en cada una de ellas, según la model card del autor de la cuantización. La arquitectura incluye además expertos compartidos, un MLP denso y proyecciones de atención. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la documentación del modelo base Amazon-FMR/Ergo, no incluida en la información disponible.

La innovación técnica de esta versión es el método de cuantización CQ de ThousandML, que no necesita datos de calibración. Tras cuantizar cada matriz, se mide su error de cuantización (error cuadrático medio normalizado); si supera el umbral de -22 dB, la matriz no se cuantiza y permanece en BF16. En este checkpoint eso afecta a 1.445 de los 32.256 expertos enrutados (aproximadamente un 4,5%), casi todos ellos proyecciones down de expertos en capas tardías. Los expertos en precisión completa se almacenan individualmente y se cargan y ejecutan de forma automática. El modelo requiere Transformers 5.26 o superior y kernels nativos compilados que incluyen una verificación de licencia de ThousandML (gratuita durante el acceso anticipado).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Ergo de Amazon.
- Capacidad de cómputo elevada gracias a su naturaleza MoE de 1,1 billones de parámetros con 256 expertos por capa.
- Fine-tuning con adaptadores GCMP sobre la base cuantizada a 4 bits: los expertos enrutados permanecen congelados y el adaptador entrena las capas de atención y las capas densas y de expertos compartidos (seleccionables con `--targets auto`).
- Servido mediante un endpoint compatible con la API de OpenAI a través de `training/serve_cq_hf.py`, con procesamiento de una petición a la vez.
- Soporte de tool calling, agentes, multilingüismo, visión o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización de modelos MoE masivos: el checkpoint permite estudiar el impacto del error de cuantización por matriz y la estrategia de reversión a BF16 en un modelo de 1,1 billones de parámetros, comparando el comportamiento de los expertos cuantizados frente a los que permanecen en precisión completa.
- Fine-tuning de adaptadores GCMP sobre base cuantizada: equipos con clústeres de 8× H200 o 8× B200 pueden entrenar adaptadores de bajo rango sobre las capas de atención y densas sin necesidad de descuantizar el modelo completo, lo que reduce el coste de memoria frente al fine-tuning en BF16.
- Evaluación comparativa de métodos de cuantización: al existir una release oficial de Amazon en MXFP4 (unos 626 GB) y esta versión CQ (unos 645 GB), es posible comparar calidad y comportamiento de ambos esquemas sobre el mismo modelo base.
- Pruebas de concepto de inferencia a gran escala: el script `serve_cq_hf.py` permite levantar un endpoint compatible con OpenAI para validar prompts y flujos de chat antes de invertir en infraestructura de producción.
- Reproducción de experimentos académicos sobre MoE: la arquitectura de 63 capas con 256 expertos enrutados y expertos compartidos ofrece un banco de pruebas realista para estudiar enrutamiento, especialización de expertos y eficiencia de cómputo.
- Desarrollo de pipelines de generación de texto en entornos de investigación con acceso a GPU de datacenter: el modelo puede servir como generador de referencia en experimentos que requieran un modelo de gran escala, siempre que se acepte la limitación de una petición concurrente del servidor incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 601 GiB de memoria GPU, más espacio adicional para activaciones.
- GPU recomendadas: 8× H200 o 8× B200, usando `--split-model` para repartir las capas entre todas las GPU visibles.
- 8× H100 (8 × 80 GB) se considera insuficiente según la model card.
- No cabe en GPU de consumo.
- Almacenamiento: aproximadamente 650 GB de disco para el checkpoint.
- Opciones de despliegue: vLLM no soporta Ergo en sus releases actuales, por lo que el plugin CQ para vLLM tampoco lo cubre. El servido se realiza mediante `training/serve_cq_hf.py` sobre Transformers, con endpoint compatible con OpenAI y una sola petición concurrente; está pensado para pruebas, no para tráfico de producción.
- Entorno: Transformers 5.26 o superior, en un entorno virtual separado del instalador de Training Factory (que fija una versión anterior para vLLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thousandml/Ergo-CQ-4bit | 53.049.065.216 (safetensors) | CQ 4-bit con reversión a BF16 por umbral de error | ~645 GB (601 GiB) | ergo (personalizada) | Hugging Face |
| Amazon-FMR/Ergo (release oficial) | 1,1 billones (según model card) | MXFP4 4-bit | ~626 GB | ergo (personalizada) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El tamaño del checkpoint (unos 645 GB) no es inferior al de la release oficial de Amazon en MXFP4 (unos 626 GB); la ventaja es el control de calidad por matriz y el soporte de fine-tuning GCMP, no la reducción de huella.
- Requiere infraestructura de datacenter (8× H200 o 8× B200); 8× H100 no es suficiente.
- vLLM no soporta Ergo en sus releases actuales, por lo que no hay servido de producción de alto rendimiento disponible con las herramientas estándar.
- El servidor incluido (`serve_cq_hf.py`) procesa una petición a la vez y no está pensado para tráfico de producción.
- Los kernels nativos requieren una verificación de licencia de ThousandML; es gratuita durante el acceso anticipado, pero implica una dependencia de licencia adicional.
- La licencia "ergo" es personalizada; hay que revisar el archivo LICENSE.md del modelo base para conocer las restricciones de uso comercial.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma: no disponible en la información proporcionada.
- El dato de parámetros totales de safetensors (53.049.065.216) no coincide con la cifra de 1,1 billones que menciona la model card; conviene verificar la configuración real del checkpoint antes de planificar el despliegue.
- La cuantización deja 1.445 expertos enrutados en BF16, lo que introduce heterogeneidad de precisión entre expertos y puede afectar a la reproducibilidad de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Ergo-CQ-4bit
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Repositorio Training Factory: https://github.com/thousandml/training-factory
