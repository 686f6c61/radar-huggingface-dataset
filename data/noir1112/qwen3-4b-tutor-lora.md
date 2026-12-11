# noir1112/Qwen3-4B-Tutor-lora

## Resumen

Qwen3-4B-Tutor-lora es un adaptador LoRA publicado por el desarrollador independiente noir1112 (Subashanan Nair) sobre el modelo base Qwen3-4B-Instruct-2507. Su objetivo es convertir un modelo conversacional generalista de 4.000 millones de parametros en un tutor paciente que explique problemas de matematicas, estadistica y ciencias (nivel de bachillerato a primeros cursos de universidad) mostrando el desarrollo paso a paso. Es un proyecto pequeno y honesto, presentado por el autor como experimento de aprendizaje y no como un lanzamiento competitivo en benchmarks.

El adaptador se entrena con QLoRA (cuantizacion 4-bit del modelo base) mediante Unsloth y TRL sobre un subconjunto de 2.500 ejemplos de TIGER-Lab/WebInstructSub, en una unica GPU Tesla T4 durante unos 21 minutos. El resultado es un repositorio de 0,3 GB que se carga sobre el modelo base y que puede desplegarse localmente con llama.cpp, Ollama o LM Studio gracias a las versiones GGUF publicadas por el mismo autor.

Su relevancia es acotada pero practica: demuestra como un fine-tune de estilo con recursos minimos puede adaptar un modelo de 4B a una tarea educativa concreta, manteniendo licencia Apache-2.0 y evitando subconjuntos de datos con restricciones no comerciales. No aporta mejoras medibles en capacidad de razonamiento ni en exactitud matematica; solo ajusta el formato y el tono de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3 (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA es un conjunto reducido de matrices de bajo rango (r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento se limita a 2.048 tokens |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; versiones GGUF Q4_K_M y Q8_0 publicadas en el repo GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros. El fine-tune usa LoRA con rango 32 y alpha 32, dropout 0, aplicado a todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down). El entrenamiento es supervisado (SFT) y solo sobre las respuestas del asistente, mediante la opcion `train_on_responses_only` de TRL. Se uso el optimizador `adamw_8bit` con learning rate 1e-4, schedule coseno, warm-up de 10 pasos y weight decay 0.01. El empaquetado de secuencias (sequence packing) comprimio 2.500 ejemplos en 508 filas de hasta 2.048 tokens; con un lote efectivo de unas 15 muestras por paso, se completo una epoca en 170 pasos.

Los datos provienen de TIGER-Lab/WebInstructSub (MAmmoTH2, Yue et al. 2024), restringido a los subconjuntos `mathstackexchange` y `stackexchange` (ambos Apache-2.0); se excluyo deliberadamente el subconjunto `socratic`, con licencia CC BY-NC 4.0, para no contaminar la licencia comercial. Se aplicaron filtros de longitud (pregunta de 40 a 1.500 caracteres, respuesta de 300 a 3.500), eliminacion de enlaces, imagenes y preguntas duplicadas, y un limite de 2.048 tokens tras aplicar la plantilla. El split final es de 2.500 ejemplos de entrenamiento y 250 de validacion, con semilla 3407. No se aplico RLHF ni DPO. El modelo se entreno con un system prompt fijo que debe reproducirse en inferencia para obtener el comportamiento esperado.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de tutoria paso a paso.
- Explicacion de conceptos y resolucion de problemas de matematicas, estadistica y ciencias a nivel de bachillerato y primeros cursos universitarios.
- Muestra del desarrollo intermedio de los calculos, no solo la respuesta final.
- Hereda del modelo base la capacidad general de generacion de texto y conversacion multi-turno.
- Soporte de tool calling y function calling: heredado del modelo base, no entrenado especificamente en este adaptador.
- Razonamiento multi-paso y uso como agente: no es una capacidad entrenada en este fine-tune; depende del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base Qwen3 es multilingue.
- Capacidad especial de generacion de quizzes: no entrenada (el dataset no contiene ejemplos de ese tipo); el autor solo la verifico superficialmente como comportamiento heredado del modelo base.

## Casos de uso

- Ayuda al estudio offline para estudiantes: el modelo explica paso a paso problemas de matematicas y ciencias, y la version GGUF Q4_K_M (unos 2,3 GB) permite ejecutarlo en un portatil sin conexion, util en entornos con conectividad limitada.
- Apoyo al profesorado en la preparacion de explicaciones: sirve para generar borradores de soluciones desarrolladas que el docente revisa y adapta, aprovechando el formato de "trabajo mostrado".
- Repaso de estadistica introductoria: responde dudas conceptuales como la correccion de Bessel en la varianza muestral, con derivaciones y justificacion teorica.
- Punto de partida para fine-tunes educativos: al ser un adaptador LoRA pequeno y con licencia Apache-2.0, se puede reentrenar o combinar para tareas como cuestionamiento socratico o generacion de ejercicios.
- Asistente local en aulas con hardware modesto: al caber en GPUs de consumo y en CPU via llama.cpp, permite desplegar un tutor en equipos sin aceleradores dedicados.
- Prototipado rapido de interfaces educativas: su integracion con Ollama o LM Studio facilita incorporar un tutor conversacional en demos y pruebas de concepto sin infraestructura cloud.
- Banco de pruebas para evaluar estilo pedagogico: util para investigadores que quieran comparar respuestas con y sin fine-tune de estilo sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. El autor solo reporta metricas de validacion sobre la misma distribucion que los datos de entrenamiento, que miden ajuste de formato y estilo, no correccion:

| Metrica (250 ejemplos de validacion, solo tokens de respuesta) | Base | Fine-tuned |
|---|---|---|
| Cross-entropy loss | 1,7415 | 0,9111 |
| Perplexity | 5,706 | 2,487 |

El propio autor advierte que estas cifras no miden exactitud ni posibles regresiones en capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador sobre el modelo base en fp16/bf16: en torno a 8-9 GB; en cuantizacion 4-bit (GGUF Q4_K_M, unos 2,3 GB de fichero) cabe en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) para el modelo cuantizado; A100 o H100 no son necesarias para un modelo de 4B.
- Cabe en GPU de consumo: si, tanto en versiones GGUF como en el adaptador PEFT con cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF publicados; vLLM o TGI con el adaptador PEFT fusionado sobre el modelo base; Transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se completo en una Tesla T4 en unos 21,4 minutos, dato que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Tutor-lora | 4B (base) + LoRA r=32 | no disponible (entreno a 2.048) | Tutoria STEM paso a paso en ingles | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Conversacion general e instrucciones | Apache-2.0 | Hugging Face |
| Modelos de tutoria especializados de mayor tamano | no disponible | no disponible | Tutoria educativa | variable | no disponible |

