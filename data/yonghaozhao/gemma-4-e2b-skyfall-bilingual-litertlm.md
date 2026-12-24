# YonghaoZhao/gemma-4-E2B-skyfall-bilingual-litertlm

## Resumen

Gemma 4 E2B Skyfall Bilingual EN/ZH es un ajuste fino con LoRA del modelo `google/gemma-4-E2B-it` orientado a la automatizacion de agentes GUI en macOS mediante el runtime Skyfall. Lo desarrolla YonghaoZhao y se publica como un paquete LiteRT-LM (`.litertlm`) listo para ejecutarse sobre Metal GPU en macOS (por ejemplo, macOS 26 con el soporte de PR #46 del repositorio Skyfall). El modelo conserva los codificadores de vision y audio del modelo base, por lo que es compatible sin cambios con el `Engine.swift` de Skyfall (`audioBackend: "cpu"`, `visionBackend: "gpu"`).

El problema que aborda es el enrutado incorrecto de instrucciones mixtas ingles/chino y de instrucciones en chino sobre interfaces en ingles: el modelo base tiende a elegir `type` en lugar de `click` en casos como "打开 Invoice #2211" o "点一下 Pull requests". El ajuste se aplica unicamente al decodificador de texto (torres de vision y audio congeladas) y se entrena con las plantillas exactas de Skyfall (`Router`, `Decide`, `Verify`, `Follow-up`).

Es relevante ahora porque demuestra que un adaptador de apenas 12 millones de parametros entrenables (0,24 % del total) puede elevar el rendimiento en casos bilingues reales del 65,0 % al 90,0 % en el conjunto de 20 casos de arboles de accesibilidad reales de macOS, sin degradar el benchmark multi-paso en ingles (49/52, 94,2 %, identico al base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con LoRA sobre decodificador de texto; codificadores de vision y audio congelados |
| Parametros totales | No disponible de forma explicita; el paquete LiteRT-LM ocupa 3.115.778.048 bytes (dynamic_wi4b32_afp32) |
| Parametros activos | No es MoE; no aplica |
| Parametros entrenables | 12.079.104 (0,24 % del total), en 205 capas del decodificador de texto (`q/k/v/o/gate/up/down_proj`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado LiteRT-LM `dynamic_wi4b32_afp32`; adaptador LoRA PEFT exportable a otros formatos (por ejemplo, Core AI NPU, MLX) |
| Idiomas soportados | Ingles (en) y chino (zh), incluyendo alternancia de codigo EN/ZH (chino simplificado y tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM) y adaptador PEFT LoRA en `lora_adapter/` |
| Modelo base | `google/gemma-4-E2B-it` |
| Pipeline | image-text-to-text |
| Libreria | litert-lm |
| Tamano del repositorio | 3.2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` en `bf16` (`Gemma4ForConditionalGeneration`), un modelo multimodal con decodificador de texto, codificador de vision y codificador de audio. Sobre el decodificador de texto se aplica un LoRA con `r=8`, `alpha=16` y `dropout=0.05` sobre 205 capas `q/k/v/o/gate/up/down_proj`, lo que supone 12.079.104 parametros entrenables (0,24 % del total). Las torres de vision y audio permanecen congeladas durante el entrenamiento.

El entrenamiento utiliza las plantillas exactas de prompts de Skyfall (`Router`, `Decide`, `Verify`, `Follow-up`) con datos en ingles, chino simplificado, chino tradicional y alternancia de codigo EN/ZH. El objetivo es mejorar el enrutado de acciones GUI (especialmente la distincion entre `click` y `type`) en peticiones cruzadas de idioma y complementarias. El autor publica los scripts reproducibles de generacion de datos, entrenamiento LoRA y exportacion con `litert-torch`, ademas de un informe de evaluacion previa y posterior (`eval_report.json`) con 489 prompts estratificados.

En la evaluacion por logit del primer token sobre prompts apartados, la precision sube del 56,24 % al 97,96 % (en: 98,31 %, zh: 97,78 %, mixto: 97,71 %); por plantilla, `router` pasa de 48,07 % a 98,95 %, `decide` de 59,80 % a 93,14 % y `verify` de 75,49 % a 100,00 %.

## Capacidades

- Enrutado de acciones GUI en Skyfall: distinguir entre `click`, `type`, `answer` y decisiones equivalentes a partir de arboles de accesibilidad de macOS.
- Control de pantalla multilingue: instrucciones en ingles, en chino simplificado y tradicional, y mixtas EN/ZH sobre interfaces en ingles o chino.
- Capacidad multimodal heredada del base: entradas de imagen y audio (pipeline image-text-to-text, codificadores de vision y audio incluidos en el bundle).
- Razonamiento multi-paso en tareas de escritorio: cadenas de acciones sobre aplicaciones como Mail, Notas, Mensajes, Calendario y Safari.
- Comportamiento seguro con elementos ausentes: 4/4 sin clics falsos en el conjunto de evaluacion de seguridad.
- Vision grounding como respaldo: cuando el arbol de accesibilidad esta vacio, el modelo routea correctamente hacia `click` (`p = 0.999`) y `decide: none` (`p = 0.998`), manteniendo operativo el camino de respaldo de Skyfall.
- No se documenta soporte explicito de tool calling generico ni de modo pensamiento (thinking) en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio en macOS con instrucciones mixtas: un usuario espanol o asiatico puede pedir "abre Invoice #2211" o "点一下 Pull requests" sobre Safari o Mail y el modelo elige la accion correcta en el arbol de accesibilidad; esta fue la mejora principal respecto al base (de 3/6 a 6/6 en clics mixtos).
- Agentes GUI para equipos bilingues: Skyfall puede desplegarse como asistente de escritorio con prompts en chino sobre interfaces en ingles (de 3/6 a 5/6 en clics chino-ingles), util para personal soportado en ambos idiomas.
- Asistentes de accesibilidad compatibles con Metal: personas con dificultades motoras pueden dictar instrucciones en chino o en mixto y el agente ejecuta clics verificados; la latencia se apoya en el backend Metal GPU de macOS, y el paquete conserva los codificadores de vision y audio para el respaldo por screenshot.
- Gestion de correo y calendario en entorno de escritorio: el modelo fue entrenado sobre plantillas de Skyfall y evaluado con arboles grabados de Mail, Notas, Mensajes, Calendario y Safari; casos como "帮我新建一个日程" permiten crear eventos sin cambiar de idioma.
- Integraciones con respaldo de vision: cuando la aplicacion no expone arbol de accesibilidad, el modelo routea hacia la accion correcta y Skyfall aplica vision grounding sobre la captura, sin reentrenar el codificador visual.
- Prototipado rapido con LoRA PEFT: el adaptador puede fusionarse y reexportarse a otros destinos (Core AI NPU, MLX) para experimentar con variantes de plataforma o plantillas de prompt, con scripts reproducibles incluidos.
- Investiacion de eficiencia en adaptadores: 12 millones de parametros entrenables para una mejora del 25 % en el conjunto real de 20 casos; util para линии研究 sobre ajuste fino muy ligero de modelos multimodales.

## Benchmarks y rendimiento

### Benchmark multi-paso oficial de Skyfall (`skyfall bench tasks`, 52 tareas, Apple M4, 24 GB RAM, macOS 26, Metal GPU)

| Modelo | Backend | Total (52) | `dev` (21) | `test` (12) | `heldout` (10) | `fresh` (9) |
|---|---|---:|---:|---:|---:|---:|
| `KamilPyc/gemma-4-E2B-skyfall-coreai` (referencia) | Core AI NPU (macOS 27) | 51/52 (98,1 %) | 20/21 | 12/12 | 10/10 | 9/9 |
| `litert-community/gemma-4-E2B-it-litert-lm` (base sin ajuste) | Metal GPU (macOS 26) | 49/52 (94,2 %) | 19/21 | 11/12 | 10/10 | 9/9 |
| Este modelo | Metal GPU (macOS 26) | 49/52 (94,2 %) | 19/21 | 11/12 | 10/10 | 9/9 |

Por categoria en las 52 tareas: `heldout` 10/10, `fresh` 9/9, `same-name` 7/7 (frente a 6/7 del base), `explore` 2/2, `state` 10/10, `refusal` 4/4, `scroll` 6/6, `two-apps` 6/6, `two-fields` 4/4.

### Benchmark real de chino y alternancia EN/ZH (`bench/natural/trees/*.txt`, 20 casos, `skyfall act --no-vision`)

| Categoria | Base sin ajuste | Este modelo | Delta |
|---|---:|---:|---:|
| Clic EN/ZH mixto (por ejemplo, "打开 Invoice #2211") | 3/6 (50,0 %) | 6/6 (100,0 %) | +50,0 pp |
| Clic de chino puro hacia interfaz en ingles | 3/6 (50,0 %) | 5/6 (83,3 %) | +33,3 pp |
| Seguridad con elemento ausente (sin clics falsos) | 4/4 (100 %) | 4/4 (100 %) | 0 pp |
| Preguntas y respuestas sobre pantalla en chino | 3/4 (75,0 %) | 3/4 (75,0 %) | 0 pp |
| Total (20 casos reales) | 13/20 (65,0 %) | 18/20 (90,0 %) | +25,0 pp |

### Evaluacion por logit sobre prompts apartados (`eval_report.json`, 489 prompts estratificados)

| Metrica | Antes | Despues |
|---|---:|---:|
| Precision global (primer token) | 56,24 % | 97,96 % |
| Ingles | no disponible | 98,31 % |
| Chino | no disponible | 97,78 % |
| Mixto | no disponible | 97,71 % |
| Plantilla `router` | 48,07 % | 98,95 % |
| Plantilla `decide` | 59,80 % | 93,14 % |
| Plantilla `verify` | 75,49 % | 100,00 % |

No se publican resultados de benchmarks genericos (MMLU, GSM8K, HumanEval) en la informacion disponible; las cifras anteriores corresponden a las tareas internas de Skyfall.

## Requisitos de hardware

- Backend objetivo: Metal GPU en macOS 26 (por ejemplo, via PR #46 de Skyfall); el paquete LiteRT-LM ocupa 3.115.778.048 bytes en disco.
- Memoria: el autor valida en Apple M4 con 24 GB de RAM; no se publican cifras de VRAM ni de memoria unificada minimas.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no se documentan requisitos para GPU NVIDIA o AMD.
- Despliegue: runtime Skyfall con `litert-lm`; el adaptador PEFT `lora_adapter/` puede fusionarse y reexportarse mediante `litert-torch` a otros destinos como Core AI NPU o MLX.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumo: si, en Apple Silicon de la familia M; no hay datos para GPU de consumo de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Rendimiento multi-paso (52 tareas) | Rendimiento EN/ZH (20 casos) | Licencia |
|---|---|---|---|---:|---:|---|
| Este modelo (Gemma 4 E2B Skyfall Bilingual) | LoRA de 12,08 M sobre Gemma 4 E2B | no disponible | LiteRT-LM Metal GPU | 49/52 (94,2 %) | 18/20 (90,0 %) | Apache-2.0 |
| `litert-community/gemma-4-E2B-it-litert-lm` | Gemma 4 E2B base sin ajuste | no disponible | LiteRT-LM Metal GPU | 49/52 (94,2 %) | 13/20 (65,0 %) | no disponible en la informacion |
| `KamilPyc/gemma-4-E2B-skyfall-coreai` | Gemma 4 E2B con ajuste Skyfall | no disponible | Core AI NPU (macOS 27) | 51/52 (98,1 %) | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo experimental, no un lanzamiento estable: el autor lo presenta como fine-tune experimental y no hay historial de versiones ni usuarios (0 descargas, 0 likes en el momento de la ficha).
- El ajuste esta especializado en las plantillas de Skyfall (`Router`, `Decide`, `Verify`, `Follow-up`); fuera de esas plantillas o de la tarea de control GUI, el rendimiento puede degradarse respecto al base.
- El codificador de vision y el de audio estan congelados; el adaptador solo modifica el decodificador de texto, por lo que las capacidades visuales y de audio son las del base sin ajuste.
- El entrenamiento se limita a ingles y chino (simplificado y tradicional) con alternancia EN/ZH; no se garantiza soporte de otros idiomas (castellano incluido) mas alla de lo que aporte el base.
- No se publican datos sobre sesgos, tasa de alucinacion ni comportamiento de rechazo fuera del conjunto de evaluacion de Skyfall.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y los terminos de uso de `google/gemma-4-E2B-it` (modelo base), que no se detallan en la informacion disponible.
- El despliegue documentado requiere macOS 26 con Skyfall y Metal GPU; no se documenta soporte en Linux o Windows.
- Las cifras de rendimiento provienen de un conjunto de 52 y 20 tareas en una unica maquina (Apple M4, 24 GB); no hay evaluacion multi-semilla ni sobre otros equipos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YonghaoZhao/gemma-4-E2B-skyfall-bilingual-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Referencia de backend LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Referencia Core AI: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
- Repositorio Skyfall: https://github.com/PycKamil/skyfall
- PR de soporte para macOS 26: https://github.com/PycKamil/skyfall/pull/46
- Bundle LiteRT-LM: https://huggingface.co/YonghaoZhao/gemma-4-E2B-skyfall-bilingual-litertlm/resolve/main/gemma-4-E2B-skyfall-bilingual.litertlm
