# one-chimera-project/Qwen3.5-27B-Stage-4-v2

## Resumen

Qwen3.5-27B-Stage-4-v2 es un ajuste fino (SFT) del modelo Qwen3.5-27B en su variante publicada por Unsloth, desarrollado por el usuario one-chimera-project. El modelo se distribuye en formato transformers/safetensors y está orientado a tareas de generación de texto conversacional, con un pipeline de ajuste supervisado (SFT) realizado mediante TRL sobre hardware H200.

Se trata de la cuarta iteración ("Stage-4-v2") de una serie de fine-tunings sobre la misma base. El modelo base Qwen3.5-27B aporta una arquitectura de transformer denso de aproximadamente 27.000 millones de parámetros, aunque la model card no especifica detalles adicionales sobre contexto, cuantizaciones o idiomas. Es relevante como ejemplo de un pipeline reproducible de SFT con TRL y Hugging Face Jobs, si bien la información publicada es mínima y no incluye benchmarks ni datos de evaluación.

Dado que el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, se trata de un modelo experimental sin validación comunitaria. Toda la información disponible procede de la model card del autor y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5-27B) |
| Parametros totales | No disponible (base ~27B segun nombre del modelo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de unsloth/Qwen3.5-27B, realizado con TRL (versión 1.20.0) sobre Hugging Face Jobs en hardware H200. El entrenamiento se llevó a cabo con Transformers 5.27.1, PyTorch 2.11.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifican el tamaño del dataset de SFT, la composición del mismo, ni si hubo etapas adicionales de RLHF o DPO.

La arquitectura subyacente corresponde al modelo base Qwen3.5-27B, un transformer denso de la familia Qwen. No se documentan innovaciones técnicas propias del ajuste (como decodificación especulativa o atención lineal), y la model card no aporta detalles sobre el proceso de entrenamiento más allá de la mención al SFT y al hardware utilizado.

## Capacidades

- Generación de texto conversacional en formato chat multi-turno (el ejemplo de la model card usa el rol `user`).
- Ajuste orientado a instrucciones mediante SFT, lo que sugiere capacidad de seguir instrucciones.
- Compatibilidad con `transformers` mediante `pipeline("text-generation")` y `device_map="auto"`.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas), lo que permite despliegue gestionado.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Generación de texto conversacional en prototipos: el modelo puede usarse con `transformers` en scripts de prueba para generar respuestas a partir de prompts de usuario, aprovechando su formato de chat.
- Evaluación de pipelines de SFT: sirve como referencia para equipos que quieran reproducir un flujo de ajuste con TRL y Hugging Face Jobs sobre la base Qwen3.5-27B.
- Despliegue en endpoints gestionados: al ser `endpoints_compatible`, puede subirse a infraestructura de inferencia gestionada para pruebas internas.
- Experimentación académica con fine-tuning sobre modelos Qwen: útil como punto de partida para comparar el efecto de distintas etapas de SFT (Stage-4-v2 sugiere una cadena de iteraciones).
- Chatbots internos de baja criticidad: para validar flujos de conversación en entornos de desarrollo antes de pasar a modelos validados.
- Generación de texto en pipelines offline: integrable en scripts por lotes mediante la API de `transformers` cuando no se requiere baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 54 GB para un modelo de 27B (no confirmado por el autor, estimación basada en el tamaño del nombre del modelo).
- Con cuantización a 8 bits: aproximadamente 27-30 GB de VRAM.
- Con cuantización a 4 bits: aproximadamente 14-16 GB de VRAM (si se generan pesos GGUF/AWQ, no publicados por el autor).
- GPU recomendadas: H100/A100 de 80 GB para bf16 sin cuantizar; H200 según la model card (hardware de entrenamiento); RTX 4090 (24 GB) solo con cuantización a 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 o RTX 3090 con cuantización a 4 bits, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: `transformers` con `device_map="auto"`; endpoints gestionados (etiqueta `endpoints_compatible`); vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-27B-Stage-4-v2 | ~27B (segun nombre) | No disponible | No disponible | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-27B (base) | ~27B | No disponible | No disponible | Hugging Face (base de este modelo) |
| Qwen3.5-27B (original) | ~27B | No disponible | No disponible | No disponible en la informacion |

La comparativa se limita a la relación de dependencia con el modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no especifica la licencia de uso; no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base (unsloth/Qwen3.5-27B).
- No hay benchmarks ni evaluación publicada, por lo que el rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes: no existe validación comunitaria ni evidencia de uso en producción.
- No se documentan sesgos, pero al estar ajustado con un dataset de SFT no especificado, existe riesgo de alucinación y de sesgos heredados del dataset de entrenamiento.
- No se especifican idiomas soportados ni longitud de contexto; el uso multilingüe o con contextos largos no está garantizado.
- El nombre "Stage-4-v2" sugiere una cadena de fine-tunings sucesivos; los efectos acumulados de esas etapas no están documentados.
- "Trained with SFT" sin detallar el dataset deja sin control de calidad el comportamiento resultante.
- Para producción, se recomienda validar el modelo frente al base Qwen3.5-27B antes de sustituirlo.

## Enlaces

- [Hugging Face: one-chimera-project/Qwen3.5-27B-Stage-4-v2](https://huggingface.co/one-chimera-project/Qwen3.5-27B-Stage-4-v2)
- [Modelo base: unsloth/Qwen3.5-27B](https://huggingface.co/unsloth/Qwen3.5-27B)
- [TRL (repositorio)](https://github.com/huggingface/trl)
