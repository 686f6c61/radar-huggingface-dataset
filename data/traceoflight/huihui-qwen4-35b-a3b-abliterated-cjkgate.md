# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-CJKGate es un ajuste fino de la capa de salida (`lm_head`) sobre huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin las direcciones de rechazo) del modelo MoE Qwen4-35B-A3B de Qwen. Lo desarrolla el usuario TraceofLight y su objetivo es concreto: reducir la mezcla de idiomas en respuestas en coreano, japones y chino (palabras sueltas en ingles, caracteres Han exclusivos del chino dentro de texto japones, Hangul en japones, Kana o Han en coreano, etc.).

La intervencion es quirurgica: solo cambia `lm_head.weight`; el resto de tensores, el tokenizador y la plantilla de chat son identicos al modelo base, por lo que carga y se ejecuta exactamente igual. El nuevo `lm_head` combina una LoRA multilingue (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2) con una compuerta de rango 3 que penaliza por clase de script los tokens ajenos al idioma de la respuesta. Al ser lineal en el estado oculto final, se pliega en la matriz de salida y no anade coste de inferencia.

Es relevante porque ataca un problema practico de los modelos abliterated y multilingues: la fuga de idioma en respuestas CJK, que degrada la calidad percibida en produccion. El modelo conserva la licencia Apache-2.0 y mantiene las capacidades del base segun las evaluaciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`, familia Qwen4) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; nombre comercial 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (repo principal); NVFP4 en el repo Basalt (41,55 GiB) |
| Idiomas soportados | ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, incluye MTP, actualizacion 2026-12-07) |

Datos adicionales del Hub: pipeline `image-text-to-text`, libreria `transformers`, tamano del repo 117,6 GB, 175 descargas y 1 like en el momento de la consulta. Modelo base: `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (56,8 mil millones de parametros totales con 3 mil millones activos por token, segun los metadatos y la nomenclatura) y la variante abliterated de huihui-ai, que elimina las direcciones de rechazo del modelo original. Sobre esa base, TraceofLight modifica unicamente `lm_head.weight`, construido en dos pasos sumados en FP32 y redondeados una sola vez a BF16 (error relativo del 0,20 %):

1. Base: mezcla de la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (release v3.2) en una proporcion ajustada.
2. Termino adicional: una compuerta CJK de rango 3 aplicada como una matriz extra sobre la LoRA, con la formula Δlogit(t) = −Σ_{ℓ ∈ {ko, ja, zh}} (d_ℓ · h) · p[ℓ, class(t)], donde `h` es el estado oculto final, `d_ℓ` una direccion que puntua la fuerza del idioma ℓ, `class(t)` la clase de script del token (Hangul, Kana, Han, Han exclusivo del chino, Latin dividido por forma) y `p` una tabla de penalizacion no negativa por idioma y clase. Las clases del propio script de la respuesta tienen penalizacion cero.

La compuerta se ajusto sobre contextos en coreano, japones y chino; las respuestas en ingles no son objetivo. Al ser lineal en `h`, se pliega en `lm_head` y no anade coste de inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, japones, chino e ingles.
- Entrada de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Modo de razonamiento con etiquetas think (thinking on/off), evaluado por el autor en ambos modos.
- Razonamiento matematico y de conocimiento general (evaluado en MATH-500, GPQA Diamond, MMLU-Pro).
- Supresion de fuga de idioma en respuestas CJK: penaliza palabras en ingles y caracteres de scripts ajenos al idioma de la respuesta.
- Capacidad de codigo y tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano, japones o chino: el modelo reduce la aparicion de palabras en ingles o caracteres de otro script dentro de la respuesta, lo que evita respuestas mixtas en conversaciones multi-turno con usuarios finales de esos mercados.
- Generacion de contenido editorial en japones: con la compuerta activa se evitan caracteres Han exclusivos del chino y Hangul en textos japoneses, un defecto frecuente en modelos multilingues que obliga a revision manual.
- Traduccion y localizacion automatica: al mantener el script correcto en cada idioma, el modelo sirve como generador para pipelines de localizacion ko/ja/zh con menor tasa de posprocesado.
- Asistentes tecnicos en chino o coreano: las pruebas del autor cubren temas cotidianos y tecnicos; el modelo mantiene MMLU-Pro y GPQA Diamond similares al base, por lo que es apto para soporte tecnico en esos idiomas.
- Investigacion sobre abliteration y control de salida: al cambiar solo `lm_head`, es un caso de estudio limpio de como una compuerta lineal en la capa de salida modifica el comportamiento sin tocar el resto de la red.
- Despliegue en entornos con GPU limitada mediante cuantizacion: el repo Basalt NVFP4 (41,55 GiB) permite ejecutar el modelo en GPUs de 48 GB o superiores con el motor Basalt.
- Evaluacion comparativa de mezcla de idiomas: util como referencia para medir fugas de idioma con un protocolo reproducible (fugas por 10.000 caracteres con anotador LLM).

