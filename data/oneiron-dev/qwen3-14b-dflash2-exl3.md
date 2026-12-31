# oneiron-dev/Qwen3-14B-DFlash2-EXL3

## Resumen
Qwen3-14B-DFlash2-EXL3 es un draft model (drafter) de decodificación especulativa para Qwen/Qwen3-14B, publicado por el usuario oneiron-dev el 31 de diciembre de 2026. No es un modelo generativo completo, sino un artefacto auxiliar cuantizado a 4.0 bits por peso (bpw) en formato EXL3 (ExLlamaV3) que propone hasta 7 tokens por paso, que el modelo objetivo valida en una única pasada. Su función es acelerar la decodificación greedy del modelo objetivo Qwen3-14B en ExLlamaV3 cuando se atiende a un solo usuario.

Según las mediciones del autor en una NVIDIA GeForce RTX 5090, el drafter eleva la tasa de decodificación greedy de 127,17 a 171,34 tokens por segundo (1,347x) sobre 80 prompts de IFEval, con un pico de memoria GPU de 9.119,8 MiB sumando objetivo, drafter y cachés. Frente al drafter BF16 del que fue convertido rinde 1,208x con menos memoria pico. El repositorio ocupa 1,1 GB y los metadatos del Hub declaran 528.877.312 parámetros de pesos completos. Su relevancia es práctica: reduce la latencia de inferencia local de un 14B en GPUs Blackwell sin necesidad de reentrenar el modelo objetivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como drafter de decodificacion especulativa (DFlash-2) para Qwen/Qwen3-14B |
| Parametros totales | 528.877.312 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la demo usa `-cs 4096` de cache |
| Tipos de cuantizacion | EXL3 4.0 bpw |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento
El modelo es un drafter de tipo DFlash-2, es decir, un modelo auxiliar que propone un bloque de tokens candidatos (profundidad de draft 7 en la configuración recomendada) y delega en Qwen3-14B la verificación en una sola pasada de atención. El modelo objetivo conserva los tokens con los que está de acuerdo, de modo que la decodificación especulativa se activa únicamente con sampling top-k 1. Se ejecuta junto al target cuantizado async0x42/Qwen3-14B-exl3_4.0bpw (rama `main`) y requiere ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2.

Los datos de entrenamiento del drafter no se detallan en la información disponible. Lo que sí se documenta es que este repositorio es una conversión del drafter BF16 original: la aceptación media de tokens fue de 1,894 tokens por paso de verificación con el drafter EXL3 de 4,0 bpw, frente a 1,902 con el drafter BF16. La tasa de coincidencia exacta con la decodificación greed de EXL3 sin especulación fue de 144/160 filas con el drafter EXL3, frente a 145/160 con el BF16. No hay información sobre datos de entrenamiento, composición del dataset, RLHF o DPO.

## Capacidades
- No genera texto de forma independiente: actúa exclusivamente como draft model para la decodificación especulativa de Qwen3-14B.
- Propone hasta 7 tokens candidatos por paso de verificación (parámetro `-ndt 7` en `examples/chat.py` de ExLlamaV3).
- Compatible con sampling top-k 1 (greedy) en la demo de referencia; el autor no documenta comportamiento con temperaturas altas.
- Integración nativa con ExLlamaV3 1.7.6 o superior mediante la librería `exllamav3`.
- Reducción del pico de memoria GPU respecto al drafter BF16 del que parte.
- No tiene capacidades de vision, audio, tool calling, function calling ni razonamiento multi-paso por sí mismo: esas capacidades residen en el modelo objetivo Qwen3-14B.
- Idioma: únicamente inglés declarado en los metadatos del artefacto, aunque la capacidad lingüística efectiva depende del modelo objetivo y no del drafter.

## Casos de uso
- Inferencia local interactiva de Qwen3-14B en GPUs de consumo: en una RTX 5090 el drafter eleva la decodificación greedy de 127,17 a 171,34 tok/s, lo que reduce el tiempo de respuesta percibido en un chat single-user sobre un modelo de 14B cuantizado a 4 bpw.
- Servidores de asistencia al desarrollador en un solo turno concurrente: en despliegues donde un único usuario ocupa la GPU (por ejemplo, estaciones de trabajo con un solo investigador o editor), el drafter acorta la latencia media por token con un coste de memoria añadido controlado (pico conjunto de 9.119,8 MiB).
- Prototipado de chatbots de código sobre Qwen3-14B: con Qwen3-14B como modelo objetivo, el drafter es transparente para la aplicación, por lo que pipelines de generación de código en local con un solo cliente concurrente se benefician sin cambiar la lógica de la app.
- Evaluación comparativa de decodificación especulativa: el repositorio publica el protocolo concreto (80 prompts de IFEval, greedy, hasta 128 tokens nuevos, depth 7, top-k 1) en el que el drafter rinde 1,347x, lo que permite reproducir y contrastar configuraciones de drafter frente al BF16.
- Entornos de generación con restricciones de memoria: el drafter EXL3 requiere menos VRAM pico que el drafter BF16 (documentado por el autor), por lo que encaja mejor en GPUs con 12-16 GB donde el BF16 del drafter no cabe junto al target de 14B a 4 bpw.
- Educación y experimentación con decodificación especulativa en ExLlamaV3: el repositorio incluye la línea de comandos concreta para lanzar `examples/chat.py` con este drafter, muy útil para desarrolladores que quieran medir la aceptación (tau) y la tasa real en su propia GPU antes de adoptarlo en producción.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados por un tercero) en una NVIDIA GeForce RTX 5090, decodificación greedy sobre 80 prompts de google/IFEval, hasta 128 tokens nuevos, draft depth 7, top-k 1, ExLlamaV3 1.7.6:

