# YonghaoZhao/gemma-4-E2B-skyfall-bilingual-litertlm

## Resumen

Gemma 4 E2B Skyfall Bilingual EN/ZH es un ajuste fino mediante LoRA del modelo multimodal `google/gemma-4-E2B-it` de Google, publicado por el usuario YonghaoZhao. El objetivo es corregir el enrutamiento de peticiones de control de interfaz grafica en macOS cuando el usuario mezcla ingles y chino (code-switching) o da instrucciones en chino sobre interfaces en ingles. El modelo base sin ajustar ya obtenia un 94,2 % en el benchmark en ingles de Skyfall, pero fallaba al decidir entre acciones como `click` o `type` en peticiones mixtas EN/ZH.

El modelo se distribuye como un paquete LiteRT-LM (`.litertlm`) listo para ejecutarse en la GPU Metal de macOS dentro del agente de escritorio Skyfall, conservando los codificadores de vision y audio del modelo base. Incluye tambien el adaptador PEFT LoRA y los scripts reproducibles de generacion de datos, entrenamiento y exportacion. Es relevante porque demuestra un ajuste muy ligero (0,24 % de parametros entrenables) orientado a una tarea concreta de agentes GUI, con mejoras medidas en un banco de pruebas real de arboles de accesibilidad de macOS.