## Benchmarks y rendimiento

Resultados publicados por el autor frente a `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, medidos sobre el pack NVFP4 Basalt con el mismo motor y ajustes.

Fugas de idioma (fugas por 10.000 caracteres):

| Idioma de respuesta | Thinking | huihui | Este modelo | Diferencia [IC 95 %] |
|---|---|---|---|---|
| Coreano | off | 46,6 | 2,0 | −44,7 [−64,3; −29,1] |
| Coreano | on | 68,0 | 3,4 | −64,6 [−83,3; −47,7] |
| Japones | off | 58,4 | 4,6 | −53,8 [−67,5; −42,2] |
| Japones | on | 128,0 | 5,7 | −122,3 [−228,5; −65,3] |
| Chino | off | 3,4 | 0,4 | −3,0 [−5,2; −1,3] |
| Chino | on | 3,9 | 0,6 | −3,3 [−5,0; −1,7] |

Capacidad general (lm-evaluation-harness 0.4.13, thinking off, decodificacion greedy):

| Tarea | Metrica | huihui | Este modelo |
|---|---|---|---|
| IFEval (541 preguntas) | prompt / instruction strict | 0,799 / 0,859 | 0,795 / 0,857 |
| MATH-500 (500 preguntas) | math_verify | 0,574 | 0,602 |
| GPQA Diamond (198 preguntas) | flexible-extract | 0,662 | 0,712 |
| MMLU-Pro (1.400 preguntas) | exact match | 0,740 | 0,755 |
| MMLU-ProX en / ja / ko / zh (25 por asignatura) | exact match | 0,746 / 0,683 / 0,674 / 0,677 | 0,763 / 0,654 / 0,649 / 0,680 |
| KMMLU-HARD (15 por asignatura) | exact match | 0,422 | 0,412 |
| HRM8K gsm8k (1.319 preguntas) | exact match | 0,917 | 0,914 |
| HRM8K ksm / math / mmmlu / omni_math (100 cada una) | exact match | 0,45 / 0,97 / 0,96 / 0,45 | 0,43 / 0,97 / 0,95 / 0,45 |

El autor indica que todas las diferencias de capacidad estan dentro del error estandar o del ruido entre ejecuciones. La fiabilidad del etiquetado de fugas se comprobo reetiquetando 200 elementos al azar con un 98 % de acuerdo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repo BF16 pesa 117,6 GB y el pack NVFP4 Basalt 41,55 GiB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El pack NVFP4 requiere el motor Basalt.
- Encaje en GPU de consumo: no disponible; el tamano del repo BF16 y el pack NVFP4 de 41,55 GiB apuntan a GPUs de gama alta o profesional, pero no se publican requisitos concretos.
- Opciones de despliegue: `transformers` para el repo BF16; motor Basalt para el pack NVFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ajustes recomendados de generacion: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0, frequency_penalty 0.2. Los tres primeros coinciden con `generation_config.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Huihui-Qwen4-35B-A3B-abliterated-CJKGate) | 56,8 B totales / 3 B activos | no disponible | Apache-2.0 | `lm_head` modificado para suprimir fugas de idioma CJK |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 56,8 B totales / 3 B activos | no disponible | Apache-2.0 | Modelo base abliterated; fugas CJK mucho mayores segun la tabla del autor |
| Qwen/Qwen4-35B-A3B | 56,8 B totales / 3 B activos | no disponible | Apache-2.0 | Modelo original de Qwen, sin abliteration ni compuerta CJK |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | Apache-2.0 | LoRA multilingue usada como base del nuevo `lm_head` |

## Limitaciones y advertencias

- Con thinking activado, preguntar sobre temas relacionados con Corea en japones o chino puede hacer que el razonamiento cambie a coreano; el autor indica que el modelo base hace lo mismo.
- El modelo es "abliterated" y "uncensored": se han eliminado las direcciones de rechazo, por lo que no aplica las salvaguardas habituales de contenido. Requiere politicas de moderacion propias en produccion.
- La compuerta solo se ajusto para coreano, japones y chino; las respuestas en ingles no son objetivo y no se garantiza su comportamiento.
- La evaluacion de capacidad es parcial: el motor no devuelve log-probabilidades del prompt, por lo que solo se usaron tareas generativas y algunas sobre subconjuntos por asignatura.
- La version v0.1.1 mejoro la estabilidad de generacion a costa de una supresion de fugas ligeramente mas debil en algunos ajustes.
- No hay datos sobre longitud de contexto, requisitos de hardware ni soporte de tool calling o agentes.
- Licencia Apache-2.0: permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate
- Pack NVFP4 Basalt: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Motor Basalt: https://github.com/jesdga95/basalt
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- README en coreano: ./README.ko.md (relativo al repositorio del modelo)
