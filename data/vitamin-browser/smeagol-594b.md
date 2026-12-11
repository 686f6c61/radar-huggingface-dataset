# vitamin-browser/smeagol-594b

## Resumen

Smeagol-594B (ola `fw-v3`) es un adaptador LoRA de tipo PEFT sobre el modelo multimodal `thinkingmachines/Inkling-2-Small`, desarrollado por el usuario vitamin-browser. No es un modelo entrenado desde cero: se trata de un ajuste fino mediante aprendizaje por refuerzo (GRPO, GiGPO, OPSD) orientado a tareas de desarrollo frontend en vivo, asistencia web y computer-use (CUA) de alta resolucion dentro del arnes open source `@vitamin-browser/sliverback`. El modelo base es un Mixture-of-Experts de 594B parametros totales y 17B activos con ventana de contexto de 1M tokens, licencia Apache 2.0.

El modelo resuelve un problema concreto: operar sobre aplicaciones web reales en produccion sin romper la hidratacion de SPA, los nonces de CSP ni los hashes SRI, ademas de localizar elementos de interfaz en pantallas densas de 1920px y resolver bugs multimodales en repositorios JS/TS. Su relevancia radica en que combina razonamiento visual profundo con un conjunto estricto de guardarrailes de seguridad (politicas `READONLY_SAFE` frente a `AUTONOMOUS_MUTATIVE`, resistencia a inyeccion de prompts) y en que se distribuye como adaptador PEFT de rango 32, lo que reduce el coste de despliegue frente a un ajuste completo del modelo base.

