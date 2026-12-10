# RhizomeResearch/tabpfn-v3-classifier-binary

## Resumen

tabpfn-v3-classifier-binary es un checkpoint del modelo fundacional tabular TabPFN-3, desarrollado originalmente por Prior Labs y convertido al ecosistema Meristax (JAX/Equinox) por RhizomeResearch. TabPFN-3 es un transformer disenado especificamente para resolver tareas de clasificacion y regresion sobre tablas nuevas mediante aprendizaje en contexto (in-context learning): dado un conjunto de entrenamiento embebido en el propio prompt, el modelo realiza la prediccion en un unico paso hacia delante, sin necesidad de entrenamiento por gradiente ni ajuste fino sobre los datos del usuario.

Esta variante concreta esta especializada en clasificacion binaria. El checkpoint contiene 53.153.136 parametros y se distribuye en formato safetensors con un peso de aproximadamente 212,7 MB, lo que lo hace muy ligero en comparacion con los grandes modelos de lenguaje. Su relevancia actual radica en que elimina el coste de entrenamiento tradicional en problemas tabulares, un dominio donde los gradient-boosted trees (XGBoost, LightGBM, CatBoost) han dominado historicamente, ofreciendo una alternativa de inferencia directa y reproducible.

La licencia es la TabPFN-3 License v1.0, heredada del modelo upstream, no las licencias MIT y Apache-2.0 de Meristax. Se trata de una conversion independiente, no de un lanzamiento oficial de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TabPFN-3, in-context learning tabular) |
| Parametros totales | 53.153.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | TabPFN-3 License v1.0 (tabpfn-3-license-v1.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un transformer basado en el diseno TabPFN-3 de Prior Labs, orientado a clasificacion tabular mediante in-context learning. En lugar de entrenar un modelo sobre la tabla objetivo, se le presenta el conjunto de entrenamiento como contexto y el modelo infiere la etiqueta de las filas de test en un solo forward pass. La implementacion distribuida por RhizomeResearch esta escrita en JAX con Equinox y empaquetada dentro de la libreria Meristax, que agrupa modelos multimodales.

Los pesos se convirtieron desde un archivo original de Equimo 1.1.1-a6 (checkpoint `tabpfn-v3-classifier-v3_20260417_binary.ckpt` del repositorio `Prior-Labs/tabpfn_3`) al layout de parametros JAX/Equinox de Meristax. La carga verifica cada archivo descargado contra su digest SHA-256. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; el informe tecnico referenciado es el documento principal para esos detalles.

## Capacidades

- Clasificacion binaria tabular mediante in-context learning en un unico forward pass.
- Inferencia sin entrenamiento por gradiente sobre la tabla del usuario.
- Acepta ejemplos no batcheados; el batching se realiza con `jax.vmap`.
- Carga de pesos en precision o dispositivo alternativo mediante `dtype=` y `device=`.
- Verificacion de integridad de los pesos mediante SHA-256.
- No es un modelo linguistico: no genera texto, no soporta tool calling ni agentes.
- No se documentan capacidades multimodales, de vision ni de audio en esta variante.

## Casos de uso

- Clasificacion binaria rapida en prototipos: dado un CSV con etiquetas binarias, se pasa el conjunto de entrenamiento como contexto y se obtienen predicciones sin entrenar, ideal para validar hipotesis en minutos.
- Sustitucion de baseline en pipelines de ciencia de datos: usar el modelo como referencia zero-shot antes de invertir en ingenieria de caracteristicas o ajuste de hiperparametros de gradient boosting.
- Clasificacion de riesgo en dominios con datos tabulares estructurados (por ejemplo, scoring de credito o deteccion de fraude binaria), aprovechando la inferencia directa para escenarios de bajo volumen donde el coste de entrenamiento no se amortiza.
- Investigacion en meta-aprendizaje: servir como punto de comparacion controlado frente a metodos de aprendizaje supervisado clasico en experimentos reproducibles sobre JAX.
- Despliegue en entornos con recursos limitados: con 53 millones de parametros y ~213 MB de pesos, cabe en CPU y en GPUs de gama baja para inferencia por lotes pequenos.
- Integracion en pipelines de validacion automatizada: ejecutar clasificaciones binarias sobre tablas nuevas dentro de un flujo CI/CD de ciencia de datos, con verificacion de integridad de pesos en cada carga.
- Educacion y docencia: ilustrar el paradigma de in-context learning tabular con un modelo ligero y de codigo abierto (bajo su licencia especifica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El informe tecnico de TabPFN-3 (arXiv:2605.13986) es la fuente indicada para consultar las metricas del modelo upstream, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en precision completa (212,7 MB de checkpoint); el consumo real depende del tamano de la tabla de contexto, que puede dominar el uso de memoria.
- GPU recomendadas: cualquier GPU con JAX/CUDA funcional; el modelo es lo suficientemente pequeno para ejecutarse en GPUs de consumo como RTX 3060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU para tablas pequenas.
- Opciones de despliegue: libreria Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen del numero de filas de contexto y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-classifier-binary (este) | 53.153.136 | no disponible | Clasificacion binaria tabular | TabPFN-3 License v1.0 | Hugging Face (conversion Meristax) |
| Prior-Labs/tabpfn_3 (upstream) | no disponible | no disponible | Clasificacion y regresion tabular | TabPFN-3 License v1.0 | Hugging Face (oficial) |
| XGBoost / LightGBM | no aplica (arboles) | no aplica | Clasificacion/regresion tabular | Apache-2.0 / MIT | Amplia |
| TabPFN v2 (referencia previa) | no disponible | no disponible | Clasificacion tabular | licencia propia | Hugging Face |

La comparacion con gradient boosting es la mas relevante en la practica: TabPFN-3 ofrece inferencia sin entrenamiento, mientras que XGBoost y LightGBM requieren ajuste pero escalan mejor a tablas muy grandes. No se dispone de cifras de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: TabPFN-3 License v1.0, distinta de las licencias permisivas de Meristax; revisar los terminos actuales antes de uso comercial, ya que pueden cambiar upstream.
- Conversion no oficial: es una conversion independiente de RhizomeResearch, sin aval de los autores originales.
- Especializacion limitada: esta variante solo cubre clasificacion binaria; para multiclase, regresion, datos fuera de distribucion o series temporales existen otros checkpoints.
- Contexto y escalabilidad: el rendimiento depende del tamano de la tabla de contexto; tablas muy grandes pueden degradar la latencia o exceder la capacidad del modelo.
- Riesgo de alucinacion: como modelo generativo de predicciones, puede producir clasificaciones erroneas sin senal de incertidumbre calibrada documentada.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; los sesgos de los datos de entrenamiento upstream pueden propagarse.
- Idiomas: no aplica, es un modelo tabular, no linguistico.
- Sin benchmarks publicados en esta ficha: no se puede garantizar rendimiento frente a alternativas sin consultar el informe tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-classifier-binary
- Modelo upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Repositorio TabPFN (Prior Labs): https://github.com/PriorLabs/TabPFN
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Informe tecnico TabPFN-3: https://arxiv.org/abs/2605.13986
- Licencia TabPFN-3: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