El repositorio ocupa 3,2 GB y el bundle `.litertlm` pesa 3.115.778.048 bytes. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino, incluyendo texto mezclado EN/ZH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (multimodal: decodificador de texto con codificadores de vision y audio) con adaptador LoRA sobre el decodificador de texto |
| Parametros totales | no disponible (el adaptador LoRA representa el 0,24 % de parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bundle LiteRT-LM `dynamic_wi4b32_afp32`; adaptador LoRA en bf16 para fusion/re-exportacion |
| Idiomas soportados | Ingles (en), chino (zh) y code-switching EN/ZH |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` en precision bf16, una arquitectura multimodal de generacion condicional que incluye torres de vision y audio. El ajuste consiste en un LoRA unicamente sobre el decodificador de texto con rango `r=8`, `alpha=16`, tasa de aprendizaje `8e-5` y el 0,24 % de parametros entrenables; las torres de vision y audio permanecen congeladas. Los datos de entrenamiento se construyen a partir de las plantillas de prompt exactas de Skyfall (`Router`, `Decide`, `Verify`, `Follow-up`) con ejemplos en ingles, chino simplificado y tradicional, y texto mezclado EN/ZH. No se indica el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

La exportacion se realiza con `litert-torch` en configuracion `dynamic_wi4b32_afp32` y con `export_vision_encoder=True` y `export_audio_encoder=True`, de modo que el bundle conserva ambos codificadores y es compatible sin modificaciones con el `Engine.swift` de Skyfall (`audioBackend: "cpu"`, `visionBackend: "gpu"`). El repositorio incluye los scripts completos de generacion de dataset, entrenamiento LoRA y exportacion, lo que permite re-exportar el adaptador a otros objetivos como Core AI NPU o MLX.

## Capacidades

- Generacion de texto multimodal con soporte de imagen (pipeline `image-text-to-text`) y de audio, al conservar los codificadores del modelo base.
- Enrutamiento de instrucciones para agentes GUI: clasificacion en acciones `Router` (por ejemplo, `click`, `type`, `answer`) y decisiones `Decide`, `Verify` y `Follow-up`.
- Control de pantalla multilingue, con mejora especifica en peticiones en chino sobre interfaces en ingles y en peticiones mezcladas EN/ZH.
- Extraccion de accion a partir de arboles de accesibilidad de macOS (AX tree) sin vision activada (`--no-vision`).
- Capacidad de rechazo seguro ante elementos inexistentes (4/4 en la prueba de "missing-element safety").
- Razonamiento multi-paso en tareas en ingles del benchmark de Skyfall (49/52 en tareas multi-paso).
- Soporte de tool calling y de agentes de multiples pasos dentro del marco Skyfall (no se detalla un formato generico fuera de ese entorno).
- Capacidad de pregunta-respuesta sobre pantalla en chino (3/4 enrutadas a `answer`).

## Casos de uso

- Automatizacion de escritorio en macOS con Skyfall: el modelo se carga directamente como `.litertlm` en la GPU Metal y ejecuta acciones sobre interfaces reales (Mail, Notes, Mensajes, Calendario, Safari) a partir de instrucciones naturales. Es adecuado porque el bundle es compatible con el `Engine.swift` sin modificar y conserva los codificadores de vision y audio.
- Agentes GUI bilingues EN/ZH: usuarios que dictan ordenes en chino a aplicaciones con interfaz en ingles obtienen enrutamiento correcto a `click` gracias a la mejora medida del 50 % al 83,3 % en las categorias correspondientes.
- Asistencia a usuarios con teclado chino en entornos corporativos en ingles: reduce errores de enrutamiento en peticiones como "打开 Invoice [ID]" o "点一下 Pull requests", donde el modelo base fallaba.
- Agentes con vision de respaldo: en arboles de accesibilidad vacios con captura de pantalla, el modelo enruta a `click` con probabilidad 0,999 y mantiene el camino de vision grounding de Skyfall.
- Flujos de verificacion y seguimiento en cadenas de varios pasos: la mejora en las plantillas `Verify` (de 75,49 % a 100 %) permite comprobar el estado de la interfaz tras una accion antes de continuar.
- Re-exportacion a otros backends: a partir del adaptador LoRA en `lora_adapter/` se puede fusionar y re-exportar a Core AI NPU o MLX para despliegues distintos del Metal GPU de macOS.
- Desarrollo de agentes de escritorio personalizados: los scripts incluidos permiten regenerar datos con plantillas propias y repetir el ajuste LoRA con el mismo procedimiento.

## Benchmarks y rendimiento

Benchmark multi-paso en ingles de Skyfall (`skyfall bench tasks`, 52 tareas):

| Modelo | Backend | Total (52) | dev (21) | test (12) | heldout (10) | fresh (9) |
|---|---|---:|---:|---:|---:|---:|
| KamilPyc/gemma-4-E2B-skyfall-coreai | Core AI NPU (macOS 27) | 51/52 (98,1 %) | 20/21 | 12/12 | 10/10 | 9/9 |
| litert-community/gemma-4-E2B-it-litert-lm (base sin ajustar) | Metal GPU (macOS 26) | 49/52 (94,2 %) | 19/21 | 11/12 | 10/10 | 9/9 |
| Este modelo | Metal GPU (macOS 26) | 49/52 (94,2 %) | 19/21 | 11/12 | 10/10 | 9/9 |

Detalle por categoria en las 52 tareas: `heldout` 10/10, `fresh` 9/9, `same-name` 7/7 (frente a 6/7 del base), `explore` 2/2, `state` 10/10, `refusal` 4/4, `scroll` 6/6, `two-apps` 6/6, `two-fields` 4/4.

Benchmark en arboles reales de accesibilidad de macOS (20 casos, `skyfall act --no-vision`, Apple M4, 24 GB de RAM, macOS 26, Metal GPU):

| Categoria | Base sin ajustar | Este modelo | Delta |
|---|---:|---:|---:|
| Click con texto mezclado EN/ZH | 3/6 (50,0 %) | 6/6 (100,0 %) | +50,0 % |
| Click en chino sobre interfaz en ingles | 3/6 (50,0 %) | 5/6 (83,3 %) | +33,3 % |
| Seguridad ante elemento inexistente | 4/4 (100 %) | 4/4 (100 %) | 0 % |
| Pregunta-respuesta sobre pantalla en chino | 3/4 (75,0 %) | 3/4 (75,0 %) | 0 % |
| Total (20 casos reales) | 13/20 (65,0 %) | 18/20 (90,0 %) | +25,0 % |

Evaluacion por logit scoring en 489 prompts estratificados (`eval_report.json`): la precision del primer token pasa de 56,24 % a 97,96 % en total (en 98,31 %, zh 97,78 %, mixed 97,71 %); `router` de 48,07 % a 98,95 %, `decide` de 59,80 % a 93,14 % y `verify` de 75,49 % a 100,00 %.

No hay resultados publicados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no se publica un dato exacto; el bundle mide 3.115.778.048 bytes (unos 2,9 GiB) y se ejecuta en un Apple M4 con 24 GB de RAM bajo macOS 26 con GPU Metal.
- Plataforma objetivo: macOS con GPU Metal (probado en macOS 26; se menciona macOS 27 con Core AI NPU para la variante de referencia, no para este bundle).
- GPU recomendadas: Apple Silicon con soporte Metal. No se indican requisitos para GPU discretas NVIDIA o AMD, ni despliegue en tarjetas como A100, H100 o RTX 4090.
- Cabe en hardware de consumo: si, en equipos Apple Silicon como el M4 de 24 GB documentado; no se especifica el minimo de memoria.
- Opciones de despliegue: Skyfall (`Engine.swift`, configuracion `config/models-macos26.lock`) y LiteRT-LM sobre Metal GPU. El adaptador LoRA permite re-exportar a Core AI NPU o MLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Benchmark Skyfall EN (52 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Gemma 4 E2B Skyfall Bilingual EN/ZH) | no disponible (LoRA del 0,24 %) | no disponible | Metal GPU (macOS 26) | 49/52 (94,2 %) | Apache 2.0 | Hugging Face, 87 descargas |
| KamilPyc/gemma-4-E2B-skyfall-coreai | no disponible | no disponible | Core AI NPU (macOS 27) | 51/52 (98,1 %) | no disponible | Hugging Face |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | Metal GPU (macOS 26) | 49/52 (94,2 %) | no disponible | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las alternativas comparadas son variantes o el mismo modelo base; no se dispone de datos de modelos de otra familia con los que contrastar parametros, contexto o rendimiento general.

## Limitaciones y advertencias

- Ajuste muy especifico: el LoRA se entrena solo sobre las plantillas de prompt de Skyfall (`Router`, `Decide`, `Verify`, `Follow-up`), por lo que el beneficio fuera de ese entorno no esta demostrado.
- El modelo mantiene el mismo rendimiento en el benchmark en ingles que el base (49/52); la mejora se concentra en peticiones en chino y mezcladas EN/ZH.
- La categoria de pregunta-respuesta sobre pantalla en chino no mejora (3/4 en ambos).
- Solo soporta ingles y chino; no se documenta comportamiento en otros idiomas.
- Los resultados se midieron en un Apple M4 con 24 GB de RAM y macOS 26; no hay datos de rendimiento en otras plataformas.
- La prediccion por logit scoring paso del 56,24 % al 97,96 %, pero no se documentan tasas de alucinacion ni sesgos en la informacion disponible.
- Los codificadores de vision y audio no se reentrenaron; su comportamiento depende integramente del modelo base.
- La licencia del adaptador es Apache 2.0, pero las condiciones del modelo base `google/gemma-4-E2B-it` no se detallan en la informacion disponible; conviene revisar sus terminos antes de uso comercial.
- Uso experimental y reciente: el repositorio se creo el 24 de diciembre de 2026 y cuenta con 87 descargas y 1 like; no hay validacion en produccion documentada.
- En los ejemplos del benchmark se anonimizaron nombres de contactos, numeros de factura y titulos de notas privadas, pero el autor advierte de la naturaleza experimental del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YonghaoZhao/gemma-4-E2B-skyfall-bilingual-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante de referencia en Core AI: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
- Analisis de la model card (no disponible)
- Repositorio Skyfall: https://github.com/PycKamil/skyfall
- PR de Skyfall para macOS 26: https://github.com/PycKamil/skyfall/pull/46
