# ZerosCODEXD/varmaan-24b-v1-gguf

## Resumen

Varmaan-24B es un modelo de lenguaje especializado en código y tareas de agente, publicado por ZerosCODEXD como exportación GGUF independiente de un LoRA entrenado sobre `mistralai/Devstral-Small-2507`. El modelo base tiene 23.572.403.200 parámetros (aproximadamente 23,6B), arquitectura transformer de tipo Llama y una ventana de contexto que no se detalla en la información disponible. Se distribuye bajo licencia Apache 2.0 y está orientado a su uso en herramientas locales de inferencia como Ollama y llama.cpp.

El modelo se presenta como el resultado de un ajuste supervisado más DPO (etiquetas think, según la model card) sobre el base, con un merge de 280 tensores LoRA en precisión F32 y una cuantización posterior a Q4_K_M (13,35 GiB, 4,86 BPW). Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable en local para tareas de programación y agentes de código, con resultados declarados por el autor en HumanEval (97,5%), MBPP+ (82,0%) y un benchmark propio de agente limpio (81,8%).

La información pública disponible es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado especificaciones detalladas de contexto, datos de entrenamiento ni benchmarks independientes.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (GGUF V3, `arch=llama`, 363 tensores verificados) |
| Parámetros totales | 23.572.403.200 (~23,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (4,86 BPW); base mergeado en Q8_0/F32 antes de cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (V3); repo de 14,3 GB |
| Modelo base | `mistralai/Devstral-Small-2507` |
| LoRA origen | `ZerosCODEXD/varmaan-24b-v1-lora` (280 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Devstral-Small-2507`, un transformer de tipo Llama con aproximadamente 23,6B parámetros. Sobre esa base se aplicó un ajuste LoRA (280 tensores) que, según la model card, corresponde a una versión `v19 SFT+DPO` con etiquetas think. El merge se realizó tensor a tensor en F32 a partir de una base Q8_0 mediante `llama-export-lora`, y después se cuantizó con `llama-quantize --allow-requantize` a Q4_K_M (13,35 GiB, 4,86 BPW).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni los hiperparámetros del SFT o del DPO. La model card únicamente indica que el ajuste se evaluó con un adaptador LoRA sobre Kaggle T4 x2, sin especificar más detalles del procedimiento.

## Capacidades

- Generación de código y asistencia de programación, heredada de Devstral-Small-2507.
- Razonamiento de múltiples pasos orientado a tareas de agente (la model card menciona un benchmark "Clean Agent").
- Soporte de etiquetas think para modos de razonamiento explícito.
- Integración con herramientas de agente: la model card incluye un ejemplo de CLI `varmaan` con verificación mediante `pytest`.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags).
- Capacidad conversacional (`conversational` en los tags).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- **Asistente de programación en local**: el modelo puede ejecutarse con Ollama (`ollama run hf.co/ZerosCODEXD/varmaan-24b-v1-gguf:Q4_K_M`) para autocompletar, explicar y refactorizar código en un entorno sin conexión, aprovechando su cuantización Q4_K_M de 13,35 GiB.
- **Agente de corrección de tests en repositorios**: la model card muestra un flujo con `varmaan --repo /path/to/repo --task "Fix failing tests" --verify "pytest -q"`, pensado para iterar sobre fallos de test y verificar la solución.
- **Integración en pipelines de CI/CD**: al exponer una API compatible con OpenAI en el puerto 11434 de Ollama, puede conectarse a scripts de revisión de código o generación de parches en integración continua.
- **Generación de código en producción con verificación**: el benchmark declarado de Clean Agent (81,8% con 5,89 pasos medios frente a 7,40 del base) sugiere un uso en tareas donde se requiere reducir el número de iteraciones del agente.
- **Migración y modernización de código**: el modelo puede recibir fragmentos de un repositorio y proponer cambios concretos, con la ventaja de ejecutarse en hardware de consumo moderado.
- **Prototipado de agentes de razonamiento**: las etiquetas think permiten experimentar con modos de razonamiento explícito en tareas de depuración y planificación de cambios.
- **Evaluación comparativa de LoRA sobre Devstral**: útil para investigadores que quieran reproducir o comparar el efecto de un SFT+DPO sobre el modelo base.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, medidos sobre el adaptador LoRA en Kaggle T4 x2 y declarados como no contaminados:

| Benchmark | Varmaan-24B (LoRA) | Devstral-Small-2507 (base) |
|---|---|---|
| HumanEval | 39/40 (97,5%) | No disponible |
| MBPP+ | 41/50 (82,0%) | No disponible |
| Clean Agent | 9/11 (81,8%), 5,89 pasos medios | 7,40 pasos medios |
| Combinado (101 tareas) | 92/101 | 89/101 |

No se han publicado resultados de benchmarks independientes ni mediciones sobre el GGUF Q4_K_M en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q4_K_M ocupa 13,35 GiB (13.662,36 MiB), por lo que se recomienda al menos 16 GB de VRAM para inferencia cómoda con contexto moderado.
- **GPU recomendadas**: A100, H100 o RTX 4090 para mayor throughput; también es viable en RTX 3090/4080 de 24 GB y en GPUs de 16 GB con contexto reducido.
- **Consumer GPU**: sí cabe en GPUs de 16 GB o más con la cuantización Q4_K_M; en GPUs de 12 GB requeriría cuantizaciones más agresivas no publicadas en este repo.
- **Opciones de despliegue**: Ollama (comando de inicio rápido incluido), llama.cpp, y servidores compatibles con GGUF; la model card menciona `endpoints_compatible` y un endpoint local en `http://127.0.0.1:11434/v1`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Varmaan-24B (este) | ~23,6B | No disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste SFT+DPO sobre Devstral-Small-2507 |
| Devstral-Small-2507 | ~23,6B | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo base de Mistral AI para agentes de código |
| Alternativas de ~24B para código | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes en la información proporcionada |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es su modelo base, Devstral-Small-2507, sobre el que la model card reporta una mejora combinada de 92/101 frente a 89/101.

## Limitaciones y advertencias

- **Idioma**: solo inglés según el campo `language`; el rendimiento en castellano no está verificado.
- **Contexto**: no se especifica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo con seguridad.
- **Benchmarks no independientes**: todos los resultados provienen del propio autor y se midieron sobre el adaptador LoRA en Kaggle T4 x2, no sobre el GGUF Q4_K_M final ni por terceros.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- **Riesgo de alucinación**: como todo modelo de código, puede generar APIs inexistentes o parches incorrectos; se recomienda verificación automática (por ejemplo, ejecutar tests) antes de aplicar cambios.
- **Cuantización**: Q4_K_M introduce pérdida de precisión respecto al modelo base en F16/BF16; el impacto exacto en tareas de agente no está cuantificado.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Devstral-Small-2507 y de los datos de entrenamiento del LoRA, no detallados.
- **Fecha de creación**: el repositorio figura como creado el 2026-12-23, dato que conviene verificar por si se trata de un error de metadatos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ZerosCODEXD/varmaan-24b-v1-gguf
- LoRA de origen: https://huggingface.co/ZerosCODEXD/varmaan-24b-v1-lora
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2507
