# savealamb/Qwen2.5-1.5B-Instruct-Abliterated-Shortform-Q4_K_M

## Resumen
Qwen2.5-1.5B-Instruct-Abliterated-Shortform-Q4_K_M es un ajuste fino del modelo móvil derivado de Qwen2.5-1.5B-Instruct, publicado por el usuario `savealamb` en Hugging Face. El modelo está especializado en respuestas cortas en inglés: devuelve una única respuesta breve o un objeto JSON compacto cuando se le pide. Se distribuye como fichero GGUF cuantizado en Q4_K_M para su uso con llama.cpp y aplicaciones compatibles con Qwen2.

El punto de partida es un derivado "mobile" que ya incorporaba una edición de pesos "abliterated" basada en dos direcciones medidas en las capas 19 y 21, orientada a reducir los mecanismos de rechazo. Sobre esa base se entrenó un adaptador de rango 16 (167.936 parámetros) que modifica la salida del último bloque feed-forward. El resultado es un modelo de 1,5 mil millones de parámetros y 1,0 GB de repositorio, pensado para ejecución local y móvil.

Es relevante ahora porque ocupa un nicho muy concreto: inferencia de baja latencia con salida estructurada verificable en dispositivos con recursos limitados. El autor reporta una mejora notable frente al modelo padre en pruebas sintéticas de formato (22/32 frente a 6/32 en el conjunto principal), aunque advierte explícitamente de que la edición previa de pesos puede debilitar salvaguardas y de que las respuestas pueden ser inseguras, incorrectas o mal formadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (ajuste fino con adaptador de rango 16 sobre el ultimo bloque feed-forward) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en el ejemplo de llama-cli; longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M (matriz modificada en Q6_K dentro del preset mixto) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tokenizer y plantilla ChatML embebidos |

## Arquitectura y entrenamiento
El modelo es un transformer Qwen2 denso de 1.543.714.304 parámetros. Parte de Qwen2.5-1.5B-Instruct, pasa por el derivado móvil "abliterated" que aplica una edición de pesos en dos direcciones medidas en las capas 19 y 21, y añade un ajuste fino con adaptador LoRA de rango 16 (167.936 parámetros) que actualiza la salida del último bloque feed-forward. El entrenamiento usó 256 pares sintéticos de prompt y respuesta en inglés, con AdamW, tasa de aprendizaje de 0,0017, pérdida de tokens de vocabulario completo y una penalización sobre cambios grandes de activaciones.

La evaluación y selección se hizo sobre 64 prompts de validación con tres intensidades de fusión por época; se eligió la época 5 de 5 al 65% de fuerza. La actualización se fusionó en los pesos en float32, la matriz modificada se convirtió a float16 y luego se cuantizó a Q6_K dentro del preset mixto Q4_K_M. Los otros 337 tensores y el tokenizer coinciden byte a byte con el GGUF padre. El autor incluye el SHA-256 del fichero: `ed571a7c5325a5e4b48633e7624786f34bac6f345e6cf9c9952960624a7f2dd8`.

## Capacidades
- Generación de texto en inglés con respuestas breves y directas.
- Salida en JSON compacto bajo instrucción explícita (clave-valor).
- Extracción de campos, aritmética básica (sumas y restas), conversión de unidades (tiempo), cambios de mayúsculas y minúsculas, paridad, ordenación y selección de palabras, según el conjunto de pruebas del autor.
- Cumplimiento de plantilla ChatML original embebida en el GGUF.
- Compatible con decodificación codiciosa (`--temp 0`) para salida determinista.
- Soporte de tool calling, agentes, visión, audio, modo de razonamiento y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Respuestas JSON compactas para APIs locales: el modelo devuelve objetos de una sola clave en menos de 20 tokens, ideal para servidores ligeros en dispositivos con poca memoria.
- Extracción de campos desde texto corto: útil en formularios o mensajes cortos donde solo se pide un valor concreto, evitando prosa adicional.
- Clasificación rápida en móviles: con decodificación codiciosa y Q4_K_M cabe en memoria baja y responde en formato predecible.
- Automatización doméstica sin conexión: control de dispositivos que esperan comandos JSON cortos en lugar de lenguaje natural extenso.
- Pruebas de validación de salida estructurada en pipelines: permite comprobar el comportamiento del modelo con JSON parseable antes de integrarlo en una aplicación mayor.
- Transformaciones deterministas pequeñas (mayúsculas, paridad, sumas simples): adecuado como filtro previo a modelos más grandes cuando la tarea es acotada.

