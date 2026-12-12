# SynhalaAI/Tharushi-Gemma4-E2B-DPO

## Resumen

Tharushi-Gemma4-E2B-DPO es un ajuste fino del modelo Gemma 4 E2B instructivo publicado por el usuario SynhalaAI en Hugging Face. El nombre sugiere que se ha aplicado un proceso de optimizacion por preferencias humanas (DPO, Direct Preference Optimization) sobre la variante cuantizada en 4 bits de Gemma 4 E2B, un modelo de la familia Gemma de Google con arquitectura transformer y aproximadamente dos mil millones de parametros efectivos. El modelo base declarado es `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, lo que indica que el entrenamiento se realizo sobre pesos ya cuantizados mediante la libreria Unsloth, orientada a fine-tuning eficiente en memoria.

El modelo esta orientado a generacion de texto y declara soporte para ingles (en) y cingales (si), lo que lo convierte en un candidato para aplicaciones bilingues en el contexto de Sri Lanka. El repositorio ocupa 0,3 GB, un tamano coherente con pesos cuantizados a 4 bits de un modelo de ~2B de parametros, y emplea el formato safetensors junto con la libreria transformers.

La relevancia actual del modelo es limitada: la propia model card indica explicitamente que el modelo "no ha sido publicado oficialmente todavia" y que la informacion de uso, datos de entrenamiento y resultados de evaluacion se publicaran proximamente. No hay descargas ni likes registrados, y no se dispone de pipeline declarado ni licencia especificada. Cualquier evaluacion debe considerarse preliminar hasta que el autor complete la documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles no disponibles |
| Parametros totales | no disponible (el nombre E2B sugiere ~2B efectivos, sin confirmar) |
| Parametros activos | no disponible (no se confirma si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenado sobre pesos bnb-4bit; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en), cingales (si) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino del checkpoint `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, es decir, una version instructiva de Gemma 4 E2B ya cuantizada a 4 bits con bitsandbytes y optimizada para entrenamiento con Unsloth. El sufijo DPO del nombre indica que se ha aplicado Direct Preference Optimization, una tecnica de alineacion que ajusta el modelo sobre pares de respuestas preferidas y rechazadas sin necesidad de un modelo de recompensa separado. No obstante, la model card no confirma explicitamente la tecnica ni detalla el dataset de preferencias utilizado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF adicional, innovaciones tecnicas como decodificacion especulativa o atencion lineal, ni la configuracion exacta de hiperparametros. La etiqueta `unsloth` en los tags y la mencion a `text-generation-inference` sugieren compatibilidad con pipelines de despliegue estandar, pero no se aportan detalles tecnicos adicionales. Toda la informacion de arquitectura y entrenamiento queda pendiente de la publicacion oficial anunciada por el autor.

## Capacidades

- Generacion de texto en ingles y cingales, segun los idiomas declarados en la model card.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 E2B instructivo (no verificado en este ajuste).
- Alineacion por preferencias mediante DPO, orientada a mejorar la calidad y utilidad de las respuestas (no documentada en detalle).
- Compatibilidad con transformers y text-generation-inference, segun los tags del repositorio.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.
- Capacidades multilingues adicionales mas alla de en y si: no disponible.

## Casos de uso

- Asistencia conversacional bilingue ingles-cingales: el modelo declara soporte para ambos idiomas, por lo que podria emplearse en chatbots de atencion al usuario para comunidades de Sri Lanka, aunque la calidad en cingales no esta evaluada.
- Generacion de texto en aplicaciones de bajo recursos: con pesos de 0,3 GB en formato 4 bits, es adecuado para entornos con VRAM limitada o despliegue en CPU mediante herramientas de cuantizacion adicional.
- Prototipado rapido de ajustes DPO: sirve como referencia para investigadores que quieran replicar o comparar pipelines de alineacion sobre modelos Gemma pequenos con Unsloth.
- Filtrado y clasificacion de texto: un modelo de ~2B puede emplearse para tareas de etiquetado, resumen o extraccion en lotes donde la latencia no es critica.
- Educacion y experimentacion: util como caso de estudio de fine-tuning eficiente en memoria sobre pesos cuantizados a 4 bits.
- Traduccion asistida ingles-cingales en borradores internos: con supervision humana, dado que no hay evaluacion publicada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluacion se publicaran en la version oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB en safetensors a 4 bits; en la practica se recomienda al menos 2-4 GB de VRAM para margen de activaciones y contexto.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema, aunque no se han publicado requisitos oficiales.
- Cabe en GPU consumer: probablemente si, en cualquier GPU con 4 GB o mas de VRAM, aunque no confirmado por el autor.
- Opciones de despliegue: transformers y text-generation-inference segun los tags; llama.cpp, Ollama o vLLM no estan confirmados, y requeririan conversion a GGUF u otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tharushi-Gemma4-E2B-DPO | no disponible (~2B segun nombre) | no disponible | no disponible | Repositorio publico, sin publicacion oficial |
| Gemma 4 E2B instructivo (base) | ~2B | no disponible | Terminos de Gemma (no confirmado) | Publico en Hugging Face |
| Modelos de ~2B de otras familias (p. ej. Qwen, Llama) | ~1,5-3B | variable | variable | Publicos |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa fiable con alternativas. La comparativa queda limitada a parametros y disponibilidad.

## Limitaciones y advertencias

- Modelo no publicado oficialmente: la model card advierte de que el lanzamiento esta pendiente y que la documentacion, datos de entrenamiento y evaluacion se publicaran mas adelante.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones derivadas del modelo base Gemma.
- Sin evaluacion publicada: no hay benchmarks que permitan estimar la calidad real del ajuste DPO.
- Riesgo de alucinacion: inherente a los modelos de ~2B de parametros, especialmente en tareas de conocimiento factual.
- Cobertura limitada de idiomas: solo ingles y cingales declarados; el rendimiento en castellano no esta soportado ni evaluado.
- Entrenado sobre pesos cuantizados a 4 bits: puede haber perdida de precision respecto al modelo original en punto flotante.
- Sin datos de sesgos: no se ha documentado la composicion del dataset de preferencias, por lo que no se pueden evaluar sesgos especificos.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SynhalaAI/Tharushi-Gemma4-E2B-DPO
- Perfil del autor: https://huggingface.co/SynhalaAI
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
