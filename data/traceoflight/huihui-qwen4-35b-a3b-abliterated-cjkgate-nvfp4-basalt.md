# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt es un empaquetado en formato NVFP4 para el motor de inferencia Basalt del modelo Huihui-Qwen4-35B-A3B-abliterated-CJKGate, publicado por TraceofLight. Parte de la familia Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, sobre el que se aplica un proceso de abliteration (eliminacion de direcciones de rechazo) realizado por huihui-ai, seguido de una modificacion de la capa de salida (`lm_head.weight`) que incorpora una puerta de rango 3 para reducir la mezcla de idiomas en respuestas en coreano, japones y chino.

La innovacion principal de esta variante es la CJKGate: un termino matricial adicional, lineal en el estado oculto final, que penaliza la aparicion de tokens de scripts ajenos al idioma de la respuesta (por ejemplo, Hangul o Han exclusivo en respuestas en japones, o Kana en respuestas en coreano). Al ser lineal, se pliega dentro de `lm_head` sin coste adicional de inferencia. El empaquetado usa cuantizacion mixta: expertos en NVFP4 calibrados con GPTQ, capas densas y cabeza de salida en INT8, hyper-conexiones en FP8 y PLE en Q8_0, con decodificacion especulativa DFlash2 y MTP.

Es relevante ahora porque aborda un problema practico poco tratado en modelos multilingues: la fuga de idioma en modelos abliterated, que degrada la calidad percibida de respuestas en CJK. El modelo esta publicado bajo licencia Apache-2.0 y soporta entrada imagen-texto (pipeline `image-text-to-text`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con hyper-connections y PLE |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, GPTQ calibrado), INT8 (capas densas y cabeza de salida), FP8 (hyper-connection), Q8_0 (PLE) |
| Idiomas soportados | ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, 41,55 GiB), motor Basalt v0.7.3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token. Sobre el se aplica abliteration por parte de huihui-ai, tecnica que identifica y elimina direcciones de rechazo en el espacio de activaciones, dando como resultado un modelo sin censura. La variante CJKGate modifica la capa de salida: `lm_head.weight` se construye sumando en FP32 dos componentes y redondeando una sola vez a BF16 (error relativo del 0,20%). El primero es una mezcla del LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (release v3.2); el segundo es una puerta de rango 3 aplicada como termino matricial adicional.

La puerta define, para cada idioma objetivo (ko, ja, zh), una direccion `d_l` que puntua la fuerza del idioma en la respuesta, y una tabla de penalizacion `p[l, class(t)]` por idioma y clase de script del token. El termino resultante, `Δlogit(t) = − Σ (d_l · h) · p[l, class(t)]`, es lineal en el estado oculto `h`, por lo que se integra directamente en `lm_head` sin coste de inferencia. Las penalizaciones son no negativas y las clases del script propio del idioma tienen penalizacion cero. La puerta se ajusta sobre contextos en coreano, japones y chino; el ingles no es objetivo.

El empaquetado NVFP4 usa calibracion GPTQ con las estadisticas de activacion del propio modelo de huihui-ai. Incluye decodificacion especulativa con un draft DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) y MTP, actualizado el 2026-12-07.

## Capacidades

- Generacion de texto multilingue en coreano, japones, chino e ingles, con supresion de mezcla de idiomas en respuestas CJK.
- Entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento activable y desactivable (thinking on/off).
- Razonamiento matematico y resolucion de problemas (MATH-500, GPQA Diamond, MMLU-Pro).
- Seguimiento de instrucciones (IFEval).
- Modelo abliterated: sin direcciones de rechazo, respuestas sin censura.
- Capacidades de codigo y tareas tecnicas inferidas del uso de benchmarks como HRM8K y MMLU-Pro; no se detallan capacidades especificas de tool calling ni de agentes en la informacion disponible.
- Decodificacion especulativa integrada (DFlash2 + MTP) para acelerar la generacion.

## Casos de uso

- Atencion al cliente en coreano, japones y chino: el modelo mantiene la respuesta en el idioma del usuario sin fugas de otros scripts, lo que reduce la necesidad de post-procesado o filtros de idioma en produccion.
- Generacion de contenido tecnico en CJK: articulos, documentacion o respuestas de soporte en japones o coreano donde la mezcla de Kana, Hangul o Han ajeno degrada la calidad percibida.
- Asistentes de razonamiento matematico y cientifico: el modelo mantiene rendimiento en MATH-500 (0,602) y GPQA Diamond (0,712) con pensamiento desactivado, adecuado para tutoria o resolucion de problemas.
- Analisis de imagenes con descripcion en CJK: gracias al pipeline `image-text-to-text`, puede generar descripciones o respuestas sobre imagenes en coreano, japones o chino sin fugas de idioma.
- Despliegue en entornos con restricciones de VRAM: el empaquetado NVFP4 (41,55 GiB) permite servir un MoE de 35B con 3B activos en GPUs de gama alta con cuantizacion de 4 bits, reduciendo el coste frente a BF16.
- Evaluacion comparativa de tecnicas de mitigacion de mezcla de idiomas: el modelo sirve como referencia reproducible para investigar la CJKGate y su efecto sobre la fuga de idioma frente al modelo base.
- Generacion sin censura para investigacion de seguridad y alineamiento: la variante abliterated permite estudiar comportamientos sin rechazo en contextos controlados.

