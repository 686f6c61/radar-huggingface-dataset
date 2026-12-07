# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Vxtzq dentro del proyecto comunitario CrowdGPT, una iniciativa de entrenamiento distribuido en la que distintos participantes aportan capacidad de computo para entrenar un modelo compartido. Se trata de la tercera arquitectura publicada del proyecto y se distribuye con pesos parcialmente entrenados: no es un lanzamiento convencional de un modelo finalizado, sino una definicion comun de arquitectura y formato de pesos que los clientes de CrowdGPT descargan para continuar el entrenamiento de forma colectiva.

La model card indica explicitamente que el modelo se entreno con 30.000 millones de tokens y que el resultado se considera fallido, con estado de entrenamiento en curso. Por tanto, sus pesos contienen conocimiento linguistico parcial y no debe esperarse una generacion de texto coherente. Esta ficha documenta el modelo tal como se publica, con todas sus limitaciones, y esta pensada para quienes evaluan si integrarse en el ecosistema de entrenamiento distribuido de CrowdGPT o estudiar su arquitectura.

Arquitectonicamente es un transformer decoder-only de tipo denso con 24 capas, atencion de consultas agrupadas (GQA), RoPE, SwiGLU, weight tying y una memoria de engramas de 350 millones de parametros en CPU. El contexto maximo es de 2048 tokens y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con GQA, RoPE, SwiGLU y memoria de engramas |
| Parametros totales | 1.007.787.392 (aprox. 1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | "ia" (codigo de idioma declarado en la model card; no disponible su significado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_bf16.safetensors y engram_bf16.safetensors) |

Otros datos tecnicos declarados: vocabulario de 151.669 tokens, dimension oculta de 1536, 16 cabezas de atencion, 4 cabezas KV, dimension de cabeza 96, dimension oculta del MLP de 2560, atencion causal con chunked attention, weight tying activado, inicializacion normal con sigma 0,02, tabla de engramas de 227.865 buckets y 350 millones de parametros en CPU.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con normalizacion LayerNorm previa a cada subcapa, atencion de consultas agrupadas (16 cabezas de consulta y 4 de clave-valor, con repeticion intercalada), codificacion posicional rotatoria RoPE con theta 10.000 y MLP SwiGLU con dimension intermedia de 2560. Incorpora weight tying entre la matriz de embedding y la cabeza de salida, y una atencion causal implementada con `scaled_dot_product_attention` y procesamiento por chunks.

El elemento diferencial es la memoria de engramas: una tabla de embedding dispersa de 227.865 buckets y 350 millones de parametros alojada en CPU, que se consulta mediante hashing de pares de tokens consecutivos (con un multiplicador 1000003) para recuperar patrones locales. Segun la model card, el entrenamiento uso 30.000 millones de tokens con los datasets openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documentan fases de RLHF, DPO ni ajuste por instrucciones, ni detalles sobre la composicion exacta del dataset o la mezcla de tokens.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial del entrenamiento.
- Conocimiento linguistico parcial derivado de los 30.000 millones de tokens vistos.
- Memoria de engramas para recuperacion de patrones locales de tokens.
- Soporte de inferencia mediante codigo Python propio incluido en la model card (clases GroupedQueryAttention, SwiGLU, Block y EngramMemory).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue real; el unico idioma declarado es "ia".
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre entrenamiento distribuido: el modelo sirve como banco de pruebas para estudiar como converge una arquitectura de 1B entrenada de forma colectiva por multiples participantes, comparando checkpoints sucesivos.
- Estudio de memorias de engramas: la tabla de 350 millones de parametros en CPU permite experimentar con recuperacion aumentada por memoria sin cargar todo en GPU, util para lineas de investigacion sobre eficiencia de parametros.
- Desarrollo de infraestructura de entrenamiento: los clientes de CrowdGPT pueden usar la definicion de pesos y el codigo de inferencia como referencia para implementar sus propios nodos de entrenamiento.
- Reproduccion de arquitecturas GQA a pequena escala: con 24 capas y 1536 de dimension oculta, es un candidato manejable para validar implementaciones de atencion agrupada, RoPE y SwiGLU en entornos academicos.
- Analisis de fallos de entrenamiento: dado que la model card declara el entrenamiento como fallido, el modelo es util como caso de estudio de divergencia, colapso de perdida o datos insuficientes en proyectos comunitarios.
- Experimentos de cuantizacion y despliegue en CPU: el peso de 12,1 GB en bf16 permite probar pipelines de conversion a GGUF y ejecucion en llama.cpp u Ollama para medir el comportamiento de pesos parcialmente entrenados.
- Docencia sobre ciclo de vida de modelos: ilustra la diferencia entre un modelo preentrenado finalizado y un checkpoint intermedio distribuido para entrenamiento colaborativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (1B parametros a 2 bytes), mas overhead de activaciones y cache KV; el repo completo ocupa 12,1 GB, lo que sugiere que incluye checkpoints u otros artefactos adicionales.
- La tabla de engramas (350 millones de parametros) se aloja en CPU segun el codigo de inferencia, por lo que no consume VRAM pero si memoria RAM del sistema (aprox. 700 MB en bf16 o 1,4 GB en fp32).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar los pesos del transformer; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o evaluacion a mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de 1B parametros.
- Opciones de despliegue: el codigo de inferencia publicado es Python con PyTorch y safetensors; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI. La model card advierte que el codigo de inferencia sera deprecado en versiones futuras y es solo para pruebas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.6 | ~1B | 2048 | MIT | Entrenamiento en curso (declarado fallido) | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Finalizado | Hugging Face |
| Llama 3.2 1B | 1,24B | 131.072 | Llama 3.2 Community License | Finalizado | Hugging Face |
| Qwen2.5-1.5B | 1,54B | 32.768 | Apache 2.0 | Finalizado | Hugging Face |

La comparacion relevante es que Crowd-v1.6 se distribuye como checkpoint intermedio para entrenamiento distribuido, mientras que las alternativas son modelos finalizados con ajuste por instrucciones y contextos mucho mayores. En igualdad de parametros, las alternativas ofrecen garantias de coherencia que Crowd-v1.6 no puede ofrecer en su estado actual.

## Limitaciones y advertencias

- El propio autor declara que el entrenamiento fallo y que el modelo no debe esperarse que genere texto coherente.
- Los pesos son parciales y estan pensados para continuar entrenamiento, no para inferencia en produccion.
- Ventana de contexto muy limitada (2048 tokens) frente a los estandares actuales.
- El unico idioma declarado es "ia", un codigo no estandar; no hay evidencia de capacidades multilingues reales.
- No se documentan fases de alineacion (RLHF, DPO), por lo que no hay control de sesgos ni de seguridad.
- Riesgo elevado de alucinacion y de salidas degeneradas por el estado incompleto del entrenamiento.
- El codigo de inferencia publicado es experimental y sera deprecado; no hay integracion con frameworks de despliegue estandar.
- La licencia MIT permite uso comercial, pero el estado del modelo hace inviable cualquier uso en produccion.
- El repo de 12,1 GB es desproporcionado para 1B parametros, lo que sugiere artefactos adicionales no documentados; conviene revisar los archivos antes de descargar.
- No hay garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub de CrowdGPT: https://github.com/Vxtzq/CrowdGPT
- Sitio web de CrowdGPT: https://crowdgpt.net
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Vxtzq/CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
