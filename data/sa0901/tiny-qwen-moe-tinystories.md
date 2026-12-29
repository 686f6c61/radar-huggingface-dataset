# SA0901/tiny-qwen-moe-tinystories

## Resumen

Tiny Qwen MoE – TinyStories es un modelo de lenguaje causal decoder-only con arquitectura de mezcla de expertos (MoE) dispersa, implementado desde cero en PyTorch por el usuario SA0901. No es un checkpoint oficial de Qwen ni un fine-tune de un modelo de Qwen: es una implementación independiente inspirada en los componentes arquitectónicos de la familia Qwen3, tal como el propio autor indica en la model card. El modelo se entrena sobre un subconjunto del dataset TinyStories (10.000 ejemplos de entrenamiento y 1.000 de validación) con el tokenizador de Qwen2.

La relevancia de esta ficha no está en el rendimiento del modelo, que es deliberadamente limitado por su escala y por el presupuesto de cómputo (una GPU de Kaggle durante 5 épocas), sino en su valor didáctico: sirve como referencia reproducible para estudiar enrutamiento disperso de expertos, Grouped Query Attention, RoPE, RMSNorm y SwiGLU en un Transformer pequeño. La dimensión oculta es de 384, con 6 capas, 8 cabezas de atención, 4 cabezas KV, 16 expertos con 2 activos por token y una longitud máxima de secuencia de 256 tokens.

