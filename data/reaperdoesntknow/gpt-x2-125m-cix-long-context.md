# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen
GPT-X2-125M-CIx-Long-Context es un checkpoint experimental de generacion de texto causal derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo decoder-only compacto de 126.006.398 parametros (125M) con arquitectura GPT-X2 de codigo personalizado, pensado para investigacion en contexto largo, estudios de codificacion posicional (RoPE, YaRN y un mecanismo experimental denominado Symplectic Metric-RoPE Governor) y pruebas del optimizador heterogeneo CIxOpt.

El modelo destaca no por su rendimiento bruto, sino por su valor como banco de pruebas reproducible: incluye soporte opcional para un "governor" simplectico que modula frecuencias rotatorias mediante un estado de reloj Hamiltoniano global y local por capa, y fue entrenado con CIxOpt, un optimizador que enruta distintos tipos de parametros hacia actualizaciones AdamW, Lion, AdaMax o ASGD segun su rol en la red.

Su relevancia actual es academica y de prototipado ligero: permite experimentar con atencion de queries agrupadas (GQA), RMSNorm, SwiGLU, embeddings atados y ventanas de hasta 32.768 posiciones en un tamano que cabe en hardware de consumo. No obstante, el propio autor lo describe como un checkpoint de investigacion sin benchmarks publicados ni evaluacion de seguridad completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-X2 (causal LM) con GQA, RMSNorm y SwiGLU |
| Parametros totales | 126.006.398 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings); soporte opcional de escalado YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers con custom code) |

Configuracion adicional declarada en la model card: vocab_size 32.768, hidden_size 576, 30 capas, 9 cabezas de query, 3 cabezas key/value, head_dim 64, intermediate_size 1.536, rope_theta 100.000,0, rms_norm_eps 1e-6 y tie_word_embeddings activado.

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer decoder-only de 30 bloques con hidden size de 576 y atencion de queries agrupadas (9 cabezas de query y 3 de key/value, head_dim 64). Incorpora RMSNorm, capas MLP SwiGLU con dimension intermedia de 1.536, embeddings de entrada y salida atados, cache dinamico para generacion y manejo de position IDs compatible con padding a la izquierda. La codificacion posicional se basa en RoPE con theta 100.000 y admite escalado estilo YaRN de forma opcional.

El checkpoint incluye un mecanismo experimental llamado Symplectic Metric-RoPE Governor, que anade un estado de reloj Hamiltoniano global y otro local por capa, modulos de proyeccion de metrica y deltas de masa y espin para modular las frecuencias rotatorias de forma dependiente del contexto. Las proyecciones del governor se inicializan de forma que, a cero, el comportamiento parte del RoPE estandar antes de aprender desviaciones. El entrenamiento se diseno alrededor de CIxOpt, un optimizador heterogeneo con enrutado por nombre de parametro (AdamW para normalizacion y parametros sensibles, Lion para matrices de proyeccion grandes, AdaMax para embeddings y lm-head, ruta adaptativa precisa para el governor), centralizacion de gradientes, weight decay desacoplado, filtrado de cautela para actualizaciones de signo y estado del optimizador en fp32. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto causal en ingles con ventana de hasta 32.768 tokens.
- Razonamiento basico y continuacion de texto de uso general, limitado por el tamano de 125M.
- Soporte experimental de contexto largo mediante RoPE con escalado YaRN opcional y governor simflectico.
- Generacion con cache dinamico y reordenamiento de estado de reloj seguro para beam search.
- Diagnostico de estado de reloj y terminos opcionales de regularizacion del governor.
- Entrenamiento y ajuste fino continuado con el optimizador CIxOpt incluido en el codigo.
- Compatibilidad con la API de Hugging Face Transformers mediante custom code (model_type gptx2).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Investigacion en codificacion posicional: permite comparar RoPE estandar con escalado YaRN y con el governor simflectico en un modelo de 125M, aislando el efecto de cada mecanismo sobre perplejidad y coherencia a distintas longitudes.
- Experimentos de contexto largo en hardware modesto: con 32.768 posiciones y 125M de parametros, sirve para validar pipelines de evaluacion de ventanas largas antes de escalar a modelos mayores.
- Pruebas de optimizadores: CIxOpt enruta actualizaciones por tipo de parametro, por lo que el checkpoint es un banco de pruebas para comparar AdamW, Lion y AdaMax en un modelo compacto con resultados reproducibles.
- Ajuste fino continuado e instruccional: el modelo se ofrece explicitamente para experimentos de instruction-style fine-tuning y ablaciones de arquitectura en entornos academicos.
- Prototipos locales de generacion de texto: cabe en GPU de consumo y permite demos de generacion en ingles sin infraestructura cloud.
- Estudio de embeddings atados y GQA: permite analizar el impacto de compartir pesos de entrada y salida y de reducir cabezas KV en calidad y memoria.
- Validacion de tecnicas de generacion: cache dinamico, padding a la izquierda y beam search con reordenamiento de estado de reloj son funcionalidades verificables en este checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de benchmarks aun no se incluyen.

## Requisitos de hardware
- VRAM estimada en fp32: aproximadamente 0,5 GB para los pesos (126M parametros x 4 bytes), mas overhead de cache KV y activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos; con cache KV para 32.768 tokens la huella crece de forma apreciable segun el batch.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4070 o RTX 4090 lo ejecutan con holgura. En entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers con custom code (trust_remote_code) es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Hugging Face (custom code) | Checkpoint experimental con governor simflectico y CIxOpt |
| AxiomicLabs/GPT-X2-125M | 125M (familia) | No disponible | No disponible | Hugging Face | Modelo base del que deriva |
| Modelos causales de ~125M (categoria generica) | ~125M | Tipicamente 2.048-8.192 | Variable | Hugging Face | No se dispone de datos verificados para comparar rendimiento |

No se dispone de datos de benchmarks ni de una comparativa cuantitativa fiable con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: el autor advierte que puede inventar hechos, fechas, citas o detalles tecnicos.
- Hereda las limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensibilidad al formato del prompt; el rendimiento puede variar segun la plantilla.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y no esta validado.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de baselines entrenados con AdamW.
- La seguridad del modelo no ha sido evaluada en profundidad.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Uso fuera de alcance: no debe usarse como unica autoridad en ambitos de alto riesgo (medico, legal, financiero, emergencias, seleccion de personal, infraestructura critica, vigilancia, ciberseguridad autonoma ni contextos que exijan exactitud factual verificada).
- Licencia Apache 2.0, sujeta a posibles restricciones de los terminos del modelo base o de los datasets de origen.
- Requiere cargar codigo personalizado (trust_remote_code) en Transformers, lo que implica revisar el codigo antes de ejecutarlo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: AxiomicLabs/GPT-X2-125M (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
