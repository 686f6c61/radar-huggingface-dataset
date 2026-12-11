# nex-agi/Nex-N3-266B-Base

## Resumen

Nex N3-266B-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Shanghai Innovation Institute (SII) y publicado bajo el identificador nex-agi/Nex-N3-266B-Base. Se trata de un checkpoint base (preentrenado, sin alineamiento) con 265.400 millones de parametros totales y 13.800 millones de parametros activos por token. Ha sido entrenado desde cero sobre 15,8 billones de tokens, incluyendo una fase de annealing con contexto de 1 millon de tokens, en un plazo declarado de dos meses.

El modelo se construye sobre la arquitectura de atencion dispersa con indexador aprendido de DeepSeek-V4-Flash, con modificaciones propias: las tres primeras capas MoE con enrutamiento hash se sustituyen por capas densas SwiGLU, se reemplaza Sinkhorn mHC por Identity HC (tasa de expansion 4) y se omite el modulo MTP. Dispone de 43 capas de transformer (3 densas y 40 MoE), con 256 expertos enrutados por capa (6 activos) mas uno compartido, y una ventana de contexto maxima de 1.048.576 tokens.

Su relevancia actual radica en que ofrece una relacion parametros-activos favorable (13,8B activos sobre 265,4B totales) con contexto de 1M y atencion dispersa, orientado a post-entrenamiento (SFT/RL) y evaluacion. La model card reporta el primer puesto en promedio en evaluaciones base con protocolo unificado y en recetas Tiny-SFT de capacidades generales y agenticas. La licencia es Apache 2.0 y los pesos se distribuyen en BF16 con safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexN3ForCausalLM (MoE con atencion dispersa e indexador aprendido, basada en DeepSeek-V4-Flash) |
| Parametros totales | 265.432.180.897 (265,4B) |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers con custom_code |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 43 capas: 3 capas densas y 40 capas MoE. Cada capa MoE contiene 256 expertos enrutados (6 activos por token) mas un experto compartido, con tamano intermedio de experto de 2.048 y tamano intermedio denso de 14.336. El tamano oculto es 4.096, con 64 cabezas de atencion de dimension 512. El patron de atencion combina 2 capas de atencion de ventana deslizante (ventana 128) seguidas de 21 capas CSA y 20 capas HCA alternadas. El indexador aprendido tiene 64 cabezas de dimension 128 con top-512. La conexion residual usa Identity HC con tasa de expansion 4, y la activacion y normalizacion son SwiGLU y RMSNorm respectivamente. El vocabulario es de 129.280 tokens.

El entrenamiento cubre 15,8 billones de tokens distribuidos en tres regimenes de contexto: 7,5T a 64K, 4,9T a 256K y 3,0T a 1M, seguidos de una fase de annealing de 400B tokens a 1M. Este checkpoint corresponde a la fase post-annealing; el checkpoint pre-annealing con tasa de aprendizaje constante (15,4T tokens) se publica como Nex-N3-266B-Phase3 para preentrenamiento continuado a gran escala. La model card no detalla la composicion del dataset ni si hubo RLHF o DPO, coherente con su naturaleza de modelo base sin alineamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y completado de texto en modo base (sin instrucciones), orientado a evaluacion mediante protocolos de completado.
- Capacidades agenticas evaluadas tras Tiny-SFT: la model card reporta primer puesto en 5 de 6 benchmarks agenticos en entorno real y superacion de Nemotron-3-Ultra-Base en los 6.
- Rendimiento destacado en KernelBench tras Tiny-SFT (Fast@1.2 del 73,6% y speedup geometrico de 2,60x).
- Capacidad de manejar contexto muy largo (hasta 1M tokens) gracias al entrenamiento con annealing a esa longitud.
- No incluye modo thinking, vision ni audio segun la informacion disponible.
- No soporta tool calling ni function calling de forma nativa al ser un modelo base sin alineamiento.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Post-entrenamiento con SFT: el modelo esta disenado explicitamente como punto de partida para SFT y RL; un equipo puede aplicar su propia receta de instrucciones sobre el checkpoint post-annealing para obtener un asistente conversacional.
- Preentrenamiento continuado: partiendo del checkpoint Phase3 (pre-annealing, LR constante), se puede continuar el preentrenamiento con datos propios y annealing personalizado antes de la decaida de la tasa de aprendizaje.
- Evaluacion de recetas de alineamiento: al ser un base reproducible con licencia Apache 2.0, sirve como banco de pruebas para comparar tecnicas de SFT, RL o DPO sobre un modelo de 265B con 13,8B activos.
- Procesamiento de documentos largos: con 1M tokens de contexto, es adecuado para tareas de completado y analisis sobre corpus extensos, codigo o expedientes que no caben en ventanas convencionales.
- Investigacion en atencion dispersa: la combinacion de indexador aprendido, CSA/HCA e Identity HC lo convierte en un objeto de estudio para analizar el comportamiento de arquitecturas de atencion eficiente a gran escala.
- Generacion de codigo como base: los resultados reportados en KernelBench tras Tiny-SFT indican utilidad como base para tareas de sintesis y optimizacion de codigo una vez aplicado un ajuste especifico.
- Experimentacion agentica: tras un SFT ligero, la model card reporta buen rendimiento en benchmarks agenticos, lo que lo hace util para prototipar pipelines de agentes multi-paso en investigacion.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados, aunque las tablas completas por tarea no estan incluidas en la informacion disponible; solo se ofrecen los promedios y afirmaciones destacadas:

| Evaluacion | Resultado reportado |
|---|---|
| Base model prompted (lm-evaluation-harness, protocolo unificado) | Promedio 80,63, puesto #1 general |
| Tiny-SFT capacidades generales (18 tareas) | Promedio 76,30, puesto #1, gana 12 de 18 tareas |
| Tiny-SFT agentico (6 benchmarks) | Puesto #1 en 5 de 6; supera a Nemotron-3-Ultra-Base en los 6 |
| KernelBench (tras Tiny-SFT) | Fast@1.2 73,6% / speedup geometrico 2,60x |
| Tasa media de recitacion (screening de contaminacion) | 0,35%, ningun benchmark por encima del 5% |

No se han publicado en la informacion disponible los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni la seccion de math formal completa.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 531 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB (por ejemplo, 8x H100 80GB o 8x A100 80GB) como minimo.
- Cuantizacion: la model card no publica pesos cuantizados; no hay GGUF ni AWQ oficiales en la informacion disponible.
- GPU consumer: no cabe en ninguna GPU consumer actual en BF16; se necesitaria cuantizacion agresiva no publicada para acercarse, y aun asi el modelo completo excede la VRAM de una RTX 4090 (24 GB).
- Opciones de despliegue: al usar custom_code de transformers, el despliegue requiere cargar el codigo remoto del repositorio; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nex N3-266B-Base | 265,4B / 13,8B | 1M | Apache 2.0 | Base con atencion dispersa; #1 en promedios reportados |
| Nemotron-3-Ultra-Base | 550B / 55B | no disponible | no disponible | Superado por Nex N3 en Tiny-SFT general y agentico segun la model card |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Arquitectura de referencia sobre la que se construye Nex N3 |

La model card solo ofrece comparaciones cualitativas y de ranking frente a Nemotron-3-Ultra-Base y los otros tres modelos base de 12B-15B activos reevaluados; no se dispone de una tabla numerica completa de alternativas.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no es apto para uso conversacional directo ni despliegue con usuarios finales sin SFT/RL y barreras de seguridad externas.
- Riesgo de alucinacion y de generar contenido inapropiado al no disponer de moderacion integrada.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Sesgos desconocidos: la model card no detalla la composicion del dataset de preentrenamiento ni analisis de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento traslada al integrador la responsabilidad legal y etica del contenido generado.
- Requiere cargar custom_code de transformers, lo que implica confiar en el codigo del repositorio y complica el despliegue en stacks estandar.
- El contexto de 1M no garantiza recuperacion perfecta de informacion en posiciones intermedias; no se publican evaluaciones tipo needle-in-a-haystack en la informacion disponible.
- El tamano (531 GB en BF16) limita el despliegue a infraestructura multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Checkpoint Phase3 (pre-annealing): https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe tecnico (PDF): https://github.com/sii-nex/Nex-N3-266B-Base/tree/main/report.pdf
- Dataset de preentrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo (L0 a L5 Evolution Explorer): https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
