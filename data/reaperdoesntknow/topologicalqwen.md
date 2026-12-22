# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1,7B parametros efectivos (2,03B en los metadatos del Hub) desarrollado por reaperdoesntknow dentro de la division de investigacion de Convergent Intelligence LLC. Se trata de un ajuste fino (SFT) con destilacion de conocimiento sobre Qwen3-1.7B, destilado a partir del profesor Qwen3-30B-A3B-Thinking-2507 mediante una metodologia propia denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento en componentes suave, de salto y de deriva.

El modelo emplea la arquitectura Qwen3ForCausalLM (transformer decoder-only con GQA) con 28 capas, hidden size 2048, 16 cabezas de atencion de consulta y 8 de clave/valor, y una ventana de contexto de 40.960 tokens. Su rasgo distintivo es el formato de salida DualMind, que estructura cada respuesta en tres bloques etiquetados (`<explore>`, `<examine>`, `<response>`) para simular un bucle cognitivo de derivacion, autocritica y sintesis.

Es relevante por su enfoque experimental de destilacion guiada por topologia y por su orientacion a razonamiento fisico-matematico en un tamano apto para edge computing, aunque la documentacion publicada es limitada y no incluye evaluaciones de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | ~2,03B (1,7B efectivos segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento en FP32, inferencia en BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: hidden size 2048, 28 capas, 16 cabezas de atencion (Q) / 8 (KV), tamano intermedio 6144, vocabulario 151.936 tokens, tamano del repositorio 4,1 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilacion documentada por el autor: Qwen3-1.7B base, pasando por DiStil-Qwen3-1.7B-uncensored (SFT sin censura), luego Disctil-Qwen3-1.7B (refinamiento DISC) y finalmente TopologicalQwen, que incorpora la destilacion TKD desde el profesor Qwen3-30B-A3B-Thinking-2507 junto con el formato DualMind.

El pipeline TKD consta de cuatro fases: cacheo de logits del profesor con compresion top-64, pasada de topologia DISC con deteccion de saltos a umbral 3 sigma y amplificacion 1,25x, ventanas adaptativas de 512 tokens cortadas en posiciones de baja discrepancia (solape 32-128) y destilacion continua con curriculum en cuatro fases. El dataset de entrenamiento son aproximadamente 1.599 muestras de chain-of-thought de fisica: ecuaciones diferenciales (636), mecanica teorica (307), electromagnetismo (580) y relatividad general (76). Hiperparametros destacados: batch efectivo 32 (2 x 16 de acumulacion), learning rate 5e-6 a 5e-7 con cosine, warmup de 30 pasos, weight decay 1e-3, gradient clip 1.0, temperatura 2.0, alfa de KD objetivo 0.45, peso de prueba 2,25 decreciente a 1,1, precision BF16 con autocast.

## Capacidades

- Generacion de texto y razonamiento estructurado en tres bloques DualMind (`<explore>`, `<examine>`, `<response>`).
- Razonamiento fisico-matematico: el entrenamiento se centra en demostraciones y derivaciones de ecuaciones diferenciales, mecanica, electromagnetismo y relatividad.
- Autocritica y verificacion: el bloque `<examine>` actua como respuesta adversarial sobre la derivacion previa.
- Generacion de codigo: no disponible como capacidad documentada especificamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el formato DualMind implementa un bucle de dos pasos (derivar y criticar).
- Capacidades multilingues: no disponible.
- Capacidades especiales: formato de salida con etiquetas de razonamiento tipo think (en este caso `<explore>`/`<examine>`), modo de generacion con temperatura recomendada 0.6, top_p 0.9 y repetition_penalty 1.15.

## Casos de uso

- Tutoria de fisica y matematicas a nivel universitario: el modelo esta entrenado especificamente en derivaciones de ecuaciones diferenciales, mecanica, electromagnetismo y relatividad, y el bloque `<explore>` permite mostrar el desarrollo completo antes de la respuesta final.
- Generacion de demostraciones paso a paso: el formato DualMind obliga al modelo a derivar, verificar y sintetizar, lo que reduce errores de razonamiento en problemas de prueba matematica.
- Sistemas de autocorreccion en pipelines de generacion: el bloque `<examine>` puede consumirse por separado como mecanismo de verificacion interna antes de exponer la respuesta al usuario.
- Despliegue en dispositivos edge: con 1,7B parametros efectivos y pesos safetensors de 4,1 GB, el modelo cabe en GPUs de consumo y en entornos con recursos limitados.
- Experimentacion en investigacion sobre destilacion: el modelo sirve como referencia reproducible de la metodologia TKD y del formato DualMind para comparar con destilacion KL estandar.
- Prototipado de asistentes conversacionales especializados: su ventana de 40.960 tokens permite mantener contexto largo en conversaciones tecnicas de varias sesiones.
- Evaluacion de tecnicas de knowledge distillation: util como caso de estudio para medir el efecto de correcciones de salto y deriva frente a destilacion convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,4 GB en BF16/FP16 (2,03B parametros); ~1,7-2 GB en cuantizacion de 4 bits; ~1 GB en 8 bits.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor throughput; el modelo cabe con holgura en cualquier GPU consumer con 8 GB o mas.
- Cabe en GPU consumer: si, incluidas RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070 12 GB; en 4 bits puede ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp, Ollama y TGI son compatibles con el formato safetensors o tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopologicalQwen | ~2,03B (1,7B efectivos) | 40.960 tokens | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | 32.768 tokens (segun version) | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales, 3B activos (MoE) | 128K tokens | Apache 2.0 | Hugging Face |
| Disctil-Qwen3-1.7B (modelo base) | 1,7B | no disponible | no disponible | Hugging Face |

La comparativa de rendimiento frente a estos modelos no esta disponible porque no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo deriva de una cadena que incluye un paso "uncensored", lo que puede implicar menor filtrado de contenido sensible.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; el bloque `<examine>` mitiga pero no elimina errores en derivaciones largas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el entrenamiento se realizo sobre un dataset de fisica en ingles presumiblemente, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base declara una cadena de derivaciones cuyo cumplimiento de licencias intermedias no esta detallado.
- Caveats para produccion: el formato DualMind exige prompts y parsing especificos; la salida puede no seguir el formato si no se inicia con `<explore>`. El modelo no declara soporte de tool calling ni de agentes, y la documentacion tecnica es escasa (un unico paper con DOI). El autor es un usuario individual y el modelo tiene 0 likes, lo que limita la validacion comunitaria.
- La model card no incluye evaluaciones de seguridad, benchmarks ni resultados de evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Metodologia (paper "Structure Over Scale"): https://doi.org/10.57967/hf/8165
- Repositorio de Convergent Intelligence: no disponible como enlace directo en la informacion proporcionada.
