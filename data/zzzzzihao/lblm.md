# zzzzzihao/LBLM

## Resumen

LBLM (Lorentz Busemann Language Models) es un modelo de lenguaje causal de tipo base, desarrollado por Zihao Liu y Menglin Yang (LiuGEO), que se presenta como el checkpoint base del articulo "Lorentz Busemann Language Models for Efficient Hyperbolic Language Modeling", aceptado en ICLR 2027. Su principal innovacion tecnica es el uso de una capa de salida basada en la distancia de Busemann en espacio hiperbolico de Lorentz (`busemann_R`), que sustituye al proyeccion lineal habitual sobre el vocabulario para puntuar tokens.

El checkpoint tiene 2.818.575.452 parametros (incluyendo los value embeddings) y cuenta con 32 capas, hidden size de 2.048 y 16 cabezas de atencion, con una ventana de contexto de 2.048 tokens. Se entreno sobre 20.132.659.200 tokens y utiliza una atencion hibrida: tres capas de ventana corta seguidas de una capa de contexto completo. La implementacion adapta el codigo de nanochat de Karpathy.

Es relevante en la actualidad porque explora la modelizacion del lenguaje en geometrias hiperbolicas, un area de investigacion activa para representar estructuras jerarquicas del lenguaje (taxonomias, relaciones semanticas) con menor distorsion que el espacio euclideo. El modelo se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code=True` para cargarse con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida (3 capas de ventana corta + 1 capa de contexto completo) y capa de salida Lorentz Busemann (`busemann_R`) |
| Parametros totales | 2.818.575.452 (incluyendo value embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card; pesos originales en FP32 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye aviso MIT upstream de nanochat) |
| Formato de pesos | Safetensors (20 shards) y PyTorch nativo (`model_009600.pt`) |
| Capas / hidden size / cabezas | 32 / 2.048 / 16 |
| Vocabulario | 32.768 tokens |
| Precision por defecto en inferencia | FP32 |
| Tokens de entrenamiento | 20.132.659.200 |
| Version del checkpoint | Paso 9.600 |

## Arquitectura y entrenamiento

LBLM emplea un transformer causal con 32 capas, hidden size de 2.048 y 16 cabezas de atencion. El esquema de atencion es hibrido: tres capas de ventana corta seguidas de una capa de contexto completo, lo que reduce el coste computacional en secuencias largas a cambio de una mezcla entre informacion local y global. El elemento diferencial es la capa de salida: en lugar de una proyeccion lineal estandar sobre el vocabulario, el modelo usa una capa Lorentz Busemann que puntua cada token del vocabulario mediante la distancia de Busemann en el modelo hiperbolico de Lorentz. La implementacion adapta el codigo de nanochat de Karpathy y requiere codigo personalizado (`modeling_lblm.py` y `configuration_lblm.py`).

El modelo se entreno sobre 20.132.659.200 tokens, con vocabulario de 32.768 tokens y contexto maximo de 2.048 tokens. Los pesos estan disponibles en precision original FP32 y BF16, y la precision recomendada en inferencia es FP32. No se documenta en la model card el uso de RLHF, DPO u otras tecnicas de alineacion; se trata de un checkpoint base sin plantilla de chat ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva (text completion) en modo base, sin ajuste por instrucciones.
- Modelado causal del lenguaje con ventana de 2.048 tokens.
- Puntuacion de probabilidad de tokens mediante la capa Lorentz Busemann, util para metricas de evaluacion como CORE y BPB.
- Capacidad implicita de representacion jerarquica derivada de la geometria hiperbolica de la capa de salida.
- No dispone de plantilla de chat ni de modo instruct; no se documenta soporte de tool calling ni function calling.
- No se documenta soporte multilingue especifico ni capacidades de vision o audio.
- Compatible con el tokenizer de Transformers; anade automaticamente un token de inicio de documento (ID 32759), que tambien actua como token de parada y de padding.

## Casos de uso

- Experimentacion en investigacion sobre modelizacion hiperbolica: el modelo sirve como checkpoint de referencia para reproducir los resultados CORE y BPB del articulo ICLR 2027, usando los scripts de evaluacion del repositorio GitHub.
- Evaluacion de geometrias de salida alternativas: investigadores que comparan capas de salida euclideas frente a Lorentz Busemann pueden partir de este checkpoint base y del codigo de referencia.
- Generacion de texto de dominio general en modo completado: util para pruebas de laboratorio donde se necesita un modelo causal base con vocabulario y contexto acotados (2.048 tokens).
- Benchmarking academico de modelos pequenos: con 2.818 M de parametros y 20 B de tokens de entrenamiento, es un punto de comparacion controlado para estudios de escalado y arquitectura.
- Base para fine-tuning experimental: al ser un checkpoint base y Apache 2.0, puede tomarse como punto de partida para experimentos de ajuste supervisado en tareas acotadas.
- Desarrollo de infraestructura de inferencia hiperbolica: el codigo personalizado y la salida `busemann_R` permiten validar runtimes y kernels especificos antes de adoptarlos en modelos mayores.
- Investigacion en representaciones jerarquicas: su espacio hiperbolico de salida puede estudiarse para tareas de jerarquia de tokens, relacion entre conceptos o analisis semantico en embebidos de vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion CORE y BPB se realiza con los scripts del repositorio de GitHub (seccion "Evaluate"), pero no incluye cifras en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.818 M de parametros, ~11,3 GB en FP32, ~5,6 GB en BF16 y ~2,8 GB en 8 bits; no se documentan formatos cuantizados oficiales, por lo que las cifras en 8 y 4 bits son estimaciones teoricas.
- Precision por defecto recomendada: FP32 (segun la model card).
- GPU recomendadas: A100, H100 o GPUs con al menos ~12 GB de VRAM para FP32; RTX 3090, RTX 4090 o L4 son suficientes para BF16.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas en BF16 (por ejemplo RTX 3070, RTX 4060 Ti, RTX 3070 Ti) y en tarjetas de 12-16 GB en FP32.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (probado con Python 3.10, PyTorch 2.9.1, Transformers 4.57.3 y Safetensors 0.6.2). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La arquitectura personalizada y la capa Lorentz Busemann requieren codigo custom, lo que limita el uso de runtimes estandar.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: el repo ocupa 18,0 GB (20 shards de safetensors mas el formato nativo). El prompt y la finalizacion juntos deben mantenerse dentro de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LBLM (este) | 2.818 M | 2.048 | Transformer causal hibrido + capa Lorentz Busemann | Apache 2.0 | Hugging Face (zzzzzihao/LBLM) y LiuGEO/LBLM |
| GPT-2 (124M) | 124 M | 1.024 | Transformer causal | MIT | Abierto |
| Pythia-2.8B | 2.800 M | 2.048 | Transformer causal | Apache 2.0 | Abierto |
| nanochat base | ~2.818 M (implementacion adaptada) | segun configuracion | Transformer causal | MIT | Abierto (GitHub) |

La comparativa con modelos de la misma escala debe tomarse como referencia estructural: no hay datos de benchmarks publicados en la informacion disponible para LBLM, por lo que no es posible comparar rendimiento numerico frente a Pythia-2.8B u otros modelos de tamano equivalente.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones y sin plantilla de chat: no responde a instrucciones ni mantiene conversacion.
- Ventana de contexto limitada a 2.048 tokens en total (prompt mas finalizacion).
- Requiere `trust_remote_code=True` y revision manual de `modeling_lblm.py` y `configuration_lblm.py` antes de habilitar la ejecucion de codigo remoto.
- No se documentan tipos de cuantizacion oficiales; el uso en formatos comprimidos no esta validado.
- Limitaciones de idioma: la model card no indica idiomas soportados; el vocabulario de 32.768 tokens sugiere cobertura, pero no esta confirmado.
- Riesgo de alucinacion: al ser un modelo base de ~2,8 B parametros y 20 B tokens, la generacion puede ser incoherente o factualmente incorrecta en dominios especializados.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso MIT upstream de nanochat (`LICENSE.nanochat`).
- El acceso al repositorio LiuGEO/LBLM en la model card indica que es privado: se requiere una cuenta con permisos para descargar los pesos.
- El checkpoint corresponde al paso 9.600; no se documenta si existen versiones posteriores o ajustes.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtrado de contenido.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/zzzzzihao/LBLM
- Hugging Face (repo referenciado en la model card): https://huggingface.co/LiuGEO/LBLM
- Repositorio GitHub: https://github.com/LiuGEO/LBLM
- Evaluacion y scripts: https://github.com/LiuGEO/LBLM#evaluate
- Implementacion upstream nanochat: https://github.com/karpathy/nanochat
- Aviso MIT upstream: https://huggingface.co/zzzzzihao/LBLM/blob/main/LICENSE.nanochat
- Codigo personalizado de modelado: https://huggingface.co/zzzzzihao/LBLM/blob/main/modeling_lblm.py
- Configuracion personalizada: https://huggingface.co/zzzzzihao/LBLM/blob/main/configuration_lblm.py
- Checkpoint PyTorch nativo: https://huggingface.co/zzzzzihao/LBLM/tree/main/native
