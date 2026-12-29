# WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning

## Resumen

WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning es un fine-tune de LiquidAI/LFM2.5-1.2B-Thinking, un modelo de lenguaje de 1.170 millones de parametros desarrollado por Liquid AI y ajustado por WithinUsAI en tres fases mediante LoRA sobre datos de razonamiento y codigo. El repositorio publica unicamente los pesos completos en bfloat16 del checkpoint final (fix2, epoca 425/425, 6.800 ejemplos), con el modo de razonamiento activado de forma permanente y cuatro niveles de esfuerzo configurables mediante la plantilla de chat.

El modelo esta orientado a generacion de codigo, depuracion y razonamiento paso a paso. Su entrenamiento combina 13 conjuntos de datos de trazas de razonamiento y trayectorias agenticas, procedentes en su mayoria de destilaciones de modelos propietarios. La ultima fase reporta una perdida de evaluacion sobre 99 ejemplos retenidos de 2,3351 a 1,9925 nats (-0,3427), una metrica interna de ajuste y no una puntuacion de benchmark.

Es relevante porque ejemplifica la practica habitual de ajuste fino de modelos pequenos (por debajo de 2.000 millones de parametros) para tareas de razonamiento y codigo con requisitos de hardware reducidos, y porque el repositorio conserva un registro detallado de fases, hashes y datos de entrenamiento. La licencia LFM Open License v1.0 condiciona el uso comercial a un umbral de ingresos de 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (familia LFM2.5 de Liquid AI); el modelo card no detalla la configuracion interna de capas |
| Parametros totales | 1.170.340.608 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento descarta ejemplos de mas de 8192 tokens, por lo que 8192 es el limite operativo observado |
| Tipos de cuantizacion | bfloat16 (pesos publicados); GGUF Q8_0 publicado en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a un umbral de ingresos de 10 millones de dolares) |
| Formato de pesos | safetensors (bfloat16); GGUF Q8_0 en repositorio derivado |
| Tamano del repositorio | 128,7 GB |
| Modelo base | LiquidAI/LFM2.5-1.2B-Thinking |
| Prefijo en la plantilla de chat | single-BOS |
| Metodo de ajuste | LoRA r=64, alpha=128, dropout=0,05 sobre proyecciones de atencion, convolucion y MLP (q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2, w3), base congelado en fp16, adaptador en fp32 y fusionado en bfloat16 en cada guardado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y se ajusta mediante LoRA con rango 64 y alpha 128 sobre las proyecciones lineales de atencion, convolucion y MLP. El adaptador se entrena en fp32 sobre una base congelada en fp16 (con chunked_sdpa y autocast en una GPU Kaggle T4) y se fusiona en el modelo bfloat16 completo en cada guardado. La arquitectura concreta del backbone LFM2.5 no se describe en la informacion proporcionada.

El entrenamiento se realizo en tres fases. La fase 1 (330 pasos, 7.610.734 tokens de perdida, 5.270 ejemplos) uso principalmente conjuntos de trazas de codigo y razonamiento destiladas; la fase 2 (802 pasos, 801.475 tokens de perdida, 12.830 ejemplos) incorporo trazas de depuracion, trayectorias agenticas de Kazuki y AgentInstruct; la fase 3 (67 pasos, 118.185 tokens de perdida, 1.068 ejemplos) anadio trayectorias de codigo de Kazuki (nivel medium), datos de resolucion de problemas de FlaneAI y trazas matematicas de FVLabs. La perdida se calcula unicamente sobre el ultimo turno supervisado del asistente y el token de fin de turno. Todos los objetivos supervisados se sincronizaron con un unico bloque de etiquetas think: se conserva el razonamiento original de forma literal y se inserta un bloque vacio cuando la fuente no tenia razonamiento visible.

El modo de razonamiento esta siempre activado: la plantilla de chat (`chat_template.jinja`) prellena la etiqueta think en cada generacion y selecciona el esfuerzo mediante la variable `reasoning_effort`, con valores `med`, `high` (por defecto), `xhigh` y `xhyper`. No existe modo desactivado. La fase 3 se calibro en esfuerzo `med`; los demas niveles se conservan de las fases 1 y 2.