No se dispone de datos de benchmarks comparativos entre este adaptador y alternativas, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El fine-tune ajusta estilo y formato; no mejora la exactitud matematica ni el razonamiento respecto al modelo base.
- Riesgo de alucinacion en pasos intermedios y resultados finales: el autor desaconseja explicitamente su uso para calificacion o decisiones de alto impacto sin revision humana.
- No apto para consejo medico, legal o financiero.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Requiere usar el system prompt exacto del entrenamiento para reproducir el comportamiento esperado; con otro prompt el estilo de tutoria puede degradarse.
- La generacion de quizzes no fue entrenada y solo se verifico superficialmente.
- El contexto de entrenamiento es de 2.048 tokens; no hay datos sobre el contexto efectivo en inferencia.
- Proyecto de un unico autor con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente ni mantenimiento garantizado.
- Aunque la licencia es Apache-2.0, conviene verificar la procedencia de los datos si se reutiliza para otros fine-tunes.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/noir1112/Qwen3-4B-Tutor-lora
- Version GGUF (Q4_K_M, Q8_0): https://huggingface.co/noir1112/Qwen3-4B-Tutor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset TIGER-Lab/WebInstructSub: https://huggingface.co/datasets/TIGER-Lab/WebInstructSub
- Paper MAmmoTH2 (arXiv:2405.03548): https://arxiv.org/abs/2405.03548
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor en Hugging Face: https://huggingface.co/noir1112
- Web del autor: https://subashanan-nair.vercel.app
- GitHub del autor: https://github.com/SubaashNair
