# SpaceshipCreative/AMMiE-2B-FP8

## Resumen

AMMiE-2B-FP8 es la variante cuantizada en FP8 (W8A8) de AMMiE-2B (Agentic Memory Management & Inference Engine), un modelo de decisión especializado de 1.880 millones de parámetros desarrollado por SpaceshipCreative. No es un modelo generativo de propósito general: es un "System One" que puntúa opciones, rankings, puertas de relevancia binaria y escalas ordinales de suficiencia en un único forward pass con probabilidades calibradas, orientado a sistemas de memoria de agentes como Hindsight y Honcho.

El modelo se construye mediante fine-tuning con LoRA sobre `fastino/GLiDE-2B`, cuyo backbone es Qwen3.5-2B con atención híbrida Gated DeltaNet más atención bidireccional. La cuantización FP8 se presenta como estadísticamente lossless (p=0.511 frente a BF16 en pruebas de equivalencia), reduce el peso de 3,51 GiB a 2,28 GiB (-35,0%) y está pensada para GPUs Ada sm_89 en adelante, Hopper y Blackwell.

Su relevancia actual radica en que ataca un problema concreto de los sistemas de agentes: decidir qué información recordar, cuándo algo ha cambiado realmente y a qué entidad pertenece cada recuerdo, en lugar de rellenar huecos con generación libre. El autor lo publica junto a un motor de inferencia propio con kernels Triton/CUDA fusionados, ejecución varlen empaquetada y CUDA Graphs, que reporta latencias de decisión de 3,62 ms y hasta 147,1K tok/s en batch sobre una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-2B: Gated DeltaNet + atención bidireccional (backbone GLiDE-2B) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 (esta variante); BF16 en el checkpoint base; NVFP4-QAD en variante separada |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (license: other, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors, readout.safetensors congelado, decision_config.json) |

## Arquitectura y entrenamiento

AMMiE-2B parte de `fastino/GLiDE-2B`, un backbone Qwen3.5-2B que combina capas Gated DeltaNet (atención lineal recurrente) con atención bidireccional. Sobre esa base se aplica un fine-tuning con LoRA para convertir el modelo generativo en un cabezal de decisión: en lugar de emitir texto libre, el modelo produce puntuaciones y probabilidades calibradas para elecciones, rankings, compuertas binarias de relevancia (`noul`) y escalas ordinales de suficiencia (`score`) en un solo paso forward. El repositorio incluye un `readout.safetensors` congelado y un `decision_config.json` que definen ese comportamiento de decisión.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; esa información no está disponible. Sí se indica que el entrenamiento y los pipelines de cuantización están publicados en el repositorio `SpaceshipCreative/hindsight-models`, y que la cuantización FP8 W8A8 se realizó con modelopt manteniendo equivalencia estadística con BF16. La innovación principal no está en el entrenamiento sino en el runtime: el motor FastGlide incluye kernels Triton y CUDA fusionados, ejecución varlen empaquetada, CUDA Graphs y epílogos de cuantización FP8/NVFP4 fusionados, lo que permite latencias de milisegundos de un solo dígito.

## Capacidades

- Puntuación de decisiones: evalúa opciones y rankings con probabilidades calibradas en un único forward pass.
- Compuertas de relevancia binaria (`noul`): determina si un recuerdo o fragmento es relevante para una consulta.
- Escalas ordinales de suficiencia (`score`): mide si el contexto disponible basta para responder.
- Detección de cambios y refresco de página: identifica cuándo un hecho ha cambiado y debe actualizarse la memoria.
- Atribución multi-peer: asigna recuerdos a la entidad o interlocutor correcto en sistemas con múltiples participantes.
- Integración con sistemas de memoria de agentes: diseñado específicamente para Hindsight y Honcho, con endpoint `/v1/systemone`.
- Soporte multilingüe en ocho idiomas (en, zh, es, fr, de, pt, ja, ko).
- Entrada image-text-to-text según el pipeline declarado, aunque la model card no detalla casos de uso de visión.
- No es un modelo de generación de texto libre ni de razonamiento multi-step conversacional; su función es clasificar y puntuar.

## Casos de uso

- Memoria de agentes conversacionales: el modelo actúa como filtro de relevancia (`noul`) para decidir qué turnos de una conversación larga deben persistir en el almacén de memoria, reduciendo ruido y coste de recuperación.
- Refresco de hechos en asistentes de larga duración: cuando un usuario cambia de dirección, trabajo o preferencia, AMMiE puntúa si el recuerdo previo sigue siendo válido o debe reemplazarse, evitando respuestas con datos obsoletos.
- Sistemas multi-peer (Honcho): en entornos donde varios usuarios comparten un agente, el modelo atribuye cada recuerdo al peer correcto y evita contaminación cruzada de contexto entre interlocutores.
- Atención al cliente automatizada: con contexto largo y múltiples sesiones, el modelo decide qué historial recuperar antes de generar una respuesta, manteniendo coherencia entre interacciones separadas en el tiempo.
- RAG con control de suficiencia: antes de invocar al LLM generador, AMMiE evalúa con `score` si los documentos recuperados bastan para responder; si no, el pipeline puede lanzar una segunda búsqueda en lugar de alucinar.
- Enrutado y ranking en pipelines de agentes: puntúa candidatos (herramientas, documentos, acciones) para que el orquestador elija el mejor en un solo paso, con latencia de milisegundos compatible con bucles de agente en producción.
- Despliegue local con privacidad: al caber en una GPU de consumo y no requerir API externa, es apto para asistentes de memoria en dispositivos personales o entornos sanitarios donde los datos no pueden salir del sistema.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Suite / metrica | Resultado AMMiE-2B |
|---|---|
| Hindsight 7-Column Mean | 95,8 |
| OOD 2WikiMultihopQA Page Refresh | 94,5% |
| Held-Out Multi-Peer Honcho | 96,9% (Brier 0,0475) |
| 5-Area General Decision Index | 74,78 (GLiDE-2B base: 75,31) |

