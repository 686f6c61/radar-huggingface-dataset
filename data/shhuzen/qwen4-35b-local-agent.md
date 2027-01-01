# shhuzen/qwen4-35b-local-agent

## Resumen

Qwen4-35B-A3B es un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, según se desprende de la información publicada en el repositorio de Hugging Face `shhuzen/qwen4-35b-local-agent`. El autor del repositorio (shhuzen) no es el desarrollador original del modelo: la ficha publicada documenta una configuración personalizada y cuantizada del modelo para ejecutarlo como agente local en una GPU de consumo con 6 GB de VRAM (NVIDIA GTX 1660 Super).

El interés de esta publicación reside en que demuestra que un modelo MoE de 35B puede ejecutarse en hardware muy limitado mediante cuantización agresiva (IQ3_S / IQ4_XS), volcado de capas expertas en RAM del sistema y un motor de inferencia específico (RustingStrata con soporte CUDA). El autor reporta métricas concretas de generación (61,2 tok/s), prefill y recuperación de información (needle recall) en contextos de hasta 98K tokens, así como resultados de suites de evaluación propias orientadas a tareas de agente.

La publicación es relevante ahora porque ilustra una tendencia práctica en IA open source: adaptar modelos MoE grandes a entornos de consumo mediante cuantización dinámica, LoRA específicos y motores optimizados, en lugar de recurrir exclusivamente a GPUs de datacenter. No obstante, la información disponible es limitada: el repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, por lo que los datos provienen únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer (detalles internos no disponibles) |
| Parametros totales | 35B (según denominación del autor) |
| Parametros activos | 3B |
| Longitud de contexto | 114.688 tokens (configuración reportada por el autor); 100K/98K en pruebas prácticas |
| Tipos de cuantizacion | IQ3_S, IQ4_XS (Unsloth Dynamic v3.5 UD-IQ3_S y UD-IQ4_XS) |
| Idiomas soportados | No disponible (se menciona un LoRA de corrección para ruso, `ru-fix.gguf`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (según las referencias a `ru-fix.gguf` y cuantizaciones GGUF) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts con 35B de parámetros totales y 3B activos por token, lo que permite que el coste computacional por token sea comparable al de un modelo denso de ~3B mientras se dispone de la capacidad representacional de 35B. El autor indica que 39 de las 40 capas MoE residen en memoria DDR5 cuando el modelo se ejecuta con la GPU de 6 GB, de modo que la RAM del sistema marca el techo de rendimiento; con RAM DDR4 el rendimiento sería notablemente inferior. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

La publicación no describe el entrenamiento del modelo base, sino la adaptación local: cuantización UD-IQ3_S (Unsloth Dynamic v3.5), un LoRA de corrección de ruso (`ru-fix.gguf`) y un LoRA ajustado a formato Hermes (`hermes-adapted-lora-F16`). El autor reporta que la variante "SC117 Abliterated" incorpora una modificación de tipo abliteration (eliminación de direcciones de rechazo) y que esta combinación reduce las negativas del modelo en tareas de agente (sin las 5/8 negativas observadas en QUASAR-QAT). También menciona el uso de decodificación especulativa con MTP (Multi-Token Prediction) con `draftMax 3`, que en sus pruebas manuales aportó un incremento del 65% frente a MTP desactivado. El motor empleado, RustingStrata 1.9.4, utiliza una atención rápida denominada QSA, activada por variables de entorno, y caché KV cuantizada en Q4.

## Capacidades

- Generación de texto en el marco de tareas de agente local, con ejecución en hardware de consumo (6 GB de VRAM más RAM del sistema).
- Razonamiento multi-paso y ejecución de tareas de agente: el autor reporta 17/18 aciertos en su suite `dev20` y 43/49 en `owner50` (87,8%), con 3,7 minutos por tarea.
- Recuperación de información en contexto largo (needle recall): 3/3 en profundidades de 15K, 40K y 98K tokens.
- Soporte de contexto extenso: hasta 114.688 tokens según la configuración del motor, con 98K mantenidos de forma estable en las pruebas del autor.
- Capacidades multilingües: no disponibles de forma explícita; se documenta un LoRA específico para ruso, lo que sugiere soporte para inglés y ruso al menos.
- Decodificación especulativa mediante MTP (3 tokens de borrador) y atención rápida QSA en el motor RustingStrata.
- Modo "uncensored" (abliterated): el autor indica ausencia de negativas en tareas de agente, frente a 5/8 negativas en la variante QUASAR-QAT.
- No se documentan capacidades de visión, audio, tool calling explícito ni function calling en la información disponible.

## Casos de uso

- Agente local en PC de consumo: ejecución de un modelo de 35B MoE en una GPU de 6 GB (GTX 1660 Super) con 32 GB de RAM DDR5, manteniendo capas expertas en RAM y caché KV en GPU. Adecuado para quienes quieren un agente local sin GPU de datacenter, aunque con el límite de rendimiento impuesto por la RAM.
- Automatización de tareas de agente de larga duración: la suite `owner50` del autor reporta 43/49 tareas completadas con 3,7 minutos por tarea y sin fugas de memoria, lo que apunta a su uso en flujos de trabajo de agente con múltiples pasos.
- Recuperación sobre documentos extensos: con 98K tokens de contexto estables y needle recall 3/3, permite hacer preguntas sobre documentación técnica, contratos o corpus largos sin fragmentación agresiva.
- Análisis de código y asistencia en desarrollo local: el contexto de 100K y el formato Hermes permiten integrar conversaciones multi-turno con repositorios o ficheros largos en un entorno sin conexión.
- Entornos con requisitos de privacidad: al ejecutarse 100% en local según el autor, el modelo es apto para procesar datos sensibles que no pueden enviarse a APIs externas.
- Evaluación y benchmarking de motores de inferencia: el repositorio documenta comparativas entre motores (RustingStrata 1.8.9 frente a 1.9.4, Vulkan frente a CUDA, distintas configuraciones de KV y MTP), útil como referencia para ajustar despliegues propios.
- Prototipado de agentes en ruso: el LoRA `ru-fix.gguf` está orientado a corregir el comportamiento del modelo en dicho idioma, por lo que puede emplearse en asistentes o agentes que trabajen en ruso.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones propias del autor en su máquina (GTX 1660 Super de 6 GB, Ryzen 5 7500F, 32 GB DDR5-6200, Windows). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla siguiente recoge las métricas reportadas por el autor para la configuración de trabajo (motor RustingStrata 1.9.4, caché KV Q4, contexto 114.688, MTP 3):

| Metrica | Valor reportado |
|---|---|
| Generación (15K, fondo limpio) | 61,2 tok/s |
| Prefill 15K | 527,7 tok/s |
| Prefill 40K | 462,5 tok/s |
| Prefill 98K | 478,1 tok/s |
| Needle recall (15K/40K/98K) | 3/3 |
| Cache hit a 98K | 1,4 s |
| Carga del modelo | ~5 s |
| VRAM en uso | 5.310 MiB |
| Suite `dev20` | 17/18 (94,4%) |
| Suite `owner50` | 43/49 (87,8%), 3,7 min/tarea |
| `real4` | 3/4 |

El autor también documenta perfiles alternativos: un perfil de récord de velocidad con `--kv turbo4-3` alcanza 69,9 tok/s de generación y prefill de 490,6 y 418,1 tok/s a 15K y 40K, pero falla la decodificación a 98K; una versión anterior (30.12, motor 1.8.9) rindió 47,6 tok/s de generación; y una primera medición de Qwen4-35B-A3B (12.12, IQ4_XS, expertos en CPU) rindió 49,1 tok/s de generación con MTP 2 y needle recall 3/3. El autor menciona además posiciones en un leaderboard local-LLM (puesto 18 con 57,5 puntos y 0 negativas para UD-IQ3_S), pero no se enlaza la fuente del ranking en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5.310 MiB en la configuración reportada, con caché KV Q4 en GPU y capas expertas en RAM del sistema. El modelo completo ocupa ~18,5 GB en disco (incluyendo LoRA de ruso y LoRA Hermes).
- GPU recomendadas: el autor lo ejecuta en una NVIDIA GTX 1660 Super de 6 GB con overclock (GDDR6 a 7500 MHz, +500; núcleo a 1860 MHz; límite de 138 W). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en una GTX 1660 Super de 6 GB, siempre que se disponga de RAM del sistema suficiente (32 GB DDR5-6200 en el caso reportado) porque 39 de las 40 capas MoE residen en DDR5.
- Opciones de despliegue: el autor utiliza el motor RustingStrata 1.9.4 (compilación CUDA personalizada `zen4-cuda`) con variables de entorno QSA y MTP. No se documenta el uso de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput reportados: generación de 61,2 tok/s a 15K; prefill de 527,7, 462,5 y 478,1 tok/s a 15K, 40K y 98K respectivamente; carga del modelo en ~5 s; cache hit a 98K en 1,4 s.
- Restricciones observadas: el perfil de máxima velocidad (`--kv turbo4-3`) falla la decodificación a 98K; la compilación Vulkan reduce la generación entre un 26% y un 41%; `--kv-stream` con MTP se ignora; `--kv turbo4-2` no arranca; el motor 1.9.x sin las variables QSA es más lento que 1.8.9 en esta máquina.

## Comparativa con modelos similares

La información disponible compara indirectamente el modelo con otras opciones dentro de la propia model card, sin especificaciones completas:

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B SC117 UD-IQ3_S + RU + Hermes | 35B MoE (3B activos) | 114.688 (configurado) | 61,2 tok/s gen; dev20 17/18 | No disponible | Repo HF con 0 descargas |
| Qwen4-35B-A3B Unbound IQ4_XS | 35B MoE (3B activos) | 100K en pruebas iniciales | 71,6 tok/s gen (pico); dev20 18/18; 0/8 negativas | No disponible | Citado en la card |
| Unbound IQ4_XS (control, mismo perfil) | 35B MoE | No disponible | dev20 12/18 | No disponible | Citado en la card |
| NemoChonk-95B IQ2_XXS | 95B | No disponible | Ranking local puesto 5 (68,83); ~20 tok/s en la GTX 1660 Super | No disponible | Citado en la card |
| Muse-Glimmer-30B UD-Q4_K_M | 30B denso | No disponible | Ranking local puesto 7 (83,56); no cabe en el presupuesto de VRAM del autor | No disponible | Citado en la card |

Los datos de estos modelos comparables provienen de la model card del autor y no se han verificado de forma independiente; las métricas de tok/s dependen del hardware y de la configuración del motor.

## Limitaciones y advertencias

- El repositorio `shhuzen/qwen4-35b-local-agent` tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que indica que los pesos no están disponibles en este repositorio o que es una ficha de documentación. La información proviene únicamente de la model card del autor.
- No se especifica la licencia del modelo ni de los componentes derivados (LoRAs, cuantizaciones). No es posible determinar si el uso comercial está permitido.
- La variante "Abliterated" elimina mecanismos de rechazo, lo que conlleva un mayor riesgo de generar contenido inadecuado o peligroso y de menores garantías de seguridad en producción.
- Los benchmarks reportados (`dev20`, `owner50`, `real4`) son suites propias del autor, no benchmarks estándar, y no son directamente comparables con MMLU, HumanEval o GSM8K.
- El rendimiento depende fuertemente de la velocidad de la RAM del sistema (DDR5-6200 frente a DDR4), del overclock de la GPU y de variables de entorno específicas del motor RustingStrata; la reproducibilidad en otro hardware puede variar considerablemente.
- El contexto máximo de 114.688 tokens solo se sostiene con la configuración concreta de KV Q4 y `STRATA_KV_HOST=all`; otros perfiles documentados (turbo4-3, turbo4-2) fallan o no arrancan en 98K.
- No se documentan sesgos conocidos ni evaluación de idiomas más allá de la mención al ruso; el soporte multilingüe no está verificado.
- No está documentado el soporte de tool calling o function calling estándar, a pesar de que se describe el modelo como "agente local"; las pruebas de agente se basan en suites propias del autor.
- La mención a "Qwen4" no aparece respaldada por un enlace a un modelo oficial Qwen; debe tratarse como una denominación utilizada por el autor del repositorio.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/shhuzen/qwen4-35b-local-agent
- Publicación en X del autor con la primera medición de Qwen4-35B-A3B: https://x.com/shhuzen/status/2131752820634427451
