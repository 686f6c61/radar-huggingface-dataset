# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-SafeRL de Qwen, adaptada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent. El modelo base es una version alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo (RL) usando una senal de recompensa derivada de Qwen3Guard-Gen para mejorar la robustez frente a peticiones daninas. Esta variante concreta aplica cuantizacion de bloque de coma flotante (block floating point, BFP) en formato bfloat4_b sobre las capas del decodificador, manteniendo el resto en bf16.

El modelo conserva la arquitectura transformer densa del Qwen3-4B original, con 4.411.424.256 parametros totales, y esta disenado para inferencia de generacion de texto en hardware Tenstorrent mediante la libreria tt-metal y el backend ttnn. La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un LLM de 4B en silicio no-GPU con perdida de calidad medida y documentada (KL medio de 0.067 frente a bf16 en el formato BFP4), lo que interesa a quienes evaluan alternativas de hardware para inferencia en produccion.

El repositorio incluye cuatro variantes de pesos (BFP4 y BFP8, cada una en formato de rejilla y empaquetado en tiles Tensix), con tamanos que van de 2.822 GB a 5.428 GB. La licencia es Apache 2.0, heredada del modelo original, y los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), cuantizado con block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en decodificador; resto en bf16 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es una version de Qwen3-4B alineada en seguridad mediante aprendizaje por refuerzo, con una senal de recompensa proporcionada por Qwen3Guard-Gen. Esta variante de Xylolabs no reentrena el modelo, sino que cuantiza los pesos del decodificador a formatos de bloque de coma flotante propios del hardware Tensix: bfloat4_b para la variante BFP4 y bfloat8_b para la BFP8. El resto de componentes permanece en bf16. La cuantizacion se realiza con la herramienta tensix-bfp-gptq v0.1.0, que genera tanto la representacion en rejilla como una version empaquetada en tiles Tensix.

La perdida de calidad se documenta mediante divergencia KL frente a bf16, calculada sobre 16.240 posiciones evaluadas con textos en ingles y coreano, tanto en bruto como en formato chat, en cuatro fragmentos de cada uno. El KL medio es de 0.067215654 para BFP4 y de 0.001148298 para BFP8, lo que indica que la variante de 8 bits es practicamente indistinguible del modelo en bf16 en esas metricas, mientras que la de 4 bits introduce una desviacion medible pero acotada. Los pesos empaquetados son identicos a los de la carpeta en rejilla salvo el signo del cero (-0.0 se carga como +0.0), por lo que las cifras de precision se aplican a ambas variantes.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento de un solo turno y multi-turno, con soporte de plantilla de chat y modo thinking desactivable mediante `enable_thinking=False`.
- Alineacion en seguridad reforzada mediante RL con recompensa de Qwen3Guard-Gen, orientada a reducir respuestas daninas.
- Inferencia en hardware Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` y `ttnn.bfloat8_b`.
- Compatibilidad con Transformers 5.23.0 y PyTorch para ejecucion en GPU/CPU con los pesos en rejilla.
- Soporte de decodificacion greedy y muestreo estandar de la API de `generate`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta pensado para ejecutarse en NPU Tensix mediante tt-metal y ttnn, lo que permite servir generacion de texto sin depender de GPUs NVIDIA. El formato empaquetado en tiles reduce el trabajo de conversion en el arranque.
- Evaluacion de cuantizacion BFP4 frente a BFP8: con KL medidos de 0.067 y 0.0011 respectivamente, un equipo puede decidir que formato usar segun su tolerancia a la perdida de calidad y su presupuesto de memoria (2.822 GB frente a 4.639 GB).
- Generacion de texto en ingles y coreano: el modelo declara ambos idiomas y se evaluo con textos en bruto y chat en las dos lenguas, lo que lo hace adecuado para asistentes bilingues en esos mercados.
- Moderacion y respuestas seguras: al estar alineado con RL sobre Qwen3Guard-Gen, encaja en flujos donde se prioriza evitar contenido danino, como chatbots de atencion al publico con requisitos de seguridad.
- Prototipado en entornos con Transformers: la carpeta en rejilla se carga con `AutoModelForCausalLM` y `dtype="bfloat16"`, lo que permite validar el comportamiento del modelo en GPU antes de portarlo a Tensix.
- Investigacion en cuantizacion de bloque: el repositorio publica scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`), utiles para reproducir el flujo y comparar formatos BFP en otros modelos.
- Inferencia de bajo consumo en el borde: el tamano de 2.822 GB en BFP4 facilita el despliegue en entornos con memoria limitada, siempre que se disponga de hardware Tensix compatible.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| KL medio frente a bf16 | 0.067215654 | 0.001148298 |
| Posiciones evaluadas | 16.240 | 16.240 |
| Tamano empaquetado (GB) | 2.822 (rejilla) / 3.612 (packed) | 4.639 (rejilla) / 5.428 (packed) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son las de divergencia KL y tamanos de archivo.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; el repo ocupa 22.8 GB e incluye las cuatro variantes, pero cada carpeta individual pesa entre 2.822 GB y 5.428 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent con tt-metal y ttnn; el ejemplo de la model card usa `ttnn.open_device` y `ttnn.DRAM_MEMORY_CONFIG`.
- GPU: la carpeta en rejilla se puede cargar en GPU con Transformers 5.23.0 y `device_map="auto"`, aunque no se especifican modelos de GPU recomendados.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el peso en BFP4 (2.822 GB) sugiere que podria caber en GPUs con 8 GB o mas, pero no se documenta.
- Opciones de despliegue: Transformers con PyTorch para los pesos en rejilla; tensix-runner (commit 1cd8d64 o posterior) para los pesos empaquetados; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 (este) | 4.411.424.256 | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 168 descargas |
| Qwen/Qwen3-4B-SafeRL (base) | 4B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | bf16 y otras | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje Qwen3-4B porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes. La diferencia clave de esta variante es el formato BFP para Tensix y la perdida de calidad documentada por KL.

## Limitaciones y advertencias

- La model card upstream esta truncada en la informacion proporcionada; no se detallan sesgos conocidos ni limitaciones especificas del modelo base.
- Riesgo de alucinacion inherente a los modelos de 4B; no se publican evaluaciones de veracidad en la informacion disponible.
- La cuantizacion BFP4 introduce una divergencia KL de 0.067 frente a bf16, superior a la de BFP8 (0.0011); en produccion conviene validar la calidad por tarea antes de adoptar BFP4.
- Los idiomas declarados son solo ingles y coreano; no se garantiza un buen rendimiento en castellano ni en otras lenguas.
- La longitud de contexto no se especifica en la informacion proporcionada, lo que impide planificar casos de uso con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y citar la release original de Qwen.
- El despliegue en Tensix requiere hardware Tenstorrent y versiones concretas de tt-metal/ttnn y tensix-runner (1cd8d64 o posterior); no es un modelo ejecutable en cualquier entorno sin conversion.
- El repositorio mezcla varias variantes de pesos; descargar la carpeta correcta es critico para evitar cargar formatos incompatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-SafeRL/blob/1b95ccb88cabaf284ffb6968719c40ae6cd4085b/README.md
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
