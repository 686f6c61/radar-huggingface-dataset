# SlayerLab/Wrobel-Cwir-1.7B-v0.4

## Resumen

Wrobel-Cwir-1.7B-v0.4 es un checkpoint de investigacion en estado work-in-progress desarrollado por Fabryka AI / SlayerLab (Arkadiusz Slota). Se trata de un ajuste fino supervisado completo de Wrobel-Cwir-1.7B-v0.3, orientado a operar como agente autonomo de ingenieria de software dentro de arneses de tool calling multiturno compatibles con el harness Oh-My-Pi (OMP) y con runtimes OpenAI-compatibles. El autor lo publica de forma deliberada pese a no superar su umbral interno de release (5/10 tareas aprobadas frente a la regla de >= 7/10), con el objetivo de documentar tambien los resultados negativos.

El modelo parte de la familia LiquidAI LFM3-1.7B-Base y emplea una arquitectura hibrida de 24 capas que combina convolucion de corto alcance con compuerta (ShortConv) y atencion de consultas agrupadas (GQA), con 1.728.801.536 parametros y embeddings de entrada/salida atados. Su foco es el polaco como idioma principal, con soporte de ingles, y esta entrenado especificamente para flujos de trabajo con herramientas (lectura y edicion de codigo, delegacion a subagentes, busqueda web, lectura de instrucciones skill://).

La relevancia de esta ficha es doble: por un lado, es un ejemplo de publicacion transparente de un checkpoint fallido con trazabilidad completa de datos y evaluacion; por otro, demuestra mejoras sustanciales de "cultura de trabajo" agentica respecto a v0.3 (10/10 sesiones completadas frente a 6/10, 0 bucles frente a 3 y unas 25 veces menos llamadas a herramientas: 48 frente a 1.229), sin ganar sin embargo en tasa de exito de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, hibrida de 24 capas: ShortConv de corto alcance con compuerta + atencion de consultas agrupadas (GQA), hidden size 2048 |
| Parametros totales | 1.728.801.536 (1,73B), embeddings de entrada/salida atados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (longitud maxima de secuencia en entrenamiento; las secuencias mayores se filtran, no se truncan) |
| Tipos de cuantizacion | No disponible en el repositorio principal; existe un repositorio hermano GGUF (SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF) con cuantizaciones no detalladas |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (bf16), library_name transformers, requiere custom_code |

## Arquitectura y entrenamiento

El modelo es una variante de Lfm3ForCausalLM con 24 capas que alternan mecanismos de atencion eficiente: convoluciones de corto alcance con compuerta (ShortConv) combinadas con atencion de consultas agrupadas (GQA), y un tamano oculto de 2048. Los pesos de entrada y salida estan atados, lo que contribuye a mantener el conteo total en 1.728.801.536 parametros. La linea de ascendencia documentada es LiquidAI/LFM3-1.7B-Base, seguida de Wrobel-1.7B-Preview, Wrobel-Cwir-1.7B-v0.2, Wrobel-Cwir-1.7B-v0.3 y, por ultimo, este ajuste SFT multiturno v0.4.

El ajuste fino supervisado se realizo sobre todos los parametros en bf16 con learning rate pico de 2e-5, decaimiento coseno, warmup de 0,10, acumulacion de gradientes de 16 (micro-batch 1), 34 pasos de optimizador (2 epocas de 17 pasos), longitud maxima de 32.768 tokens, gradient checkpointing y perdida de entropia cruzada calculada solo sobre los turnos del asistente. Se ejecuto con semilla 20261223 en una unica NVIDIA H200. La plantilla de chat es "dual-think" (chat_template.jinja) usada con la opcion de razonamiento desactivada.

En cuanto a los datos, el conjunto congelado contiene 263 conversaciones de entrenamiento y 9 de validacion. Las 272 respuestas del asistente fueron generadas integramente por un modelo profesor de pesos abiertos (meta-models/Muse-Glimmer-30B), sin salidas de modelos cerrados. Las familias de tarea incluyen edicion de codigo (54 filas), general/razonamiento (50), delegacion a subagentes (29), preguntas de clarificacion de diseno (28), chat en polaco (21), busqueda web (19), correccion de juegos HTML (15), lectura de instrucciones skill (15), identidad del modelo (24) y otras. Las fuentes de prompts provienen de semillas sinteticas, IFEval, ARC, gsm8k, OASST2 y arena-webdev-preferences, con licencias Apache-2.0, CC BY-SA 4.0, MIT y CC BY 4.0.

## Capacidades

- Generacion de texto y razonamiento general, con instrucciones en estilo IFEval y respuesta en polaco e ingles.
- Edicion de codigo dentro de flujos de agente: leer, editar y ejecutar pruebas en el harness OMP.
- Tool calling / function calling en runtimes compatibles con la API de OpenAI.
- Operacion como agente multiturno: delegacion a subagentes, cierre de subagentes, lectura de instrucciones skill://.
- Busqueda web integrada mediante herramientas.
- Correccion de juegos HTML.
- Preguntas de clarificacion de diseno en lugar de asumir requisitos.
- Identidad de modelo declarada ("Fabryka AI - Slayer Lab"), tambien sin prompt de sistema.
- Conversacion en polaco como idioma principal.
- Plantilla de chat "dual-think" con etiquetas think desactivables mediante enable_thinking = False.
- No soporta vision, audio ni otras modalidades.

## Casos de uso

- Automatizacion de edicion de codigo en el harness OMP: el modelo lee ficheros, aplica ediciones y ejecuta pruebas dentro de una sesion agentica; en las pruebas del autor completo 10/10 sesiones sin bucles, lo que lo hace adecuado para prototipos de agentes de refactorizacion supervisada.
- Delegacion de tareas a subagentes: entrenado con 29 ejemplos de delegacion, puede descomponer una tarea y asignar subtareas a subagentes en entornos compatibles con tool calling.
- Clarificacion de requisitos: con 28 filas de ask_design, el modelo pregunta antes de asumir decisiones de diseno, util para asistentes de planificacion de proyectos.
- Atencion al cliente en polaco: la componente chat_pl y la ventana de 32.768 tokens permiten conversaciones multiturno en polaco con contexto largo.
- Asistente de busqueda web: integrado con herramientas de busqueda para responder consultas que requieren recuperacion externa.
- Correccion de juegos HTML generados: util como paso de autoprueba en pipelines de generacion de minijuegos web.
- Evaluacion comparativa de agentes: al publicarse junto a v0.3 y al hermano de 2.5B con la misma receta, sirve como punto de referencia para medir cultura de trabajo agentica en modelos pequenos.
- No debe emplearse en produccion sin validacion adicional, dado su estado WIP y su tasa de exito real del 20-30 %.

## Benchmarks y rendimiento

Los resultados publicados en la informacion disponible corresponden a una evaluacion propia en 10 sesiones reales del harness OMP:

| Metrica | Wrobel-Cwir-1.7B-v0.4 | Wrobel-Cwir-1.7B-v0.3 | LFM3-1.7B-Instruct (proveedor) |
|---|---|---|---|
| Sesiones completadas | 10/10 | 6/10 | No disponible |
| Bucles detectados | 0 | 3 | No disponible |
| Llamadas a herramientas | 48 | 1.229 | No disponible |
| Tareas aprobadas (loop real) | 5/10 | No disponible | 9/10 |
| Tareas aprobadas tras comprobacion de contenido | 2-3/10 | No disponible | No disponible |

La regla interna de release exigia >= 7/10 tareas aprobadas sin bucles; v0.4 no la alcanza y el veredicto interno es "NOT A WIN". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento documentado en 1x NVIDIA H200 por modelo; inferencia en bf16 cabe en GPU consumer de gama alta (24 GB) con margen.
- VRAM estimada: aproximadamente 3,5 GB para pesos en bf16, mas cache KV para contexto de hasta 32.768 tokens (sin cifra oficial de VRAM total).
- Recomendaciones: RTX 4090 (24 GB) o superior; A100/H100 para despliegue concurrente y contextos largos.
- El repositorio GGUF permite despliegue en CPU o GPU consumer de menor VRAM mediante llama.cpp/Ollama (cuantizaciones no detalladas).
- Opciones de despliegue: transformers con custom_code, servidores compatibles con OpenAI (tool calling); vLLM no confirmado para esta arquitectura hibrida; Ollama y llama.cpp via GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OMP, 10 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.4 | 1,73B | 32.768 | 5/10 (2-3/10 tras comprobacion) | LFM Open License v1.0 | Hugging Face, GGUF hermano |
| LFM3-1.7B-Instruct (LiquidAI) | 1,7B | No disponible | 9/10 | Licencia del proveedor | Disponible (proveedor) |
| Wrobel-Cwir-2.5B-v0.4 | 2,46B (36 capas) | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| Wrobel-Cwir-1.7B-v0.3 | 1,73B | No disponible | No disponible (6/10 sesiones completadas) | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint work-in-progress que no paso el umbral interno de release; el propio autor lo desaconseja como release de produccion.
- Tasa de exito real de aproximadamente 2-3/10 tras comprobacion de contenido; el modelo de proveedor LFM3-1.7B-Instruct rinde claramente mejor en OMP (9/10).
- Huecos conocidos en los datos: cero tareas de agente en ingles, cero filas para el eje "informe tras error persistente de herramienta" y ausencia de control sobre el idioma de la respuesta.
- Dataset pequeno (272 conversaciones), generado en su totalidad por un modelo profesor; riesgo de alucinacion y de sobreajuste al formato del harness OMP.
- Licencia LFM Open License v1.0 ("other"): revisar condiciones antes de uso comercial; existen restricciones propias de la licencia que no se detallan en la informacion disponible.
- Requiere custom_code y la plantilla de chat dual-think del repositorio; la integracion en runtimes genericos puede fallar.
- Sesgos heredados del modelo base y del profesor; no hay evaluacion publicado de sesgos.
- Soporte de ingles limitado y ausencia de tareas de agente en ingles en el entrenamiento.
- No disponible: cuantizaciones concretas en el repo GGUF, throughput, latencia y benchmarks academicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Variante GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF
- Hermano de 2.5B: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4
- Modelo base LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Profesor de datos: https://huggingface.co/meta-models/Muse-Glimmer-30B