## Capacidades

- Generacion de texto y razonamiento paso a paso con pensamiento visible obligatorio en cada respuesta.
- Cuatro niveles de esfuerzo de razonamiento configurables por plantilla: `med`, `high` (por defecto), `xhigh` y `xhyper`.
- Generacion de codigo y generacion de tests, procedente de trayectorias de codegen y testgen de Kazuki.
- Depuracion de codigo, con trazas de codigo y depuracion de greghavens.
- Razonamiento matematico, con datos de destilacion matematica de FVLabs y trazas de resolucion de problemas de FlaneAI.
- Soporte de llamadas a herramientas en formato de herramientas de LFM: se analizaron 3.383 conjuntos de argumentos JSON y los no analizables se conservaron literalmente.
- Razonamiento agentico de varios pasos, con datos de AgentInstruct y trazas de trayectorias agenticas.
- Capacidades multilingues: no disponibles.
- Capacidad multimodal (vision, audio): no disponible.
- Modo de pensamiento desactivado: no existe; todas las generaciones llevan bloque de razonamiento.

## Casos de uso

- Generacion de codigo en un IDE local: el modelo produce codigo y procesos de razonamiento visibles con solo 1.170 millones de parametros, lo que permite ejecutarlo en una GPU de consumo y en cuantizacion Q8_0 para autocompletado y refactorizacion con privacidad de datos.
- Generacion de pruebas unitarias: el ajuste incluye trayectorias de testgen, adecuado para producir tests a partir de funciones existentes cuando se quiere expresar el razonamiento previo a la escritura de la prueba.
- Depuracion asistida: dada una traza de error y el contexto del repositorio, el modelo expone su razonamiento antes de proponer un parche, lo que facilita la revision del diagnostico en pipelines de desarrollo.
- Razonamiento matematico y problemas estructurados: los datos de destilacion matematica y de resolucion de problemas permiten usarlo en cuadernos de calculo escolar o concursos, con la advertencia de que los datos sinteticos pueden contener errores de razonamiento.
- Agentes con llamadas a herramientas: el formato de herramientas de LFM permite integrar el modelo en un bucle de agente que invoque funciones externas, aunque el tamaño reducido limita la fiabilidad en cadenas largas.
- Tutor de programacion con explicacion del razonamiento: al estar las etiquetas think siempre presentes, cada respuesta puede mostrarse con justificacion previa, util en entornos educativos donde interesa el proceso y no solo el resultado.
- Prototipado de pipelines de razonamiento cognitivo: los cuatro niveles de esfuerzo permiten medir la relacion entre coste de tokens de pensamiento y calidad en tareas internas sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card indica explicitamente que las puntuaciones de benchmark del modelo origen describen a este ultimo, no al fine-tune, hasta que exista una evaluacion independiente.

Las unicas metricas reportadas son de perdida interna sobre conjuntos retenidos, que no constituyen una puntuacion de benchmark:

| Evaluacion | Antes | Despues | Cambio |
|---|---|---|---|
| Fase 1 (retenido) | 1,6476 | 1,4406 | -0,2071 |
| Fase 2 (retenido) | 2,3226 | 0,6540 | -1,6686 |
| Fase 3 (99 ejemplos, grupo-consciente) | 2,3351 | 1,9925 | -0,3427 nats |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,3 GB para los pesos (el archivo `model.safetensors` ocupa 2.340,7 MB) mas la cache KV; cabe literalmente en cualquier GPU de consumo con 8 GB o mas.
- Alternativa cuantizada Q8_0: disponible en WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF y generada exclusivamente desde el checkpoint final fix2; reduce el peso por debajo de los 1.300 MB aproximados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor entreno en una Kaggle T4 (16 GB). Una RTX 4090 o una A100/H100 quedan sobredimensionadas pero son compatibles y maximizan throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores; con cuantizaciones apropiadas es viable incluso en equipos sin GPU dedicada mediante llama.cpp.
- Opciones de despliegue: Transformers con `chat_template.jinja` y la variable `reasoning_effort`, llama.cpp y Ollama mediante el GGUF Q8_0, vLLM y TGI como servidores compatibles; la etiqueta `endpoints_compatible` indica compatibilidad con Inference Endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada. La penalizacion principal sera el coste de generar bloques de pensamiento en todos los niveles de esfuerzo, especialmente en `xhigh` y `xhyper`.
- Nota de almacenamiento: el repositorio ocupa 128,7 GB, muy por encima del tamano de los pesos, por lo que la descarga completa resulta mucho mas costosa de lo que sugiere el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning | 1,17 B | no disponible (limite operativo 8192 en entrenamiento) | Sin benchmarks independientes; perdida retenida 1,9925 | lfm1.0 (uso comercial condicionado a 10 M USD) | Hugging Face, GGUF Q8_0 y endpoints compatibles |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2 B (modelo base) | no disponible | Puntuaciones del modelo origen publicadas en su model card, no transferidas al fine-tune | lfm1.0 | Hugging Face, modelo oficial de Liquid AI |
| WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF | derivado del anterior cuantizado | no disponible | Sin datos propios | lfm1.0 | Hugging Face (solo cuantizacion Q8_0) |

