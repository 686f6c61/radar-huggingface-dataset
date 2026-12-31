# poliyenko-maks/DeltixCoder-3B

## Resumen

DeltixCoder-3B es un ajuste fino (fine-tune) del modelo abierto Qwen/Qwen2.5-Coder-3B-Instruct, desarrollado por WeaveNode Lab (Polienko Maksim). Se presenta como una variante de 3.000 millones de parámetros orientada a tareas de código y flujos agénticos, con énfasis en el despliegue local en Windows, Linux y Android mediante llama.cpp, además de compatibilidad con Ollama, LM Studio y Transformers.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y la licencia Qwen Research del modelo base, y añade soporte explícito de ruso e inglés, tool calling y seguimiento de instrucciones de sistema. Su principal propuesta de valor es operar sin GPU en hardware convencional y en dispositivos móviles con una cuantización Q4_K_M de aproximadamente 1,8 GB, manteniendo capacidades de generación y edición de código, explicación de errores, refactorización y planificación por pasos.

Resulta relevante como opción de código abierto para asistentes embebidos en aplicaciones de escritorio y móviles, plugins de IDE y pipelines agénticos locales donde la privacidad y el funcionamiento sin conexión son requisitos. El repositorio, publicado el 31 de diciembre de 2026, no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF); bf16 en safetensors |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

DeltixCoder-3B se construye sobre Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de tipo Qwen2 con 3.085.938.688 parámetros. El modelo base está entrenado específicamente para código y ha recibido ajuste de instrucciones; DeltixCoder-3B parte de ese punto de control y aplica un ajuste fino adicional del que la model card no detalla la metodología, el volumen de datos ni el número de tokens utilizados.

La model card indica que el modelo está optimizado para tareas agénticas: escritura y edición de código, refactorización, explicación de errores, manejo de archivos y comandos, planes de acción paso a paso, invocación de herramientas y seguimiento de instrucciones de sistema. También señala que el modelo conoce su propio nombre y propósito y responde de forma concisa. No se documentan en la información disponible detalles sobre RLHF, DPO, decodificación especulativa u otras innovaciones técnicas. El repositorio incluye pesos en safetensors (bf16) para Transformers y cuantizaciones GGUF Q4_K_M y Q5_K_M para llama.cpp, Ollama y LM Studio.

## Capacidades

- Generación y edición de código en ruso e inglés.
- Explicación de errores y refactorización de fragmentos existentes.
- Planificación de tareas agénticas paso a paso y seguimiento de instrucciones de sistema.
- Tool calling y function calling.
- Trabajo con archivos y comandos dentro de flujos agénticos.
- Conversación multi-turno con rol de asistente.
- Respuestas concisas y orientadas a la tarea.
- Ejecución local y sin conexión en Windows, Linux y Android mediante llama.cpp.
- Compatibilidad con Ollama y LM Studio vía GGUF.
- Integración con Transformers mediante pesos safetensors.
- Sin soporte de visión, audio ni modo de razonamiento explícito documentado.

## Casos de uso

- Asistente de código en IDE: el modelo puede completar funciones, sugerir refactorizaciones y explicar errores de compilación en inglés o ruso; su tamaño de 3B y su cuantización Q4_K_M de ~1,8 GB permiten incrustarlo en plugins que funcionan sin conexión.
- Aplicación de escritorio multiplataforma: Windows, Linux y Android pueden cargar el mismo archivo GGUF mediante llama.cpp (C API, JNI o bindings), lo que simplifica el empaquetado de un asistente local con privacidad de datos.
- Atención al usuario técnica en ruso: el modelo responde en ruso de forma concisa, con soporte de conversación multi-turno, adecuado para asistentes internos de soporte a desarrolladores.
- Pipelines agénticos locales: con tool calling y planificación por pasos, puede coordinar llamadas a herramientas de lectura de archivos, ejecución de comandos y edición en entornos donde no se permite enviar código a la nube.
- Prototipado en móvil con Ollama o LM Studio: la cuantización Q4_K_M cabe en memoria de dispositivos Android y permite pruebas rápidas de asistentes de código sin GPU.
- Automatización de tareas de mantenimiento de repositorios: generación de scripts, explicación de diffs y propuesta de parches en un entorno controlado.
- Educación en programación en ruso: el modelo puede explicar conceptos y corregir ejercicios en ruso y en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en GGUF Q4_K_M: aproximadamente 1,8 GB de archivo; el consumo en ejecución ronda los 2-2,5 GB según el contexto.
- VRAM estimada en GGUF Q5_K_M: aproximadamente 2,1 GB de archivo; consumo estimado de 2,5-3 GB.
- Pesos bf16 en safetensors: alrededor de 6,2 GB de VRAM, más memoria para el contexto.
- GPU recomendadas: no se especifican en la información; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 si se despliega en servidor.
- Cabe en GPU de consumo y también en CPU: la model card destaca el funcionamiento sin GPU en ordenadores convencionales y dispositivos Android.
- Opciones de despliegue: llama.cpp (llama-cli y bindings C/JNI), Ollama (`ollama run hf.co/poliyenko-maks/DeltixCoder-3B:Q4_K_M`), LM Studio y Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeltixCoder-3B | 3.085.938.688 | no disponible | qwen-research | safetensors, GGUF | Fine-tune de Qwen2.5-Coder-3B-Instruct con soporte ru/en |
| Qwen2.5-Coder-3B-Instruct | ~3B (modelo base) | no disponible en la informacion | qwen-research | safetensors, GGUF | Modelo base oficial de Qwen; sin ajuste específico para ruso |
| Otros fine-tunes de Qwen2.5-Coder-3B | ~3B | no disponible | depende del autor | variable | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; es imprescindible revisar los términos antes de desplegar en producción.
- Es un fine-tune de un modelo de 3B: la calidad de razonamiento complejo, matemáticas avanzadas y tareas de código extensas será inferior a la de modelos de mayor tamaño.
- Riesgo de alucinación de APIs, nombres de funciones o fragmentos de código; conviene validar las salidas con tests y linters.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está soportado explícitamente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No hay benchmarks publicados que respalden el rendimiento frente al modelo base.
- La model card está en ruso; parte de la documentación técnica puede requerir traducción.
- El repositorio tenía 0 descargas y 0 «likes» en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se especifica la longitud de contexto soportada, dato crítico para tareas agénticas con historiales largos.

## Enlaces

- Hugging Face: https://huggingface.co/poliyenko-maks/DeltixCoder-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- GGUF Q4_K_M: https://huggingface.co/poliyenko-maks/DeltixCoder-3B/resolve/main/DeltixCoder-3B-Q4_K_M.gguf
- GGUF Q5_K_M: https://huggingface.co/poliyenko-maks/DeltixCoder-3B/resolve/main/DeltixCoder-3B-Q5_K_M.gguf
