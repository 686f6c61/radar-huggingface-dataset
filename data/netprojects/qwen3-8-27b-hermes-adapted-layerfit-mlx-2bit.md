# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit

## Resumen
Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptación del Qwen3.8-27B de Alibaba pensada para su uso como agente Hermes. Publicada por netprojects (Paris Michalas, NetProjects), la versión ocupa 9,1 GB en disco y está diseñada específicamente para Macs con 16 GB de memoria unificada y chips Apple Silicon.

La particularidad técnica es LayerFit, un esquema de cuantización de precisión mixta por capas en el que el presupuesto de bits se reparte de forma no uniforme entre los bloques MLP, atención, atención lineal, embeddings y cabeza de salida. Según el autor, con el mismo tamaño en disco un 2-bit estándar logra un 68,3 % de coincidencia top-1 con el bf16 frente al 76,4 % de LayerFit 2-bit, con un error KL de 0,3717 (un 46 % menor).

Es relevante porque permite ejecutar en local un modelo de 27B con ventana de contexto de 262K en hardware de consumo Apple, aunque a costa de sacrificar la torre de visión y la cabeza MTP. El modelo es solo de texto y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B (incluye bloques de atención lineal, según la receta LayerFit) |
| Parametros totales | 27,0 B nominales (según nomenclatura del ID); recuento exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | 2 bits, precisión mixta por capas (LayerFit); receta en `layerfit-recipe.json` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (consumible por mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento
El modelo subyacente es una adaptación de Qwen3.8-27B realizada por harness-hub para el agente Hermes; sobre esa base, netprojects aplica una búsqueda por capas que mide la degradación de cada componente (bloques MLP, atención, atención lineal, embeddings y cabeza de salida) al reducir la precisión y reparte los bits disponibles donde el impacto es menor. La receta se calculó sobre la base Qwen3.8-27B y se volvió a validar sobre esta variante hermes-adapted; los detalles exactos de asignación de bits por capa están en `layerfit-recipe.json` dentro del repositorio.

No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO para el modelo base. Esta versión elimina la torre de visión (construcción solo de texto) y omite la cabeza MTP, que según el autor no aporta beneficio en 2 bits.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de contexto de 262K tokens.
- Razonamiento matemático básico aritmético orientado a problemas tipo GSM8K (43/50 con modo thinking desactivado).
- Generación de código y ejecución de llamadas a herramientas (tool calling): la tarjeta reporta 2/3 en la categoría "tool call and coding".
- Modo thinking: la tarjeta reporta 2/2 en la categoría "thinking".
- Integración como agente: base adaptada para el framework Hermes, orientada a flujos multi-paso.
- Capacidades multilingües: no disponibles a nivel de idioma; el arnés de evaluación menciona pasajes en inglés, otros idiomas, código, tool calls y matemáticas, pero no se detallan idiomas concretos.
- Solo texto: sin visión, audio ni capacidades multimodales en esta versión.

## Casos de uso
- Asistente local en Mac de 16 GB: el peso de 9,1 GB deja margen para macOS y prompts largos, permitiendo conversaciones locales sin enviar datos a servicios externos.
- Agente de código en local: soporta tool calling, por lo que puede utilizarse como orquestador en entornos de edición asistida sobre proyectos personales que no requieren latencia de servidor.
- Procesamiento de documentación extensa: la ventana de 262K tokens permite cargar manuales, artículos o expedientes completos para resumen y pregunta-respuesta sin fragmentación agresiva.
- Prototipado de agentes Hermes: al estar adaptado al framework Hermes, sirve para desarrollar y depurar cadenas de agentes en local antes de migrar a versiones de mayor precisión.
- Automatización personal de razonamiento numérico ligero: la evaluación GSM8K-50 con 43/50 indica utilidad razonable para cálculo aplicado y comprobación de operaciones en scripts personales.
- Investigación en cuantización: comparar comportamiento de LayerFit 2-bit frente a 2-bit estándar y a las variantes de 3/4/6/8 bits del mismo autor para estudiar degradación por capa.
- Evaluación offline de modelos en portátil: útil para demos o estudios comparativos sin acceso a GPU NVIDIA ni a servicios en la nube.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K-50, modo thinking desactivado | 43/50 | Arnés interno de NetProjects |
| Tool call y coding | 2/3 (pass) | Arnés interno |
| Thinking | 2/2 (pass) | Arnés interno |
| Coincidencia top-1 con bf16 (2-bit estándar) | 68,3 % | KL 0,6856 |
| Coincidencia top-1 con bf16 (LayerFit 2-bit) | 76,4 % | KL 0,3717 (46 % menos error) |

Los valores proceden de la model card del autor; no se han publicado resultados de benchmarks externos adicionales (MMLU, HumanEval, etc.) en la información disponible. Los benchmarks del modelo base pueden consultarse en la tarjeta de harness-hub/Qwen3.8-27B-hermes-adapted.

## Requisitos de hardware
- VRAM/memoria unificada: aproximadamente 9,1 GB para pesos; el autor indica que está pensado para Macs de 16 GB dejando margen para macOS y prompt largo.
- Hardware recomendado: Apple Silicon con 16 GB (esta versión); otras variantes sugeridas por el autor: 2,5-bit (11,5 GB) para 16 GB en modo stretch, 3-bit (13,1 GB) para 24 GB, 4-bit (16,5 GB) para 32 GB, y 6-bit/8-bit para 48 GB o más.
- GPU NVIDIA compatibles: no aplica directamente al formato MLX; se requiere Apple Silicon para inferencia con `mlx-lm`.
- Ajuste de memoria opcional: `sudo sysctl iogpu.wired_limit_mb=12800` (efectivo hasta reinicio) para ampliar el uso de GPU en modo stretch con prompts de pocos miles de tokens.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Notas | Licencia |
|---|---|---|---|---|---|
| netprojects Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit | LayerFit 2-bit, solo texto | 9,1 GB | 262K | Foco en Mac 16 GB | Apache-2.0 |
| netprojects Qwen3.8-27B-hermes-adapted MLX 4-bit | 4-bit MLX | 16,5 GB | 262K | Para 32 GB | Apache-2.0 |
| netprojects Qwen3.8-27B-hermes-adapted MLX 6/8-bit | 6/8-bit MLX | no disponible | 262K | Para 48 GB o más | Apache-2.0 |
| Qwen3.8-27B-hermes-adapted (base, bf16) | bf16 | no disponible | 262K | Modelo de referencia | Apache-2.0 |

Los otros formatos disponibles para modelos comparables en cuantización GGUF (llama.cpp, Ollama) no se detallan en la información proporcionada.

## Limitaciones y advertencias
- Cuantización 2-bit: la coincidencia top-1 con bf16 es del 76,4 %, lo que implica degradación significativa respecto al modelo en precisión completa.
- Solo texto: sin torre de visión, no apta para tareas multimodal.
- Sin cabeza MTP: no se dispone de decodificación especulativa multí-token en esta versión.
- Idiomas soportados no declarados: no se garantiza comportamiento multilingüe consistente; la evaluación del autor menciona inglés y "otros idiomas" sin especificarlos.
- Exclusiones de la evaluación: los benchmarks reportados son de arnés interno con muestras pequeñas (GSM8K-50, 3 pruebas de tool/coding y 2 de thinking); no sustituyen evaluaciones completas.
- Rendimiento en Macs de 16 GB: aunque cabe en disco y memoria, el uso de contexto largo puede agotar la memoria y requerir ajustes (`iogpu.wired_limit_mb`) o reducir el tamaño de prompt.
- Licencia Apache-2.0: permite uso comercial con atribución; no afiliada a Alibaba Cloud, al equipo Qwen ni a harness-hub, según el aviso del autor.
- Marcas: LayerFit es una marca registrada de NetProjects; la receta de asignación de bits está publicada en `layerfit-recipe.json`, no descrita en la tarjeta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Variantes 6-bit y 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit y https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
