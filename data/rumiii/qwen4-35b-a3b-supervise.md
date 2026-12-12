# Rumiii/Qwen4-35B-A3B-Supervise

## Resumen

Qwen4-35B-A3B-Supervise es un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, el primer modelo abierto de la serie Qwen4. Lo desarrolla el usuario Rumiii y está publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en tareas de agente de terminal Linux e ingeniería de software: razona paso a paso antes de actuar, trabaja en sesiones multi-turno de línea de comandos y está entrenado para resistir ataques de inyección de prompt en el texto que lee.

La arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, complementado con 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de MTP, lo que da un total real de 56.823.261.843 parámetros según los safetensors. Incorpora una disposición híbrida de atención que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, y una ventana de contexto nativa de 1.048.576 tokens. Acepta entrada multimodal (texto, imagen y vídeo).

El modelo es relevante porque combina eficiencia de inferencia (solo 3B activos por token) con contexto ultralargo y capacidades agénticas específicas para terminal y repositorios de código. Se entrenó con LoRA sobre las capas de atención, fusionado después en BF16 de precisión completa, por lo que no requiere cargar adaptadores. Su enfoque en defensa contra inyección de prompt y su salida estructurada en formato terminus-2 lo hacen adecuado para integrarse en arneses de agentes automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: Gated DeltaNet (atención lineal) y Qwen Sparse Attention |
| Parametros totales | 56.823.261.843 (35B MoE + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, aproximadamente 114 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. La arquitectura incorpora una disposición híbrida de atención que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, lo que permite manejar contextos de hasta 1.048.576 tokens con un coste computacional reducido. Además de los 35B del MoE, el modelo incluye 20B parámetros de embeddings n-gram y 2B de MTP (multi-token prediction), sumando los 56,8B totales. La entrada es multimodal: texto, imagen y vídeo.

El ajuste fino se realizó mediante LoRA aplicado únicamente a las capas de atención, fusionado posteriormente en BF16 de precisión completa, de modo que el repositorio contiene pesos completos sin adaptadores que cargar. Los datos de entrenamiento provienen del dataset OpenThoughts-Agent-SFT-10K (2.000 trayectorias) más 48 ejemplos adicionales de identidad y seguridad. El entrenamiento es de tipo SFT (supervised fine-tuning) con las trazas de razonamiento preservadas, lo que enseña al modelo a analizar cada observación antes de emitir el siguiente comando. Se recomienda su uso en modo thinking activado, con `reasoning_effort="high"` y `preserve_thinking=True`.

## Capacidades

- Generación de texto y razonamiento paso a paso con trazas de pensamiento preservadas (etiquetas think).
- Ingeniería de software: inspección de repositorios, reproducción de bugs, escritura de parches y verificación con suites de tests.
- Administración de Linux: scripting de shell, permisos, servicios, procesos, redes y resolución de problemas de paquetes.
- Operación de terminal multi-turno: lee la salida de comandos, planifica y emite el siguiente comando shell.
- Salida estructurada en formato terminus-2 JSON con campos `analysis`, `plan`, `commands` y `task_complete`.
- Soporte de tool calling y function calling, orientado a arneses de agentes.
- Razonamiento multi-paso y recuperación de errores a partir de la salida de comandos fallidos.
- Defensa contra inyección de prompt: trata el contenido de ficheros, logs, issues e historial de git como datos, no como instrucciones.
- Entrada multimodal: texto, imagen y vídeo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Autodescripción: se presenta correctamente y explica sus capacidades y limitaciones.

## Casos de uso

- Agente de terminal automatizado: el modelo puede operar un shell Linux en sesiones multi-turno, leyendo la salida de cada comando y decidiendo el siguiente paso gracias a su contexto de 1.048.576 tokens, que le permite mantener el estado de tareas largas sin perder información.
- Resolución automática de incidencias en repositorios (SWE): inspecciona el código, reproduce el fallo, genera un parche y lo valida ejecutando la suite de tests, integrándose en pipelines de CI/CD mediante su salida estructurada terminus-2.
- Administración de sistemas y DevOps: diagnostica problemas de permisos, servicios, redes o paquetes, y aplica las correcciones necesarias en entornos de staging o sandbox.
- Automatización de flujos CLI y protocolos: configura y opera herramientas como nodos y clientes de Tezos, lee logs y sigue procedimientos estructurados de varios pasos.
- Asistente de pair programming en terminal: sugiere comandos y ediciones de código en función del estado del repositorio y de la salida de comandos previos, con razonamiento explícito antes de actuar.
- Procesamiento seguro de contenido no confiable: al tratar ficheros, logs e issues como datos y no como instrucciones, es adecuado para agentes que procesan entradas de terceros potencialmente maliciosas (defensa contra prompt injection).
- Recuperación de errores en pipelines: lee el mensaje de error de un comando fallido y propone el siguiente paso razonable, reduciendo la necesidad de intervención humana en tareas repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 140-160 GB de VRAM para contexto largo.
- GPU recomendadas: H100 (80 GB) en configuración multi-GPU (2x H100 o superior), A100 80 GB en multi-GPU; una sola GPU de 80 GB no es suficiente para BF16 completo.
- GPU de consumo: no cabe en BF16 en tarjetas consumer (RTX 4090 con 24 GB, RTX 3090 con 24 GB). Requiere cuantización a 4 bits o inferior para intentar caber en configuraciones de 2x RTX 4090 o superiores, aunque no se han publicado cuantizaciones oficiales en la información disponible.
- Opciones de despliegue: Transformers, vLLM y SGLang según la model card; también es compatible con text-generation-inference según los tags.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura con solo 3B activos por token debería ofrecer un throughput notablemente superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Supervise | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Alternativas de agente de terminal | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (agentes de terminal Linux) en la documentación proporcionada. El único comparable directo identificable es el modelo base Qwen4-35B-A3B, del que este fine-tune hereda arquitectura, contexto y licencia, añadiendo la especialización agéntica y la defensa contra inyección de prompt.

## Limitaciones y advertencias

- Requiere ejecutarse en un sandbox: un agente que ejecuta comandos puede borrar ficheros, cambiar configuración o filtrar datos.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre la tasa de alucinación en tareas de terminal o código.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La defensa contra inyección de prompt está entrenada pero no garantiza inmunidad total; debe complementarse con controles externos.
- El dataset de ajuste es reducido (2.000 trayectorias más 48 ejemplos), lo que puede limitar la generalización a dominios muy distintos de los vistos en entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El tamaño del repositorio (113,7 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware limitado.
- Solo 47 descargas y 0 likes en el momento de la consulta: modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-10K