El modelo es de generación de texto base en inglés, sin ajuste de instrucciones, con decodificación autoregresiva voraz y sin resultados de benchmarks publicados. Su utilidad práctica se limita a experimentación, prototipado educativo y tareas de generación de historias cortas muy simples; no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts dispersa (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | no disponible (el autor no publica el recuento; con dim 384, 6 capas y 16 expertos de dimensión 1536 el orden de magnitud es de decenas de millones, pero no se confirma) |
| Parametros activos | no disponible (2 de 16 expertos activos por token, sin recuento publicado) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`); repositorio de 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño de Transformer decoder-only con atención causal y mezcla de expertos dispersa. La configuración publicada especifica una dimensión oculta de 384, 6 capas de Transformer, 8 cabezas de atención con 4 cabezas KV (Grouped Query Attention), dimensión de cabeza de 48, 16 expertos en total con 2 activos por token y dimensión oculta de experto de 1536. El bloque de atención incorpora embeddings posicionales rotatorios (RoPE) y el bloque de feed-forward usa activación SwiGLU; la normalización emplea RMSNorm en configuración de pre-normalización. El tokenizador es el de Qwen2, reutilizado del proyecto de Qwen.

El entrenamiento se realizó desde inicialización aleatoria, sin pesos preentrenados, sobre el dataset `roneneldan/TinyStories` con 10.000 ejemplos de entrenamiento y 1.000 de validación. El objetivo es predicción de siguiente token con entropía cruzada, optimizador AdamW, learning rate 1e-4, weight decay 0,1, batch size 4, secuencia máxima de 256 tokens y 5 épocas en una GPU de Kaggle (el acelerador exacto no se especifica). No se menciona ningún tipo de RLHF, DPO ni ajuste por instrucciones; tampoco se publican valores finales de pérdida, que en la model card aparecen como pendientes de rellenar desde los logs. No hay innovaciones técnicas más allá de la propia combinación de componentes estándar.

## Capacidades

- Generación de texto autoregresiva con decodificación voraz sobre prompts en inglés.
- Continuación de historias cortas muy simples, propias del dominio de TinyStories.
- Modelado de lenguaje causal: predicción de siguiente token y puntuación de secuencias.
- Exploración de enrutamiento disperso de expertos (MoE top-2 sobre 16 expertos).
- Soporte conversacional: el tag `conversational` aparece en el repositorio, pero el propio autor advierte que es un modelo base y no un modelo ajustado a instrucciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, visión, audio ni capacidades multimodales.
- Capacidades multilingües limitadas al inglés por los datos de entrenamiento.

## Casos de uso

- **Estudio de arquitecturas MoE en investigación y docencia:** el modelo sirve como caso reproducible para analizar cómo se distribuye el enrutamiento entre 16 expertos con top-2 y cómo afecta al coste por token. Es adecuado porque la implementación es pequeña, transparente y entrenable en una GPU de consumo o de plataforma gratuita como Kaggle.
- **Prototipado de pipelines de entrenamiento desde cero:** permite validar código de entrenamiento (AdamW, batch 4, longitud 256, 5 épocas) antes de escalar a modelos mayores, gracias a que el dataset de TinyStories cabe cómodamente en un entorno de cómputo reducido.
- **Generación de historias infantiles muy simples en inglés:** con prompts del estilo "Once upon a time, there was..." el modelo puede continuar cuentos cortos del dominio de TinyStories con hasta 100 tokens nuevos. Su idoneidad se limita a ese estilo de texto; no es fiable fuera de él.
- **Punto de partida para fine-tuning experimental:** su tamaño pequeño y el uso del tokenizador de Qwen2 permiten usarlo como base para estudiar curvas de pérdida o comparar variantes de configuración (por ejemplo, número de expertos) en trabajos académicos.
- **Evaluación de tokenizadores y embeddings de Qwen2 en modelos pequeños:** al reutilizar el tokenizador de Qwen2 con una dimensión de 384, permite experimentar con vocabularios grandes en modelos de baja escala y medir su efecto en memoria y velocidad.
- **Demostración educativa de GQA frente a MHA:** con 8 cabezas de atención y 4 cabezas KV, el modelo ilustra la reducción de memoria del cache KV (un 50 % menos de cabezas en KV respecto a las Q) en un entorno con secuencias cortas de 256 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas equivalentes, y los valores finales de pérdida de entrenamiento y validación aparecen sin rellenar.

## Requisitos de hardware

- **VRAM estimada:** no se publica. El repositorio ocupa 0,9 GB en disco con los pesos completos en `pytorch_model.bin`, de modo que la inferencia en precisión nativa cabe en GPUs de consumo con 2–4 GB de VRAM; una cuantización a 8 o 4 bits reduciría ese requisito, pero no hay variantes publicadas.
- **GPU recomendadas:** dada la escala del modelo y el contexto máximo de 256 tokens, cualquier GPU de consumo (RTX 3060, RTX 4090) o incluso una GPU de plataforma gratuita como la usada en Kaggle (el acelerador exacto no se especifica) es suficiente.
- **Cabe en GPU de consumo:** sí; con el tamaño del checkpoint (0,9 GB) es esperable que quepa en GPUs con 4 GB o más.
- **Opciones de despliegue:** PyTorch nativo mediante el script `inference.py` del repositorio de GitHub del autor y la librería `transformers`/`huggingface_hub`. No hay configuraciones publicadas para vLLM, llama.cpp, Ollama ni TGI, ni archivos GGUF.
- **Latencia y throughput:** no disponibles. La generación es autoregresiva voraz y el modelo tiene 6 capas y 2 expertos activos por token, lo que implica un coste por token bajo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento propio del modelo ni de recuento de parámetros publicados para hacer una comparativa cuantitativa fiable. Como referencias cualitativas de la misma categoría de trabajo (modelos pequeños entrenados sobre TinyStories para investigación) se pueden citar:

| Modelo | Parametros | Contexto | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Qwen MoE – TinyStories (SA0901) | no disponible | 256 tokens | TinyStories (10.000 ejemplos) | no disponible | Hugging Face |
| Modelos TinyStories originales (Eldan & Li) | hasta ~33M en el paper | no disponible | TinyStories | según publicación y repositorio | repositorios de investigación; no disponibles como checkpoint único en la informacion proporcionada |
| Qwen3 oficial (Alibaba) | desde <1B hasta cientos de B | hasta 128K en variantes oficiales | corpus propietario a gran escala | según variante oficial | Hugging Face (organización Qwen) |

La comparación importante es que este modelo es una reimplementación educativa, no un checkpoint oficial de Qwen ni un fine-tune de Qwen, tal como aclara el autor; el modelo oficial de Qwen3 tiene capacidad, contexto y datos muy superiores y sirve como referencia ante la que este modelo no está pensado para medirse.

## Limitaciones y advertencias

- Entrenado sobre un subconjunto muy pequeño de TinyStories (10.000 ejemplos), lo que limita drásticamente la calidad y la generalización de las generaciones.
- Contexto máximo de 256 tokens, insuficiente para tareas de párrafo o documento.
- Datos centrados en inglés; no hay capacidades multilingües demostradas.
- Es un modelo base, no ajustado a instrucciones ni conversacional: no debe esperarse seguimiento de instrucciones ni diálogo coherente.
- No hay valores finales de pérdida publicados y no se ha comparado con modelos de producción.
- Licencia no especificada en el repositorio: no se puede asumir uso comercial hasta que el autor la declare.
- Riesgo de alucinación y de texto incoherente elevado fuera del dominio de cuentos infantiles simples.
- Al ser una implementación independiente, no está respaldada por Alibaba Cloud ni por el equipo de Qwen, y la reutilización del tokenizador de Qwen2 debe verificarse respecto a las condiciones de uso aplicables.
- No hay cuantizaciones ni formatos GGUF, y las opciones de despliegue se limitan a PyTorch con el script incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SA0901/tiny-qwen-moe-tinystories
- Repositorio de GitHub del autor (script de inferencia incluido): https://github.com/SitanshuA091/tiny-qwen/blob/master/inference.py
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Organización Qwen (referencia arquitectónica y tokenizador): https://huggingface.co/Qwen