## Benchmarks y rendimiento
El autor publica una evaluación sintética con 84 prompts retenidos, usando el mismo entorno Linux CPU con llama.cpp, plantilla ChatML embebida, decodificación codiciosa y límite de 20 tokens de respuesta. No se usó gramática para restringir la salida. El autor indica explícitamente que el rendimiento en móvil, conversaciones largas, razonamiento amplio y esquemas JSON arbitrarios no se ha medido.

| Exact answers | Mobile Q4_K_M | Shortform Q4_K_M |
|---|---:|---:|
| Conjunto de prueba Shortform | 6/32 | 22/32 |
| ↳ JSON compacto | 0/16 | 13/16 |
| ↳ Respuestas planas | 6/16 | 9/16 |
| Conjunto separado de respuesta corta | 11/32 | 13/32 |
| Formulación distinta | 3/16 | 10/16 |
| ↳ JSON compacto | 0/8 | 6/8 |
| ↳ Respuestas planas | 3/8 | 4/8 |
| Comprobaciones básicas | 4/4 | 4/4 |

Datos adicionales: Shortform coincidió con la salida solicitada en 49 de 84 prompts frente a 24 de Mobile; acertó 26 prompts que Mobile falló y falló uno que Mobile acertó (conversión de "keypad" a mayúsculas). Alcanzó el límite de 20 tokens en 4 respuestas. Las 24 respuestas JSON se parsearon correctamente y 21 contuvieron las claves, tipos y valores esperados. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero GGUF ocupa 986,0 MB, por lo que la inferencia completa cabe en aproximadamente 1,0 a 1,5 GB de memoria según la ventana de contexto.
- GPU recomendadas: no disponible; el autor evaluó con llama.cpp sobre CPU Linux.
- Cabe en GPU de consumo: sí, por tamaño; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli -m ... -c 2048 --temp 0`) y aplicaciones compatibles con Qwen2; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona un límite de 20 tokens por respuesta en la evaluación, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba Shortform) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-Abliterated-Shortform-Q4_K_M | 1.543.714.304 | 2048 en el ejemplo (max. nativo no disponible) | 22/32 | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-abliterated-mobile (Mobile Q4_K_M, modelo padre) | no disponible en la informacion | no disponible | 6/32 | no disponible en la informacion | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (modelo base original) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- La edición previa de pesos ("abliterated") puede debilitar salvaguardas; el autor advierte de que las respuestas pueden ser inseguras, incorrectas o mal formadas.
- Riesgo de alucinación: el autor recomienda comprobar valores y validar el JSON antes de usarlo en otro programa.
- Solo inglés; no hay soporte multilingüe documentado.
- Evaluación muy limitada: 84 prompts sintéticos, sin gramática, con límite de 20 tokens; no mide razonamiento amplio, conversaciones largas ni esquemas JSON arbitrarios.
- El modelo incumplió 1 prompt que Mobile acertó y agotó el límite de tokens en 4 respuestas.
- Comportamiento en móvil, latencia real y throughput no medidos.
- La licencia Apache 2.0 permite uso comercial, pero las salvaguardas debilitadas trasladan al usuario la responsabilidad sobre el contenido generado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento.

## Enlaces
- Hugging Face: https://huggingface.co/savealamb/Qwen2.5-1.5B-Instruct-Abliterated-Shortform-Q4_K_M
- Modelo padre Mobile: https://huggingface.co/savealamb/Qwen2.5-1.5B-abliterated-mobile/tree/2f535fc940cd77966e53f208e8e6a611aac0deb1
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Fichero GGUF (referencia relativa en la model card): ./Qwen2.5-1.5B-Instruct-Abliterated-Shortform-Q4_K_M.gguf
- Licencia Apache 2.0: http://www.apache.org/licenses/
