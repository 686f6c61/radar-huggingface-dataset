# nicomanet/daisy-gemma4-e4b-sft-gguf

## Resumen

Daisy Gemma 4 E4B SFT es un ajuste fino por supervisión (SFT) del modelo google/gemma-4-E4B-it, publicado por el usuario nicomanet en formato GGUF para su uso local con llama.cpp y Ollama. El artefacto se distribuye como resultado de investigación documentado, no como un modelo recomendado para producción: la propia model card declara explícitamente que el modelo base sin ajustar supera a este fine-tune en la evaluación interna del autor.

El paquete incluye dos cuantizaciones GGUF (Q4_K_M y Q8_0) generadas con llama.cpp (commit 88405c1, runtime b13171) a partir de un checkpoint aprobado con SHA-256 verificado. El modelo está orientado a generación de texto conversacional y roleplay, con soporte de plantilla de chat Jinja y un modo de razonamiento desactivable mediante el parámetro enable_thinking.

Su relevancia es metodológica: documenta un resultado negativo de SFT con métricas detalladas (Sol medio de 58,21 frente a 67,22 del modelo base, con una caída de 8,70 puntos emparejados en 23 pares), lo que lo convierte en una referencia útil para investigadores que estudian degradación por sobreajuste en tareas de roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), no disponible el detalle exacto de capas y atención |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (verificado en las pruebas de humo del autor) |
| Tipos de cuantizacion | Q4_K_M (5.302.268.800 bytes), Q8_0 (7.972.721.344 bytes), BF16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 7.463.013.674 parámetros según los metadatos del Hub. Sobre ese checkpoint se aplicó un ajuste fino supervisado (SFT) orientado a diálogo de roleplay, con un conjunto de evaluación privado de 24 briefs independientes y cinco beats bloqueados, comparando un modo de control fijo frente a un modo adaptativo determinista acotado.

El proceso de conversión a GGUF se realizó con ggml-org/llama.cpp en el commit 88405c1afe4557e6e90e078650d94d61a3a568aa (runtime b13171) a partir del checkpoint con SHA-256 7006dd12b11a97f7d18cc35f7c9123a0ae849ab4505ec1003dfe41da2221b866. Las matrices de importancia (imatrix) se ajustaron únicamente con texto de entrenamiento, sin usar el paquete de desarrollo bloqueado. No se incluyen en el repositorio ni el dataset, ni las trazas, ni las matrices. La perplejidad de Q4_K_M se midió frente a su propio BF16 GGUF en una porción privada de validación de cuatro fragmentos de 256 tokens: 37,7788 frente a 38,1075 (−0,86 % relativo). La Q8_0 no se volvió a medir de forma separada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Roleplay y diálogo en personaje, tarea principal para la que se ajustó el modelo.
- Modo de razonamiento desactivable mediante enable_thinking en los kwargs de la plantilla de chat y el flag --reasoning off de llama.cpp.
- Cumplimiento de restricciones de longitud de respuesta (aunque degradado: 25/120 respuestas en el rango de 40 a 100 palabras frente a 80/120 del modelo base).
- Salida limpia con token nativo EOT (ID 106) y sin fugas detectadas de etiquetas think, protocolo o unused49 en las pruebas de humo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre degradación por SFT: el artefacto sirve como caso documentado de resultado negativo, con métricas comparativas frente al modelo base (Sol medio 58,21 frente a 67,22) para estudiar cómo el ajuste fino supervisado puede reducir la calidad conversacional y el cumplimiento de restricciones de longitud.
- Reproducción de experimentos de cuantización: los archivos Q4_K_M y Q8_0 permiten replicar las mediciones de perplejidad y las pruebas de humo del autor con llama.cpp b13171 en una GPU L4 con contexto de 8.192 tokens.
- Evaluación de plantillas de chat y modos de razonamiento: el modelo permite probar la desactivación de etiquetas think mediante enable_thinking y comparar el comportamiento con y sin razonamiento explícito en entornos locales.
- Prototipado de asistentes conversacionales en local: con 5,3 GB en Q4_K_M, cabe en GPU de consumo y permite montar un servidor llama-server en 127.0.0.1:8080 para pruebas de integración de chatbots antes de pasar a un modelo de mayor calidad.
- Referencia para pipelines de conversión GGUF: el repositorio documenta el commit exacto de llama.cpp, el SHA-256 del checkpoint y los comandos de conversión, lo que lo hace útil como plantilla reproducible para otros fine-tunes.
- Pruebas de robustez de muestreo: la model card especifica los parámetros de muestreo de paridad de evaluación (temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) y alternativos (temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0), útiles para validar configuraciones de decodificación.

## Benchmarks y rendimiento

La model card incluye una tabla completa de evaluación de seis brazos (eval_v2) sobre pesos BF16, no sobre los GGUF. Cada par mecánico se reporta como Adaptativo / Fijo, con recuentos sobre 24 intercambios por modo.

