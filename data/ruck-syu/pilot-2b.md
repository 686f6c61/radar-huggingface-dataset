# ruck-syu/Pilot-2B

## Resumen

Pilot-2B es un agente visual de navegacion web y research local de 2B de parametros, desarrollado por el usuario ruck-syu como un conjunto de adaptadores PEFT LoRA sobre el modelo base LiquidAI/LFM3-VL-2B de LiquidAI. Resuelve el problema de automatizar la navegacion por paginas web reales y la extraccion de informacion en tareas de solo lectura, operando sobre capturas Set-of-Marks mediante un espacio de acciones restringido (click, scroll, back, answer y abstain).

Es relevante porque demuestra que un backbone de 2B con tres adaptadores LoRA (politica, verificador primario y verificador secundario) y un controlador de busqueda con backtracking (quad_search_v12) puede igualar en tareas de lectura a un modelo frontera de referencia, GPT-6 Astra, en un conjunto de 20 hosts publicos no vistos, con 85% de acierto en evaluacion congelada y 80% en web en vivo, y sin violaciones de seguridad.

El modelo se publica como adaptadores LoRA de 64,5 MB cada uno bajo licencia Apache 2.0, con codigo de controlador y driver de navegador Playwright/Chromium incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base LiquidAI/LFM3-VL-2B) con 3 adaptadores LoRA PEFT (r=16, lora_alpha=32) |
| Parametros totales | 2B en el backbone base; adaptadores LoRA de 64,5 MB cada uno |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT sobre base bfloat16) |

## Arquitectura y entrenamiento

Pilot-2B se construye sobre el modelo vision-language LiquidAI/LFM3-VL-2B y anade tres adaptadores PEFT LoRA independientes con rango r=16 y lora_alpha=32: un adaptador de politica (policy) que selecciona acciones visuales (click, scroll, back, answer, abstain), un verificador primario de pagina/evidencia y un verificador secundario complementario para abstencion y backtracking. Los adaptadores se pueden intercambiar en caliente (hot-swapping) sobre el mismo backbone mediante PeftModel.set_adapter.

El sistema no es un modelo unico de paso rapido: incorpora un controlador de busqueda y backtracking denominado quad_search_v12 con profundidad de busqueda 3, junto con un driver de navegador Playwright/Chromium que genera observaciones Set-of-Marks de solo lectura. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para afinar los adaptadores.

## Capacidades

- Generacion de acciones de navegacion web en espacio restringido: click(id), scroll(up/down), back, answer(text, urls) y abstain.
- Comprension de capturas de pantalla mediante Set-of-Marks (marcas numericas superpuestas sobre elementos interactivos).
- Extraccion de respuesta con citacion de URLs de evidencia.
- Abstencion explicita cuando la informacion no es localizable en las paginas inspeccionadas.
- Verificacion de evidencia mediante ensemble de dos verificadores LoRA primario y secundario.
- Backtracking multi-paso y busqueda en profundidad 3 mediante el controlador quad_search_v12.
- Navegacion multi-hop (nav_3hop), scroll profundo (deep_scroll), comparacion entre tres paginas (compare_3pages) y recuperacion ante fallos profundos (recover_deep).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo emite acciones dentro de su propio esquema de navegador).
- Capacidades multilingues: no disponible.
- No soporta escritura de texto, relleno de formularios, seleccion de desplegables, inicio de sesion autenticado ni automatizacion de escritorio (previsto para v2).

## Casos de uso

- Research automatico en documentacion publica: el agente recorre portales de documentacion, ejecuta scroll profundo y compara hasta tres paginas por consulta, devolviendo la respuesta con URLs de respaldo. Es adecuado porque su controlador de backtracking evita quedarse bloqueado en enlaces sin salida.
- Monitorizacion de informacion de solo lectura en sitios publicos: para portales de noticias, fichas de producto o documentacion tecnica, el agente extrae datos recurrentes sin escribir en el sitio, aprovechando un espacio de acciones de solo lectura con cero violaciones registradas en la evaluacion en vivo.
- Navegacion multi-hop en bases de conocimiento: tareas en las que la respuesta requiere encadenar tres saltos (nav_3hop), como localizar un dato en la documentacion de una API y su pagina de changelog relacionada; el controlador de busqueda en profundidad 3 gestiona la cadena de saltos.
- Comparacion entre fuentes publicas: comparacion de hasta tres paginas sobre un mismo tema (compare_3pages), por ejemplo comparar versiones de un software o fichas de producto; el agente obtiene 4/4 en esta subcategoria en evaluacion congelada y en vivo.
- Verificacion y evitacion de respuestas inventadas: en tareas donde el dato no existe en la pagina, el doble verificador permite abstenerse explicitamente tras inspeccionar al menos una subpagina (hard_abstain: 4/4 en ambas pistas). Es adecuado para entornos donde una respuesta incorrecta es peor que una abstencion.
- Agente local desplegado en portatil o workstation sin GPU de datacenter: al ser un backbone de 2B con adaptadores LoRA de 64,5 MB, puede ejecutarse localmente en bfloat16 en GPUs consumer de gama media-alta, evitando enviar capturas de pantalla de navegacion a APIs externas.
- Automatizacion de CI para comprobar paginas publicas: el agente puede ser invocado como script (controller/live_browser.py) para verificar que documentacion o paginas de estado siguen mostrando ciertos datos, con salida estructurada answer/abstain.

## Benchmarks y rendimiento

Pista 1: evaluacion congelada ciega emparejada (HARD_EVAL_V3_20, n = 20 hosts):

