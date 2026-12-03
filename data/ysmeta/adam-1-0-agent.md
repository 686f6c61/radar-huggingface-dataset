# ysmeta/ADAM-1.0-Agent

## Resumen

ADAM-1.0-Agent es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.6-35B-A3B desarrollado por YSMETA AI LAB, orientado específicamente a tareas de codificación agéntica en terminal. Se trata de la primera entrega de la serie ADAM y constituye el modelo que impulsa EVE, el agente de codificación de la compañía. El modelo parte de una arquitectura MoE híbrida con 35.951.822.704 parámetros totales y aproximadamente 3B activos, con 256 expertos (8 activos por token) y una ventana de contexto de 262.144 tokens.

El ajuste se realizó mediante LoRA con rango 32 sobre 250 módulos (proyecciones de atención, linear-attention y expertos compartidos), posteriormente fusionado en los pesos, de modo que la publicación es un checkpoint completo y sustituible directamente por el modelo base. La innovación principal no reside en la arquitectura (que se hereda íntegra del base, incluido el codificador de visión y la cabeza MTP para decodificación especulativa) sino en el condicionamiento del comportamiento hacia el uso nativo de herramientas, el canal de razonamiento ("thinking") y el trabajo multi-paso en terminal.

Es relevante ahora porque demuestra una estrategia de especialización de bajo coste (LoRA sobre MoE con router congelado) que preserva las capacidades del base mientras reduce la pérdida en tareas agénticas retenidas de 0,5627 a 0,5145 (-8,6%). No obstante, el propio autor advierte que esta métrica no equivale a tasa de éxito en tareas y que los benchmarks estándar (Terminal-Bench, SWE-bench) aún no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + atención, 256 expertos (8 activos), 40 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (aproximadamente 3.000 millones) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo, fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.6-35B-A3B: un transformer de mezcla de expertos con 40 capas que combina 10 capas de atención con 30 capas de Gated DeltaNet (linear attention), 256 expertos enrutados con 8 activos por token y una cabeza MTP (multi-token prediction) para decodificación especulativa. El ajuste fino se aplicó con LoRA de rango 32, alpha 32 y dropout 0,05 sobre 250 módulos: proyecciones `q/k/v/o` de las 10 capas de atención, `in_proj_qkv / in_proj_z / out_proj` de las 30 capas Gated DeltaNet y el MLP del experto compartido en las 40 capas. El router y los 256 expertos enrutados permanecieron congelados deliberadamente, para evitar el fallo clásico del fine-tuning de MoE en el que el router deriva y concentra el tráfico en unos pocos expertos.

El entrenamiento consistió en 1 época con AdamW, learning rate 1e-4, warmup del 5%, decaimiento coseno, clipping de gradiente 1,0 y precisión bf16, con secuencias de hasta 65.536 tokens y checkpointing de gradientes. La pérdida sobre el vocabulario de 248K se calculó en fragmentos de 4.096 tokens para no materializar los logits completos. Se ejecutó en 2 GPU NVIDIA H200 y los pesos resultantes se fusionaron en los shards originales de safetensors, con un cambio relativo medio de pesos de 4,4e-03. No se documenta el volumen total de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se trata de tareas agénticas en formato EVE (system prompt + herramienta `Bash` + tarea).

## Capacidades

- Generación de texto y razonamiento con canal de pensamiento ("thinking") activable o desactivable.
- Codificación y trabajo en terminal: ejecución de comandos mediante una única herramienta `Bash`, con llamadas estructuradas nativas.
- Tool calling / function calling en formato compatible con OpenAI, con parser `qwen3_coder` en vLLM.
- Razonamiento multi-paso y comportamiento agéntico: planificación, inspección de entorno y ejecución secuencial de comandos.
- Capacidades de visión heredadas del base (pipeline `image-text-to-text`, codificador de visión sin modificar).
- Multilingüismo limitado a inglés y coreano; se verificó respuesta correcta en coreano (94 caracteres Hangul) con thinking desactivado.
- Decodificación especulativa mediante la cabeza MTP del modelo base.
- Compatibilidad drop-in con todo el ecosistema que ejecuta Qwen3.6-35B-A3B (tokenizer, chat template y configuración idénticos).

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir una instrucción en lenguaje natural y traducirla a una secuencia de comandos `Bash` (por ejemplo, `apt-get update && apt-get install -y git openssh-server nginx openssl`), inspeccionando previamente el entorno con comandos como `ls -la` o `head -20 /app/input.csv`.
- Agente de codificación en pipelines de CI/CD: integrado vía vLLM con tool calling, puede diagnosticar fallos de build, inspeccionar logs y proponer o aplicar correcciones dentro de un contenedor.
- Asistencia en resolución de incidentes: su entrenamiento en "incident work" y su ventana de 262K tokens permiten cargar trazas extensas, ficheros de configuración y logs de sistema en un mismo contexto para correlacionar errores.
- Automatización de tareas de mantenimiento de repositorios: clonado, instalación de dependencias, ejecución de tests y análisis de resultados, todo mediante la herramienta `Bash` en un bucle agéntico.
- Procesamiento de documentación técnica con imágenes: gracias al codificador de visión heredado, puede interpretar capturas de terminal, diagramas de arquitectura o tablas escaneadas junto con texto.
- Atención a desarrolladores en coreano e inglés: útil para equipos bilingües que necesitan explicaciones o comandos en coreano manteniendo la precisión técnica en inglés.
- Evaluación y prototipado de agentes: al ser un checkpoint completo compatible con el base, sirve como referencia para comparar comportamiento agéntico antes y después de un ajuste LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, Terminal-Bench, SWE-bench) en la información disponible. El autor indica explícitamente que las tasas de éxito en Terminal-Bench y SWE-bench no se han medido todavía.

