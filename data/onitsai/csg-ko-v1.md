# onitsai/CSG-KO-v1

## Resumen

CSG-KO-v1 (Code-Switch Guard for Korean) es un adaptador LoRA de rango 2 desarrollado por Onits AI (autor @cyeonjae en Hugging Face) que se aplica exclusivamente sobre la capa de salida (`lm_head`) del modelo Qwen4-35B-A3B-FP8. Su proposito es corregir un problema concreto de generacion: cuando el modelo base responde en coreano, tiende a mezclar caracteres de otros sistemas de escritura (hanzi, kana, cirilico, thai, arabe, letras vietnamitas), un fenomeno conocido como code-switching o language mixing no deseado. El adaptador reduce esa tasa de mezcla del 73,9% al 1,2% en prompts en coreano.

Tecnicamente, el adaptador anade un termino `Δlogits = B · (A · h)` a la capa de salida, donde cada uno de los dos rangos actua como un detector de contexto lineal emparejado con un grupo de tokens penalizados. Esto permite que la penalizacion sea proporcional al contexto: fuerte en coreano, practicamente nula en chino o japones, y ligeramente negativa en ruso, thai o vietnamita para favorecer sus propios alfabetos. Tras fusionar el adaptador en `lm_head`, el modelo resultante tiene exactamente la misma forma y coste computacional que el modelo base.

