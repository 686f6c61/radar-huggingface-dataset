# we-dream/pretrain-latent-5kh

## Resumen

we-dream/pretrain-latent-5kh es un modelo de visión-lenguaje-acción (VLA, vision-language-action) publicado por la organización we-dream en Hugging Face. Está etiquetado como "world-action-model" y "latent-action", lo que indica que se trata de un modelo de preentrenamiento orientado a robótica que aprende representaciones latentes de acción a partir de datos, presumiblemente combinando observaciones visuales con comandos de acción. El pipeline declarado es "robotics" y los pesos están en formato safetensors con un total de 22.924.107.603 parámetros (aproximadamente 22,9 mil millones).

El modelo está diseñado para servir como base de preentrenamiento en tareas robóticas, no como un asistente conversacional general. Su relevancia radica en el creciente interés por modelos fundacionales de robótica que puedan transferirse a múltiples plataformas y tareas mediante ajuste fino. El repositorio ocupa 91,7 GB, lo que es coherente con un modelo de ~23B parámetros en precisión completa (bf16/fp16) junto con posibles ficheros adicionales.

La información pública disponible es muy limitada: no se han publicado detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni documentación técnica en la información proporcionada. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia es MIT y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como VLA / world-action-model) |
| Parámetros totales | 22.924.107.603 (~22,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la información disponible. Las etiquetas del repositorio ("vla", "world-action-model", "latent-action", "robotics", "pretraining") sugieren un modelo de visión-lenguaje-acción orientado a robótica, probablemente con un codificador visual, un componente lingüístico y un cabezal de acción que opera sobre representaciones latentes. El nombre "pretrain-latent-5kh" apunta a un preentrenamiento sobre un conjunto de datos con representaciones latentes de acción, aunque no se especifica qué significa "5kh" ni la composición del dataset.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, la presencia de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta si el modelo emplea un transformer estándar, una arquitectura híbrida o mecanismos específicos para el modelado de acciones. Toda esta información debe considerarse no disponible hasta que el autor publique una model card detallada.

## Capacidades

- Modelo de visión-lenguaje-acción (VLA) orientado a robótica: se espera que procese observaciones visuales y comandos en lenguaje para producir acciones, aunque no se detalla el formato exacto de entrada/salida.
- Preentrenamiento con representaciones latentes de acción ("latent-action"), según las etiquetas del repositorio.
- Etiquetado como "world-action-model", lo que sugiere capacidades de modelado del mundo y predicción de acciones, sin documentación adicional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la visión se infiere del carácter VLA, pero no está documentada.

## Casos de uso

- Investigación en robótica de manipulación: usar el modelo como base de preentrenamiento y ajustarlo con datos propios de un brazo robótico para tareas de pick-and-place, aprovechando las representaciones latentes de acción aprendidas.
- Navegación de robots móviles: ajuste fino sobre secuencias de observaciones visuales y comandos de movimiento para políticas de navegación en entornos interiores.
- Aprendizaje por imitación: emplear el modelo como inicialización en pipelines de imitation learning, reduciendo la cantidad de demostraciones necesarias gracias al preentrenamiento.
- Investigación en world models: utilizar el componente de modelado del mundo para predecir consecuencias de acciones y planificar en entornos simulados.
- Benchmarking de modelos VLA: servir como referencia de ~23B parámetros para comparar con otros modelos de robótica en tareas estandarizadas, una vez publicados los resultados.
- Prototipado en simulación: integrar el modelo en entornos como Isaac Sim o MuJoCo para evaluar políticas antes de desplegarlas en hardware real.
- Fine-tuning multitaréa: adaptar el modelo a varias tareas robóticas con un único preentrenamiento compartido, explotando la licencia MIT para uso comercial interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~22,9B parámetros, en bf16/fp16 se requieren aproximadamente 46 GB solo para pesos; en cuantización de 8 bits, unos 23 GB; en 4 bits, unos 12-13 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits y posibles limitaciones de memoria para activaciones.
- ¿Cabe en GPU de consumo? Sí, potencialmente en RTX 4090/3090 con cuantización de 4 bits, aunque el rendimiento y la compatibilidad con el pipeline de robótica no están documentados.
- Opciones de despliegue: no disponible; al ser un modelo VLA, es probable que requiera un stack específico del autor (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| we-dream/pretrain-latent-5kh | ~22,9B | no disponible | MIT | Gated | VLA / world-action-model |
| Alternativas VLA públicas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (por ejemplo, otros VLA de robótica). Se indica "no disponible".

## Limitaciones y advertencias

- Ausencia de model card detallada: no hay documentación sobre arquitectura, datos de entrenamiento ni evaluación, lo que dificulta su uso responsable en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción y posibles restricciones adicionales.
- Idioma limitado al inglés: no se declara soporte multilingüe.
- Riesgo de alucinación y comportamiento impredecible: al ser un modelo de preentrenamiento sin ajuste documentado, las políticas generadas pueden ser inseguras en hardware real.
- Sin benchmarks publicados: imposible verificar su rendimiento frente a alternativas.
- Uso comercial: la licencia MIT lo permite, pero la falta de documentación sobre los datos de entrenamiento impide evaluar riesgos de propiedad intelectual o sesgos.
- Despliegue en robótica: requiere validación exhaustiva en simulación y con protocolos de seguridad antes de operar en entornos físicos.
- Fecha de creación futura (2026-11-07) en los metadatos: conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/pretrain-latent-5kh
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
