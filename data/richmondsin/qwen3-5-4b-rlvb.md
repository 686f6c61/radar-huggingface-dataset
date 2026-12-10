# richmondsin/Qwen3.5-4B-RLVB

## Resumen

Qwen3.5-4B-RLVB es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por Richmond Sin Jing Xuan (y colaboradores Peilin Feng, Wenbin Wang y Soujanya Poria) en el marco del proyecto RLVB (Reinforcement Learning with Verifiable Beliefs). El modelo parte del checkpoint base de Qwen y le incorpora un adaptador LoRA fusionado que se ha entrenado mediante GRPO (Group Relative Policy Optimization) para corregir un comportamiento patologico de los agentes: responder en contra de sus propias creencias. El resultado es un modelo de 4.66 mil millones de parametros que hereda la arquitectura y las capacidades del Qwen3.5-4B original, con el pipeline image-text-to-text.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de investigacion reproducible sobre aprendizaje por refuerzo con recompensas verificables aplicado a la coherencia interna de agentes. Por otro, permite evaluar si el ajuste degrada o preserva las capacidades del modelo base. El autor publica el procedimiento de fusion con detalle (200 modulos fusionados, escala 2.0, calculo en fp32 y almacenamiento en bf16) y verifica que el resto de tensores permanece identico byte a byte al modelo base.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con informacion incompleta sobre licencia e idiomas. Cualquier evaluacion en produccion debe partir de esas limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA r=16, alpha=32, fusionado (merge) |
| Algoritmo de RL | GRPO con recompensas verificables (RLVB) |

## Arquitectura y entrenamiento

El modelo no introduce una arquitectura nueva: es el Qwen3.5-4B completo con un adaptador LoRA fusionado en los pesos. La fusion aplica la regla estandar `W <- W + (lora_alpha / r) * B @ A`, con escala 2.0 (alpha 32 / r 16), calculada en fp32 y almacenada en bf16. Se fusionaron 200 modulos LoRA; el resto de tensores (538) se verifico como identico byte a byte al modelo base, y el total de bytes de tensores coincide con el del checkpoint original (9.319.737.856 bytes). Los ficheros no relacionados con pesos (config, tokenizer, chat template, processor configs, generation config) son los del modelo base sin modificar. El autor advierte que, al estar fusionado en bf16, las salidas pueden diferir ligeramente de la combinacion base + adaptador en tiempo de ejecucion.

El entrenamiento corresponde a la fase 5 del paper RLVB, con `phase_set 240`, `set_keep 160`, sin termino de longitud, `stall_cap 3.5` y `stall_play 1` (variante "stall run"). La variante concreta es "belief line, action term only", es decir, sin recompensa explicita de creencia. El identificador del run es `phase5_nobelief_trow_stall_qwen35_4b` y el experimento esta registrado en Weights & Biases con el id `67165dhm`. El objetivo del metodo es ensenar al agente a actuar conforme a lo que cree, penalizando las respuestas que contradicen su propia linea de creencia.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con salida textual.
- Razonamiento orientado a agentes: el ajuste RLVB busca mejorar la coherencia entre creencias internas y acciones/respuestas.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del base y no se documenta en esta ficha.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Modo thinking explicito: no documentado en la informacion proporcionada.
- Capacidades de codigo y matematicas: presumibles por herencia del base, pero no verificadas en esta ficha.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con recompensas verificables: el modelo sirve como checkpoint reproducible para estudiar si el ajuste GRPO con "belief line" reduce las respuestas contradictorias en agentes; el autor documenta el run y el hash del adaptador.
- Evaluacion de coherencia de agentes: util para montar experimentos que comparen la tasa de respuestas contra las propias creencias del agente antes y despues del ajuste, usando el base Qwen3.5-4B como control.
- Prototipos de agentes multimodales con requisitos de consistencia: en tareas donde el agente debe razonar sobre una imagen y mantener una linea de decision estable a lo largo de varios pasos.
- Reproduccion de articulos cientificos: al publicar el merge report y el identificador de W&B, permite replicar la fusion y comparar contra el adaptador original.
- Analisis de degradacion por ajuste fino: sirve para medir si un LoRA de RL de 200 modulos altera capacidades del base en tareas de vision-lenguaje.
- Base para experimentos de alineacion: punto de partida para aplicar DPO, RLHF u otras tecnicas sobre un modelo ya ajustado con GRPO y comparar efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de vision-lenguaje, y el paper referenciado (arXiv:2611.32884) no aporta cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda un minimo de 16-24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, unos 3 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 8-12 GB, siempre que se generen los pesos cuantizados por cuenta propia.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido en bf16; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RLVB | 4,66 B | no disponible | imagen-texto | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | imagen-texto | no disponible | Hugging Face |
| Modelos Qwen de ~4B de generaciones previas | ~4 B | no disponible | texto | Apache 2.0 en varias versiones | Hugging Face |

La comparacion directa con el base es la mas informativa: comparten arquitectura, tokenizer y configuracion, y solo difieren en los 200 modulos LoRA fusionados. Frente a otras familias de ~4B, no se dispone de datos de rendimiento del RLVB que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; debe consultarse al autor o al modelo base antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingue real y la calidad por idioma.
- Riesgo de alucinacion: no evaluado; el ajuste se centra en coherencia de creencias, no en factualidad.
- Sesgos: no documentados; hereda los del modelo base Qwen3.5-4B, que tampoco se detallan.
- Diferencias por fusion en bf16: las salidas pueden no coincidir exactamente con base + adaptador en tiempo de ejecucion.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ/GPTQ publicados, lo que limita el despliegue en hardware modesto.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni reportes de terceros.
- Contexto desconocido: no se especifica la longitud de ventana, un dato critico para planificar aplicaciones de contexto largo.
- Naturaleza experimental: es un artefacto de investigacion con un run concreto de GRPO; no debe tratarse como un modelo pulido para producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
