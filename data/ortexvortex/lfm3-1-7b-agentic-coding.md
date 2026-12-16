# ortexvortex/LFM3-1.7B-Agentic-Coding

## Resumen
LFM3-1.7B-Agentic-Coding es un ajuste fino de parametros completos (full-parameter fine-tune) de LiquidAI/LFM3-1.7B, un modelo de 1,73 mil millones de parametros desarrollado originalmente por Liquid AI con arquitectura Liquid. El checkpoint, publicado por el usuario ortexvortex, esta especializado en codigo agentico multi-turno dentro de arneses tipo OpenCode: leer ficheros, buscar con grep, editar codigo, ejecutar pytest e iterar sobre fallos de test.

El entrenamiento se realizo sobre el dataset ortexvortex/Qwen4Max-Hy4Flash-Distill, compuesto por 8.529 trayectorias de codigo agentico multi-turno verificadas con suites de test, generadas por Hy4 Flash y Qwen4 Max sobre 54 repositorios Python. El resultado final es una mezcla lineal 50/50 de pesos (Model Soup) de dos checkpoints SFT complementarios.

Su relevancia radica en que demuestra que un modelo de 1,7B puede pasar de un 15% a un 60% de tasa de exito en una tarea agentica real (benchmark retenido de 40 tareas sobre 5 repositorios no vistos), lo que lo hace candidato para despliegue en entornos de borde o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3, segun tags y ficheros modeling_lfm3.py / lfm3_conv.py) |
| Parametros totales | 1,73B (1.73B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (segun configuracion de evaluacion y entrenamiento hasta 81.920) |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en HF) |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, de la familia LFM3 de Liquid AI, con ficheros de modelado propios (modeling_lfm3.py, configuration_lfm3.py, lfm3_conv.py) que sugieren una arquitectura hibrida con componentes convolucionales propios de la linea Liquid. El ajuste es de parametros completos, no LoRA.

El entrenamiento se estructura en dos ramas SFT sobre el dataset Qwen4Max-Hy4Flash-Distill (8.529 trayectorias verificadas con tests, 54 repositorios Python):

- run3: SFT progresivo en 3 etapas (run1 -> run2 -> run3) con 3.447 trayectorias unicas, max_len = 40.960, entropia cruzada promediada por tokens sobre todos los turnos del asistente, lr = 7e-6 -> 5e-6 -> 1e-5, 1.013 pasos de optimizador. Resultado: 23/40.
- run4-final: SFT fresco desde el checkpoint base sobre 8.433 trayectorias (98,9% del dataset, ~225M tokens de entrada/epoca), max_len = 81.920, 1,5 epocas (791 pasos), batch fijo de 16 trayectorias, schedule WSD con lr = 1.2e-5, warmup 5%, cooldown coseno al 20% hasta 1.2e-6, weight_decay = 0.01, preserve_thinking = True y perdida normalizada por raiz cuadrada de la longitud. Resultado: 21/40.

El checkpoint final (run34-merge) es una media lineal 50/50 en FP32 de run3 y run4-final, exportada a BF16, que alcanza 24/40 y mejora a ambos progenitores, especialmente en tareas multi-fichero (6/11).

## Capacidades
- Generacion de texto y razonamiento orientado a tareas de codigo.
- Codigo agentico multi-turno: lectura de ficheros, busqueda con grep, edicion y ejecucion de tests (pytest).
- Soporte de tool calling mediante el formato XML nativo de LFM3 definido en chat_template.jinja.
- Razonamiento multi-paso con modo thinking (etiquetas think, activable con enable_thinking=True).
- Iteracion sobre fallos de test y depuracion de bucles muertos (la temperatura 0,6 ayuda a escapar de callejones sin salida).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso
- Reparacion automatica de tests en CI/CD: el modelo puede recibir el fallo de pytest, inspeccionar el repositorio con herramientas y proponer un parche que arregle los tests sin regresiones, integrándose en pipelines de integracion continua como paso previo a la revision humana.
- Agente de codigo en IDE o CLI tipo OpenCode: con 131K de contexto y tool calling XML nativo, puede gestionar sesiones largas de edicion sobre repositorios pequenos y medianos en local.
- Despliegue en borde o portatil: al ser un modelo de 1,7B con GGUF Q8_0 de ~2,0 GB, cabe en GPU de consumo y permite asistencia de codigo sin conexion.
- Automatizacion de tareas de refactorizacion acotadas: renombrado de simbolos, migracion de APIs o actualizacion de dependencias, donde el modelo itera con tests hasta estabilizar.
- Generacion de parches sobre issues de GitHub: dado un issue y el repositorio, el modelo puede reproducir el fallo, localizar el fichero y proponer un cambio verificable con la suite de tests.
- Educacion y evaluacion de agentes: sirve como referencia ligera para investigar tecnicas de destilacion y mezcla de pesos en tareas agenticas, con un benchmark reproducible de 40 tareas.
- Prototipado de asistentes de codigo especializados: base para fine-tunes adicionales en dominios concretos (por ejemplo, frameworks Python especificos) con coste de entrenamiento bajo.

