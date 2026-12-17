# Shadow-Weave/PMM-9B

## Resumen

PMM-9B es el modelo "Root" del sistema Programmatic Multimodal Memory (PMM), desarrollado por Shadow-Weave. Se trata de un ajuste fino (SFT y RL) de Qwen3.5-9B orientado a la comprension de videos largos mediante memoria multimodal programatica: el modelo lee la memoria de un video largo escribiendo codigo, buscando en memoria textual, invocando la herramienta `see` sobre fragmentos de video y delegando subtareas a `ask`.

Con 9.653.104.368 parametros y un repositorio de 19,3 GB en formato safetensors, el modelo se distribuye bajo licencia Apache-2.0 y pipeline `image-text-to-text`. Su relevancia radica en que mejora de forma consistente al modelo base en tareas de video largo: la media de cinco benchmarks pasa de 60,62 % (Qwen3.5-9B zero-shot) a 72,70 % (PMM-9B), con incrementos de hasta 18,8 puntos en EgoLifeQA.

No es un modelo de uso directo con `transformers`: la model card indica `inference: false` y requiere servirse con SGLang y ejecutarse a traves del codigo del proyecto PMM, que aplica la plantilla de chat y envia token IDs al endpoint nativo `/generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.538 tokens (valor usado en el comando de lanzamiento con SGLang) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

PMM-9B es un ajuste fino de Qwen3.5-9B (modelo base multimodal de Qwen) entrenado con SFT y RL. El modelo actua como "Root" dentro de un sistema de memoria multimodal programatica: en lugar de procesar directamente un video largo completo, escribe codigo para consultar una memoria estructurada, buscar en memoria textual, llamar a `see` sobre clips de video y repartir subtareas mediante `ask`. El sistema completo requiere ademas un servidor submodelo Qwen3-VL-8B-Instruct, segun indica la model card.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles concretos de la fase de RL (recompensas, algoritmos o datos). El paper asociado (arXiv:2611.41408) y el repositorio de codigo del proyecto son las fuentes para esos detalles.

## Capacidades

- Comprension de video largo mediante memoria multimodal programatica: el modelo genera codigo para consultar la memoria en lugar de atender directamente a todos los fotogramas.
- Busqueda en memoria textual y acceso selectivo a clips de video mediante la herramienta `see`.
- Delegacion de subtareas a un submodelo mediante la herramienta `ask`.
- Razonamiento multi-paso y comportamiento de agente orientado a tareas de video.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`) heredada de Qwen3.5-9B.
- Conversacion multi-turno (tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: el modelo usa herramientas propias del sistema PMM (`see`, `ask`, busqueda en memoria); no se especifica soporte generico de function calling fuera de ese entorno.

## Casos de uso

- Analisis de videos largos de vigilancia o grabaciones de reunion: el modelo consulta la memoria programatica para localizar eventos concretos sin cargar el video completo en contexto, lo que permite responder preguntas sobre horas de metraje con un contexto de 65.538 tokens.
- Resumen y QA sobre videos de cuerpo en primera persona (egocentric video): con un 68,4 % en EgoLifeQA frente al 49,6 % del modelo base, es adecuado para asistencia en escenarios de vida diaria grabados.
- Agente de recuperacion de informacion audiovisual: integrado en el pipeline PMM con SGLang, el modelo orquesta busquedas en memoria textual y llamadas a `see`/`ask` para responder consultas complejas sobre contenido de video.
- Evaluacion automatica de contenido audiovisual: el modelo puede responder preguntas de benchmarks como MLVU, LongVideoBench o VideoMME Long, util para validar pipelines de video antes de desplegarlos.
- Asistencia a editores y documentalistas: localizacion de fragmentos relevantes en archivos extensos mediante consultas en lenguaje natural que el modelo traduce a operaciones sobre la memoria.
- Investigacion en agentes multimodales: como Root de referencia para experimentos de memoria programatica, con codigo y dataset publicados (PMM-Memory) para reproducir resultados.
- Analisis de clases o conferencias grabadas: preguntas sobre contenido de videos de larga duracion sin transcripcion ASR obligatoria (VideoMME Long se evalua sin transcripciones).

## Benchmarks y rendimiento

Resultados de precision (%) reportados en el paper. HippoVlog usa las 960 preguntas de los 24 videos disponibles; MLVU usa M-Avg en el conjunto de test; en VideoMME Long la memoria se construye sin transcripciones ASR.

| Root | EgoLifeQA | HippoVlog | MLVU | LongVideoBench | VideoMME Long | Avg. |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (zero-shot) | 49,6 | 74,9 | 54,5 | 65,8 | 58,3 | 60,62 |
| PMM-9B | 68,4 | 80,8 | 68,6 | 75,1 | 70,6 | 72,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9.653.104.368 parametros en safetensors (19,3 GB de repo, probablemente pesos en bf16/fp16), la inferencia en precision nativa requiere aproximadamente 20 GB de VRAM mas el overhead de KV cache para 65.538 tokens de contexto.
- GPU recomendadas: no se especifican en la model card. El comando de lanzamiento usa `--tensor-parallel-size 1`, lo que sugiere que el modelo cabe en una sola GPU con suficiente memoria (por ejemplo, A100 40/80 GB o H100).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) en precision nativa; no hay datos de cuantizacion publicados para reducir el requisito.
- Opciones de despliegue: SGLang 0.5.22 es el unico servidor documentado (comando con `--context-length 65538 --max-running-requests 16 --mem-fraction-static 0.7 --port 30000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito adicional: un servidor submodelo Qwen3-VL-8B-Instruct, lo que incrementa el total de VRAM necesaria del sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Avg. en los 5 benchmarks del paper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMM-9B | 9.653.104.368 | 65.538 tokens | 72,70 | Apache-2.0 | Hugging Face (59 descargas, 1 like) |
| Qwen3.5-9B (base, zero-shot) | 9B (aprox.) | No disponible | 60,62 | Apache-2.0 (heredada) | Hugging Face |
| Qwen3-VL-8B-Instruct (submodelo del sistema) | 8B (aprox.) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de otros modelos comparables de video largo en la informacion proporcionada.

## Limitaciones y advertencias

- `inference: false`: el modelo no esta pensado para usarse directamente con `transformers`; requiere el codigo de PMM y un servidor SGLang.
- Dependencia de un sistema externo: necesita un servidor submodelo Qwen3-VL-8B-Instruct y una memoria multimodal construida previamente; sin ese pipeline el modelo no funciona como se describe.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo de codigo y texto, es un riesgo a evaluar en produccion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la evaluacion del paper se centra en benchmarks de video en ingles.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Adopcion muy baja (59 descargas, 1 like) y fecha de creacion reciente (2026-12-01): ecosistema y soporte comunitario limitados.
- El contexto de 65.538 tokens es el valor configurado en el lanzamiento documentado; no se especifica si es el maximo nativo del modelo.
- La evaluacion en VideoMME Long se realiza sin transcripciones ASR, lo que puede afectar a escenarios con audio relevante.

## Enlaces

- Hugging Face: https://huggingface.co/Shadow-Weave/PMM-9B
- Paper: https://arxiv.org/abs/2611.41408
- Pagina del proyecto: https://shadow-weave.github.io/PMM/
- Codigo: https://github.com/Shadow-Weave/PMM
- Dataset de memoria: https://huggingface.co/datasets/Shadow-Weave/PMM-Memory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
