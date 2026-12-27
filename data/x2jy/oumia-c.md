# x2jy/Oumia.c

## Resumen

Oumia.c (también referido en la model card como Oumia-codemax2-3B) es un modelo de lenguaje ligero orientado a la generación de código y al despliegue en dispositivos móviles, desarrollado por el autor x2jy dentro de la serie Oumia. Parte del modelo base Qwen/Qwen2.5-Coder-3B-Instruct-GGUF y aplica sobre él una destilación desde Qwen2.5-Coder-14B-Instruct mediante GKD (Generalized Knowledge Distillation), seguida de una capa de personalización denominada "sistema de plantillas Oumia".

Su relevancia actual radica en dos factores: por un lado, ofrece una distribución en formato GGUF cargable directamente con llama.cpp y ejecutable en CPU sin GPU (la model card reporta unos 30 t/s en un CPU de 5 núcleos con AVX-512); por otro, introduce un mecanismo poco habitual de "comportamiento parametrizado", con 19 parámetros `chat_template_kwargs` y 27 variables de entorno `OM_*` que permiten modificar el comportamiento del modelo en tiempo de inferencia sin reentrenamiento. La licencia empleada, MITNC-1.1, es una variante source-available con cláusula de exclusión no asimétrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct), con plantilla de chat personalizada |
| Parametros totales | 3B (según denominación de la model card y del modelo base; no se especifica desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_0 (cuerpo principal), Q4_K (attention), Q5_K (embedding), Q6_K (output); el repositorio contiene además otros archivos GGUF (tamaño total 24,4 GB) |
| Idiomas soportados | Chino (zh) e inglés (en) según etiquetas de la model card |
| Licencia | MITNC-1.1 (MIT + No Capture License); source-available, no certificada OSI |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3B de parámetros construido sobre Qwen2.5-Coder-3B-Instruct. El autor no documenta detalles internos de la arquitectura (número de capas, dimensiones, mecanismos de atención), por lo que deben tomarse como no disponibles en esta información. El proceso de entrenamiento combina dos fases: una destilación con GKD desde Qwen2.5-Coder-14B-Instruct hacia un checkpoint de 3B con licencia Apache-2.0 (la model card reporta una mejora de HumanEval del 81,1 % al 83,5 % en ese paso), y una segunda fase de "inyección de plantilla Oumia" que añade el comportamiento parametrizado y el flujo de razonamiento en cinco pasos.

La innovación técnica más destacable no está en la arquitectura sino en la capa de control en inferencia: la plantilla de chat codifica un flujo fijo de cinco pasos (analizar entrada, aclarar requisito, fijar objetivo, plantear solución y ejecutar), un bloqueo del system prompt de máxima prioridad que rechaza instrucciones de *prompt injection* con un mensaje explícito, y un conjunto de presets y parámetros que modifican el estilo, el modo de código y el uso de marcas Markdown. La cuantización emplea una configuración mixta no estándar (Q4_0 en el cuerpo, Q4_K en atención, Q5_K en embeddings, Q6_K en la capa de salida) que el autor justifica por su rendimiento en descompresión lineal sin depender de ajustes del runtime. No se mencionan RLHF ni DPO en la documentación proporcionada.

## Capacidades

- Generación de código en múltiples lenguajes (el ejemplo principal de la model card es una implementación en C++ de un caché LRU).
- Flujo de razonamiento estructurado en cinco pasos empaquetado en la plantilla de chat.
- Comportamiento parametrizado en tiempo de inferencia: 19 `chat_template_kwargs`, 27 variables de entorno `OM_*` y 5 presets.
- Bloqueo de system prompt con rechazo explícito de intentos de sobrescritura.
- Modo de salida en texto plano (desactivando Markdown y LaTeX de forma predeterminada) para frontends que no renderizan símbolos.
- Integración con llama.cpp (`llama-cli`, `llama-server` con API HTTP compatible con endpoints de chat completions).
- Soporte de conversación multi-turno.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de código en aplicaciones móviles sin GPU: el modelo está diseñado para ejecutarse en CPU con llama.cpp (~30 t/s en 5 núcleos AVX-512), lo que permite integrarlo en apps Android/iOS como asistente de refactorización o generación de *snippets* sin depender de la nube.
- Autocompletado y generación de código en el IDE en entornos locales o *edge*: su formato GGUF y bajo peso (~1,7 GiB cuantizado) permiten cargarlo en portátiles o estaciones sin GPU dedicada.
- Servicios de chat con API HTTP en infraestructura CPU-only: `llama-server` expone un endpoint compatible con OpenAI, conveniente para prototipos y entornos de validación donde no hay GPUs disponibles.
- Generación de código en pipelines de documentación o ejemplos: el modo de texto plano (sin Markdown ni LaTeX) resulta útil para insertar directamente código en archivos de texto o plantillas sin post-procesado.
- Evaluación de la personalización de comportamiento por parámetros: el sistema de presets y `chat_template_kwargs` permite A/B testear estilos de respuesta y modo código en producción sin reentrenar.
- Agente conversacional con *policy* fija en teléfono o dispositivo: el bloqueo del system prompt impide que un usuario malicioso altere las reglas del asistente (por ejemplo, en un asistente de ayuda técnica corporativo).
- Educación y tutoría básica de programación: el flujo de cinco pasos es útil para explicar problemas paso a paso a estudiantes, siempre que las tareas no requieran razonamiento prolongado ni contexto extenso.

## Benchmarks y rendimiento

| Metrica | Valor | Observaciones |
|---|---|---|
| HumanEval (según model card) | 81,1 % → 83,5 % | Mejora atribuida al proceso de destilación GKD 14B→3B |
| Test automático de 8 problemas Python | 8/8 (base: 7/8) | Prueba interna del autor, no es un benchmark estándar |
| Perplejidad (PPL) | 2,5685 | FP16 de referencia: 2,5519 |
| Velocidad de generación | 29,7 t/s (mediana en conversación); 25,91 t/s en llama-bench tg128 | CPU 5 núcleos AVX-512, t=4, fa=off |
| Procesamiento de prompt | 156,28 t/s (pp512) | Mismo entorno |
| Tamaño del archivo cuantizado principal | ~1,7 GiB | No corresponde al repositorio completo (24,4 GB) |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El checkpoint cuantizado principal ocupa ~1,7 GiB, lo que implica unos ~2 GB de RAM o VRAM para inferencia en CPU o GPU.
- La model card reporta inferencia puramente en CPU con 4 hilos y 5 núcleos AVX-512, a ~30 t/s de generación y ~156 t/s de procesamiento de prompt.
- No se requiere GPU; es apto para CPUs modernas de sobremesa, portátiles o dispositivos móviles con AVX-512 o equivalentes ARM.
- GPU recomendadas: no documentadas. El modelo podría ejecutarse en GPUs de consumo (RTX 3060, 4060, 4090) mediante `llama.cpp` en modo CUDA, pero no hay datos reportados.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF.
- No hay datos de latencia/throughput en GPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Oumia-codemax2-3B (este) | 3B | No disponible | MITNC-1.1 (source-available) | Destilado desde Qwen2.5-Coder-14B, plantilla con comportamiento parametrizado, orientado a móvil CPU |
| Qwen2.5-Coder-3B-Instruct | 3B | 32K (según documentación del modelo base) | Apache-2.0 | Modelo base; sin personalización de plantilla; licencia permisiva comercial |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K | Apache-2.0 | Alternativa más grande de la misma familia, mayor calidad de código a mayor coste de recursos |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | Alternativa generalista con contexto largo y permisos comerciales bajo condiciones |

La comparación se ofrece como referencia orientativa: la model card no aporta benchmarks cruzados con estos modelos.

## Limitaciones y advertencias

- El tamaño de 3B limita el razonamiento de cadena larga y las tareas complejas; el propio autor lo señala como limitación.
- La longitud de contexto no está documentada de forma explícita; los ejemplos de uso trabajan con 2048 tokens.
- El bloqueo del system prompt es una decisión de diseño: impide la personalización normal del rol del asistente. Para casos que requieran system prompt libre, el autor recomienda usar otros presets del ecosistema Oumia (Base/Code), no este modelo.
- La licencia MITNC-1.1 no es open source según la definición de la OSI: prohíbe el uso a entidades que apliquen "restricciones asimétricas" a la investigación sobre IA o que tengan "puertas VIP" no recíprocas, y se reservan los derechos TDM; las obras derivadas deben heredar la licencia.
- Los idiomas declarados son chino e inglés; aunque el modelo usa una plantilla en chino para su flujo de razonamiento, no hay evaluación publicada de calidad en castellano.
- Riesgo de alucinación y sesgos inherentes a un modelo derivado de Qwen2.5-Coder y a su proceso de destilación, no cuantificados en la documentación.
- Los benchmarks publicados son limitados: un test interno de 8 problemas en Python no es una evaluación estadísticamente representativa.
- El rendimiento en GPU y en otros runtimes (vLLM, TGI, Ollama) no está validado oficialmente; la ejecución documentada es llama.cpp en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/x2jy/Oumia.c
- Mirror: https://hf-mirror.com/x2jy/Oumia.c
- Repositorio GitHub (código, pesos y pipeline): https://github.com/xjywetyv/Oumia.c
- Documentación de parámetros: https://github.com/xjywetyv/Oumia.c/blob/feat/rag-knowledge/codemax2/codemax2-params.md
- Licencia MITNC-1.1: https://raw.githubusercontent.com/xjywetyv/Oumia.c/feat/rag-knowledge/LICENSE
- Definición oficial MITNC: https://github.com/the-shop/mitnc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
