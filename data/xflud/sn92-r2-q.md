# xflud/sn92-r2-q

## Resumen

xflud/sn92-r2-q es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario xflud en Hugging Face. Por los tags asociados (gemma4, reax, bittensor, sn92) se trata de un modelo derivado de la familia Gemma, adaptado para el ecosistema de Bittensor, concretamente para la subred 92 (SN92), una red descentralizada de mineros y validadores que entrenan y evaluan modelos de IA de forma colaborativa. El modelo tiene 31.273.088.876 parametros (aproximadamente 31B), lo que lo situa en la gama de modelos grandes de proposito general.

El repositorio se publico el 5 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes, lo que sugiere que es una publicacion reciente o de circulacion limitada dentro de la comunidad de la subred. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia de este modelo radica en su vinculacion con el entrenamiento incentivado por la red Bittensor, un paradigma en el que los participantes compiten por producir el mejor modelo segun las metricas definidas por la subred. Al estar construido sobre karpo-decision-31B, hereda las capacidades del modelo base y anade el ajuste especifico de la ronda 2 (r2) de la subred 92.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, segun tags; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags, que apuntan a una base Gemma 4 (gemma4) y a un ajuste fino sobre MachinePulseAI/karpo-decision-31B. No se especifican el numero de capas, la dimension de los embeddings, el tipo de atencion ni si se emplean tecnicas como atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El prefijo "reax" en los tags sugiere la integracion con el framework Reax, asociado al entrenamiento de agentes o modelos dentro de ecosistemas de incentivos. El tag "sn92" identifica la subred 92 de Bittensor, lo que implica que el ajuste se realizo en el contexto de una competicion de mineros de esa subred. El sufijo "r2" indica que corresponde a la ronda 2. No hay informacion publica sobre la funcion de perdida, el regimen de entrenamiento ni las innovaciones tecnicas empleadas.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base de 31B parametros.
- Capacidades de codigo y matematicas presumiblemente presentes por la escala del modelo, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking o vision: no disponible.
- Orientacion a tareas de decision (por el nombre "decision" del modelo base), posiblemente clasificacion, seleccion de respuestas o evaluacion, aunque sin documentacion que lo confirme.

## Casos de uso

- Participacion en la subred 92 de Bittensor: el modelo se puede desplegar como candidato de minero o validador en la competicion de la SN92, evaluando su rendimiento frente a las metricas de la subred.
- Experimentacion con ajustes finos sobre Gemma 4: sirve como punto de partida para investigadores que quieran estudiar el efecto del entrenamiento incentivado sobre un modelo base de 31B.
- Evaluacion comparativa de modelos de decision: util para medir como se comporta un fine-tune de subred frente al modelo base karpo-decision-31B en tareas de seleccion o clasificacion.
- Investigacion sobre ecosistemas descentralizados de IA: permite analizar la calidad de los modelos producidos por mineros de Bittensor y su viabilidad frente a modelos entrenados de forma centralizada.
- Reproduccion de pipelines de entrenamiento: al estar publicado con licencia Apache 2.0, puede usarse para replicar el proceso de ajuste y comparar resultados entre rondas.
- Base para despliegues internos de generacion de texto: con 31B parametros y licencia permisiva, es candidato para prototipos en entornos con GPUs de 80 GB, siempre que se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: en torno a 16-20 GB, posible en una RTX 4090 (24 GB) o RTX 3090, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; RTX 4090 o A6000 para cuantizaciones agresivas.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs de 24 GB, aunque sin garantias al no existir versiones GGUF publicadas.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF), asi como transformers con accelerate para carga por capas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xflud/sn92-r2-q | ~31B | no disponible | Apache 2.0 | Gated en Hugging Face |
| MachinePulseAI/karpo-decision-31B (base) | ~31B | no disponible | no disponible | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto |
| Qwen2.5 32B (referencia de tamano) | 32B | 128K | Apache 2.0 | Abierto |

La comparativa con Gemma 2 27B y Qwen2.5 32B es orientativa por tamano; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Documentacion escasa: no hay model card detallada, benchmarks ni especificaciones de contexto o idiomas, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; sin datos de evaluacion no se puede acotar.
- Sesgos conocidos: no documentados; al derivar de Gemma 4 y de un fine-tune de subred, puede heredar sesgos del corpus de entrenamiento original y del dataset de la competicion.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base karpo-decision-31B y la familia Gemma no impongan restricciones adicionales (Gemma suele tener su propia licencia con condiciones de uso).
- Sin garantias de soporte: al ser una publicacion de un usuario individual con cero descargas, no hay comunidad ni mantenimiento documentado.
- Fecha de publicacion futura (diciembre de 2026): conviene verificar la autenticidad y procedencia del repositorio antes de usarlo en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/xflud/sn92-r2-q
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (ecosistema de subredes): https://bittensor.com
- Documentacion de subredes de Bittensor: https://docs.bittensor.com
