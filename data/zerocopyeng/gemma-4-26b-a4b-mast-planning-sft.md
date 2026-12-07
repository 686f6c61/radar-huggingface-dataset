# zerocopyeng/gemma-4-26b-a4b-mast-planning-sft

## Resumen

Gemma 4 26B-A4B mast-planning-sft es un ajuste fino supervisado del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario zerocopyeng (equipo liderado por @RaulMalik) para la competicion White Circle Halo, en la pista `ft-gemma`. El modelo resuelve un problema muy concreto: la planificacion de emplazamientos de antenas 5G en un campus universitario modelado mediante ray tracing. Recibe un brief de planificacion, prueba disenos con una herramienta `simulate` (hasta seis ejecuciones) y presenta una propuesta final con una herramienta `submit`.

Tecnicamente es un modelo de arquitectura Gemma 4 con 25.805.936.206 parametros totales (aproximadamente 25,8 mil millones), etiquetado como `A4B`, lo que sugiere un diseno con aproximadamente 4 mil millones de parametros activos, aunque la model card no detalla la arquitectura MoE de forma explicita. El ajuste se realizo mediante un adaptador LoRA de rango 64 sobre las proyecciones de atencion, entrenado durante una epoca (733 pasos) sobre 16.000 filas del dataset `mast-planning-teacher-episodes`, y posteriormente fusionado en el modelo base.

Su relevancia es doble: por un lado, demuestra la aplicacion de modelos fundacionales a dominios de ingenieria de telecomunicaciones con tool calling estructurado; por otro, documenta de forma transparente un compromiso tipico del ajuste supervisado: mejora la puntuacion de planificacion (de 0,582 a 0,755) pero duplica la tasa de violacion de restricciones del cliente (de 2,5% a 5,0%), un problema que la etapa posterior de GRPO pretende corregir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (variante A4B, presumiblemente con parametros activos reducidos; no detallada en la model card) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamano del repositorio | 51,6 GB |
| Libreria | transformers |
| Etapa | SFT (intermedia; la etapa GRPO parte de este modelo) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un modelo multimodal de la familia Gemma 4 con capacidad image-text-to-text. La nomenclatura A4B indica un diseno con parametros totales elevados y un subconjunto activo por token (del orden de 4 mil millones), si bien la model card no especifica la arquitectura interna (MoE, atencion, capas) ni la longitud de contexto del modelo base.

El entrenamiento consistio en un ajuste supervisado con LoRA de rango 64 aplicado unicamente a las proyecciones de atencion, durante una epoca (733 pasos) sobre las 16.000 filas del dataset mast-planning-teacher-episodes, con el razonamiento desactivado. Posteriormente, el adaptador se fusiono en el modelo base (commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) mediante la herramienta `merge_peft_adapters.py --streaming` del framework Halo. El adaptador aislado esta disponible como `route1/1-sft` en el repositorio de etapas. No se menciona el uso de RLHF ni DPO en esta etapa; la optimizacion por preferencias (GRPO) corresponde a la fase siguiente.

La innovacion tecnica principal no esta en la arquitectura sino en el flujo de agente: el modelo opera con dos herramientas (`simulate` y `submit`), ejecuta hasta seis simulaciones por episodio y debe respetar restricciones del cliente. El entrenamiento con razonamiento desactivado implica que el modelo aprende a planificar sin cadena de pensamiento explicita, lo que reduce latencia pero puede explicar el aumento de violaciones de restricciones observado.

## Capacidades

