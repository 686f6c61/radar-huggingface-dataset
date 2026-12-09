# OneScience-Group/FengWu

## Resumen

FengWu es un modelo fundacional de predicción meteorológica global de medio plazo desarrollado por el Shanghai Artificial Intelligence Laboratory (Shanghai AI Lab) junto con varias universidades, y reproducido en este repositorio por la comunidad OneScience. A diferencia de los modelos climáticos tradicionales basados en ecuaciones físicas, FengWu emplea un enfoque de aprendizaje profundo multimodal y multitarea entrenado exclusivamente sobre datos de reanálisis ERA5. Su relevancia radica en que ha sido adoptado por organismos como el Hong Kong Observatory para predicción operativa, y su artículo fundacional (arXiv:2304.02948) demuestra que extiende la habilidad de predicción global de medio plazo más allá de los 10 días de antelación.

El repositorio de OneScience-Group/FengWu es una reproducción del artículo original y proporciona el código, la configuración de entrenamiento y los pesos entrenados sobre 39 años de datos de reanálisis ERA5 (los pesos se indican como pendientes de subida en el momento de la ficha). El modelo está etiquetado para ciencias de la Tierra y predicción meteorológica de corto a medio plazo, con soporte de idiomas en inglés y chino en la documentación, y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo de dominio científico (no un LLM de propósito general): no genera texto ni código, sino campos meteorológicos globales. Su pipeline en Hugging Face figura como no disponible y el número de descargas es reducido (37), lo que refleja que es un artefacto de investigación más que un servicio listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aprendizaje profundo multimodal y multitarea (no basada en ecuaciones físicas); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana temporal de predicción de medio plazo, más de 10 días según el paper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentación) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); pesos entrenados sobre 39 años de ERA5 en `weights/` |
| Framework | PyTorch (GPU y DCU con DTK 25.04.2+) |
| Datos de entrenamiento | ERA5 reanálisis (dataset OneScience/ERA5, en HDF5) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

FengWu se construye sobre un enfoque de aprendizaje profundo multimodal y multitarea que prescinde de las ecuaciones físicas tradicionales de la predicción numérica del tiempo. El modelo se entrena íntegramente sobre datos de reanálisis ERA5, que actúan como verdad de referencia para aprender la dinámica atmosférica directamente de los datos. La model card no detalla el número de capas, la dimensión oculta ni el recuento exacto de parámetros, por lo que esos datos figuran como no disponibles.

El repositorio de OneScience reproduce el artículo original y ofrece pesos entrenados sobre 39 años de ERA5. El flujo de entrenamiento se ejecuta con `scripts/train.py` (mono-GPU) o mediante `torchrun` con 8 procesos por nodo para multi-GPU, guardando checkpoints en `data/checkpoints/model_bak.pth`. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo científico.

## Capacidades

- Predicción meteorológica global de corto a medio plazo (más de 10 días de antelación según el artículo fundacional).
- Modelado multimodal y multitarea de variables atmosféricas a partir de reanálisis ERA5.
- Entrenamiento reproducible sobre datos ERA5 en formato HDF5.
- Inferencia por lotes con salida a `result/output/`.
- Evaluación y visualización de resultados por fecha y variable mediante `scripts/result.py`.
- Entrenamiento distribuido multi-GPU con `torchrun`.
- Ejecución en GPU y en aceleradores DCU (requiere DTK 25.04.2 o superior).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM; no es un modelo de lenguaje generativo.

## Casos de uso

- Predicción operativa de medio plazo: el modelo genera campos meteorológicos globales con más de 10 días de antelación, lo que lo hace adecuado para centros meteorológicos que necesitan extender la habilidad predictiva más allá de los modelos físicos tradicionales; el Hong Kong Observatory ya lo ha adoptado con este fin.
- Entrenamiento e investigación en AI4S: investigadores pueden reentrenar FengWu sobre ERA5 HDF5 usando `scripts/train.py` para estudiar variantes arquitectónicas o de datos sin partir de cero.
- Validación rápida local: con datos sintéticos se verifica la carga de datos, el entrenamiento, la inferencia y la visualización antes de lanzar ejecuciones costosas, reduciendo el ciclo de depuración.
- Experimentación multi-GPU en clústeres: el soporte de `torchrun` con 8 procesos por nodo permite escalar el entrenamiento en infraestructuras GPU o DCU, útil para grupos con clústeres HPC.
- Evaluación comparativa de modelos meteorológicos: la función de visualización por fecha y variable facilita contrastar las predicciones de FengWu con reanálisis u otros modelos en estudios de verificación.
- Docencia y divulgación en ciencias de la Tierra: el paquete autónomo y el entorno OneCode permiten ejecutar el modelo sin montar infraestructura propia, adecuado para cursos y talleres.
- Prototipado en entornos DCU: organizaciones con aceleradores DCU pueden desplegar el modelo instalando DTK y el extra `onescience[earth-dcu]`, ampliando las opciones de hardware más allá de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo sirve para importación y verificación de conectividad a pequeña escala, con velocidad muy reducida.
- VRAM estimada para inferencia: no disponible (el recuento de parámetros no se documenta).
- GPU recomendadas: no se especifican modelos concretos; se indica únicamente "GPU o DCU".
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12`, instalando `onescience[earth-gpu]`.
- Despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y `torchrun` para multi-GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| FengWu (OneScience) | Predicción meteorológica global de medio plazo | ERA5 (39 años) | Apache 2.0 | Pesos en preparación; código en HF/GitHub/Gitee |
| Modelos de predicción numérica tradicional (p. ej. IFS/GFS) | Físico-numérico | Asimilación de observaciones | Propietaria/institucional | Operativa |
| Otros modelos de IA meteorológica (p. ej. Pangu-Weather, GraphCast) | Aprendizaje profundo | Reanálisis | Varía | Varía |

No se dispone en la información proporcionada de parámetros, contexto ni resultados de benchmarks de los modelos alternativos, por lo que la comparación cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con ERA5, el modelo hereda los sesgos y las limitaciones del reanálisis, sin asimilación directa de observaciones en tiempo real.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de predicciones físicamente inconsistentes fuera del régimen cubierto por los datos de entrenamiento.
- Limitaciones de contexto o idioma: la ventana predictiva se limita al medio plazo (más de 10 días según el paper); los idiomas en/zh se refieren a la documentación, no a capacidades generativas.
- Pesos: la model card indica que los pesos entrenados sobre 39 años de ERA5 se subirán próximamente; en el momento de la ficha pueden no estar disponibles, lo que impide la inferencia directa.
- Datos: el repositorio de ERA5 contiene solo una porción del dataset completo por límites de tamaño, lo que puede afectar a la reproducibilidad del entrenamiento completo.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio es una reproducción del artículo original; conviene citar el paper original (arXiv:2304.02948).
- Producción: el pipeline figura como no disponible y las descargas son muy bajas (37), por lo que no debe tratarse como un servicio maduro sin validación propia.
- Hardware: sin GPU o DCU el entrenamiento e inferencia completos son inviables en la práctica.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/FengWu
- Artículo: https://arxiv.org/abs/2304.02948
- Dataset ERA5 (OneScience): https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills GitHub: https://github.com/onescience-ai/oneskills
- Repositorio Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