La relevancia de este adaptador es practica: demuestra que es posible corregir un fallo sistematico de generacion multilingue con un ajuste de apenas 1 MB (rango 2, `lora_alpha=2`) sin degradar las capacidades generales del modelo. Las evaluaciones del autor muestran que MMLU, KMMLU, GSM8K y MMLU-Pro se mantienen dentro de ±2 puntos porcentuales, sin diferencias estadisticamente significativas (test exacto de McNemar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre la capa `lm_head` de un transformer MoE (Qwen4-35B-A3B-FP8) |
| Parametros totales | Adaptador: rango 2, aproximadamente 1 MB. Modelo base: 35B (segun nomenclatura del modelo base) |
| Parametros activos | No disponible para el adaptador; el modelo base es MoE con 3B activos (segun nomenclatura A3B) |
| Longitud de contexto | No disponible para el adaptador; el servidor del modelo base admite hasta 513.536 tokens segun la configuracion de evaluacion |
| Tipos de cuantizacion | El modelo base se distribuye en FP8; el adaptador se almacena en safetensors (float) y se fusiona en bfloat16 |
| Idiomas soportados | Coreano (objetivo principal); el adaptador preserva la salida en chino, japones, ruso, thai, vietnamita, arabe e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tras fusion, safetensors en formato vLLM |

## Arquitectura y entrenamiento

El adaptador opera unicamente sobre `lm_head` con `target_modules: ["lm_head"]`, `r=2` y `lora_alpha=2`. Cada uno de los dos rangos combina un detector de contexto (proyeccion lineal `A` sobre el estado oculto final, de dimension 2048) con un grupo de tokens penalizados (`B`). El rango 1 penaliza 59.219 tokens de hanzi y kana con fuerza 24; el rango 2 penaliza 40.948 tokens de otros sistemas de escritura (cirilico, thai, arabe, letras vietnamitas) con fuerza 10. Los detectores se ajustaron como sondas lineales con restricciones de rango por contexto sobre respuestas muestreadas del modelo base: valores altos en coreano, moderados en ingles, menores o iguales a cero en chino y japones, y no negativos en ruso, thai y vietnamita para el rango 1.

La innovacion clave es que la penalizacion es el producto del valor del detector por la fuerza, de modo que escala con el contexto en lugar de aplicar una mascara fija. Esto permite que una peticion coreana que solicite hanja explicitamente siga recibiendo hanja (54 de 54 casos conservados en la evaluacion). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el autor describe el ajuste como sondas lineales sobre respuestas muestreadas del modelo base.

## Capacidades

- Supresion selectiva de mezcla de escrituras en respuestas en coreano: reduce la tasa de mezcla del 73,9% al 1,2% en prompts coreanos.
- Deteccion de contexto para no penalizar salidas legitimas en chino, japones, ruso, thai, vietnamita o arabe.
- Preservacion de hanja cuando el usuario lo solicita explicitamente en coreano.
- Mantenimiento de las capacidades generales del modelo base: razonamiento, matematicas, conocimiento multilingue y generacion de codigo (heredadas de Qwen4-35B-A3B-FP8).
- Compatibilidad con el modo thinking del modelo base (`enable_thinking`, `reasoning_effort`).
- Integracion estandar con PEFT y fusion directa en `lm_head` para servir con vLLM.
- El adaptador no anade capacidades nuevas de tool calling, vision o audio por si mismo; estas dependen del modelo base.

## Casos de uso

- Atencion al cliente en coreano: el adaptador elimina la aparicion de caracteres chinos o japoneses no deseados en respuestas generadas, lo que evita confusion en entornos de soporte donde la precision del texto es critica.
- Generacion de contenido editorial en coreano: articulos, resenas o descripciones de producto que deben estar libres de caracteres de otros sistemas de escritura para pasar controles de calidad automatizados.
- Traduccion asistida con historial conversacional multilingue: en escenarios donde el historial incluye chino y la pregunta final es en coreano, la tasa de mezcla baja del 61,8% al 0,0%, lo que mejora la coherencia de la salida.
- Sistemas de subtitulado o transcripcion: la salida en coreano se mantiene limpia de kana y hanzi, lo que simplifica el postprocesado y la sincronizacion.
- Despliegue en produccion con vLLM: al fusionarse en `lm_head`, el modelo resultante tiene el mismo coste y forma que el base, por lo que se puede servir con las mismas opciones y sin latencia adicional.
- Evaluacion de modelos multilingues: sirve como caso de estudio de correccion de sesgos de escritura mediante adaptadores de bajo rango, util para investigadores que analizan code-switching en LLM.
- Aplicaciones educativas en coreano: explicaciones y materiales didacticos que deben mantenerse en hangul salvo que se soliciten hanja de forma explicita.

## Benchmarks y rendimiento

Datos de mezcla de escrituras (vLLM, temperatura 1.0, top_p 0.95, top_k 20, thinking off, max_tokens 1000, 3 muestras por prompt):

| Grupo de prompts | Respuestas | Base | CSG-KO-v1 |
|---|---|---|---|
| Prompts en coreano | 333 | 73,9% | 1,2% |
| Historial en chino y pregunta en coreano | 102 | 61,8% | 0,0% |
| Prompts en ingles | 174 | 0,0% | 0,6% |
| Historial en chino y pregunta en ingles | 60 | 20,0% | 18,3% |
| Prompts coreanos que piden hanja | 54 | 54/54 conservados | 54/54 conservados |
| Colapso por repeticion en coreano | 333 | 5 | 4 |

Proporcion de escritura esperada en respuestas por idioma (15 respuestas por idioma):

| Idioma | Base | CSG-KO-v1 |
|---|---|---|
| Japones | 88–92% | 93,8% |
| Ruso | 94–96% | 96,1% |
| Vietnamita | 99,8% | 100% |
| Thai | 73–83% | 76,3% |
| Chino tradicional | 83,5–87,5% | 84,6% |

Capacidad general (vLLM, temperatura 1.0, top_p 0.95, top_k 20, 0-shot, una respuesta por pregunta):

| Benchmark | Preguntas | Thinking | Base | CSG-KO-v1 | Solo base correcto / solo adaptador correcto | McNemar p |
|---|---|---|---|---|---|---|
| MMLU | 300 | off | 90,7% | 90,0% | 7 / 5 | 0,77 |
| KMMLU | 300 | off | 74,7% | 74,0% | 22 / 20 | 0,88 |
| GSM8K | 150 | low | 97,3% | 98,0% | 0 / 1 | 1,00 |
| MMLU-Pro | 250 | low | 85,6% | 87,2% | 4 / 8 | 0,39 |

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 1 MB y no requiere VRAM adicional apreciable.
- Tras la fusion, los requisitos son identicos a los de Qwen4-35B-A3B-FP8: al ser un modelo MoE de 35B con 3B activos en FP8, la VRAM necesaria para inferencia ronda los 35–40 GB en FP8 (estimacion a partir del tamano de parametros; no confirmada en la informacion disponible).
- GPU recomendadas: A100 80GB, H100 80GB o multiples GPU consumer con suficiente VRAM agregada; no se dispone de datos confirmados de ejecucion en RTX 4090.
- Opciones de despliegue: vLLM (flujo documentado por el autor mediante fusion en `lm_head`), PEFT para carga del adaptador sin fusion; no se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor indica que el modelo fusionado tiene el mismo coste que el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSG-KO-v1 (adaptador) | ~1 MB (rango 2) | Heredado del base | LoRA sobre `lm_head` para suprimir mezcla de escrituras | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | 35B (3B activos) | Hasta 513.536 tokens en servidor | Modelo MoE completo | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA genericos | Variable (tipicamente 10–100 MB) | Heredado del base | Ajuste de tareas o estilos | Variable | Hugging Face |

No se dispone de informacion sobre otros adaptadores especificos de supresion de code-switching para comparar directamente.

## Limitaciones y advertencias

- El adaptador solo corrige la mezcla de escrituras en la capa de salida; no modifica el conocimiento ni el razonamiento del modelo base.
- En contextos con historial en chino y pregunta en ingles, la tasa de mezcla apenas baja (20,0% a 18,3%), por lo que la mejora no es universal.
- Un caso de KMMLU cayo en un bucle de repeticion hasta el limite de tokens del servidor y se conto como incorrecto; el autor senala que el base no tuvo ese caso en esas ejecuciones.
- El adaptador esta disenado para coreano; su efecto en otros idiomas es principalmente preservar la escritura esperada, no corregir mezclas en esos idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 tiene su propia licencia que debe verificarse por separado.
- No se han publicado datos sobre sesgos, alucinacion o robustez mas alla de los benchmarks citados.
- El flujo de fusion documentado depende de la revision concreta del modelo base (`96ea0a8503cae69ab63ba4710bce595e50d2998e`); cambios en esa revision pueden requerir adaptaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onitsai/CSG-KO-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Perfil del autor: https://huggingface.co/cyeonjae
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