Los únicos datos cuantitativos publicados son la pérdida retenida y comprobaciones funcionales:

| Metrica | Antes | Paso 38/76 | Despues (paso 76) | Cambio |
|---|---|---|---|---|
| Pérdida retenida (media por token supervisado) | 0,5627 | 0,5183 | 0,5145 | -8,6% |
| Perplejidad | 1,755 | 1,679 | 1,673 | -4,7% |

| Comprobacion funcional | Resultado |
|---|---|
| Formato de respuesta compatible con OpenAI (17 comprobaciones) | 17/17 superadas |
| Primera acción en tareas agénticas no vistas (límite 4.096 tokens) | 3/4 con llamada `Bash` bien formada |
| Primera acción con límite ampliado a 16.384 tokens | 3/4 (idéntico al modelo base; la tarea 3 no se completa ni en el base) |
| Respuesta en coreano (thinking off) | Superada (94 caracteres Hangul) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 72 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB por GPU o sharding multi-GPU.
- GPU recomendadas: NVIDIA H200 (usadas en entrenamiento), H100 (80 GB), A100 (80 GB). Para bf16 en una sola GPU se necesita una H100/H200 de 80 GB o configuraciones tensor-parallel.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bf16; requeriría cuantización agresiva (no documentada oficialmente) y aun así el tamaño de 35B dificulta su ajuste en 24 GB.
- Opciones de despliegue: vLLM es la opción documentada, con los flags `--reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder --max-model-len 262144`. Al ser compatible con el base, también debería funcionar en TGI y llama.cpp (con conversión a GGUF), aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles. El modelo base emplea decodificación especulativa vía cabeza MTP, lo que en principio mejora el throughput, pero no se publican cifras para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ADAM-1.0-Agent | 35,95B totales / ~3B activos | 262K | Apache-2.0 | Agéntico en terminal, tool calling | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | 262K | Apache-2.0 | Propósito general, multimodal | Hugging Face |
| Alternativas comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa y fiable es con su propio modelo base: ADAM-1.0-Agent comparte arquitectura, tokenizer y chat template, y difiere únicamente en el ajuste de comportamiento hacia el trabajo en terminal, con una pérdida retenida un 8,6% menor en tareas agénticas. No se dispone de datos para comparar con otros modelos agénticos de la competencia.

## Limitaciones y advertencias

- El modelo está ajustado para trabajar en terminal mediante una única herramienta `Bash`; cuando el entorno ofrece herramientas de fichero dedicadas, puede seguir recurriendo a `Bash` por inercia del entrenamiento.
- El fine-tuning moldea el comportamiento pero no añade conocimiento más allá del modelo base; los hechos y capacidades de razonamiento son los de Qwen3.6-35B-A3B.
- Las secuencias de entrenamiento se limitaron a 65.536 tokens; el comportamiento en contextos más largos (hasta 262K) proviene del base y no está validado específicamente para tareas agénticas.
- La pérdida retenida menor no implica mayor tasa de éxito en tareas: los benchmarks Terminal-Bench y SWE-bench no se han medido.
- Idiomas soportados limitados a inglés y coreano; no se garantiza un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinación inherente al modelo base, especialmente en comandos de terminal inventados o rutas inexistentes; requiere validación en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.6-35B-A3B enlazados en la model card.
- El modelo tiene un volumen de adopción muy bajo (38 descargas, 0 likes en el momento de la consulta), por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ysmeta/ADAM-1.0-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
