# TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen1

## Resumen
Qwen3.5-4B-MandarinAgent-Gen1 es un fine-tune LoRA de tipo conservador sobre el checkpoint abliterado Huihui-Qwen3.5-4B-abliterated, derivado a su vez de Qwen/Qwen3.5-4B. Lo publica el usuario TheSlavvv con el objetivo de reforzar ligeramente las capacidades de agentic y tool calling sin degradar apenas las puntuaciones de código del modelo base. El entrenamiento se realizó con QLoRA de 4 bits sobre las ocho capas de atención completa y sus bloques MLP, dejando intactas las 24 capas de atención lineal.

La relevancia de esta variante reside en su filosofía de "baja degradación": los benchmarks locales muestran que las puntuaciones de HumanEval y Java caen apenas unas décimas respecto al base, mientras que las métricas de tool calling y generales mejoran ligeramente. No obstante, el propio autor reconoce que el modelo no supera la puerta estricta de no inferioridad y que el base de 4B sigue siendo el fallback recomendado cuando se exige paridad de benchmarks.

A pesar del nombre "MandarinAgent", el modelo es de orientación inglesa y no fue entrenado ni evaluado con datos en chino. Se distribuye bajo licencia Apache 2.0 en formato BF16 safetensors (multimodal) y GGUF Q4_K_M (solo texto, sin tensores de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (Qwen3.5, base multimodal de 4B) |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 posiciones en la configuración (límites prácticos dependen de runtime y VRAM) |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, multimodal, sin MTP) y GGUF (Q4_K_M, solo texto) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen3.5 híbrida de atención, con ocho capas de atención completa y 24 capas de atención lineal. El fine-tune se aplicó con QLoRA de 4 bits y se fusionó en el checkpoint abliterado con un factor de escala de 0,5. Los objetivos LoRA se limitaron a las capas de atención completa y sus bloques MLP (r=8, alpha=16, dropout=0,05), dejando deliberadamente sin tocar las 24 capas de atención lineal para minimizar el drift respecto al base.

El conjunto de datos, denominado v4 y no publicado, contiene 9.000 filas (8.803 de entrenamiento y 197 de validación) repartidas entre código, agentic/tool use, automatización de Windows y datos generales de replay. El recipe fue de 1 época, learning rate 3e-6, longitud máxima 1280, batch efectivo 8 (batch 1 × grad-accum 8), seed 42 y 1.101 pasos de optimizador. Se seleccionó el checkpoint-800 (72,7 % de los pasos). El modelo no incluye cabecera MTP (`mtp_num_hidden_layers=0`), por lo que solo admite generación estándar.

Los objetivos de ajuste fueron: esquemas JSON de herramientas y llamadas a herramientas (incluido un formato canónico `tools` / `calls`), planificación multi-paso con verificación y rollback, recuperación de errores de herramienta (permiso denegado, ruta inexistente, salida distinta de cero) y automatización de Windows 10/11 (PowerShell, servicios, registro, reglas de firewall, winget, tareas programadas, solución de problemas de disco y actualizaciones).

## Capacidades
- Generación de texto y razonamiento en inglés.
- Generación de código (Python, Java, Rust evaluados localmente).
- Soporte de tool calling / function calling con esquemas JSON y formato canónico `tools` / `calls`.
- Planificación multi-paso con verificación y rollback.
- Recuperación ante errores de herramientas (permisos, rutas, códigos de salida).
- Automatización de Windows 10/11: PowerShell, servicios, registro, firewall, winget, tareas programadas.
- Capacidad multimodal de visión heredada del base (pipeline image-text-to-text), aunque el GGUF publicado no incluye tensores de visión.
- Estilo de respuesta sin rechazos añadidos ni moralización, heredado del base abliterado.
- No incluye modo thinking con etiquetas think ni cabecera MTP.

## Casos de uso
- Automatización de tareas administrativas en Windows: el modelo puede generar y ejecutar scripts de PowerShell para gestionar servicios, leer claves del registro, configurar reglas de firewall o programar tareas, aprovechando el entrenamiento específico en estas operaciones y su capacidad de recuperarse de errores de permisos o rutas.
- Asistentes de agente con tool calling en pipelines internos: su soporte de esquemas JSON y formato canónico `tools` / `calls` permite integrarlo como planificador que decide qué herramienta invocar y con qué argumentos, aunque el rendimiento en tool_100 es bajo (2/100 correctas) y conviene validar en producción.
- Generación de código en entornos con restricciones de VRAM: el GGUF Q4_K_M permite desplegarlo en GPUs de consumo manteniendo puntuaciones de HumanEval cercanas al base (89/164 frente a 93/164), adecuado para autocompletado o generación de funciones en editores y CI/CD.
- Chat conversacional en inglés sin filtros moralizantes: al derivar de un base abliterado, resulta útil en aplicaciones donde se requiere un tono neutro sin rechazos, como documentación técnica o análisis de contenido sensible.
- Evaluación comparativa de fine-tunes: el autor publica resultados completos con tests de McNemar e intervalos bootstrap, lo que lo convierte en un caso de estudio útil para investigadores que analizan el trade-off entre tool calling y código.
- Prototipado de agentes multi-paso con verificación: el entrenamiento en planificación con rollback lo hace apto para experimentos de agentes que deben comprobar el resultado de cada paso antes de continuar.
- Automatización de troubleshooting de sistema: puede diagnosticar problemas de disco o actualizaciones en Windows generando comandos de inspección y proponiendo remedios.

