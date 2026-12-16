# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por SZL Holdings, orientado a la generacion de planes de recuperacion (retrieval plans) en modo propuesta sobre identificadores (handles) suministrados por el usuario. El modelo se presenta como un artefacto de investigacion dentro de un ecosistema denominado "governed agent", con enfasis en respuestas ancladas a evidencia ("grounded-only") y en la trazabilidad mediante recibos firmados (training_receipt, eval_receipt).

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con una ventana de contexto de 32.768 tokens (heredada del modelo base). El ajuste se realizo mediante QLoRA, segun las etiquetas del repositorio. El modelo esta publicado con licencia Apache 2.0 y solo declara soporte para ingles.

Su relevancia actual es limitada y de caracter experimental: la propia model card indica explicitamente que la publicacion esta bloqueada (`publication_eligible: false`) debido a un resultado de abstencion de 2/6 que actua como release blocker, y advierte de que los planes generados requieren validacion y autorizacion externas. No obstante, resulta interesante como ejemplo de fine-tune pequeno especializado en tareas de planificacion de recuperacion con controles de gobernanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,3 GB |
| Metodo de ajuste | QLoRA |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y atencion con query/key/value projections agrupadas (GQA). El ajuste se realizo mediante QLoRA, lo que implica que los pesos base se mantuvieron congelados en precision reducida y se entrenaron adaptadores de bajo rango que posteriormente se fusionaron o se distribuyen junto al checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste. La model card menciona "small owner-run synthetic contract counts" como base de entrenamiento, lo que sugiere un dataset sintetico y de tamano reducido generado por el propio autor. El modelo esta disenado para producir planes de recuperacion en modo propuesta sobre handles suministrados, con un enfoque "grounded-only" que restringe las respuestas a la evidencia proporcionada. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (heredado del modelo base).
- Generacion de planes de recuperacion (retrieval plans) en modo propuesta sobre identificadores (handles) proporcionados por el usuario.
- Comportamiento "grounded-only": el modelo esta orientado a anclarse a la evidencia suministrada en lugar de generar contenido libre.
- Capacidad de abstencion: el modelo puede declinar responder cuando la evidencia es insuficiente (aunque el resultado documentado de 2/6 abstenciones se senala como insuficiente).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo se enmarca en un ecosistema de "governed agent", pero no se documentan capacidades concretas de multi-step reasoning.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se documentan modos de pensamiento (thinking), vision ni audio.

## Casos de uso

- Planificacion de recuperacion documental: el modelo genera planes de recuperacion en modo propuesta sobre handles suministrados, util en pipelines de RAG donde se requiere que el modelo proponga que fuentes consultar antes de ejecutar la recuperacion, dejando la validacion y autorizacion a un sistema externo.
- Prototipado de agentes gobernados: sirve como componente de investigacion en arquitecturas de agentes que requieren que cada propuesta quede registrada y validada externamente, gracias a su enfoque "proposal-only" y a los recibos de entrenamiento y evaluacion incluidos en el repositorio.
- Evaluacion de mecanismos de abstencion: el modelo puede usarse como caso de estudio para investigar cuando un modelo pequeno debe abstenerse ante evidencia insuficiente, dado que el autor documenta explicitamente un resultado de 2/6 abstenciones como limitacion conocida.
- Experimentacion academica con QLoRA: al ser un fine-tune de 1.5B con QLoRA sobre Qwen2.5, es un candidato practico para reproducir experimentos de ajuste eficiente en GPU de consumo.
- Sistemas de recuperacion con restriccion de evidencia: en escenarios donde no se permite que el modelo invente contenido fuera de las fuentes proporcionadas, el enfoque "grounded-only" puede integrarse como capa de propuesta previa a un validador humano o automatico.
- Demostraciones de trazabilidad y auditoria de modelos: los recibos firmados (training_receipt.signed.json, eval_receipt.signed.json) y el manifiesto de reproduccion permiten usar el modelo como ejemplo de publicacion con evidencia verificable, aunque el propio autor advierte que la integridad de los recibos no certifica precision ni rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona un resultado interno de abstencion de 2/6, que el autor senala como release blocker, pero no se proporcionan metricas comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16/BF16 para los 1.5B parametros mas overhead de activaciones y cache KV; alrededor de 1-1,5 GB en cuantizacion de 4 bits (estimacion basada en el tamano del modelo, no en datos del autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para cuantizacion 4-bit cabe en GPUs integradas o de gama baja con 2 GB o mas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en muchas integradas con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1.5B | 32.768 | Apache 2.0 | Hugging Face (1634 descargas, 1 like) | Fine-tune QLoRA de Qwen2.5-1.5B-Instruct; publicacion bloqueada; solo ingles |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face | Modelo base; multilingue (29+ idiomas); capacidades generales |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community License | Hugging Face | Multilingue; requiere aceptar licencia; no Apache 2.0 |
| SmolLM2-1.7B-Instruct | 1.7B | 8K | Apache 2.0 | Hugging Face | Enfoque en eficiencia; contexto menor |

El modelo se diferencia de sus alternativas principalmente por su especializacion en planes de recuperacion con enfoque "grounded-only" y su ecosistema de trazabilidad, a costa de un rendimiento general previsiblemente inferior al del modelo base y de una disponibilidad mas limitada (publicacion bloqueada, solo ingles).

## Limitaciones y advertencias

- La model card indica explicitamente que la publicacion esta bloqueada (`publication_eligible: false`) por un resultado de abstencion de 2/6, que actua como release blocker.
- Los datos de entrenamiento son sinteticos y de tamano reducido ("small owner-run synthetic contract counts"), lo que no permite establecer capacidades generales ni garantizar comportamiento de rechazo.
- Los planes generados requieren validacion y autorizacion externas; no se establece ningun endpoint desplegado ni ejecucion autonoma.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion: aunque el modelo se presenta como "grounded-only", no se aportan garantias formales de anclaje a evidencia.
- La integridad de los recibos firmados (training_receipt, eval_receipt) certifica origen e integridad, no precision ni rendimiento, segun advierte el propio autor.
- La perdida de entrenamiento no equivale a rendimiento en datos no vistos; un recibo copiado no cualifica una cuantizacion o un checkpoint fusionado.
- Licencia Apache 2.0: permite uso comercial, pero el estado de investigacion y la publicacion bloqueada desaconsejan su uso en produccion sin validacion adicional.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Fuente canonica (szl-forge/khipu): https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Baseline de autoria revisado: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/khipu/card/README.md
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Solicitud de soporte de proveedores: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- Dataset szl-lake: https://huggingface.co/datasets/SZLHOLDINGS/szl-lake
- Estate map (Space): https://huggingface.co/spaces/SZLHOLDINGS/estate-holo
- Evidencia wall: https://a-11-oy.com/
- Doctrina v11: https://github.com/szl-holdings/.github/tree/main/doctrine
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Evaluacion de navegacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/agent-run-2026-07-16/eval-navigate-0.json
- Publication.json: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
- Manifiesto de reproduccion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
