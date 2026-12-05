# Outlier-Ai/gemma-3-4b-it-MLX-4bit

## Resumen

`Outlier-Ai/gemma-3-4b-it-MLX-4bit` es una conversion cuantizada a 4 bits en formato MLX del modelo `google/gemma-3-4b-it` de Google DeepMind, publicada por el equipo de Outlier (la empresa detrás de la app macOS Outlier para inferencia local). No es un modelo nuevo ni un fine-tune: es una reempaquetado de pesos orientado a ejecutar Gemma 3 4B Instruct de forma nativa sobre Apple Silicon mediante el framework MLX, con el objetivo de reducir el peso en disco y la memoria unificada necesaria para inferencia en Mac.

El modelo base Gemma 3 4B es un transformer decoder-only de aproximadamente 3.880 millones de parámetros (dato real de los safetensors del repo), con ventana de contexto de 128.000 tokens y capacidades multimodales (texto e imagen) según la familia Gemma 3. Esta conversión concreta conserva la licencia Gemma original y el pipeline de text-generation, y está pensada para despliegue en local, sin nube ni claves de API.

Su relevancia práctica es acotada pero clara: permite ejecutar un modelo instructivo de 4B con soporte de tool calling y multilingüe (14 idiomas europeos) en portátiles y equipos de escritorio Mac con memoria unificada modesta, a cambio de una pérdida de precisión derivada de la cuantización a 4 bits. El repo ocupa 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos convertidos a MLX |
| Parametros totales | 3.880.263.168 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (no verificado en esta conversion) |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repo) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 4B Instruct: un transformer decoder-only denso con atencion por ventanas deslizantes y atencion global intercalada, disenado por Google DeepMind. El modelo base fue entrenado por Google con datos multimodales (texto e imagen) y posteriormente alineado mediante tecnicas de instruccion y preferencias; los detalles exactos de volumen de tokens, composicion del dataset y pipeline de RLHF/DPO no se especifican en la informacion disponible de esta conversion.

Esta publicacion concreta no aporta entrenamiento adicional: es una cuantizacion post-entrenamiento a 4 bits realizada con las herramientas de MLX (presumiblemente `mlx_lm.convert`), que reduce los pesos de punto flotante a enteros de 4 bits con escalas por grupo. El resultado se carga con `mlx-lm` y se ejecuta sobre la GPU integrada de los chips Apple Silicon (M1, M2, M3, M4) mediante Metal. La model card no documenta la tecnica exacta de cuantizacion (group size, simetria, calibracion) ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct.
- Razonamiento basico y respuesta a preguntas generales.
- Generacion de codigo y matematicas a nivel de modelo de 4B (sin garantias de precision en tareas complejas).
- Soporte de tool calling / function calling (etiquetado explicitamente en el repo).
- Capacidades multilingues en 14 idiomas europeos (incluido el espanol).
- Capacidad multimodal de vision heredada del modelo base Gemma 3 (no confirmada en esta conversion MLX).
- Ejecucion 100% local y offline, sin telemetria ni API keys.
- Integracion con el ecosistema `mlx-lm` para scripts y pipelines.

## Casos de uso

- Asistente personal offline en macOS: ejecutar el modelo con `mlx-lm` o la app Outlier para responder consultas sin enviar datos a la nube, aprovechando que el repo pesa 2,2 GB y cabe en memoria unificada de 8-16 GB.
- Prototipado de agentes con tool calling en local: usar el soporte de function calling para conectar el modelo a APIs locales (ficheros, calendario, shell) en un Mac de desarrollo antes de mover el agente a produccion.
- Generacion de codigo asistida en el editor: integracion via `mlx-lm` en flujos de autocompletado o explicacion de fragmentos, adecuada para tareas acotadas por el tamano del modelo.
- Traduccion y redaccion multilingue: cubre espanol, aleman, frances, italiano, portugues y otros diez idiomas, util para equipos que trabajan con documentacion en varias lenguas europeas.
- Procesamiento de documentos largos: con la ventana de contexto de 128k del modelo base, permite resumir o extraer informacion de contratos, informes o transcripciones extensas (sujeto a la memoria disponible en el Mac).
- Educacion e investigacion: entorno reproducible y ligero para experimentar con cuantizacion 4-bit, comparar calidad frente al modelo en bf16 y medir latencia en Apple Silicon.
- Chatbot de atencion al cliente en prototipos: valido para demos internas y pruebas de concepto, no recomendado como backend de produccion de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Outlier indica explicitamente que las cifras mencionadas alli provienen de experimentos internos y no de tests de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas para esta conversion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 2,5-3,5 GB para pesos 4-bit mas overhead de KV cache; con contexto largo la cache crece de forma proporcional.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4) con Metal; el repo lista explicitamente MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo: si, en Mac con 8 GB de memoria unificada o superior; no esta pensado para GPUs NVIDIA/AMD (formato MLX).
- Opciones de despliegue: `mlx-lm` (CLI y API Python), app Outlier para macOS (`brew install --cask outlier-host/tap/outlier`). No compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | 3,88B | 128k (base) | MLX safetensors 4-bit | gemma | Hugging Face, 134 descargas |
| google/gemma-3-4b-it | 3,88B | 128k | safetensors bf16 | gemma | Hugging Face (oficial) |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | ~4B | no disponible | MLX 4-bit | no disponible | Hugging Face |
| Outlier-Ai/gemma-3-27b-it-MLX-4bit | ~27B | 128k (base) | MLX 4-bit | gemma | Hugging Face |

La comparativa directa mas relevante es con el modelo base en bf16: misma arquitectura y capacidades, pero mayor huella de memoria y sin optimizacion para Apple Silicon. Frente a la variante de 27B del mismo autor, esta version sacrifica calidad por velocidad y menor requisito de memoria. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base en tareas de razonamiento, matematicas y codigo; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a un modelo de 4B: no es fiable como fuente de verdad sin verificacion externa.
- La ventana de contexto de 128k pertenece al modelo base; su usabilidad real en esta conversion depende de la memoria unificada del Mac y no esta verificada en la model card.
- La capacidad de vision del modelo base no aparece confirmada para esta conversion MLX; conviene validarla antes de usarla.
- Licencia Gemma: impone condiciones de uso (terminos de uso de Gemma) que deben revisarse antes de un despliegue comercial; no es una licencia permisiva tipo Apache 2.0.
- La model card incluye promocion comercial de la app Outlier y enlaces con parametros UTM; las cifras citadas alli son de experimentos internos, no de tests de release.
- Solo funciona en el ecosistema MLX/Apple Silicon; no es portable a CUDA sin reconversion.
- Modelo con muy poca traccion (134 descargas, 1 like) y sin comunidad consolidada; el soporte depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- App Outlier: https://outlier.host/
- Otras conversiones del autor:
  - https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