## Benchmarks y rendimiento

Evaluacion con el mismo arnes OpenCode, mismo conjunto de herramientas, cuantizacion Q8_0 en llama.cpp, contexto de 131K por slot y grading con pytest (aprobado = todos los tests fail-to-pass corregidos sin regresiones), sobre 40 tareas retenidas en 5 repositorios no vistos (configobj, croniter, glom, hyperlink, inflect):

| Modelo | Pass | single | test_only | implement | multi | Notas |
|---|---:|---:|---:|---:|---:|---|
| LiquidAI/LFM3-1.7B (stock) | 6/40 | 4/15 | 2/10 | 0/4 | 0/11 | Checkpoint base |
| run1 | 16/40 | 8/15 | 5/10 | 2/4 | 1/11 | 297 ejemplos (2 ep) |
| run2 | 19/40 | 10/15 | 7/10 | 1/4 | 1/11 | +837 ejemplos (1 ep) |
| run3 | 23/40 | 7/15 | 8/10 | 3/4 | 5/11 | +2.313 ejemplos (1 ep, max_len=40.960) |
| run4-final | 21/40 | 10/15 | 6/10 | 2/4 | 3/11 | SFT completo (8.433 ejemplos, max_len=81.920) |
| LFM3-1.7B-Agentic-Coding (run34-merge) | 24/40 | 9/15 | 7/10 | 2/4 | 6/11 | Mezcla lineal 50/50 de run3 + run4-final |
| Hy4 Flash (teacher, referencia) | 39/40 | 14/15 | 10/10 | 4/4 | 11/11 | Cota superior del profesor |

Ajuste de muestreo recomendado por el autor: temperature=0.6, top_p=0.95, sin penalizacion de repeticion agresiva (temperature=0.1 con repeat_penalty=1.1 dio 19/40 frente a 24/40).

## Requisitos de hardware
- VRAM estimada en BF16: ~3,5 GB de pesos mas overhead de atencion y KV cache; con contexto de 131K la KV cache puede dominar el consumo y requerir 8-16 GB o mas segun lote.
- VRAM estimada en GGUF Q8_0 (~2,0 GB): viable en GPU de 4-6 GB para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4090 para contextos largos; A100/H100 solo si se necesita throughput alto o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o superiores con Q8_0 y contexto moderado; en BF16 conviene 8 GB o mas.
- Opciones de despliegue: transformers (>= 5.12.1, trust_remote_code=True), vLLM, SGLang, llama.cpp (llama-server con -c 131072), Ollama y LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass (benchmark retenido) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LFM3-1.7B-Agentic-Coding | 1,73B | 131K | 24/40 (60%) | lfm1.0 | HF (safetensors + GGUF Q8_0) |
| LiquidAI/LFM3-1.7B (stock) | 1,73B | 131K (segun evaluacion) | 6/40 (15%) | lfm1.0 | HF |
| Hy4 Flash (teacher) | no disponible | no disponible | 39/40 (97,5%) | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria fuera del benchmark del autor.

## Limitaciones y advertencias
- Entrenado exclusivamente en trayectorias de codigo agentico Python; el rendimiento fuera de ese dominio o en otros lenguajes no esta documentado.
- Solo soporta ingles; el uso en castellano puede degradar la calidad.
- Riesgo de alucinacion en APIs, nombres de ficheros o comandos no presentes en el repositorio; conviene validar con tests.
- La tasa de exito es del 60% en el benchmark retenido, lejos del profesor (97,5%); no es adecuado para automatizacion sin supervision en produccion.
- La licencia lfm1.0 ("other") impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva estandar.
- Requiere trust_remote_code=True y transformers >= 5.12.1 por el codigo personalizado de la arquitectura Liquid.
- El ajuste esta orientado a arneses tipo OpenCode con formato XML de tool calling; otros arneses pueden requerir adaptacion del chat template.
- La mezcla de pesos es una tecnica empirica; los resultados pueden no transferirse a otros benchmarks.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ortexvortex/LFM3-1.7B-Agentic-Coding
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/ortexvortex/Qwen4Max-Hy4Flash-Distill
- GGUF Q8_0: https://huggingface.co/ortexvortex/LFM3-1.7B-Agentic-Coding/blob/main/gguf/LFM3-1.7B-Agentic-Coding-Q8_0.gguf
- OpenCode: https://opencode.ai
