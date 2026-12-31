# prabanta-dev/Qwen2.5-1.5B-Instruct-JNS

## Resumen
Qwen2.5-1.5B-Instruct-JNS es una conversion de pesos del modelo Qwen2.5-1.5B-Instruct de Alibaba Cloud (equipo Qwen) al formato JNS, propietario del motor de inferencia Janas-LLM, escrito en C y desarrollado por prabanta-dev. No es un modelo nuevo: no se ha reentrenado ni podado ningun parametro; el archivo es el GGUF q4_k_m publicado por el equipo Qwen, reescrito por la herramienta `gguf2jns` en el orden que lee Janas y con los metadatos transferidos.

El interes practico es la inferencia local en CPU, GPU integrada y NPU sin salir del ecosistema Janas. El autor publica una verificacion de numeros frente a llama.cpp sobre el mismo GGUF: en CPU, GPU integrada y pase completo en GPU coincide el token mas probable en 188 de 200 posiciones, y en NPU (capas completas en FP16) en 184 de 200. No se han medido cifras de velocidad.

La relevancia es limitada y muy especifica: solo lo puede leer Janas-LLM en versiones posteriores a la 0.2 que lean la arquitectura `qwen2`; la model card advierte de que no es compatible con Janas y Brebus de la version del 28 de diciembre de 2026 ni anteriores. El repo pesa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura `qwen2` segun Janas-LLM); modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5 B (segun el nombre y el modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `qwen2.5-1.5b-instruct-q4km.jns`) |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | JNS (formato de Janas-LLM); no es safetensors ni GGUF, aunque se deriva de un GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo Qwen2.5-1.5B-Instruct de Alibaba Cloud: un transformer decoder-only denso de aproximadamente 1,5 miles de millones de parametros. Esta publicacion no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus, ni sobre las etapas de ajuste (por ejemplo RLHF o DPO) que aplico el equipo Qwen al modelo original.