La informacion proporcionada no incluye datos de otros modelos de tamano comparable ajenos a la familia LFM, por lo que no es posible una comparativa mas amplia.

## Limitaciones y advertencias

- No existen resultados de benchmarks independientes; la perdida de evaluacion no permite inferir calidad en tareas reales ni comparar con otros modelos.
- El razonamiento esta siempre activo y no puede desactivarse, lo que incrementa el consumo de tokens y la latencia en todos los casos de uso, incluidos los triviales.
- El modelo se entreno con datos sinteticos de varios conjuntos: la tarjeta de FlaneAI advierte que puede contener errores de razonamiento y que no esta verificada de forma independiente; los datos de Kazuki (nivel medium) no contienen razonamiento visible y se envolvieron con bloques de pensamiento vacios, lo que puede degradar la calidad del razonamiento en esas tareas.
- Riesgo de alucinacion propio de un modelo de 1.170 millones de parametros, acentuado por la obligacion de generar razonamiento visible que puede presentarse como justificacion de respuestas imprecisas.
- El limite operativo de 8192 tokens observado en entrenamiento (con ejemplos descartados por encima) puede provocar perdida de calidad o truncamiento en entradas mas largas, aunque la longitud de contexto oficial no se declara.
- No hay informacion sobre idiomas soportados ni sesgos conocidos; cabe esperar un comportamiento preferente en ingles por los conjuntos de datos empleados.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos inferiores a 10 millones de dolares; cualquier despliegue empresarial debe revisar el archivo `LICENSE`.
- La pestana de derivados exige conservar la atribucion a Liquid AI.
- El repositorio de 128,7 GB contiene historial y artefactos de fases anteriores; descargar solo los archivos de pesos en bfloat16 o el GGUF Q8_0 es imprescindible para un despliegue razonable.
- La carpeta de datos de la fase 3 incluye contenido GPL-2.0 (FlaneAI) y CC BY 4.0 (greghavens); las implicaciones de licencia para el modelo resultante se limitan a la licencia LFM declarada, pero conviene documentarlas.
- La ficha del modelo conserva secciones historicas de fases previas con hashes y checkpoints antiguos; el modelo vigente es fix2 (SHA-256 `2f693dff25de97d91378ee023e48aa9553f1df113c5161a8d9029c91b28696d6`, commit `737ca344fb97259a11f901a037c5e1c20b055405`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- GGUF Q8_0: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Articulo referenciado (arXiv): https://arxiv.org/abs/2511.23404
- Conjuntos de datos de entrenamiento:
  - https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x
  - https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x
  - https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x
  - https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning
  - https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x
  - https://huggingface.co/datasets/techfren/pelican-astra-trace
  - https://huggingface.co/datasets/greghavens/gpt-5.6-sol-coding-and-debugging-traces
  - https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_xhigh
  - https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_high
  - https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_medium
  - https://huggingface.co/datasets/zai-org/AgentInstruct
  - https://huggingface.co/datasets/FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled
  - https://huggingface.co/datasets/FVLabs/tiny-gpt6.2sol-distill-math