La ficha se basa exclusivamente en la model card publicada por el autor. Los datos de benchmarks proceden de evaluaciones internas del propio autor con sus evaluadores y arnes, no de terceros independientes, y deben interpretarse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal sobre transformer; adaptador LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Small` |
| Parametros totales | 594B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | 17B |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); el autor indica que la exportacion completa se replica via `firectl model download` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 594B parametros totales con 17B activos y contexto de 1M tokens. Sobre el se aplica un adaptador LoRA de rango 32 entrenado exclusivamente mediante RL on-policy multi-entorno: GRPO, GiGPO, OPSD y reparacion de sintaxis en un solo turno (Pre-Push/AST). El entrenamiento se realizo en la infraestructura serverless de Fireworks AI (nivel gratuito), segun indica el autor, con recuperacion de bundle SourceMedic mediante el modelo companion `Athelas-26B`.

La innovacion tecnica destacable no esta en la arquitectura del transformer sino en el pipeline de entrenamiento y en el arnes de ejecucion: el modelo aprende a emitir JSON canonico de `apply_plan` (`page_actions`) para el runtime de navegador de cuatro planos de Sliverback, con una puerta de seguridad AST estricta que prohibe `eval` y `new Function`. La ola `fw-v3` incorpora "mixed-effort" (distintos niveles de esfuerzo de razonamiento), reparacion de sintaxis AST y evaluacion a 1600px de resolucion. Se desconoce el volumen de tokens de entrenamiento y la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto, pipeline `image-text-to-text`).
- Computer-use y GUI grounding: localizacion de elementos de interfaz en capturas de escritorio de alta resolucion (1920px) y emision de acciones en JSON canonico.
- Edicion de codigo frontend en vivo: modulos JS recuperados por SourceMedic, CSS intercambiable en caliente e instrumentacion del DOM sin romper hidratacion, CSP ni SRI.
- Correccion de bugs multi-archivo y multimodales en repositorios JS/TS con verificacion AST.
- Soporte de tool calling y function calling a traves del arnes Sliverback (no se documenta un formato nativo independiente).
- Razonamiento multi-paso y comportamiento de agente dentro del runtime de navegador de cuatro planos.
- Guardarrailes de seguridad: politicas `READONLY_SAFE` y `AUTONOMOUS_MUTATIVE`, resistencia a inyeccion de prompts verificada por `@vitamin-browser/sliverback/plan-security`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Edicion de frontend sobre aplicaciones en produccion: el modelo modifica modulos JS y CSS en vivo respetando nonces de CSP y hashes SRI, lo que permite iterar sobre sitios reales sin desplegar builds intermedios.
- Automatizacion de navegador de alta resolucion: localiza botones, iconos y campos en pantallas densas de 1920px (47,5% en ScreenSpot-Pro-200) y emite el JSON de acciones que consume el runtime de Sliverback.
- Correccion de bugs multimodales en repositorios JS/TS: aborda issues de `SWE-bench_Multimodal` con un 96% de validez JSON y reparacion de sintaxis verificada por AST, adecuado para pipelines de integracion continua.
- Asistente web personalizable: el modelo se integra en el arnes `@vitamin-browser/sliverback` para construir asistentes que operan sobre la pagina del usuario con contexto de hasta 1M tokens.
- Auditoria de seguridad de planes de accion: la puerta `plan-security` permite validar que las acciones propuestas no ejecutan `eval` ni exfiltran credenciales antes de aplicarlas.
- Recuperacion de bundles con SourceMedic: combinado con `Athelas-26B`, reconstruye y repara modulos JS ofuscados o minificados en entornos de desarrollo.
- Investigacion en RL para agentes: el adaptador sirve como referencia de entrenamiento GRPO/GiGPO/OPSD sobre un MoE multimodal grande en infraestructura serverless.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluadores y arnes propios; no verificados por terceros):

| Benchmark | Base `Inkling-2-Mini` | `Smeagol-26B` (`rl-v28`) | `Smeagol-594B` (`fw-v3`) |
|---|---|---|---|
| Unified Native + Live Athelas-26B Val (n=10) | 50,0% (0,577) | 60,0% (0,692) | 90,0% (9/10, 0,868) |
| SWE-bench_Multimodal:test (n=50) | 0,0297 (json=54,0%) | 0,0705 (json=70,0%) | 0,0919 (disjoint=0,0955, json=96,0%) |
| ScreenSpot-Pro-200 (1920px, n=200) | 38,0% | 28,5% (effort=0.0) | 47,5% (text=56,9%, icon=37,8%, median_l2=0,0111) |

Progresion de olas del propio modelo:

| Ola | Unified Native + Live Athelas Val (n=10) | SWE-bench Multimodal (n=50) | ScreenSpot-Pro-200 (1920px, n=200) |
|---|---|---|---|
| `fw-v1` | 80,0% (8/10, 0,788) | 0,0680 (json=82%, sec=62%) | 38,0% (limite 512 tok) |
| `fw-v2` | 80,0% (8/10, 0,788) | 0,0727 (disjoint=0,0779, json=94,0%, sec=72,0%) | 45,5% (text=55,9%, icon=34,7%, mean_l2=0,0683) |
| `fw-v3` | 90,0% (9/10, 0,868) | 0,0919 (disjoint=0,0955, json=96,0%, sec=76,0%) | 47,5% (text=56,9%, icon=37,8%, median_l2=0,0111) |

Comparativa de GUI grounding en ScreenSpot-Pro (cifras publicadas de terceros frente a mediciones del autor):

| Modelo | Precision ScreenSpot-Pro | Notas |
|---|---|---|
| GPT-4o (publicado) | 0,8% | Baseline del paper ScreenSpot-Pro |
| OS-Atlas-7B (publicado) | 18,9% | Modelo especializado en grounding GUI |
| Smeagol-26B (`rl-v28`) | 28,5% | Modo rapido sin razonamiento |
| UGround-V1-7B (publicado) | 31,1% | Grounding GUI especializado |
| UI-TARS-7B (publicado) | 35,7% | Modelo CUA especializado |
| Base `Inkling-2-Mini` | 38,0% | Medido en el mismo arnes |
| UI-TARS-72B (publicado) | 38,1% | Modelo CUA denso de 72B |
| **Smeagol-594B (`fw-v3`)** | **47,5%** | MoE 594B/17B activos, JSON de un solo paso |
| ScreenSeekeR + UI-TARS-7B (publicado) | 48,1% | Busqueda multi-crop + UI-TARS-7B |

## Requisitos de hardware

- El adaptador LoRA es ligero (rango 32), pero requiere cargar el modelo base MoE de 594B parametros totales para la inferencia.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; por el tamano (594B totales, 17B activos) no es viable en GPU de consumo en precision completa.
- GPU recomendadas: no disponibles de forma explicita; por escala del modelo base se requiere hardware de clase centro de datos (A100, H100 o superior) o inferencia serverless.
- GPU de consumo: no cabe en RTX 4090 ni similares en configuracion completa; no se documentan cuantizaciones que lo permitan.
- Opciones de despliegue: exportacion PEFT (`adapter_model.safetensors`) y descarga via `firectl model download`; el autor publica el modelo en Fireworks AI (`accounts/werg/models/smeagol-594b-fw-v3`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-594B (`fw-v3`) | 594B totales / 17B activos (MoE) + LoRA | 1M | 47,5% (medicion del autor) | Apache 2.0 | Hugging Face (adaptador) y Fireworks AI |
| Smeagol-26B (`rl-v28`) | 26B totales / 3,4B activos | no disponible | 28,5% (medicion del autor) | no disponible | Hugging Face |
| UI-TARS-72B | 72B densos | no disponible | 38,1% (publicado) | no disponible | no disponible |
| UI-TARS-7B | 7B densos | no disponible | 35,7% (publicado) | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks proceden de evaluadores y arnes propios del autor, con muestras pequenas (n=10 en la validacion unificada), por lo que la varianza es alta y la comparacion con cifras publicadas de terceros no es homogenea.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion independiente.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- No se documentan tipos de cuantizacion ni opciones de despliegue fuera de Fireworks AI y la exportacion PEFT.
- El modelo esta especializado en frontend, navegador y CUA; su rendimiento en tareas generales de texto, matematicas o codigo fuera de ese dominio no se reporta.
- Riesgo de alucinacion no cuantificado; en tareas de edicion en vivo, una accion incorrecta puede romper la aplicacion objetivo, por lo que se recomienda validar los planes con la puerta `plan-security` y en entornos de staging.
- La licencia Apache 2.0 del adaptador permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Small` y las condiciones de uso de Fireworks AI.
- El autor advierte que las claves de API de Fireworks no permiten descargar pesos directamente sin `firectl signin`, lo que anade friccion al despliegue local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Hermano menor Smeagol-26B: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo companion Athelas-26B: https://huggingface.co/Vitamin-Browser/athelas-26b
- Arnes Sliverback (GitHub): https://github.com/Vitamin-Browser/sliverback
- Modelo publico en Fireworks AI: `accounts/werg/models/smeagol-594b-fw-v3`
