# richmondsin/Qwen3.5-4B-SFT-Action-Only

## Resumen

Qwen3.5-4B-SFT-Action-Only es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el investigador Richmond Sin Jing Xuan (richmondsin) en el marco del proyecto RLVB (Reinforcement Learning with Verifiable Beliefs) de Declare-Lab. Se trata de un modelo multimodal image-text-to-text de aproximadamente 4.660 millones de parametros, obtenido mediante la fusion de un adaptador LoRA de rango 16 en los pesos del modelo base. El resultado es un checkpoint "vanilla SFT" que sirve como referencia base (baseline) frente a las variantes entrenadas con RL en el paper asociado.

El modelo no es un lanzamiento de proposito general, sino un artefacto experimental de investigacion. Su entrenamiento se limita a un objetivo muy concreto: aprender a emitir la linea de accion (action line) en tareas de agente conversacional por turnos, enmascarando en la perdida las etiquetas de razonamiento y de cierre de turno. La relevancia actual radica en que documenta de forma reproducible el punto de partida de una linea de trabajo sobre "agentes perezosos" que actuan en contra de sus propias creencias, y permite a otros investigadores comparar el efecto del RL con creencias verificables frente a un SFT puro.

Por su tamano (4B) y su ventana de contexto heredada del base, es un modelo manejable en hardware de consumo y util como banco de pruebas para estudiar el comportamiento de agentes multimodales pequenos bajo distintos paradigmas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), ajustada mediante LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (heredada del base Qwen/Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | SFT con LoRA fusionado (r 16, alpha 32, escala 2.0) |
| Modulos fusionados | 200 |
| Tamano del repo | 9,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre ese base se entreno un adaptador LoRA de rango 16 y alpha 32, aplicado a 200 modulos, que posteriormente se fusiono en los pesos con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16. El resto de tensores (538 en total) permanecen byte-identicos al base, y los ficheros no asociados a pesos (config, tokenizer, chat template, processor configs, generation config) se copian sin cambios del modelo original.

El entrenamiento es un SFT "vanilla" por turnos: la perdida incluye unicamente la linea de accion (action line), mientras que las etiquetas think y de cierre de turno (CLOSE) se enmascaran. La configuracion reportada incluye pensamientos del modelo base con temperatura 1.0, drop_cut 1, learning rate 1e-5 y 32 partidas por paso, dentro del suite vanilla_sft_turn_qwen35_4b_suite. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni fases de RLHF o DPO; el modelo forma parte del paper arXiv:2611.32884 sobre aprendizaje por refuerzo con creencias verificables, donde este checkpoint actua como linea base SFT. La fusion se verifico con un informe MERGE-REPORT.json (tres modulos aleatorios dentro del redondeo bf16 de W + s*B@A y 538 tensores byte-identicos).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del base Qwen3.5-4B.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto segun el pipeline declarado.
- Emision de lineas de accion (action line) en entornos de agente por turnos, que es el objetivo especifico del ajuste.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion; depende de las capacidades del base.
- Razonamiento multi-paso y comportamiento agentico: el ajuste se centra en el formato de turno con etiquetas think enmascaradas, orientado a tareas de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): vision si (pipeline image-text-to-text); audio y modo thinking explicito no disponibles.

## Casos de uso

- Investigacion sobre agentes conversacionales: sirve como linea base SFT para comparar, en igualdad de condiciones, el efecto del RL con creencias verificables del paper RLVB frente a un ajuste supervisado puro.
- Reproduccion de experimentos: al documentarse la configuracion exacta (rango LoRA, alpha, lr, partidas por paso, hashes), permite replicar el pipeline de SFT y auditar la fusion de pesos.
- Evaluacion de formato de turno en agentes: util para medir como un modelo de 4B aprende a emitir solo la linea de accion cuando se enmascaran pensamiento y cierre.
- Prototipado de asistentes multimodales en local: con ~4,66B de parametros en bf16, se puede desplegar en una GPU de consumo alta para pruebas de concepto con entrada de imagen y texto.
- Analisis de "agentes perezosos": el modelo permite estudiar sesgos de comportamiento donde el agente responde en contra de sus propias creencias, al ser el punto de partida sin RL.
- Docencia y formacion: ejemplo reproducible de fusion LoRA, verificacion de integridad de tensores y evaluacion de checkpoints derivados de un base abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 12 y 16 GB para inferencia comoda.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos; a 4 bits, en torno a 2,5 a 3 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion a 4 bits (no publicada).
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no disponibles en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SFT-Action-Only | 4,66B | no disponible | image-text-to-text | no disponible | Hugging Face (105 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | image-text-to-text | segun el base | Hugging Face |
| Variantes RL del paper RLVB | no disponible | no disponible | image-text-to-text | no disponible | no disponible en la informacion |

La comparacion con alternativas de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint SFT de referencia para un paper, no un modelo listo para produccion.
- La perdida se limita a la linea de accion; el modelo puede no estar optimizado para generacion libre de texto ni para razonamiento general fuera del formato de turno.
- La fusion en bf16 puede producir diferencias numericas ligeras respecto a la inferencia base + adaptador en tiempo de ejecucion.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del base Qwen/Qwen3.5-4B.
- Idiomas soportados no documentados: el comportamiento multilingue depende del base y no esta verificado.
- Riesgo de alucinacion inherente a los modelos de ~4B, no cuantificado en la informacion.
- Sesgos conocidos no documentados; el dataset de entrenamiento (partidas de un suite de juegos) puede introducir sesgos de dominio.
- No se publican cuantizaciones ni resultados de benchmarks, lo que dificulta la evaluacion comparativa.
- Contexto maximo no especificado en la model card; conviene consultar la configuracion del base antes de disenar pipelines de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-SFT-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
