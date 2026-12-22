# nerdmanai/nerdman-qwen3-0.6b-agent-lora

## Resumen

`nerdmanai/nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA de PEFT publicado por NerdMan LLC (firma de consultoria de IA con sede en Milwaukee) que ajusta el modelo base Qwen/Qwen3-0.6B para una tarea muy acotada: convertir una descripcion de flujo de trabajo empresarial en ingles en un unico objeto JSON con cinco campos de planificacion (categoria de industria, arquitectura de IA recomendada, tier de hardware local AMD ROCm, postura de privacidad y primer paso de implementacion).

El adaptador tiene un tamano de unos 4,4 MB y 1,15 millones de parametros entrenables (0,19% del modelo base), con rango r=8, alpha=16 y adaptadores en las proyecciones `q_proj` y `v_proj`. La propuesta es deliberadamente estrecha: no es un asistente generalista, sino un clasificador estructurado de workflows orientado a consultoria empresarial y despliegue local sobre ROCm.

Su relevancia radica en que demuestra que un modelo de 0,6B parametros puede ejecutarse en CPU y producir salida JSON estricta y valida a nivel de esquema tras un ajuste LoRA ligero, algo util para pipelines de enrutamiento o triaje previo a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) + adaptador LoRA (PEFT) |
| Parametros totales | Modelo base Qwen3-0.6B; adaptador con 1,15M parametros entrenables (0,19% del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros con licencia Apache-2.0. El ajuste se realizo mediante PEFT LoRA con rango r=8, alpha=16, aplicado a `q_proj` y `v_proj`. El resultado son 1,15M parametros entrenables, aproximadamente el 0,19% del modelo base, y un tamano de adaptador de unos 4,4 MB.

El entrenamiento se realizo sobre un dataset sintetico propio de NerdMan LLC, `nerdmanai/enterprise-agentic-eval-suite`: 200 descripciones de flujos de trabajo empresariales distintas, 25 por cada una de ocho industrias (sanidad, legal, finanzas, manufactura, SaaS, retail, logistica y pequenas empresas de veteranos), balanceadas entre los cinco patrones de arquitectura. Cada descripcion combina una peticion de workflow con una senal de escala de despliegue y una senal de residencia de datos. El split se estratifico por industria x arquitectura (40 estratos de 5), con 3 de entrenamiento, 1 de validacion y 1 de test reservado por estrato. No es dato real de clientes.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La evaluacion se realizo con la plantilla de chat de Qwen3 con el modo de razonamiento desactivado y decodificacion greedy.

## Capacidades

- Generacion de texto en ingles orientada a la tarea especifica de clasificacion de workflows empresariales.
- Salida estructurada en JSON estricto con un esquema fijo de cinco campos: `workflow_category`, `recommended_architecture`, `local_rocm_tier`, `privacy_posture` y `first_step_action`.
- Cumplimiento de valores permitidos por campo (enumeraciones cerradas).
- Inferencia sobre CPU (el modelo base de 0,6B es lo bastante pequeno para ejecutarse sin GPU).
- Soporte de despliegue local con orientacion a AMD ROCm en la taxonomia de tiers que produce.
- No se documentan capacidades de tool calling, uso de agentes multi-paso, vision, audio ni modo de razonamiento en el adaptador.
- Capacidad multilingue no documentada; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Triaje de consultoria tecnica: dado un texto libre en ingles que describe un flujo empresarial, el adaptador devuelve directamente la categoria de industria y la arquitectura recomendada, lo que permite clasificar solicitudes entrantes en un pipeline de preventa sin intervencion manual.
- Enrutamiento previo a modelos mayores: el adaptador actua como primera etapa en un pipeline donde su salida JSON decide a que modelo o herramienta se envia la peticion, reduciendo coste y latencia en comparacion con invocar un modelo grande para cada solicitud.
- Generacion de propuestas de despliegue local: al producir un `local_rocm_tier` y una `privacy_posture` a partir de las senales de escala y residencia de datos incluidas en la descripcion, sirve para prellenar borradores de propuestas tecnicas de hardware y cumplimiento.
- Clasificacion de requisitos de privacidad: la salida `privacy_posture` (fully_local_private, private_cloud_vpc, hybrid_controlled) permite etiquetar automaticamente solicitudes segun su restriccion de residencia de datos antes de asignar recursos.
- Automatizacion de primer paso en proyectos: el campo `first_step_action` propone una accion concreta (inventariar documentos, mapear APIs, documentar reglas, recoger ejemplos, definir revisores), util para generar checklists iniciales en herramientas de gestion de proyectos.
- Ejecucion en entornos sin GPU: al poder correr en CPU con el modelo base de 0,6B, es adecuado para entornos de desarrollo, portatiles o servidores sin acelerador donde solo se necesita esta clasificacion.
- Filtrado y normalizacion de datos de entrenamiento: puede usarse para etiquetar descripciones de workflows en un corpus interno y mantener consistencia en las categorias antes de entrenar otros modelos.

## Benchmarks y rendimiento

Evaluacion sobre 40 ejemplos de test reservados, mismo prompt de sistema, misma plantilla de chat de Qwen3 con razonamiento desactivado y decodificacion greedy, comparando el base Qwen3-0.6B sin ajustar frente al adaptador LoRA:

| Metrica | Base Qwen3-0.6B | Adaptador LoRA |
|---|---|---|
| Validez JSON estricta (sin bloques de codigo) | 0,8750 (35/40) | 1,0000 (40/40) |
| JSON parseable permitiendo bloques de codigo | 1,0000 | 1,0000 |
| Completitud de esquema (5 claves presentes) | 0,9750 | 1,0000 |
| Esquema completo y todos los valores permitidos | 0,8000 | 0,9750 |
| Precision exacta en `workflow_category` | 0,2500 | 0,8500 |
| Precision exacta en `recommended_architecture` | 0,1250 | 1,0000 |
| Precision exacta en `local_rocm_tier` | 0,6750 | 1,0000 |
| Precision exacta en `privacy_posture` | 0,4250 | 1,0000 |
| Precision exacta en `first_step_action` | 0,2000 | 1,0000 |
| Precision macro por campo | 0,3350 | 0,9700 |
| Coincidencia exacta en los 5 campos | 0,0000 (0/40) | 0,8500 (34/40) |

Los errores residuales del adaptador se concentran en `workflow_category`: 6 de 40 descripciones no nombran explicitamente la industria y el adaptador predijo `logistics`, `legal` o `manufacturing`, o en un caso emitio `security`, que no es un valor permitido. El repositorio incluye `eval_results.json` y el directorio `eval/` con todas las predicciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-0.6B, la huella es la del modelo base, que puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la informacion proporcionada. La taxonomia del adaptador menciona tiers AMD ROCm (`edge_ai_pc`, `workstation_gpu`, `single_gpu_server`, `multi_gpu_cluster`) como valores de salida, no como requisitos del propio adaptador.
- Cabe en GPU consumer: si, al ser un modelo de 0,6B; no se detallan modelos concretos.
- Opciones de despliegue: no se documentan en la informacion disponible (el adaptador es PEFT/LoRA y requiere cargarse junto al modelo base Qwen3-0.6B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada solo compara el adaptador con su propio modelo base sin ajustar. No se aportan datos de modelos alternativos de clasificacion estructurada.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerdman-qwen3-0.6b-agent-lora | 0,6B base + 1,15M adaptador | No disponible | Macro 0,9700; 5 campos exactos 0,8500 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | Macro 0,3350; 5 campos exactos 0,0000 | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tarea muy acotada: el adaptador solo produce el JSON de cinco campos definido; no es un asistente generalista y su uso fuera de ese esquema no esta evaluado.
- Idioma: entrenado y evaluado solo en ingles; no hay evidencia de comportamiento en castellano u otros idiomas.
- Errores residuales en `workflow_category`: cuando la descripcion no nombra explicitamente la industria, el adaptador puede predecir una categoria incorrecta o un valor fuera de la enumeracion (`security`).
- Dataset sintetico: el entrenamiento usa 200 descripciones generadas por el autor, no datos reales de clientes; el rendimiento en distribuciones distintas no esta medido.
- Riesgo de alucinacion en el sentido de que el modelo puede emitir valores no permitidos en el esquema; se recomienda validar la salida con un parser JSON estricto y comprobar las enumeraciones en produccion.
- Sesgos: no se documentan analisis de sesgo; el dataset esta balanceado por industria y arquitectura pero es pequeno.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-0.6B, cuya licencia tambien es Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte y mantenimiento por parte del autor no estan garantizados.
- El tamano del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los ficheros del adaptador no estan subidos o que la medicion no los refleja; conviene verificar antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerdmanai/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/nerdmanai/enterprise-agentic-eval-suite
- PEFT: https://github.com/huggingface/peft
- Web del autor: https://nerdmanai.com
- Contacto: hello@nerdmanai.com