Rendimiento de inferencia declarado:

| Variante | Precision | Tamano | Throughput pico (sm_120) |
|---|---|---|---|
| AMMiE-2B | BF16 | 3,51 GiB | 73,3K tok/s (5,51 ms, B1_T256) |
| AMMiE-2B-FP8 | FP8 W8A8 | 2,28 GiB | 111,5K tok/s (4,22 ms en Blackwell); hasta 147,1K tok/s en batch |

El autor afirma que supera a modelos de decisión open-weight y comerciales del mismo tamano y mayores, así como a LLMs comerciales de propósito general evaluados con un adaptador JSON estructurado y `reasoning.effort=none`. No se aportan en la información disponible los desgloses por benchmark individual (MMLU, HumanEval, GSM8K) ni las cifras de los competidores.

## Requisitos de hardware

- VRAM estimada: en FP8 el checkpoint pesa 2,28 GiB; con overhead de runtime y KV cache, cabe holgadamente en GPUs de 8 GB o más. La variante BF16 requiere unos 3,51 GiB de pesos.
- GPU recomendadas: Ada sm_89 o superior (RTX 4090, L40S), Hopper (H100) y Blackwell. El BF16 admite Ampere sm_86+.
- GPU de consumo: sí, cualquier GPU con soporte FP8 nativo (serie RTX 40 en adelante); en Ampere se usaría la variante BF16.
- Opciones de despliegue: motor propietario FastGlide (contenedor de servicio en `AMMiE-2B-Inference-Engine`) y carga directa con `Glide.from_pretrained(...)` vía transformers. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI para este checkpoint.
- Latencia y throughput: 3,62 ms por decisión en el mejor caso; 4,22 ms y 111,5K tok/s en Blackwell con FP8; hasta 147,1K tok/s en batch. El stack completo incluye además el embedding (puerto 8002, ~1,8 GiB) y el reranker (puerto 8003, 66 ms a N=50).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMMiE-2B-FP8 | 1,88B | no disponible | Decisión de memoria de agentes (System One) | fastino-community | Hugging Face, motor propio |
| GLiDE-2B (base) | ~2B | no disponible | Backbone generativo Qwen3.5-2B | fastino-community | Hugging Face |
| LLMs comerciales (OpenAI, Anthropic, Perplexity) | no disponible | no disponible | Generación general con adaptador JSON | propietaria | API |
| Modelos de reranking (p. ej. Vetti-Rerank-1.5B) | 1,54B | no disponible | Ranking de pasajes | Apache 2.0 | vLLM |

La comparación directa con modelos de decisión especializados es limitada porque el autor no publica los nombres ni las cifras de los competidores evaluados. Frente a LLMs comerciales, la ventaja declarada es latencia (milisegundos frente a cientos) y privacidad local; frente a modelos de embedding o reranking, AMMiE cubre una función distinta (decisión estructurada, no similitud vectorial).

## Limitaciones y advertencias

- Modelo especializado: no está pensado para generación de texto libre, chat abierto ni razonamiento multi-step; usarlo fuera de su función de decisión dará resultados pobres.
- Licencia `fastino-community` con cláusula `other`: es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia OSI estándar.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las comparaciones con modelos comerciales carecen de detalle reproducible en la información disponible.
- El ecosistema de despliegue está atado al motor propietario FastGlide; no hay soporte documentado para llama.cpp, Ollama o vLLM, lo que limita la portabilidad.
- La longitud de contexto no se especifica, lo que impide planificar cargas con historiales muy largos.
- Riesgo de alucinación estructuralmente bajo al ser un clasificador, pero las probabilidades calibradas pueden desviarse en dominios alejados de los datos de entrenamiento (OOD).
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3.5-2B y de datasets de memoria de agentes, puede heredar sesgos lingüísticos y de dominio.
- La fecha de creación del repositorio (diciembre de 2026) y el identificador arXiv citado no han podido contrastarse en la información disponible.
- Cobertura multilingüe declarada en ocho idiomas, pero sin métricas por idioma que permitan evaluar la calidad real fuera del inglés.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- Modelo base BF16: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Variante NVFP4-QAD: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Backbone GLiDE-2B: https://huggingface.co/fastino/GLiDE-2B
- Motor de inferencia: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Scripts de entrenamiento y benchmarks: https://github.com/SpaceshipCreative/hindsight-models
- Embedding complementario: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Reranker complementario: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Hindsight: https://hindsight.ai y https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev y https://github.com/plastic-labs/honcho
- Licencia: https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8/blob/main/LICENSE
