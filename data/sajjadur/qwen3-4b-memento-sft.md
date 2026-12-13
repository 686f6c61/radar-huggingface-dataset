# Sajjadur/Qwen3-4B-Memento-SFT

## Resumen

Qwen3-4B-Memento-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Sajjadur para la competicion White Circle Halo (pista de post-entrenamiento ft-hf). El modelo esta especializado en mantener una memoria a largo plazo a traves de cinco herramientas invocables: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`. Con 4.022 millones de parametros, es un transformer denso de la familia Qwen3 que hereda la ventana de contexto de su modelo base y anade un comportamiento agentico orientado a la gestion de memoria conversacional.

El problema que aborda es concreto: los asistentes conversacionales olvidan informacion entre sesiones o la recuperan de forma poco fiable. Este modelo aprende a decidir cuando guardar, actualizar, olvidar o buscar un recuerdo, y a escribir un perfil persistente del usuario. El entrenamiento combina trayectorias destiladas de profesores grandes (gpt-oss-120b y Mistral Large 3) con datos generales de auto-destilacion, y los pesos LoRA se fusionaron en los pesos base.

Es relevante ahora porque representa un ejemplo reproducible de post-entrenamiento para agentes con memoria, con un harness y unos datos publicados, y porque demuestra que un modelo de 4B puede multiplicar su rendimiento en tareas de memoria (de 39,6 a 71,4 de MemScore) sin sacrificar apenas capacidades generales (IFEval cae 1,3 puntos). Es la etapa SFT de Qwen3-4B-Memento, que anade 75 pasos de GRPO; esta version es el fallback de la entrada de la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste LoRA SFT fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio en vLLM indicada en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se entrena mediante LoRA SFT con la configuracion `memory-agent/sft/sft-memory-v3.yaml` sobre 12.860 filas del dataset Sajjadur/memento-train. Esas filas se componen de 8.104 trayectorias del profesor gpt-oss-120b (via Nebius Token Factory), 2.934 trayectorias del profesor Mistral Large 3 (via API de Mistral) y 1.822 filas generales auto-destiladas de estilo IFEval e instrucciones GSM8K, incluidas para preservar las capacidades del modelo base. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos base, por lo que el artefacto publicado es un modelo denso estandar servible con transformers o vLLM.

La innovacion no esta en la arquitectura sino en el comportamiento aprendido: el modelo opera con un system prompt y un mecanismo de busqueda de memoria concretos, y emite llamadas a las cinco herramientas de memoria mediante tool calling. El entrenamiento se realizo con Halo, el toolkit abierto de post-entrenamiento de White Circle, y las fusiones y evaluaciones se ejecutaron en Modal. La version completa (Qwen3-4B-Memento) anade 75 pasos de GRPO sobre esta base SFT, con recompensa proporcionada por un juez LLM servido via OpenRouter.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Tool calling / function calling con cinco herramientas de memoria: guardar, actualizar, olvidar, buscar y escribir perfil.
- Comportamiento agentico de gestion de memoria a largo plazo entre sesiones.
- Decision de cuando persistir, actualizar o eliminar informacion del usuario.
- Escritura de un perfil persistente del usuario (`profile_write`).
- Busqueda semantica de recuerdos previos (`memory_search`) para responder con contexto historico.
- Conservacion parcial de capacidades generales del base (instrucciones tipo IFEval y matematicas basicas tipo GSM8K), gracias a las filas de auto-destilacion.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistentes conversacionales con memoria persistente: el modelo decide guardar y recuperar preferencias del usuario entre sesiones mediante `memory_save` y `memory_search`, lo que permite conversaciones coherentes a lo largo del tiempo sin reinyectar todo el historial.
- Agentes de soporte tecnico multi-sesion: puede actualizar datos de incidencias previas (`memory_update`) y consultar el historial del cliente, reduciendo repeticiones en tickets recurrentes.
- Gestión de perfiles de usuario en productos SaaS: `profile_write` permite mantener un perfil estructurado y actualizado que otros componentes del sistema pueden consumir.
- Cumplimiento de olvido de datos (derecho al olvido): `memory_forget` ofrece un mecanismo explicito para eliminar informacion concreta del almacen de memoria, integrable en flujos de privacidad.
- Investigacion en agentes con memoria: el harness, los datos y las metricas publicadas permiten reproducir experimentos de memoria a largo plazo y comparar variantes de post-entrenamiento.
- Prototipado rapido de asistentes personales: al ser un modelo de 4B con licencia Apache-2.0, se puede desplegar en infraestructura modesta para validar productos de memoria conversacional antes de escalar a modelos mayores.
- Evaluacion de estrategias de recuperacion: sirve como baseline SFT frente a la version con GRPO para medir el impacto del refuerzo en tareas de memoria.

## Benchmarks y rendimiento

Resultados sobre el split de test de Sajjadur/convomem-memops (300 episodios, herramientas de memoria y system prompt finales, temperatura 0, media ± desviacion estandar sobre 3 semillas):

| Modelo | MemScore (juez) | MemScore (solo codigo) | Correccion de acciones |
|---|---:|---:|---:|
| Qwen3-4B-Memento (este modelo + GRPO) | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT (este modelo) | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

Dato adicional: IFEval cae 1,3 puntos respecto al modelo base. En conjuntos externos las ganancias son menores; medido sobre Qwen3-4B-Memento, LongMemEval-100 alcanza 38,0 frente a 22,0 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8-9 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 16-24 GB para contexto largo.
- Cuantizacion: no se publican GGUF ni cuantizaciones oficiales; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto de 32K y concurrencia; RTX 4090 (24 GB) es viable en BF16 para una sola peticion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en BF16; en cuantizacion 8 bits cabria en GPUs de 12 GB.
- Despliegue: vLLM es la opcion documentada, con `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`. Tambien es compatible con text-generation-inference y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MemScore (juez) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Memento-SFT | 4,02B | 32.768 | 71,4 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Memento (con GRPO) | 4,02B | 32.768 | 72,4 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en esta ficha | 39,6 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de memoria comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El harness importa: el modelo fue entrenado y evaluado con una unica busqueda de memoria y un unico system prompt, ambos en `memory-agent/`. Otras herramientas o prompts no estan probados.
- Las acciones de actualizacion y olvido son las mas debiles: aproximadamente el 61% de las actualizaciones dejan un unico valor vigente y el resto conserva el valor antiguo en una segunda nota; el 72% de los olvidos eliminan el valor de todas las notas. Un modelo que responde correctamente puede mantener un valor obsoleto u olvidado en su almacen.
- Los datos de test son basados en plantillas: los episodios son conversaciones ConvoMem con turnos de plantilla insertados, y expresiones como "next Friday" pueden ser ambiguas segun las fechas de sesion. En conjuntos externos las ganancias son menores.
- Solo ingles.
- Es un modelo de 4B y comete errores; no debe usarse para memoria en contextos medicos, legales o de seguridad critica.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento se publican por separado bajo CC-BY-NC-4.0 por derivar de ConvoMem, lo que restringe su uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version con GRPO: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Dataset de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Dataset de evaluacion (MemScore): https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Demo en vivo: https://memento-agent.lovable.app/
- Repositorio Halo (competicion): https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Paper ConvoMem: https://arxiv.org/abs/2511.10523
