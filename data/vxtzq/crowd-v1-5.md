# Vxtzq/Crowd-v1.5

## Resumen

Crowd-v1.5 es un modelo de lenguaje de tipo transformer desarrollado por Vxtzq bajo el paraguas del proyecto CrowdGPT, una iniciativa comunitaria de entrenamiento distribuido. El modelo cuenta con aproximadamente 1.007 millones de parametros (1B) y una longitud de contexto maxima de 2048 tokens. Su particularidad es que se distribuye con pesos parcialmente entrenados: el objetivo de la release no es ofrecer un modelo listo para produccion, sino proporcionar una definicion de arquitectura y un formato de pesos comunes que los clientes de CrowdGPT puedan descargar y entrenar de forma colectiva.

En el momento de la publicacion, el modelo ha sido entrenado con 11.000 millones de tokens y el entrenamiento sigue en curso. La model card advierte explicitamente de que los pesos contienen solo conocimiento linguistico parcial y que no debe esperarse una generacion de texto coherente. Esto lo situa en una categoria distinta a la de un modelo preentrenado convencional: es infraestructura de entrenamiento distribuido empaquetada como checkpoint.

La relevancia actual del modelo reside en su propuesta de entrenamiento descentralizado y en detalles tecnicos como el uso de Grouped-Query Attention con 16 cabezas de atencion y 4 cabezas KV, RoPE, SwiGLU, weight tying y un modulo de memoria denominado Engram con 350 millones de parametros en CPU. La licencia MIT facilita su reutilizacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped-Query Attention |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | "ia" (codigo de idioma declarado en la model card, sin detalle adicional) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_bf16.safetensors, engram_bf16.safetensors) |
| Vocabulario | 151.669 tokens |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion | 16 (4 cabezas KV) |
| Dimension de cabeza | 96 |
| Dimension MLP | 2560 |
| Posicional | RoPE (theta = 10000.0) |
| Normalizacion | LayerNorm |
| Weight tying | Si |
| Modulo Engram | 350M parametros en CPU, 227.865 buckets |
| Inicializacion | Distribucion normal, sigma = 0.02 |
| Tamano del repositorio | 387 GB |

## Arquitectura y entrenamiento

Crowd-v1.5 es un transformer decoder-only con atencion causal y chunked. Emplea Grouped-Query Attention con 16 cabezas de consulta y 4 cabezas de clave-valor, lo que reduce el coste de memoria del KV cache respecto a atencion multi-cabeza completa. La codificacion posicional es RoPE con theta de 10000, el MLP usa SwiGLU con dimension intermedia de 2560 y se aplica weight tying entre la capa de embedding y la de salida. La normalizacion es LayerNorm estandar, no RMSNorm.

Una innovacion destacable es el modulo Engram: una tabla de embedding dispersa de 227.865 buckets y 350 millones de parametros que reside en CPU y actua como memoria asociativa basada en hashes de pares de tokens consecutivos. Este componente se carga por separado (engram_bf16.safetensors) y se consulta fuera de la GPU, lo que permite ampliar la capacidad de memoria del modelo sin incrementar la VRAM necesaria para el transformer principal.

El entrenamiento se ha realizado sobre los datasets openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT, acumulando 11.000 millones de tokens hasta la fecha. No se especifica en la informacion disponible si hubo fases de RLHF, DPO o ajuste fino supervisado; el estado declarado es "training in progress" durante el preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial del entrenamiento.
- Razonamiento y coherencia conversacional: no garantizados segun la propia model card.
- Generacion de codigo y matematicas: no documentada ni validada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el unico idioma declarado es "ia", sin aclaracion sobre su significado o cobertura real.
- Modo thinking, vision o audio: no disponible.
- Memoria asociativa via modulo Engram, orientada a recuperacion de patrones de tokens.

## Casos de uso

- Investigacion en entrenamiento distribuido: el modelo sirve como definicion de arquitectura y formato de pesos para que multiples participantes contribuyan computo al entrenamiento colectivo de CrowdGPT. Es su proposito principal declarado.
- Experimentacion con modulos de memoria externa: el componente Engram permite estudiar el impacto de tablas de embedding dispersas en CPU sobre la perplejidad y la coherencia, comparandolo con arquitecturas sin memoria externa.
- Desarrollo de infraestructura de entrenamiento: los clientes de CrowdGPT pueden integrar el checkpoint en sus pipelines para validar sincronizacion de pesos, comunicacion entre nodos y estrategias de agregacion de gradientes.
- Reproduccion de arquitecturas GQA a escala 1B: util para comparar configuraciones de cabezas KV, RoPE y SwiGLU en entornos academicos con recursos limitados.
- Pruebas de carga y benchmarking de inferencia: con 1B parametros y contexto de 2048, sirve para medir throughput y latencia en GPUs de consumo antes de escalar a modelos mayores.
- Educacion y divulgacion: el codigo de inferencia autocontenido y la arquitectura documentada facilitan explicar el funcionamiento interno de un transformer a estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (1.007M parametros x 2 bytes), mas el KV cache y activaciones. El repositorio completo ocupa 387 GB, por lo que el checkpoint incluye probablemente estados de optimizador u otros artefactos no necesarios para inferencia.
- El modulo Engram (350M parametros) reside en CPU y requiere memoria RAM del sistema, no VRAM.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar el transformer principal en bf16 o fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: el codigo de inferencia proporcionado es Python/PyTorch puro con transformers para el tokenizer y safetensors para los pesos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El codigo de inferencia incluido se marca como "for testing only" y sera deprecado en versiones futuras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.5 | ~1B | 2048 | MIT | Preentrenamiento en curso (11B tokens) | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Entrenado (3T tokens) | Hugging Face |
| Llama 3.2 1B | 1.2B | 128K | Llama 3.2 Community License | Entrenado e instruido | Hugging Face |
| Qwen2.5-1.5B | 1.5B | 32K | Apache 2.0 | Entrenado e instruido | Hugging Face |

La comparacion es estructural: Crowd-v1.5 comparte escala con modelos de ~1B parametros, pero se diferencia en que no es un modelo finalizado sino un checkpoint de entrenamiento colectivo. TinyLlama, Llama 3.2 1B y Qwen2.5-1.5B estan completamente entrenados y superan ampliamente a Crowd-v1.5 en coherencia y capacidades, aunque este ultimo ofrece una licencia MIT mas permisiva y un diseno orientado a entrenamiento distribuido con memoria Engram.

## Limitaciones y advertencias

- Modelo en preentrenamiento parcial: la model card advierte que no debe esperarse texto coherente. No es apto para produccion ni para uso conversacional real.
- Sesgos conocidos: no documentados, pero al entrenarse sobre FineWeb y Ultra-FineWeb es probable que herede sesgos de web crawling.
- Riesgo de alucinacion: elevado, agravado por el estado incompleto del entrenamiento.
- Limitacion de contexto: 2048 tokens, muy por debajo de los estandares actuales de 32K-128K.
- Idioma: el unico codigo declarado es "ia", sin especificar que idioma representa ni su cobertura.
- Restricciones de licencia: MIT permite uso comercial, pero el estado del modelo hace inviable su uso en produccion.
- El codigo de inferencia incluido se declara obsoleto y solo para pruebas.
- El modulo Engram depende de CPU y puede introducir latencia adicional en inferencia.
- No hay garantias de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.5
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio web del proyecto: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
