# Thox-ai/ThoxIOS-Mesh-8B

## Resumen

ThoxIOS-Mesh-8B es un paquete de configuración publicado por Thox-ai sobre los pesos sin reentrenar de Qwen/Qwen3-8B (8B parámetros, licencia Apache-2.0). No es un modelo entrenado por Thox-ai: la model card indica explícitamente que el repositorio contiene el embalaje (Modelfile, manifiesto y Knowledge Pack) y que los pesos provienen del modelo base, servidos desde Ollama. La variante se describe como nodo asistido de malla (mesh) para iOS, orientada a inferencia local-first en dispositivos como ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM).

El modelo se distribuye en un único archivo GGUF cuantizado Q4_K_M de 5,23 GB (5.225.374.496 bytes, SHA256 `a3de86cd…686f`), con contexto de 32.768 tokens y pico de RAM medido de 10.028 MB en los dispositivos objetivo. Comparte exactamente los mismos pesos con Thox-ai/thoxmeshgroup-federated-8b; lo que cambia entre publicaciones es el nombre, el system prompt y los ajustes.

Su relevancia radica en el empaquetado para despliegue on-device vía llama.cpp/Ollama, no en una innovación de entrenamiento: los datos publicados son resultados de evaluación (GSM8K 89,3%, MATH L1–4 73,3%, ARC-C 92,7%, 52,7% de coincidencia exacta en tool calling) obtenidos sobre los pesos de Qwen3-8B con un system prompt neutro, no sobre un modelo afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; detalles concretos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (único tamaño publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada del modelo base; conservar aviso Apache) |
| Formato de pesos | GGUF / Ollama Modelfile |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-8B, un transformer de 8B parámetros, pero la model card no detalla capas, dimensiones, datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO. Thox-ai no ha entrenado estos pesos: la aportación consiste en configuración (system profile del THOX iOS Model Kit), un Knowledge Pack versionado y el embalaje para Ollama. La model card remite a la página previa del modelo para estas descripciones y advierte de que esas cifras no se volvieron a medir.

No se describen innovaciones técnicas propias como decodificación especulativa o atención lineal. El modelo se etiqueta como "configuration-derived" y "knowledge-pack", es decir, un ajuste de instrucciones y recuperación sobre el modelo base, no un fine-tuning de parámetros.

## Capacidades

- Generación de texto y razonamiento: resultados publicados de 89,3% en GSM8K, 73,3% en MATH niveles 1–4 y 92,7% en ARC-Challenge.
- Razonamiento matemático multi-paso: la mediana de tokens de respuesta es de 1.032 en GSM8K y 1.826 en MATH.
- Tool calling / function calling: 100% de llamadas nativas realizadas en 146 prompts retenidos, con 52,7% de coincidencia exacta; 100% de no-llamada cuando ninguna herramienta aplica (100 preguntas).
- Modo de razonamiento activado (thinking on) durante la evaluación, según la model card.
- Capacidades de agente y razonamiento multi-paso dependientes del modelo base; no se documentan flujos específicos de agente en la fuente.
- Capacidades multilingües: la etiqueta de idioma es únicamente "en"; no hay evidencia publicada de rendimiento en castellano.
- Capacidades especiales declaradas en la configuración: perfil de malla iOS ("mesh-assisted remote node", nunca fallback silencioso), Knowledge Pack y grounding medido en 8/8.
- No hay vision ni audio (pipeline text-generation).

## Casos de uso

- Asistente local en móvil o dispositivo empotrado: desplegado como Q4_K_M de 5,23 GB en ThoxMini/ThoxClip con 32.768 tokens de contexto, permite conversaciones largas sin salida a la nube.
- Node asistido en una malla iOS: la configuración define explícitamente un rol de nodo remoto asistido, útil para repartir inferencia entre dispositivos sin fallback silencioso a un backend no autorizado.
- Respuestas con conocimiento encapsulado: el Knowledge Pack permite recuperar y citar conocimiento versionado con grounding medido 8/8 en la evaluación previa.
- Automatización de llamadas a herramientas: con 100% de llamadas nativas y 100% de no-llamada ante tools no aplicables, es adecuado para orquestar funciones en flujos con herramientas bien definidas; la exactitud del 52,7% obliga a validar argumentos.
- Servicio de razonamiento matemático de baja latencia: 89,3% en GSM8K y mediana de 1.032 tokens de respuesta, apto para tutoría o resolución de problemas aritméticos en local.
- Evaluación comparativa de configuraciones: al compartir pesos con thoxmeshgroup-federated-8b, sirve para comparar system prompts y ajustes sobre un mismo archivo (SHA256 `a3de86cd…686f`).
- Despliegue rápido con Ollama: `ollama run Thox-ai/thox-ios-mesh-8b` permite pruebas en un solo comando, útil en prototipos de investigación sobre IA local-first.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 con Ollama 0.40.17, 150 ítems por conjunto, thinking activado y seed por ítem, usando system prompt neutro. El modelo base no fue evaluado ("not measured").