## Benchmarks y rendimiento

Fuga de idioma (fugas por 10.000 caracteres, comparado con huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, mismo motor y ajustes):

| Idioma de respuesta | Thinking | huihui | Este modelo | Diferencia [IC 95%] |
|---|---|---|---|---|
| Coreano | off | 46,6 | 2,0 | −44,7 [−64,3; −29,1] |
| Coreano | on | 68,0 | 3,4 | −64,6 [−83,3; −47,7] |
| Japones | off | 58,4 | 4,6 | −53,8 [−67,5; −42,2] |
| Japones | on | 128,0 | 5,7 | −122,3 [−228,5; −65,3] |
| Chino | off | 3,4 | 0,4 | −3,0 [−5,2; −1,3] |
| Chino | on | 3,9 | 0,6 | −3,3 [−5,0; −1,7] |

Capacidad general (lm-evaluation-harness 0.4.13, thinking off, greedy decoding):

| Tarea | Metrica | huihui | Este modelo |
|---|---|---|---|
| IFEval (541 preguntas) | prompt / instruction strict | 0,799 / 0,859 | 0,795 / 0,857 |
| MATH-500 (500 preguntas) | math_verify | 0,574 | 0,602 |
| GPQA Diamond (198 preguntas) | flexible-extract | 0,662 | 0,712 |
| MMLU-Pro (1.400 preguntas) | exact match | 0,740 | 0,755 |
| MMLU-ProX en / ja / ko / zh (25 por materia) | exact match | 0,746 / 0,683 / 0,674 / 0,677 | 0,763 / 0,654 / 0,649 / 0,680 |
| KMMLU-HARD (15 por materia) | exact match | 0,422 | 0,412 |
| HRM8K gsm8k (1.319 preguntas) | exact match | 0,917 | 0,914 |
| HRM8K ksm / math / mmmlu / omni_math (100 cada una) | exact match | 0,45 / 0,97 / 0,96 / 0,45 | 0,43 / 0,97 / 0,95 / 0,45 |

El autor indica que todas las diferencias de capacidad estan dentro del error estandar o del ruido entre ejecuciones.

## Requisitos de hardware

- Tamano del empaquetado: 41,55 GiB en formato `.basalt` (NVFP4 + INT8 + FP8 + Q8_0), lo que sugiere requisitos de VRAM en torno a 42-48 GiB para inferencia.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPUs de 48 GiB o superiores (por ejemplo, A6000, L40S, H100, A100 80GB). No cabe en GPUs consumer de 24 GiB (RTX 4090) sin reducir el empaquetado o descargar pesos a RAM.
- Opciones de despliegue: motor Basalt v0.7.3 (requerido, el formato `.basalt` es propietario de este motor). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El empaquetado incluye decodificacion especulativa DFlash2 + MTP para acelerar la generacion.
- Ajustes recomendados de generacion: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0, frequency_penalty 0.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt (este modelo) | 35B totales / 3B activos | no disponible | Apache-2.0 | NVFP4 Basalt, CJKGate, abliterated |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo base abliterated; mayor fuga de idioma en CJK (46,6-128,0 fugas/10k) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo original sin abliteration ni CJKGate |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B totales / 3B activos (base) | no disponible | Apache-2.0 | LoRA de correccion multilingue usado como componente de la CJKGate |

## Limitaciones y advertencias

- Con el modo de pensamiento activado, preguntar sobre temas relacionados con Corea en japones o chino puede hacer que el razonamiento cambie a coreano; el modelo de huihui-ai presenta el mismo comportamiento.
- La CJKGate se ajusta solo sobre coreano, japones y chino; el ingles no es objetivo y no se garantiza mejora en ese idioma.
- Al ser un modelo abliterated, no aplica direcciones de rechazo: puede generar contenido sensible o inapropiado sin filtros, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks muestran rendimiento similar al base, pero no se reportan metricas de factualidad.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El formato `.basalt` requiere el motor Basalt v0.7.3; no hay indicacion de compatibilidad con otros motores de inferencia.
- El empaquetado NVFP4 depende de calibracion GPTQ con estadisticas del modelo de huihui-ai; cambios en el motor o en los ajustes de generacion pueden alterar la estabilidad.
- El autor recomienda ajustes especificos (temperature 1.0, top_p 0.95, top_k 20, frequency_penalty 0.2) para estabilidad de generacion; no seguirlos puede degradar la calidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben cumplir sus respectivas licencias.
- El modelo tiene solo 3 likes y 1.042 descargas en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- README en coreano: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt/blob/main/README.ko.md
