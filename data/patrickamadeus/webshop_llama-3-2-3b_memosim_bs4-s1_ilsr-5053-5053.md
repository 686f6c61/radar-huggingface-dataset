# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s1_ILSR.5053.5053

## Resumen

El modelo `webshop_Llama-3.2-3B_MemoSim_bs4-s1_ILSR.5053.5053` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario patrickamadeus como parte de un experimento de investigacion sobre aprendizaje por experiencia en entornos de agentes. El objetivo del trabajo es evaluar si un modelo pequeno de 3B parametros puede adquirir habilidades de navegacion web y compra online en el benchmark WebShop mediante una combinacion de datos expertos liberados y datos de "experiencia imaginada" generados por un modelo mundo (Qwen3.8-27B-FP8).

El modelo se entrena con SFT (supervised fine-tuning) sobre 20.212 filas: 15.678 filas expertas del dataset Early Experience de osunlp y 4.534 filas de reflexion generadas sinteticamente y filtradas con el propio modelo base. La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes, sin model card publica en espanol ni documentacion de uso general, por lo que debe interpretarse como un punto de control experimental mas que como un modelo listo para produccion.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), con 3.606.752.256 parametros totales segun los pesos safetensors. El contexto de entrenamiento se limita a 4.096 tokens. El modelo esta especializado en tareas de WebShop (compra online) y no se han publicado evaluaciones fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atencion causal estandar y 3.606 millones de parametros. El ajuste es un full fine-tune (no LoRA) realizado con LlamaFactory en SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 1. El entrenamiento se ejecuta en una sola etapa (`ILSR.5053.5053`), con batch efectivo de 4 filas por paso y 5.053 pasos de optimizador, lo que equivale a 1,00 epoca sobre las 20.212 filas del dataset.

El dataset combina dos fuentes: 15.678 filas expertas del split `webshop/expert_sft.jsonl` del dataset `osunlp/early-experience`, y 4.534 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de resultados de la ronda 2 de MemoSim (Qwen3.8-27B actuando como modelo mundo), filtradas con el modelo base segun las decisiones D-108 y D-122 del proyecto. La innovacion metodologica del trabajo es el uso de "experiencia imaginada" (rollouts sinteticos con reflexion) para aumentar los datos expertos disponibles, en lugar de depender exclusivamente de trayectorias humanas. No se documenta RLHF ni DPO en esta etapa.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama 3.2 3B Instruct.
- Navegacion de entornos WebShop: seleccion de productos, busqueda por atributos y finalizacion de compras dentro del simulador.
- Aprendizaje por imitacion de trayectorias expertas y de reflexiones sinteticas sobre resultados previos.
- Soporte de tool calling y function calling: no documentado en la model card; se desconoce si el ajuste preserva estas capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: limitado al bucle de WebShop (15 pasos maximos de evaluacion), no evaluado en otros entornos.
- Capacidades multilingues: no evaluadas; se asume el comportamiento del modelo base, sin garantias.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje por experiencia en agentes: el modelo sirve como punto de comparacion para medir el efecto de anadir datos de reflexion sintetica frente a solo datos expertos en WebShop.
- Reproduccion de experimentos de la linea MemoSim: util para validar las decisiones D-107, D-108 y D-122 del repositorio `imagined-experience` y comparar contra otros brazos del mismo estudio.
- Baseline de agentes de compra en entornos simulados: permite estudiar politicas de seleccion de producto y finalizacion de compra con un modelo de 3B que cabe en una sola GPU consumer.
- Estudio de destilacion de modelo mundo: el uso de Qwen3.8-27B como generador de reflexiones permite analizar como se transfiere conocimiento de un modelo grande a uno pequeno mediante datos sinteticos filtrados.
- Analisis de robustez en entornos con objetivos sinteticos: los 1.000 productos y metas generadas del split de validacion de verl-agent permiten medir generalizacion a metas no vistas.
- Docencia y experimentacion con SFT de Llama 3.2: la receta (LlamaFactory, full fine-tune, lr 1e-5, bf16, paged AdamW) es reproducible en hardware modesto y sirve como plantilla para ajustes similares.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a WebShop, con 256 episodios extraidos como validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos maximos y temperatura 0,4.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, temp. 0,4) | Success rate | 35,9 |
| WebShop (256 episodios, temp. 0,4) | Score | 53,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible, ni comparaciones directas con el modelo base u otros brazos del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,6-4 GB; en 4 bits: alrededor de 2-2,5 GB (aunque no se publican pesos cuantizados, es posible cuantizar el checkpoint safetensors con herramientas estandar).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para evaluacion por lotes; RTX 4090, RTX 4080 o RTX 3090 para inferencia individual.
- Cabe en GPU consumer: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes con al menos 8 GB de VRAM en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop success | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s1_ILSR.5053.5053 | 3,6B | 4.096 | 35,9 | llama3.2 | Hugging Face (0 descargas) |
| Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32K | no disponible | Apache 2.0 | Hugging Face |
| Otros brazos del estudio MemoSim | 3,6B | 4.096 | no disponible | llama3.2 | Hugging Face (repositorio del autor) |

La comparacion con el modelo base no puede establecerse con rigor porque no se publica su resultado en WebShop con el mismo protocolo. Las alternativas Qwen2.5-3B-Instruct y otros modelos de 3B no tienen evaluacion WebShop publicada en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay validacion independiente ni uso en produccion documentado.
- Especializado exclusivamente en WebShop: el ajuste puede degradar capacidades generales del modelo base (razonamiento, codigo, tool calling) por sobreajuste al dominio.
- Contexto de 4.096 tokens: insuficiente para conversaciones largas, documentos extensos o trayectorias de agente con historial amplio.
- Riesgo de alucinacion: alto en tareas fuera de WebShop, ya que el modelo no ha sido alineado con RLHF ni evaluado en dominios generales.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 y los del dataset Early Experience y de las reflexiones generadas por Qwen3.8-27B.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales para licencia adicional) y obligaciones de atribucion ("Built with Llama").
- Idiomas: no se ha evaluado el rendimiento multilingue; el entrenamiento se realiza sobre datos en ingles de WebShop.
- Reproducibilidad: la model card no incluye hiperparametros completos de filtrado ni scripts de evaluacion, solo referencias a documentos del repositorio del autor.
- Fecha de creacion futura (2026-12-10) en los metadatos de Hugging Face: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s1_ILSR.5053.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Documento de diseno: https://github.com/patrickamadeus/imagined-experience/blob/main/report/DESIGN.md
- Decisiones del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/main/report/DECISIONS.md
- Convencion de nombres: https://github.com/patrickamadeus/imagined-experience/blob/main/HF_UPLOAD.md
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark WebShop: https://webshop-pnlp.github.io/
- Repositorio verl-agent: https://github.com/langfengQ/verl-agent
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
