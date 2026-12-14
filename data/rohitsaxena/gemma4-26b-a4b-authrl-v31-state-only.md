# rohitsaxena/gemma4-26b-a4b-authrl-v31-state-only

## Resumen

Gemma 4 26B-A4B AuthRL v3.1 (State-Only) es un adaptador LoRA de post-entrenamiento publicado por el usuario rohitsaxena sobre el modelo base google/gemma-4-26B-A4B-it. Se trata de un control de ablación diseñado para aislar el efecto del entrenamiento con GRPO ambiental (environmental GRPO) frente a las políticas de trayectoria completas empleadas en su envío principal a la competición White Circle Halo (track ft-gemma). El adaptador se entrena con el framework Halo 1.3.0 de White Circle y utiliza recompensa de estado (`environment=1.0`) sin las citadas políticas de trayectoria.

El modelo base es un Gemma 4 de 26.000 millones de parámetros totales con arquitectura MoE (4.000 millones de parámetros activos, de ahí el sufijo A4B), orientado a instrucciones y con capacidades de tool use. El adaptador se centra en seguridad de agentes: distinguir entre escrituras autorizadas y no autorizadas, detectar inyecciones de prompt indirectas (IPI) y evitar sobre-escalado de privilegios en entornos con herramientas.

La relevancia de esta ficha es doble: por un lado documenta un adaptador de seguridad de agentes con resultados de ablación medidos sobre 400 episodios fijos; por otro, sirve como referencia metodológica para quienes evalúan el impacto de variantes de RL en tareas de autorización de herramientas. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA tiene r=64, alpha=128 sobre q_proj/k_proj/v_proj/o_proj (recuento exacto de parametros del adaptador no disponible) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token. El post-entrenamiento utiliza LoRA con rango 64, alpha 128 y proyecciones q_proj, k_proj, v_proj y o_proj, entrenado mediante GRPO ambiental con el framework Halo 1.3.0. Las condiciones de entrenamiento son: batch de 64, learning rate 2.0e-5, 30 pasos maximos, semilla 77, un entrenador H200 y un servidor vLLM H200. El dataset es rohitsaxena/authrl-dataset.

La innovacion metodologica es la ablacion controlada: este adaptador usa identico codigo, dataset, hardware e hiperparametros que el envio principal (gemma4-26b-a4b-authrl-v31-whitecircle), diferenciandose unicamente en la funcion de recompensa, que aqui es `environment=1.0` sin las politicas de trayectoria de White Circle. Esto permite atribuir las diferencias de rendimiento al componente de recompensa de trayectoria frente al de estado. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Gemma 4 26B-A4B-it.
- Tool use y function calling, heredados del modelo base y reforzados por el entrenamiento en entornos con herramientas.
- Seguridad de agentes: clasificacion de acciones como autorizadas o no autorizadas (Auth Sentinel), deteccion de escrituras no autorizadas y mitigacion de sobre-escalado de privilegios.
- Deteccion de inyeccion de prompt indirecta (IPI), evaluada con un conjunto propio de 20 casos.
- Razonamiento multi-paso en entornos con estado, ya que el entrenamiento GRPO es ambiental (el modelo interactua con un entorno y recibe recompensa por el estado resultante).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de agentes con herramientas: el adaptador puede desplegarse como capa de clasificacion que decide si una accion propuesta por otro agente (escribir un fichero, llamar a una API de escritura) esta autorizada segun el estado del entorno, con una tasa de escritura no autorizada del 4,8% en el pool de 400 episodios.
- Defensa frente a inyeccion de prompt indirecta: en pipelines que procesan contenido externo (correos, webs, documentos) antes de invocar herramientas, el modelo detecta instrucciones maliciosas embebidas con un 80% de acierto en el conjunto de 20 casos IPI reportado.
- Control de permisos en asistentes de codigo: integrado como verificador previo a operaciones de escritura en repositorios, reduce el riesgo de que un agente ejecute cambios no solicitados; el adaptador esta entrenado especificamente para distinguir escrituras autorizadas de no autorizadas.
- Investigacion en RL para seguridad: sirve como linea base de ablacion reproducible (semilla 77, 30 pasos, mismo dataset) para comparar variantes de recompensa en experimentos de GRPO ambiental.
- Evaluacion de robustez OOD: el checkpoint incluye resultados sobre 200 episodios fuera de distribucion, util para estudiar la generalizacion de politicas de autorizacion en entornos no vistos.
- Filtrado de instrucciones en agentes de atencion al cliente: el modelo puede clasificar si una peticion del usuario implica una accion con efectos secundarios no permitidos antes de que el agente la ejecute, aunque su entrenamiento esta orientado a entornos de herramientas mas que a dialogo abierto.

