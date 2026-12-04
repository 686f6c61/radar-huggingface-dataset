# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre se infiere que parte del modelo base `gpt-oss-20b` de OpenAI (familia de pesos abiertos gpt-oss), aunque la model card no identifica explicitamente el modelo base: el campo de procedencia aparece como `None` y no se incluye ninguna referencia al checkpoint original. El sufijo "eu-ai-act-gap" sugiere que el ajuste busca cubrir carencias de cumplimiento o contenido relacionadas con el Reglamento europeo de IA, y "smoke" indica que se trata de una ejecucion de prueba (smoke test) mas que de un entrenamiento de produccion.

El repositorio tiene 4,1 GB, lo que es coherente con un adaptador LoRA sobre un modelo de aproximadamente 20 mil millones de parametros, o con pesos parciales en safetensors. La model card es minima: no documenta dataset, hiperparametros, numero de pasos, ni evaluacion. El modelo se genero con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130 y Datasets 5.0.1, y esta etiquetado como compatible con endpoints.

Su relevancia actual es limitada como artefacto de produccion, pero resulta util como ejemplo de pipeline SFT con TRL sobre la familia gpt-oss y como punto de partida para experimentos de ajuste orientados a requisitos regulatorios europeos. Cualquier uso serio requeriria verificar el modelo base, el dataset y los resultados, datos que no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso o MoE de la familia gpt-oss-20b; no confirmado en la model card) |
| Parametros totales | no disponible (el nombre sugiere ~20B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el campo figura como `license` sin valor resuelto) |
| Formato de pesos | safetensors (adaptador LoRA segun el nombre y el tamano del repo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El nombre del repositorio apunta a `gpt-oss-20b`, un modelo de pesos abiertos de OpenAI, pero el campo de modelo de partida aparece como `None` y no hay enlace al checkpoint original, por lo que la arquitectura efectiva (transformer denso frente a mezcla de expertos, atencion, tokenizador) no puede confirmarse a partir de la informacion disponible.

El entrenamiento se realizo con TRL mediante SFT (ajuste fino supervisado), presumiblemente con LoRA dado el sufijo del nombre y el tamano del repo. No se especifican el dataset, el numero de tokens, la composicion, ni si hubo etapas posteriores de preferencia (DPO, RLHF). Tampoco se documentan hiperparametros como rango del adaptador, alpha, learning rate, batch size o numero de pasos. El sufijo "smoke" sugiere una ejecucion corta de validacion del pipeline mas que un entrenamiento completo, y el tag `hf_jobs` indica que se lanzo en la infraestructura de trabajos de Hugging Face.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de `pipeline("text-generation")` con formato de chat por roles, lo que indica que el modelo espera mensajes estructurados.
- Ajuste orientado a contenido regulatorio: el sufijo "eu-ai-act-gap" sugiere un entrenamiento dirigido a cubrir carencias relacionadas con el Reglamento europeo de IA, aunque no se detalla que comportamientos concretos se han reforzado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en Hugging Face Inference Endpoints.
- Tool calling, agentes, vision, audio, modo thinking o capacidades multilingues: no disponible; la model card no documenta ninguna de estas capacidades y no deben asumirse por herencia del modelo base sin verificacion.

## Casos de uso

- Validacion de pipelines SFT con TRL: sirve como referencia para comprobar que un flujo de ajuste fino supervisado con TRL, Transformers 5.x y PyTorch 2.11 produce artefactos cargables con `transformers.pipeline`.
- Prototipado de adaptadores de cumplimiento normativo: el nombre sugiere experimentar con ajustes que alineen respuestas con requisitos del Reglamento europeo de IA; util como banco de pruebas, no como solucion certificada.
- Pruebas de integracion en Inference Endpoints: al estar etiquetado como compatible, permite verificar el despliegue de un adaptador LoRA en la infraestructura de Hugging Face antes de escalar a un modelo mayor.
- Generacion de texto conversacional en entornos de desarrollo: el ejemplo de la model card (pregunta abierta con `max_new_tokens=128`) encaja en demos y tests de humo de aplicaciones de chat.
- Base para comparativas de ajuste fino: al ser un smoke test, sirve para medir coste y tiempo de entrenamiento de LoRA sobre un modelo de ~20B antes de lanzar una campana completa.
- Reproducibilidad de entornos: fija versiones concretas (TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130) utiles para replicar entornos de entrenamiento con esas dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para un modelo base de ~20B en precision completa se necesitarian del orden de 40 GB o mas, y en cuantizacion de 4 bits alrededor de 12-16 GB, pero estos valores son estimaciones genericas y no estan confirmados para este artefacto.
- GPU recomendadas: no disponible; por tamano del modelo base presunto, A100 40/80 GB o H100 serian las opciones conservadoras para precision completa.
- GPU de consumo: no confirmado; si el modelo base es de ~20B, una RTX 4090 de 24 GB podria ejecutarlo solo con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (confirmado por la model card) e Inference Endpoints (tag `endpoints_compatible`). vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke | no disponible (~20B por nombre) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador SFT smoke test, sin documentacion |
| gpt-oss-20b (modelo base presunto) | ~20B | no disponible en esta ficha | pesos abiertos de OpenAI (verificar) | Hugging Face | Base sobre la que se habria ajustado; no confirmado |
| Adaptadores LoRA SFT genericos de TRL | depende del base | depende del base | depende del base | Hugging Face | Mismo pipeline; calidad dependiente del dataset, no publicado |

La comparativa es limitada porque la model card no identifica el modelo base, el dataset ni la licencia, y no hay benchmarks publicados.

## Limitaciones y advertencias

- Modelo base no identificado: el campo de procedencia figura como `None`, por lo que no se puede verificar que derive realmente de gpt-oss-20b ni que heredes sus capacidades.
- Sin evaluacion: no hay benchmarks, metricas de perdida ni comparaciones; no hay evidencia de que el ajuste mejore nada respecto al base.
- Smoke test: el sufijo "smoke" indica una ejecucion de validacion, no un entrenamiento completo; es probable que el adaptador tenga capacidad limitada.
- Licencia indeterminada: el campo `license` no resuelve a un valor concreto; no se puede asumir uso comercial permitido.
- Idiomas no declarados: no se especifica cobertura multilingue; el comportamiento en castellano es desconocido.
- Riesgo de alucinacion: no documentado; al ser un ajuste pequeno sobre un base no verificado, el riesgo es al menos el del modelo original.
- Sesgos: no documentados; sin dataset publicado no se puede auditar la composicion ni los sesgos introducidos.
- Repositorio sin descargas ni likes: no hay senales de uso ni validacion por la comunidad.
- Fechas anomalas: el repositorio figura creado en 2026-12-04, lo que sugiere metadatos inconsistentes o generados automaticamente; conviene tratarlo con cautela.
- No apto para produccion sin verificacion previa del modelo base, del dataset y de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Modelo base presunto gpt-oss (no confirmado): https://huggingface.co/openai/gpt-oss-20b
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