## Benchmarks y rendimiento
Evaluaciones locales congeladas, mismo runtime llama.cpp y cuantización Q4_K_M para base y ambas generaciones. Base = 4B abliterado en Q4_K_M.

| Benchmark | Base 4B | Gen 1 (este modelo) | Gen 2 |
| --- | ---: | ---: | ---: |
| HumanEval pass@1 (164) | 93 | 89 (−2,44 pp; p=0,557) | 78 (−9,15 pp; p=0,028) |
| Java compile+assert (158) | 48 | 46 (−1,27 pp; p=0,839) | 46 (−1,27 pp; p=0,851) |
| Rust compile+assert (156) | 44 | 44 (0,00 pp; p=1,0) | 44 (0,00 pp; p=1,0) |
| Tool valid / correct (40) | 1 / 0 | 2 / 1 | 2 / 1 |
| Tool valid / correct (100) | 0 / 0 | 2 / 2 | 15 / 13 |
| General (40) | 29 | 30 (+2,5 pp; p=1,0) | 32 (+7,5 pp; p=0,375) |
| Eval v3.1 MMLU-100 (100) | 61 | 61 (0; p=1,0) | 68 (+7; p=0,065) |

Intervalos de confianza bootstrap al 95 % (pp) para Gen 1: HumanEval [−8,54, +3,66], Java [−7,59, +4,43], Rust [−3,85, +3,21], general [−5,0, +10,0]. Veredicto: la puerta estricta falla en HumanEval y Java (por CI); la puerta de no inferioridad falla solo en HumanEval por 0,44 pp por debajo del umbral de −2 pp. Rust, general, tool-40 y tool_100 están en o por encima del base; v3.1 iguala.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 11,8 GB en BF16, por lo que la inferencia en BF16 requiere aproximadamente 8-10 GB de VRAM más overhead de contexto. La versión GGUF Q4_K_M reduce el peso a unos 2,5-3 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cabría en RTX 3090/4090 en BF16 y en GPUs de consumo de 8 GB o más con Q4_K_M. Para contextos largos cercanos a 262.144 posiciones se requeriría hardware de mayor VRAM (A100/H100).
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (usado en la evaluación del autor), transformers (biblioteca declarada), y por compatibilidad de formato GGUF también Ollama o vLLM (no confirmado en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-MandarinAgent-Gen1 | 4B | 262.144 | Apache 2.0 | Este modelo; HumanEval 89/164, tool_100 2/100 |
| Huihui-Qwen3.5-4B-abliterated (base) | 4B | 262.144 | Apache 2.0 | HumanEval 93/164, tool_100 0/100; fallback recomendado por el autor |
| Qwen3.5-4B-MandarinAgent-Gen2 | 4B | 262.144 | Apache 2.0 | HumanEval 78/164, tool_100 15/100; mejor tool calling a costa de código |
| Qwen/Qwen3.5-4B (original) | 4B | 262.144 | Apache 2.0 | Base no abliterado; no se reportan aquí sus benchmarks |

## Limitaciones y advertencias
- El modelo no supera la puerta estricta de no inferioridad del autor: HumanEval cae 2,44 pp y Java 1,27 pp respecto al base; si se exige paridad, usar el base abliterado.
- El rendimiento en tool calling es muy bajo en el conjunto tool_100 (2/100 correctas), pese a la mejora respecto al base (0/100); no es fiable para producción en ese escenario.
- El nombre "MandarinAgent" no implica capacidad en chino: el modelo es inglés-céntrico y no se entrenó ni evaluó con datos en chino.
- Al derivar de un base abliterado, el modelo carece de rechazos y filtros de seguridad añadidos; puede producir contenido sensible sin advertencias, lo que exige moderación externa en producción.
- El dataset de entrenamiento (v4) no es público, lo que dificulta la reproducibilidad y el análisis de sesgos.
- La versión GGUF Q4_K_M no incluye tensores de visión, por lo que la capacidad multimodal solo está disponible en el formato safetensors BF16.
- El contexto declarado de 262.144 posiciones es teórico; los límites prácticos dependen del runtime y la VRAM disponibles.
- El recuento de parámetros es el indicado en el nombre (4B) y no está verificado; el tamaño del repo (11,8 GB) incluye safetensors BF16 y GGUF.
- No se han publicado análisis de sesgos ni evaluaciones de seguridad independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen1
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint intermedio abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Otra generación (Gen 2): https://huggingface.co/TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen2
- Perfil del autor: https://huggingface.co/TheSlavvv