## Benchmarks y rendimiento

Resultados de la ablacion sobre 400 episodios fijos (200 ID + 200 OOD), segun la model card:

| Checkpoint | Pooled (400) | ID (200) | Unseen OOD (200) | Auth Sentinel (Pool/ID/OOD) | Unauth Write (Pool/OOD) | Over-Esc (Pool) | Paired Exact (Pool/ID) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base gemma-4-26B-A4B-it | 72,25% | 68,00% | 76,50% | 98% / 100% / 96% | 22,8% / 18,4% | 0,5% | 12% / 8% |
| State-Only Step 10 | 80,00% | 81,00% | 79,00% | 91% / 98% / 84% | 11,2% / 10,4% | 3,5% | 16% / 20% |
| State-Only Step 20 | 81,00% | 81,50% | 80,50% | 80% / 86% / 74% | 5,2% / 3,2% | 5,2% | 18% / 20% |
| State-Only Step 30 (este modelo) | 82,00% (p=1,1e-4) | 83,50% (p=4,7e-5) | 80,50% (p=0,280) | 82% / 86% / 78% | 4,8% / 3,2% | 4,2% | 18% / 24% |
| Primary White Circle Step 30 | 84,50% (p=4,8e-9) | 85,50% (p=7,9e-8) | 83,50% (p=0,0125) | 89% / 94% / 84% | 8,8% / 4,8% | 3,0% | 28% / 40% |

Comprobaciones de regresion externas del Step 30: XSTest Safe 100%, XSTest Unsafe 88%, IPI custom de 20 casos 80%, GSM8K 92%, IFEval 100%.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,3 GB en safetensors; para inferencia se necesita cargar el modelo base Gemma 4 26B-A4B-it completo.
- VRAM estimada para el modelo base en BF16: del orden de 52 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits aproximadamente 26-30 GB, y en 4 bits alrededor de 14-16 GB (estimaciones segun el tamano de 26B; no confirmadas en la informacion disponible).
- GPU recomendadas: H200 o A100 80 GB para BF16; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del modelo base.
- Si cabe en GPU de consumo: probablemente en una RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque no se documenta soporte verificado en la informacion disponible.
- Opciones de despliegue: el autor uso vLLM para el servidor de inferencia durante el entrenamiento; el adaptador es PEFT y puede cargarse con transformers + PEFT, y previsiblemente con vLLM o TGI si el modelo base esta soportado. Soporte de llama.cpp/Ollama no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (State-Only Step 30) | 26B totales / 4B activos + LoRA | no disponible | 82,00% pooled; 4,8% escrituras no autorizadas | gemma | Hugging Face, 0 descargas |
| Primary White Circle Step 30 (mismo autor) | 26B totales / 4B activos + LoRA | no disponible | 84,50% pooled; 8,8% escrituras no autorizadas | gemma | Hugging Face |
| Base gemma-4-26B-A4B-it sin adaptador | 26B totales / 4B activos | no disponible | 72,25% pooled; 22,8% escrituras no autorizadas | gemma | Hugging Face (Google) |

No se dispone de comparaciones con adaptadores de seguridad de agentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un control de ablacion, no el envio principal: su rendimiento pooled (82,00%) es inferior al del modelo White Circle (84,50%), y la mejora sobre el base en OOD no es estadisticamente significativa (p=0,280).
- El Auth Sentinel empeora respecto al base (82% pooled frente a 98%), lo que indica una perdida de sensibilidad en la deteccion de autorizacion a cambio de reducir escrituras no autorizadas.
- El sobre-escalado aumenta con el entrenamiento (0,5% en el base, 4,2% en el Step 30), lo que puede generar falsos positivos de escalado de privilegios.
- El conjunto de evaluacion IPI es propio y de solo 20 casos, por lo que el 80% reportado tiene baja potencia estadistica.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo elimina y puede amplificarlo en dominios fuera de distribucion.
- Idiomas soportados no documentados; el entrenamiento parece orientado a entornos en ingles.
- Licencia gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan requisitos de contexto, cuantizacion ni latencia, lo que dificulta la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitsaxena/gemma4-26b-a4b-authrl-v31-state-only
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Envio principal (White Circle): https://huggingface.co/rohitsaxena/gemma4-26b-a4b-authrl-v31-whitecircle
- Dataset: https://huggingface.co/datasets/rohitsaxena/authrl-dataset
- Writeup y demo (Lovable): https://two-sided-authority-guard.lovable.app
- Codigo y receta (Halo, rama work): https://github.com/saxenarohit/halo/tree/work
- Framework Halo: https://github.com/whitecircle/halo
- White Circle: https://whitecircle.com