Lo unico que cambia respecto al original es el formato. El archivo se obtiene a partir de `qwen2.5-1.5b-instruct-q4_k_m.gguf` (revision `91cad511`, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`) mediante la conversion `gguf2jns` de Janas-LLM, que reordena los tensores segun el orden de lectura del motor y conserva los metadatos. No hay cambios en los pesos mas alla de la cuantizacion Q4_K_M ya aplicada por el equipo Qwen. La model card documenta que las conversaciones se construyen token a token segun la plantilla de chat propia del modelo, incluido el mensaje de sistema por defecto, y con soporte de llamada a herramientas.

## Capacidades
- Generacion de texto en formato conversacional (pipeline `text-generation`), con la plantilla de chat original del modelo.
- Llamada a herramientas (tool calling), confirmada en la verificacion del autor con conversaciones que incluyen herramientas.
- Convesaciones con y sin mensaje de sistema, e inclusion del mensaje de sistema por defecto.
- Inferencia en tres dispositivos: CPU, GPU integrada y NPU con capas en FP16.
- Precedencia de pesos por capas: el pase completo en GPU integrada produce numeros identicos bit a bit a los de la CPU; el NPU difiere en 4 de 200 posiciones.
- El modelo base Qwen2.5-1.5B-Instruct es conocido por capacidad multilingue, codigo y matematicas, pero la model card de esta republicacion no documenta capacidades adicionales propias, ni modo de razonamiento, vision o audio.

## Casos de uso
- Integracion de un modelo pequeno en un motor C sin dependencias: para proyectos que quieren ejecutar un modelo conversacional en equipos de escritorio dentro de Janas-LLM, sin servidores Python ni bibliotecas externas.
- Evaluacion y validacion de motor: usar este archivo como referencia para comparar los logits de Janas-LLM frente a llama.cpp con el mismo GGUF, tal y como hace el autor con `llm_eval` sobre 200 posiciones.
- Inferencia por capas en hardware heterogeneo: repartir capas entre CPU, GPU integrada y NPU, por ejemplo en portatiles con Intel Core Ultra (el caso validado es Core Ultra 9 185H con Arc y AI Boost NPU).
- Sustitucion de un Qwen2.5-1.5B en un proyecto existente de Janas, manteniendo la misma plantilla de chat y el mismo comportamiento de llamada a herramientas.
- Pruebas de bajo recurso: con 1,12 GB de archivo en Q4_K_M, encaja en equipos de gama media sin GPU dedicada, util para prototipado de chatbots de soporte o asistencia local.
- Reproduccion de numeros para depuracion: cuando el comportamiento de un modelo en Janas difiere de llama.cpp, este archivo sirve para aislar si la discrepancia viene del motor o de la cuantizacion.
- Base para futuras conversiones al formato JNS de otros modelos Qwen2 con la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo publica una comparacion de numeros frente a llama.cpp, no de tareas:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp (de 200 posiciones) | Diferencia media de logits |
|---|---|---|
| CPU | 188 | 0,144 |
| GPU, productos o pase completo | 188 | 0,144 |
| NPU, capas completas (FP16) | 184 | 0,210 |

La verificacion se hizo el 30 de diciembre de 2026 con `llm_eval` contra los logits de llama.cpp sobre el mismo archivo GGUF. Es un control de numeros, no de velocidad: no se midieron cifras de rendimiento.

## Requisitos de hardware
- VRAM/RAM: el unico archivo publicado ocupa 1,12 GB en disco (Q4_K_M), por lo que la carga en memoria es del orden de esa cifra, mas la cache KV, de la que no se da tamano.
- Dispositivos validados: CPU x86, GPU integrada Intel Arc y NPU Intel AI Boost en un Core Ultra 9 185H.
- GPU dedicada: no se especifica ninguna; al ser un motor en C con soporte de GPU integrada y NPU, no hay lista publicada de A100, H100 ni RTX 4090 para esta configuracion.
- Si cabe en GPU de consumo: por tamano (1,12 GB), es compatible en terminos de memoria con cualquier GPU de consumo, aunque la model card no lo valida ni lo recomienda explicitamente.
- Opciones de despliegue: exclusivamente Janas-LLM con una version posterior a la 0.2 que lea `qwen2`, o una compilacion de la rama `develop` del repositorio mientras dicha version no se publique. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica expresamente que no se han medido cifras de velocidad para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-JNS (este) | 1,5 B | no disponible | JNS (Q4_K_M) | Apache 2.0 | Hugging Face, solo para Janas-LLM |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,5 B | no disponible en esta ficha | GGUF (Q4_K_M entre otros) | Apache 2.0 | Hugging Face, llama.cpp, Ollama |

La diferencia practica entre los tres es solo el formato y el motor: los pesos cuantizados son los mismos en el caso de este JNS y el GGUF del que procede.

## Limitaciones y advertencias
- Compatibilidad restringida: solo lo lee Janas-LLM, con la arquitectura `qwen2`, desde la version posterior a la 0.2; no funciona con Janas y Brebus (28-12-2026) ni con versiones anteriores.
- La version del motor aun no esta publicada: durante ese periodo hay que compilar la rama `develop` de `prabanta-dev/janas`.
- La licencia del motor (GPL-3.0-or-later) no afecta a estos archivos, que mantienen la Apache 2.0 del modelo original; cualquier imposicion adicional del proyecto Janas debe revisarse aparte.
- No hay benchmarks de tareas, solo una comparacion de logits; el rendimiento en calidad es el del Qwen2.5-1.5B-Instruct original en cuantizacion Q4_K_M, con la perdida asociada a la cuantizacion.
- No hay mediciones de velocidad; no se puede inferir rendimiento en tiempo real a partir de la model card.
- Riesgo de alucinacion y sesgos heredados del modelo base de 1,5 B, sin documentacion adicional en esta republicacion.
- Idiomas soportados no documentados en esta ficha; la model card no indica cobertura linguistica.
- Reputacion y soporte comunitario nulos en el momento de la consulta (0 descargas, 0 likes); es un proyecto en desarrollo, con cambios de formato y compatibilidad posibles.
- La cuantizacion Q4_K_M es fija: no se ofrecen variantes de mayor o menor precision en esta republicacion.

## Enlaces
- Hugging Face: https://huggingface.co/prabanta-dev/Qwen2.5-1.5B-Instruct-JNS
- Motor Janas (repositorio): https://github.com/prabanta-dev/janas
- Rama `develop` de Janas: https://github.com/prabanta-dev/janas/tree/develop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF de origen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
