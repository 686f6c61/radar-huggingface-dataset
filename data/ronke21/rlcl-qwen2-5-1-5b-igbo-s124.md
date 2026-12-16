# ronke21/rlcl-Qwen2.5-1.5B-igbo-s124

## Resumen

rlcl-Qwen2.5-1.5B-igbo-s124 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, publicado por el usuario ronke21 en Hugging Face. Segun las etiquetas del repositorio, se trata de un modelo derivado mediante tecnicas de RLCL (aprendizaje continuo con refuerzo, por sus siglas en ingles) orientado al idioma igbo, con el objetivo declarado de estudiar el olvido catastrofico ("forgetting") durante el ajuste. El resultado es un modelo conversacional obtenido fusionando adaptadores LoRA sobre el modelo base.

El modelo conserva la arquitectura Qwen2 del original, con 1.543.714.304 parametros (aproximadamente 1.500 millones) y un tamano de repositorio de 3,1 GB en formato safetensors. Esta pensado para generacion de texto y es compatible con text-generation-inference y endpoints de Hugging Face. Su relevancia es principalmente de investigacion: es un ejemplo de experimento de ajuste continuo sobre un modelo pequeno para un idioma de bajos recursos como el igbo, con acceso restringido (gated) que requiere aceptar condiciones en la plataforma.

La informacion disponible en la ficha del Hub es muy limitada: no se especifican licencia, idiomas soportados ni detalles del dataset de entrenamiento, por lo que varios apartados de esta ficha indican explicitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (etiqueta del repo sugiere enfoque en igbo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only de la familia Qwen2 con atencion causal estandar y 1,5 mil millones de parametros. Sobre ese modelo base se aplico un ajuste fino con adaptadores LoRA que posteriormente se fusionaron en los pesos ("lora-merged"), segun las etiquetas del repositorio. La nomenclatura "rlcl" y la etiqueta "forgetting" indican que el entrenamiento se enmarco en un experimento de aprendizaje continuo con refuerzo, probablemente orientado a evaluar cuanto conocimiento previo del modelo se pierde al adaptarlo a un nuevo idioma o tarea (igbo, segun el sufijo "igbo-s124").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). Todo ello debe considerarse no disponible a partir de la informacion publicada.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Qwen2.5-1.5B.
- Razonamiento basico y respuesta a instrucciones heredados del modelo base.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte potencial de tool calling / function calling (heredado de Qwen2.5, no confirmado en este ajuste).
- Capacidades multilingues del modelo base, con posible enfasis adicional en igbo segun la nomenclatura del repositorio.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como caso de estudio para medir la perdida de capacidades del Qwen2.5-1.5B original tras el ajuste continuo con RLCL, comparando benchmarks antes y despues del entrenamiento.
- Procesamiento de texto en igbo: generacion y continuacion de texto en igbo para tareas de bajo recurso, aprovechando el enfoque declarado del ajuste.
- Experimentos academicos de ajuste continuo: replicar la metodologia LoRA fusionada sobre modelos pequenos para validar tecnicas de mitigacion del olvido.
- Prototipado de asistentes conversacionales multilingues de bajo coste: al ser un modelo de 1,5B, puede desplegarse en entornos con recursos limitados para pruebas de concepto.
- Evaluacion comparativa de modelos pequenos: usar el checkpoint como referencia en estudios que comparan modelos de ~1,5B en tareas de generacion de texto.
- Generacion de datos sinteticos en igbo: producir corpus de texto para tareas posteriores de entrenamiento o evaluacion, siempre que la calidad del ajuste se valide previamente.
- Integracion en pipelines de text-generation-inference: el modelo es compatible con TGI, lo que permite desplegarlo detras de una API compatible con endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 a 4 GB para los pesos (1,5B parametros a 2 bytes por parametro) mas memoria para el contexto y el estado de la cache KV.
- Cuantizacion en 8 bits: aproximadamente 1,8 a 2,5 GB de VRAM.
- Cuantizacion en 4 bits (si se generan pesos GGUF o AWQ, no publicados): aproximadamente 1 a 1,5 GB de VRAM.
- GPU recomendadas: cabe con holgura en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) y RTX 4090 (24 GB). En GPUs de datacenter como A100 o H100 sobra capacidad y se puede aumentar el tamano de lote.
- Despliegue: compatible con text-generation-inference (TGI) segun las etiquetas; tambien deberia ser convertible a GGUF para llama.cpp y Ollama, aunque no hay conversiones publicadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-igbo-s124 | 1,5B | no disponible | no disponible | Acceso restringido (gated) |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens (segun documentacion publica del modelo base) | Apache 2.0 (segun documentacion publica del modelo base) | Publico en Hugging Face |
| Llama-3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Publico en Hugging Face |
| Gemma-2-2B | 2,6B | 8.192 tokens | Gemma Terms of Use | Publico en Hugging Face |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas fichas del Hub.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que limita su uso inmediato.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base Qwen2.5-1.5B tiene licencia Apache 2.0, pero la ficha de este ajuste no la declara.
- Riesgo de olvido catastrofico: por la propia naturaleza del experimento (etiqueta "forgetting"), es probable que el ajuste haya degradado capacidades del modelo base en otros idiomas o tareas; debe validarse antes de usar en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste sobre un modelo pequeno entrenado principalmente en datos web, es esperable que herede sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 1,5B tienden a alucinar mas que modelos mayores.
- Idiomas soportados no declarados: la cobertura multilingue no esta confirmada, y el enfasis en igbo puede implicar un rendimiento reducido en castellano u otros idiomas.
- Longitud de contexto no confirmada: aunque el modelo base Qwen2.5-1.5B soporta 32.768 tokens segun su documentacion, no se ha verificado que este ajuste conserve esa ventana.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del ajuste, lo que dificulta su evaluacion objetiva.
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni validacion externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