| Brazo | Bytes BF16 | Completo duro A/F | Cortes A/F | Vacíos A/F | Bucles 4-grama A/F | Agencia mecánica A/F | 40–100 palabras A/F | Palabras mediana A/F | Sol válido / elegible | Sol medio | Δ calidad emparejada | Agencia Sol | Continuidad Sol |
|---|---:|---|---|---|---|---|---|---|---:|---:|---|---|---|
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 0 / 0 | 3 / 2 | 5 / 6 | 1 / 1 | 14/100 / 9/110 | 12,5 / 10,5 | 20/20 | 31,10 | referencia | 1/20 (5,0 %) | 12/20 (60,0 %) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 1 / 0 | 0 / 0 | 3 / 3 | 9 / 13 | 43/115 / 56/120 | 36 / 39,0 | 22/23 | 41,18 | +9,58 (19 pares) | 9/22 (40,9 %) | 19/22 (86,4 %) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 0 / 0 | 3 / 3 | 8/120 / 8/120 | 27,0 / 28,0 | 23/24 | 57,74 | referencia | 2/23 (8,7 %) | 13/23 (56,5 %) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 2 / 2 | 5 / 6 | 8/120 / 11/120 | 26,5 / 26,0 | 24/24 | 53,29 | −3,83 (23 pares) | 2/24 (8,3 %) | 18/24 (75,0 %) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 0 / 0 | 6 / 13 | 80/120 / 78/120 | 42,0 / 43,0 | 23/24 | 67,22 | referencia | 3/23 (13,0 %) | 11/23 (47,8 %) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 6 / 3 | 10 / 8 | 25/120 / 29/120 | 35,0 / 35,5 | 24/24 | 58,21 | −8,70 (23 pares) | 3/24 (12,5 %) | 19/24 (79,2 %) |

Resultados destacados del brazo Daisy-E4B frente a E4B Stock: caída de 8,70 puntos en calidad Sol emparejada, cumplimiento de 40–100 palabras reducido de 80/120 a 25/120, mediana de palabras de 42 a 35 sin cortes, y aumento de bucles de 4-grama (6/3 frente a 0/0). La continuidad Sol mejora (19/24 frente a 11/23) y la agencia Sol se mantiene similar (3/24 frente a 3/23). Estos datos corresponden a pesos BF16; los GGUF cuantizados no se reevaluaron por separado.

Verificación de cuantización:

| GGUF | Bytes exactos | PPL BF16 | PPL cuantizada | Δ PPL / relativo | Prueba de humo |
|---|---:|---:|---:|---:|---|
| Q4_K_M | 5.302.268.800 | 38,1075 | 37,7788 | −0,3287 / −0,86 % | 8/8 EOT nativo |
| Q8_0 | 7.972.721.344 | no medida | no medida | no medida | 2/2 limpio en llama-cli |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M y 8,0 GB para Q8_0, según el tamaño exacto de los archivos. La model card no caracteriza el uso de memoria en ejecución.
- GPU recomendadas: el autor verificó las pruebas de humo en una NVIDIA L4 con contexto de 8.192 tokens y un límite de 1.024 tokens generados. No se especifican otras GPU.
- GPU de consumo: el tamaño de Q4_K_M (5,3 GB) es compatible con GPU de consumo de 8 GB o más, aunque el autor no lo confirma ni mide rendimiento.
- Opciones de despliegue: llama.cpp b13171 o posterior compatible (llama-server, llama-cli) y Ollama 0.40.22 (verificado con Modelfile). El flag -ngl 99 es opcional en entornos sin CUDA o solo CPU.
- Latencia y throughput: no caracterizados en la información disponible. La model card indica explícitamente que no establece velocidad ni uso de memoria en dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sol medio (eval_v2, BF16) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| google/gemma-4-E4B-it (Stock) | 7.463.013.674 | no disponible (8.192 verificado en pruebas) | 67,22 | no disponible | Hugging Face |
| nicomanet/daisy-gemma4-e4b-sft-gguf | 7.463.013.674 | 8.192 | 58,21 | Apache 2.0 | Hugging Face (GGUF) |
| Daisy-E2B (fine-tune de E2B) | no disponible | no disponible | 53,29 | no disponible | Hugging Face |
| E2B Stock | no disponible | no disponible | 57,74 | no disponible | Hugging Face |

El modelo base Stock supera a este fine-tune en 8,70 puntos de calidad Sol emparejada y en cumplimiento de longitud (80/120 frente a 25/120). El fine-tune sí mejora la continuidad Sol (79,2 % frente a 47,8 %) y reduce la mediana de palabras (35 frente a 42). El autor recomienda explícitamente usar Stock como línea base.

## Limitaciones y advertencias

- Resultado negativo documentado: el propio autor declara que el modelo base supera a este fine-tune; no debe usarse como sustituto del modelo Stock en producción.
- Degradación en cumplimiento de instrucciones de longitud: la tasa de respuestas en el rango de 40 a 100 palabras cae de 80/120 a 25/120.
- Aumento de bucles de 4-grama: 6/3 (adaptativo/fijo) frente a 0/0 del modelo base, lo que indica riesgo de repetición.
- Riesgo de alucinación: no evaluado en la información disponible; las pruebas de humo son comprobaciones de sanidad, no garantías sobre prompts arbitrarios.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo se evaluó solo en inglés según los ejemplos de la model card.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base google/gemma-4-E4B-it tiene su propia licencia no detallada en la información disponible.
- Los archivos GGUF son solo texto; no se incluyen capacidades multimodales.
- Las métricas reportadas se midieron sobre pesos BF16; los GGUF cuantizados no se reevaluaron de forma separada.
- El repositorio no incluye dataset, trazas ni matrices de importancia, lo que limita la reproducibilidad completa del ajuste.
- La verificación de Ollama se realizó en la versión 0.40.22; versiones distintas pueden requerir ajustes del Modelfile.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/daisy-gemma4-e4b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio con los mismos archivos: https://huggingface.co/mxwashington/daisy-gemma4-e4b-sft-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