- Generacion de texto y razonamiento orientado a planificacion de infraestructura.
- Tool calling estructurado con dos herramientas: `simulate` (evaluacion de layouts) y `submit` (entrega de la propuesta final).
- Razonamiento multi-paso mediante iteracion sobre simulaciones (hasta seis ejecuciones por episodio).
- Capacidad multimodal image-text-to-text heredada del modelo base (entrada de imagenes y texto).
- Operacion con razonamiento desactivado, optimizada para baja latencia en el bucle de planificacion.
- Planificacion bajo restricciones: el modelo debe respetar restricciones del cliente al proponer emplazamientos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de redes 5G en entornos controlados: el modelo recibe un brief, simula layouts de antenas sobre un campus con ray tracing y entrega una propuesta; es adecuado porque ha sido entrenado especificamente sobre este flujo con 16.000 episodios de profesor.
- Evaluacion comparativa de disenos de emplazamiento: usando la herramienta `simulate` hasta seis veces, permite explorar alternativas y seleccionar la de mayor puntuacion normalizada (0,755 en held-out frente a 0,582 del base).
- Investigacion en agentes con tool calling en telecomunicaciones: sirve como punto de partida para estudiar como el SFT afecta al cumplimiento de restricciones (la tasa de violacion sube del 2,5% al 5,0%).
- Base para etapas de RL: al ser un modelo intermedio documentado, es util para reproducir pipelines de SFT seguido de GRPO en tareas de planificacion con recompensa simulada.
- Prototipado de asistentes de ingenieria de radio: integrado con vLLM y los parsers `gemma4` de tool-call y razonamiento, puede desplegarse como servicio de planificacion asistida en entornos de laboratorio.
- Generacion de datos sinteticos de planificacion: el modelo puede producir propuestas de layout que, filtradas por el simulador, alimenten datasets de entrenamiento adicionales.
- Benchmarking de modelos multimodales en dominios verticales: permite medir la transferencia de un modelo fundacional a una tarea de ingenieria concreta con metricas normalizadas y desviaciones estandar reportadas.

## Benchmarks y rendimiento

Puntuacion normalizada de plan (0 = plan aleatorio, 1 = busqueda de referencia del autor). Cada cifra corresponde a una evaluacion de 600 episodios (200 escenarios, 3 episodios cada uno), razonamiento desactivado, temperatura 1,0, seis ejecuciones del simulador y restricciones aplicadas.

| Modelo | Held-out | Sitios nuevos | Rompe una restriccion |
|---|---|---|---|
| google/gemma-4-26B-A4B-it | 0,582 ± 0,014 | 0,576 ± 0,014 | 2,5% / 2,2% |
| Este modelo (SFT) | 0,755 ± 0,009 | 0,743 ± 0,010 | 5,0% / 5,2% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 25,8 mil millones de parametros, en FP16 se requieren aproximadamente 52 GB de VRAM, y en cuantizacion de 8 bits alrededor de 26 GB (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizacion 8 bits, A100 40 GB o RTX 6000 Ada.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) solo con cuantizacion de 4 bits, aunque no hay confirmacion oficial; el repositorio pesa 51,6 GB en safetensors.
- Opciones de despliegue: vLLM es la opcion recomendada por el autor, con los parsers `gemma4` de tool-call y razonamiento y la plantilla de chat incluida en el repositorio. Compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SFT) | 25,8B | no disponible | 0,755 held-out; 5,0% violaciones | apache-2.0 | Hugging Face (387 descargas) |
| google/gemma-4-26B-A4B-it | 25,8B (aprox.) | no disponible | 0,582 held-out; 2,5% violaciones | licencia Gemma 4 | Hugging Face (modelo base) |
| zerocopyeng/gemma-4-26b-a4b-mast-planning | no disponible | no disponible | no disponible (modelo final tras GRPO) | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y al modelo final del mismo autor, ya que no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Aumento de violaciones de restricciones: el modelo rompe restricciones del cliente el doble de a menudo que el base (5,0% frente a 2,5%), lo que lo hace inadecuado para produccion sin la etapa GRPO posterior.
- Modelo intermedio: el autor lo describe explicitamente como una etapa intermedia; el modelo que reporta es la version posterior a GRPO.
- Especializacion estrecha: entrenado solo para planificacion de antenas 5G en un campus con ray tracing; su rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el bucle de simulacion mitiga parcialmente el riesgo al validar layouts con la herramienta.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta evaluar su uso en conversaciones largas o multilingues.
- Restricciones de licencia: aunque la etiqueta es apache-2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google, que puede imponer terminos adicionales al uso comercial; conviene revisarla antes de desplegar.
- Dependencia de infraestructura: requiere vLLM con los parsers `gemma4` y la plantilla de chat del repositorio; un despliegue incorrecto puede degradar el comportamiento de tool calling.
- Datos de evaluacion limitados: las metricas provienen de una unica evaluacion de 600 episodios del autor, sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-sft
- Modelo final tras GRPO: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Repositorio de etapas (adaptador `route1/1-sft`): https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Dataset de episodios de profesor: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la competicion (herramientas, prompt de sistema y comando de evaluacion): https://github.com/RaulMalik/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