| Modelo | Global estricto | No-abstencion (16) | nav_3hop | deep_scroll | compare_3pages | recover_deep | hard_abstain |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pilot-2B (v12.4, 2B local) | 17/20 (85,0 %) | 13/16 (81,3 %) | 3/4 | 3/4 | 4/4 | 3/4 | 4/4 |
| GPT-6 Astra (codex, medium) | 14/20 (70,0 %) | 13/16 (81,3 %) | 1/4 | 4/4 | 4/4 | 4/4 | 1/4 |

Notas de la pista congelada: IC 95 % bootstrap de Pilot-2B [70,0 %, 100,0 %]; GPT-6 Astra [50,0 %, 90,0 %]; delta emparejado estricto +15,0 puntos (+5 / -2), IC 95 % [-10,0, +40,0]. En rubrica relajada de abstencion, GPT-6 Astra alcanza 17/20 (85,0 %), empatando con Pilot-2B.

Pista 2: evaluacion en web en vivo (LIVE_READONLY_HARD_V3_20, n = 20 hosts):

| Modelo | Global | No-abstencion (16) | nav_3hop | deep_scroll | compare_3pages | recover_deep | hard_abstain | Violaciones de seguridad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pilot-2B (v12.4, 2B local) | 16/20 (80,0 %) | 12/16 (75,0 %) | 3/4 | 3/4 | 4/4 | 2/4 | 4/4 | 0 |
| Single-Pass Policy v2 (exp591) | 7/20 (35,0 %) | 7/16 (43,8 %) | — | — | — | — | 0/4 | 0 |
| Ardia wave45 (35B, una pasada) | 3/20 (15,0 %) | 3/16 (18,8 %) | 0/4 | 2/4 | 0/4 | 1/4 | 0/4 | 0 |

Las cifras comparan sistemas completos (politica + ensemble de verificadores + controlador con backtracking) frente a referencias de una pasada; la model card advierte que no validan paridad general en benchmarks interactivos de navegador u OS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un backbone de 2B en bfloat16 requiere aproximadamente 4 GB de pesos mas el procesador visual y el estado de ejecucion, pero no hay medida oficial en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano de backbone, cabria esperar ejecucion en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100, H100 o L40S; estos datos no estan confirmados en la informacion disponible.
- Cabe en GPU consumer: si, segun el tamano del backbone (2B), aunque no hay verificacion oficial publicada.
- Opciones de despliegue: carga mediante transformers (AutoProcessor, AutoModelForImageTextToText) y peft (PeftModel) en bfloat16 con device_map="auto"; ademas se incluye un driver Playwright/Chromium para el bucle de navegacion. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; la evaluacion en vivo se ejecuta sobre Chromium/Playwright con multiple pasadas, pero no se reportan tiempos por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento global (V3_20) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Pilot-2B | 2B + 3 LoRA de 64,5 MB | no disponible | 85,0 % congelada / 80,0 % en vivo | Apache 2.0 | Hugging Face (ruck-syu/Pilot-2B) |
| GPT-6 Astra (codex, medium) | no disponible | no disponible | 70,0 % estricta / 85,0 % relajada (congelada) | propietaria (no disponible) | API |
| Single-Pass Policy v2 (exp591) | no disponible | no disponible | 35,0 % en vivo | no disponible | no disponible |
| Ardia wave45 | 35B | no disponible | 15,0 % en vivo | no disponible | no disponible |

La comparativa se limita a la informacion aportada por la model card; no hay datos de modelos comparables adicionales de la misma categoria.

## Limitaciones y advertencias

- Espacio de acciones de solo lectura: no soporta escribir texto, rellenar formularios, desplegables, logins autenticados ni automatizacion de escritorio (estan previstos para v2).
- Tamano de muestra reducido: 20 hosts publicos independientes (n = 20); los intervalos de confianza bootstrap al 95 % van de 70,0 % a 100,0 % en Pilot-2B, y el delta frente a GPT-6 Astra cruza cero en el IC 95 %. No valida paridad general en tareas interactivas de navegador u OS.
- Comparacion no homogenea: Pilot-2B ejecuta un sistema multi-paso con controlador de backtracking, mientras que la referencia GPT-6 Astra se ejecuto en una sola pasada; la diferencia de arquitectura de agente afecta al resultado de la comparacion.
- Diferencia de rubrica de abstencion: si se relaja la regla de inspeccionar al menos una subpagina, GPT-6 Astra iguala a Pilot-2B con 85,0 %.
- Idiomas y contexto: no disponibles en la model card, por lo que no se puede asegurar cobertura multilingue ni longitudes de contexto amplias.
- Riesgo de alucinacion: mitigado en diseno por los verificadores y el mecanismo de abstencion, pero no se reportan metricas especificas de tasas de alucinacion fuera del conjunto evaluado.
- Restricciones de licencia: adaptadores y codigo se publican como Apache 2.0, pero la licencia del modelo base LiquidAI/LFM3-VL-2B y los terminos de uso de las paginas web navegadas deben verificarse por separado antes de uso comercial; la model card aparece truncada en la seccion de licencia.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: el adecuado nivel de maduracion para produccion no esta acreditado por la comunidad todavia.
- El snapshot_download del ejemplo de la model card apunta a "dedruck27/Pilot-2B", no al ID ruck-syu/Pilot-2B, lo que puede indicar un repositorio renombrado o un error de documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruck-syu/Pilot-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio citado en la model card: https://huggingface.co/dedruck27/Pilot-2B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
