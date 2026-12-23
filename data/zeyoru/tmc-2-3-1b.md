# ZeYoru/TMC-2.3-1B

## Resumen
TMC-2.3-1B es un modelo de lenguaje de 1,7 mil millones de parametros desarrollado por ZeYoru como un full finetune (todos los pesos, sin LoRA ni adaptadores) del modelo base LiquidAI/LFM3-1.7B de Liquid AI. Es un modelo decoder de tipo chat/instruct enfocado en cinco areas concretas que suelen flaquear en modelos pequenos: honestidad (admitir desconocimiento en lugar de alucinar), razonamiento paso a paso, tool calling con salida JSON estructurada, conocimiento general y asistencia de codigo. Su idioma principal es el aleman, con soporte de ingles.

El modelo se entrena mediante SFT supervisado sobre aproximadamente 25.000 ejemplos de instrucciones, chat, razonamiento, tool calling y codigo, usando 2x NVIDIA T4 en Kaggle. La arquitectura subyacente es la del LFM3 de Liquid AI, un modelo decoder de 1.728.801.600 parametros de pesos completos segun los metadatos del Hub. El repositorio ocupa 12,8 GB e incluye pesos en safetensors y conversiones GGUF, lo que facilita su despliegue en entornos locales y hardware modesto.

Su relevancia actual radica en que demuestra que un modelo de menos de 2.000 millones de parametros puede cubrir razonamiento, tool calling y honestidad en aleman con un finetune completo realizado por un solo desarrollador en hardware de consumo/cloud gratuito, ofreciendo una alternativa ligera para asistentes en edge y agentes simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer (basado en LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 (aprox. 1,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye formato gguf; niveles concretos no disponibles) |
| Idiomas soportados | aleman (principal), ingles |
| Licencia | lfm-open-license (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
TMC-2.3-1B parte del modelo LiquidAI/LFM3-1.7B de Liquid AI, un decoder de aproximadamente 1,7 mil millones de parametros. Sobre esa base se aplica un full finetuning supervisado (SFT) de todos los parametros, no un ajuste con LoRA ni adaptadores, lo que implica que el modelo resultante es una nueva version completa de los pesos. El entrenamiento se realizo con PyTorch y Transformers sobre 2x NVIDIA T4 en Kaggle.

El conjunto de entrenamiento consta de unos 25.000 ejemplos orientados a instrucciones, chat, razonamiento, tool calling y codigo, con enfasis en honestidad, aleman, conocimiento general y asistencia de codigo. La model card deja constancia de que faltan por documentar el nombre exacto de los datasets, sus fuentes y licencias, el numero de epocas, la tasa de aprendizaje, el tamano de batch, la longitud de secuencia y la precision (fp16/bf16) empleada. No se menciona el uso de RLHF ni DPO; el metodo indicado es exclusivamente SFT.

## Capacidades
- Generacion de texto conversacional en aleman e ingles, con formato chat/instruct.
- Razonamiento paso a paso en tareas de logica, matematicas y problemas de pensamiento antes de emitir la respuesta final.
- Tool calling y function calling: selecciona funciones adecuadas y genera los argumentos en JSON; si ningun tool encaja, responde de forma normal en lugar de inventar una llamada.
- Honestidad entrenada: admite desconocimiento o incertidumbre, evita inventar fuentes, citas o enlaces, y reconoce sus limites como modelo pequeno (sin acceso a internet ni conocimiento de eventos actuales).
- Asistencia de codigo: escritura, explicacion y depuracion.
- Conocimiento general razonable para su tamano.
- Capacidad multilingue limitada a aleman e ingles.
- No se documentan capacidades de vision, audio ni modo thinking con etiquetas think explicitas.

## Casos de uso
- Asistente de chat en aleman sobre hardware modesto: el modelo puede mantener conversaciones multi-turno en aleman con un consumo de VRAM reducido, adecuado para despliegues locales u offline en portatiles o equipos con GPU de gama media.
- Agente simple con tool calling: en aplicaciones donde el modelo debe decidir que funcion invocar y construir los argumentos en JSON (por ejemplo, consultar el clima o recuperar datos de una API interna), el modelo emite la llamada estructurada y la aplicacion se encarga de ejecutarla y devolver el resultado.
- Soporte y FAQ en aleman: para respuestas a preguntas frecuentes donde la honestidad entrenada reduce el riesgo de inventar politicas o cifras, el modelo tiende a indicar cuando no dispone de la informacion.
- Asistencia de codigo ligera: ayuda a explicar fragmentos de codigo, sugerir correcciones o depurar errores sencillos en un IDE o pipeline de desarrollo, con temperatura baja para mantener la sintaxis limpia.
- Prototipado de agentes multi-paso: al combinar razonamiento paso a paso con tool calling, puede encadenar una llamada a herramienta con una reflexion posterior antes de dar la respuesta final en flujos de investigacion o experimentacion.
- Educacion y tutoria en aleman: explicaciones paso a paso de conceptos de matematicas o logica, aprovechando el modo de razonamiento para tareas escolares o de autoaprendizaje.
- Experimentacion academica con modelos pequenos: como base para estudiar tecnicas de SFT completo, evaluacion de honestidad o comparativas de modelos sub-2B en aleman.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en bf16/fp16, alrededor de 3,5 GB solo para pesos (1,7B parametros), mas overhead de activaciones y cache KV; en cuantizacion GGUF de 4 bits, aproximadamente 1-1,5 GB.
- GPU recomendadas: el modelo se entreno en 2x NVIDIA T4, por lo que una T4 individual es suficiente para inferencia; tambien funciona en A100, H100, L4 o RTX 4090 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en fp16 y en tarjetas con 2-4 GB usando GGUF cuantizado (por ejemplo, RTX 3050, RTX 3060, GTX 1660 con cuantizacion).
- Opciones de despliegue: Transformers (AutoModelForCausalLM), llama.cpp y Ollama mediante los ficheros GGUF del repositorio, y servidores compatibles con la API de endpoints (el modelo esta marcado como endpoints_compatible).
- Nota de precision: en T4, bfloat16 no esta soportado de forma nativa; la model card recomienda usar torch.float16 en esas GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TMC-2.3-1B | 1,7B | no disponible | de, en | lfm-open-license | Full finetune de LFM3-1.7B, enfocado en honestidad, tool calling y aleman |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | no disponible | lfm-open-license | Modelo base del que deriva TMC-2.3-1B |
| TMC-1.5-12B (mismo autor) | 12B | no disponible | no disponible | no disponible | Linea anterior basada en otros modelos base; no es comparable en tamano |
| Modelos sub-2B de proposito general | 1-2B | variable | variable | variable | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Con 1,7 mil millones de parametros, el conocimiento es limitado y el riesgo de alucinacion es real, especialmente en hechos poco frecuentes, cifras y nombres.
- El razonamiento y el codigo son correctos para su tamano, pero insuficientes para tareas complejas o de produccion critica.
- La honestidad esta entrenada pero no garantizada: el modelo puede seguir cometiendo errores.
- No es adecuado para decisiones medicas, legales o financieras, ni para aplicaciones criticas de seguridad.
- No debe ejecutarse codigo generado ni llamadas a herramientas sin revision humana; el modelo no ejecuta funciones por si mismo.
- No es fiable para tareas que exijan conocimiento factual actualizado; no tiene acceso a internet.
- La licencia lfm-open-license impone condiciones especificas (license: other); es necesario revisar los terminos antes de uso comercial.
- Faltan datos de entrenamiento documentados (datasets, epocas, hiperparametros), lo que dificulta la reproducibilidad.
- El soporte multilingue se limita a aleman e ingles; otros idiomas no estan garantizados.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZeYoru/TMC-2.3-1B
- Perfil del autor: https://huggingface.co/ZeYoru
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (referencia Liquid AI): https://huggingface.co/LiquidAI