| Test | Base (Qwen3-8B) | ThoxIOS-Mesh-8B |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1–4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa realizada | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No call cuando ninguna tool aplica | no medido | 100,0% |
| GSM8K mediana de tokens por respuesta | no medido | 1.032 |
| MATH mediana de tokens por respuesta | no medido | 1.826 |
| ARC mediana de tokens por respuesta | no medido | 525 |

Advertencias de la propia fuente: con 150 ítems la incertidumbre es de ±4 puntos; los números cercanos deben tratarse como empates. La medición previa (2026-11-01, CPU) reporta 8,38 tok/s en generación larga, huella de 6,68 GB y grounding 8/8.

## Requisitos de hardware

- VRAM/RAM para inferencia: archivo Q4_K_M de 5,23 GB; pico de RAM medido de 10.028 MB en los dispositivos THOX, con contexto de 32.768 tokens.
- GPUs recomendadas: no disponibles en la fuente; la evaluación declarada se ejecutó en CPU y en Allwinner A733, no en GPU discreta.
- Cabida en GPU de consumo: no confirmado en la información proporcionada; el modelo está empaquetado para dispositivos móviles y empotrados de 12 GB de RAM.
- Despliegue: Ollama (probado en 0.40.17) y llama.cpp por formato GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: 8,38 tok/s en generación larga medido en CPU (2026-11-01); sin datos de GPU ni de memoria por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-Mesh-8B | 8B | 32.768 | GSM8K 89,3%; MATH L1–4 73,3%; ARC-C 92,7%; tool calling exacto 52,7% | Apache-2.0 | Hugging Face y Ollama |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | 32.768 | Mismos pesos; resultados compartidos | Apache-2.0 | Ollama |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la fuente | no medido en esta evaluación | Apache-2.0 | Hugging Face |

Cualquier otra alternativa de la misma categoría (modelos de 7–9B para on-device) no está cubierta por la información suministrada.

## Limitaciones y advertencias

- No es un modelo entrenado por Thox-ai: las capacidades provienen íntegramente de Qwen3-8B; el valor añadido es el empaquetado y la configuración.
- La coincidencia exacta en tool calling es del 52,7% pese al 100% de llamadas nativas: hay que validar y normalizar argumentos en producción.
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en castellano no está evaluado.
- Conjuntos de evaluación pequeños (150 ítems, ±4 puntos): los resultados cercanos entre modelos no son concluyentes.
- No hay datos de sesgo, de riesgo de alucinación ni de comparaciones con modelos externos en la fuente.
- Restricción de licencia: Apache-2.0 heredada del modelo base; debe conservarse el aviso Apache. Los elementos propios de THOX (system profile, knowledge pack, embalaje) se declaran bajo la misma licencia, pero no se detallan términos adicionales.
- El rol de malla implica dependencia de una infraestructura THOX concreta (ThoxMini, ThoxClip, Ollama 0.40.17) para los valores medidos.
- La model card advierte de que algunas métricas (tok/s, huella de 6,68 GB, grounding 8/8) provienen de una tarjeta anterior y no se volvieron a medir.
- El repositorio de Hugging Face contiene embalaje y documentación; los pesos se descargan desde el base fijado por Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-ios-mesh-8b
- Modelo relacionado en Ollama: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/thox-ios-mesh-8b-badges.png, https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/thox-ios-mesh-8b-stack.png, https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/thox-ios-mesh-8b-accuracy.png, https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/thox-ios-mesh-8b-tools.png, https://huggingface.co/Thox-ai/ThoxIOS-Mesh-8B/resolve/main/assets/thox-ios-mesh-8b-tokens.png