| Metrica | Valor |
|---|---|
| Tasa de decodificación greedy con drafter EXL3 4.0 bpw | 171,34 tok/s |
| Tasa de decodificación greedy sin drafter (EXL3 base) | 127,17 tok/s |
| Speedup frente a EXL3 sin especulación | 1,347x (IC 95% emparejado: [1,274; 1,427]) |
| Speedup frente a drafter BF16 original | 1,208x |
| Pico de memoria GPU (target + drafter + cachés) | 9.119,8 MiB |
| Longitud media de aceptación (tau) drafter EXL3 | 1,894 tokens por paso de verificación |
| Longitud media de aceptación (tau) drafter BF16 | 1,902 tokens por paso de verificación |
| Coincidencia exacta con decodificación plana (drafter EXL3) | 144/160 filas greedy |
| Coincidencia exacta con decodificación plana (drafter BF16) | 145/160 filas greedy |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no se evalúa como modelo generativo, sino por su efecto en la tasa de aceptación y en el throughput del target.

## Requisitos de hardware
- VRAM estimada: el autor reporta 9.119,8 MiB de GPU asignada en pico sumando Qwen3-14B EXL3 4.0 bpw (`async0x42/Qwen3-14B-exl3_4.0bpw`, rama `main`), este drafter EXL3 4.0 bpw y las cachés, con `-cs 4096`. Hay que reservar además espacio para la longitud de contexto propia.
- GPU recomendada: NVIDIA GeForce RTX 5090 en la medición de referencia. No hay datos publicados para otras GPU; por su arquitectura Blackwell conviene una GPU con soporte nativo de EXL3 y al menos 12-16 GB de VRAM considerando el espacio extra de contexto.
- Consumo: solo se documenta el uso de una GPU. No hay cifras de consumo energético.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior (librería `exllamav3`), mediante `examples/chat.py` del checkout v1.7.6 o a través de la API de Python de ExLlamaV3. No es compatible con llama.cpp, Ollama, vLLM ni TGI por el formato EXL3 y por la funcionalidad DFlash-2, y tampoco está pensado para serving batched.
- Latencia y throughput: 171,34 tok/s en decodificación greedy single-user sobre RTX 5090 con 80 prompts de IFEval, incluyendo una reducción de latencia por token medida como speedup de 1,347x respecto al target EXL3 sin especulación.
- Nota importante: el autor indica que si se sirven varios usuarios simultáneamente, la decodificación batched sin drafter puede ser más rápida. Este drafter está pensado para un único usuario a la vez.

## Comparativa con modelos similares
No se han publicado comparativas directas con otros drafters para Qwen3-14B en la información disponible. Los únicos puntos de referencia documentados son internos al propio repositorio: el drafter BF16 del que fue convertido (1,208x más lento que esta versión EXL3 y con mayor memoria pico) y la decodificación plana de Qwen3-14B EXL3 (127,17 tok/s frente a 171,34 tok/s). No se dispone de datos sobre otros drafters DFlash-2, EAGLE, Medusa o variantes equivalentes para Qwen3-14B en ExLlamaV3.

## Limitaciones y advertencias
- Este repositorio no es un modelo generativo independiente: no debe usarse para generar texto sin Qwen3-14B como target, y la calidad final depende por completo del modelo objetivo.
- El autor advierte de que la salida puede diferir de la decodificación plana del mismo target. En la prueba publicada, 16 de 160 filas greedy del drafter EXL3 diferían de la decodificación plana, y la aceptación se hizo bajo una regla relativa frente al drafter BF16, no bajo un test de exactitud estricta.
- Solo validado con un build concreto del target: `async0x42/Qwen3-14B-exl3_4.0bpw` en rama `main`. Otros builds de Qwen3-14B EXL3 no han sido probados.
- Requiere ExLlamaV3 1.7.6 o superior con soporte nativo DFlash-2; no funciona en versiones anteriores ni en otros motores (llama.cpp, vLLM, TGI, Ollama).
- Rendimiento dependiente del caso de uso: pensado para decodificación single-user; en serving batched el speedup puede desaparecer o ser negativo.
- El benchmark se midió con greedy (top-k 1) y 80 prompts de IFEval; no hay datos para sampling con temperatura alta, prompts largos ni contextos de más de 4096 tokens.
- Licencia apache-2.0, permisiva para uso comercial, pero el usuario debe cumplir también la licencia del modelo target (Qwen3-14B es Apache-2.0).
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, por lo que la validación por la comunidad es prácticamente inexistente: conviene reproducir las mediciones antes de desplegarlo en producción.
- Riesgo de alucinación: no aplica directamente como modelo generativo, pero las diferencias de salida frente a la decodificación plana implican que la salida del sistema puede variar respecto a la decodificación determinista sin drafter.
- Idioma: el artefacto declara solo inglés; aunque el target soporta más idiomas, no hay datos de aceptación del drafter fuera del inglés.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-EXL3
- Modelo base (target): https://huggingface.co/Qwen/Qwen3-14B
- Build EXL3 de Qwen3-14B usado en las mediciones (rama `main`): https://huggingface.co/async0x42/Qwen3-14B-exl3_4.0bpw/tree/main
- Documento de datos de la release: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-EXL3/resolve/main/oneiron-release.json
- Repositorio ExLlamaV3 (v1.7.6 o superior, `examples/chat.py`, `requirements_examples.txt`): no se proporciona URL en la información disponible.
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Paper de Qwen3 sobre el que se basa el target: no disponible en la información proporcionada.
