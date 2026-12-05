# zimplex/roboturn-pear-rl-sft-task124-t50-lr1e6-b32-20261202

## Resumen

Roboturn PEAR RL es un modelo de 27.356 millones de parámetros derivado por aprendizaje por refuerzo (RL) a partir del checkpoint de SFT `miscalculation/qwen38-r2-g2-lora-code-merged`, publicado por el usuario zimplex. Está especializado en robótica y en la resolución de tareas de manipulación mediante código Python ejecutable, dentro de un pipeline denominado Roboturn. El modelo parte de una arquitectura de la familia Qwen 3.5 (etiqueta `qwen3_5` en los metadatos) y se distribuye en formato safetensors con licencia Apache 2.0.

Este release corresponde al checkpoint 50 de una ejecución de RL configurada para 100 actualizaciones, con receta B32/N8, tasa de aprendizaje 1e-6 y contexto configurado de 204.800 tokens (prompt de 8.192 y respuesta de 196.608). El prompt de SFT exige una explicación y código de `python_exec` y utiliza la API fusionada `get_cloud`. Los pesos conservan la precisión real de exportación, incluyendo módulos visuales y `A_log` en FP32.

La relevancia del modelo es acotada: se trata de un artefacto de investigación con 14 descargas y sin likes en el momento de la consulta, orientado a experimentos de RL sobre tareas robóticas y no a un uso generalista. Su interés principal reside en documentar un pipeline reproducible de RL sobre un modelo base de código, con métricas de validación explícitas por checkpoint.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (etiqueta `qwen3_5`), con módulos visuales |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 204.800 tokens configurados (prompt 8.192, respuesta 196.608) |
| Tipos de cuantizacion | no disponible (pesos exportados en precisión real, con módulos FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards de pesos, 33 archivos fuente) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27,36 mil millones de parámetros perteneciente a la familia Qwen 3.5, según la etiqueta `qwen3_5` de los metadatos. Incluye módulos visuales y parámetros `A_log` conservados en FP32, lo que sugiere componentes de atención con escalado aprendido o mecanismos híbridos, aunque la model card no detalla la arquitectura interna. El punto de partida es un checkpoint de SFT obtenido mediante fusión de LoRA (paso 99 de la ejecución G2), sobre el que se aplica un proceso de RL.

El entrenamiento de RL se ejecutó con receta B32/N8 (batch 32, 8 muestras por prompt), tasa de aprendizaje 1e-6, T50, shuffle activado y validación inicial habilitada, con guardado y testeo cada 10 pasos (SAVE10/TEST10). El prompt de SFT requiere explicación y código de `python_exec` y emplea la API fusionada `get_cloud`. La validación en el checkpoint 50 reporta 24/99 en 33 tareas vistas durante el SFT y excluidas del RL, y 32/124 en el pool antiguo de entrenamiento RL, con temperatura 0,2 y N=1. Se verificaron las 223 identidades y puntuaciones de episodios nativos y las 157 medias por tarea. La model card indica que el modelo de partida, el prompt, la API de nubes de puntos, el código fuente y el contexto configurado difieren de ejecuciones BASE anteriores, por lo que las comparaciones directas con esos runs no son válidas.

## Capacidades

- Generación de código Python ejecutable orientado a tareas de robótica, con explicación previa del razonamiento y del código (`python_exec`).
- Uso de la API `get_cloud` para el acceso a nubes de puntos en el entorno Roboturn.
- Razonamiento multi-paso para la resolución de tareas de manipulación y episodios robóticos.
- Procesamiento de entradas visuales gracias a los módulos visuales conservados en FP32.
- Capacidad de operar con contextos muy largos (hasta 204.800 tokens configurados), adecuada para prompts con historiales extensos o código de gran tamaño.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en RL para robótica: el modelo sirve como checkpoint intermedio para estudiar la evolución de la recompensa y la validación a lo largo de las 100 actualizaciones configuradas, comparando el checkpoint 50 con los estados inicial y final.
- Generación de scripts de manipulación robótica: dado un episodio descrito en lenguaje natural o mediante una nube de puntos, el modelo produce código Python que invoca `get_cloud` y ejecuta la secuencia de acciones, lo que permite prototipar políticas en simulación.
- Evaluación de pipelines de SFT a RL: al conservar métricas de validación separadas para tareas vistas en SFT (24/99) y para el pool RL (32/124), resulta útil para medir la transferencia y el olvido catastrófico entre ambas fases.
- Automatización de tareas de percepción 3D: los módulos visuales en FP32 permiten procesar nubes de puntos y generar código de postprocesado o segmentación en entornos de investigación.
- Reproducibilidad de experimentos: la model card incluye huellas SHA256 del dataset, de la configuración y del paquete fuente, lo que facilita la replicación exacta del entrenamiento en entornos de laboratorio.
- Docencia y formación en RL aplicado: el modelo y su receta (B32/N8, lr 1e-6, T50) constituyen un ejemplo concreto y documentado de ajuste por refuerzo sobre un modelo de código, útil para cursos avanzados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas reportadas son las de validación internas del pipeline Roboturn:

| Metrica | Resultado |
|---|---|
| Validación en tareas vistas en SFT (excluidas de RL) | 24/99 |
| Validación en pool antiguo de RL | 32/124 |
| Temperatura de validación | 0,2 |
| N de muestreo | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV para contextos largos.
- VRAM estimada en cuantización de 8 bits: alrededor de 28 GB; en 4 bits, alrededor de 14 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 con contexto largo; A100 40 GB o RTX 6000 Ada para contextos más cortos; RTX 4090 (24 GB) solo viable con cuantización agresiva y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización a 4 bits y ventanas de contexto moderadas; el contexto configurado de 204.800 tokens excede con holgura la memoria de estas tarjetas.
- Opciones de despliegue: vLLM o TGI para FP16 en GPU de datacenter; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Roboturn PEAR RL (este modelo) | 27,36 mil millones | 204.800 tokens configurados | Apache 2.0 | Hugging Face, 14 descargas |
| miscalculation/qwen38-r2-g2-lora-code-merged (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de robótica con RL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables con otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a la relación con su modelo base.

## Limitaciones y advertencias

- Modelo de investigación con muy baja adopción (14 descargas, 0 likes) y sin documentación externa; no se recomienda su uso en producción sin una evaluación propia.
- Las métricas de validación reportadas son internas del pipeline Roboturn (24/99 y 32/124) y no son comparables con benchmarks estándar de la comunidad.
- La model card advierte que el modelo de partida, el prompt, la API de nubes de puntos, el código fuente y el contexto configurado difieren de ejecuciones BASE anteriores, lo que invalida comparaciones directas con esos runs.
- El archivo `merge_info.json` retenido describe la fusión SFT original y no este hito de RL; el README y el `crc32.txt` copiados del SFT no deben usarse como tarjeta ni como sumas de verificación de estos pesos.
- Riesgo de alucinación en la generación de código Python y en las llamadas a `get_cloud`: el modelo puede producir scripts sintácticamente válidos pero semánticamente incorrectos para el entorno robótico.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del inglés técnico habitual en código.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación independiente y de garantías hace desaconsejable su despliegue sin auditoría previa.
- El tamaño del repositorio (111,3 GB) y la presencia de módulos FP32 dificultan su descarga y despliegue en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-sft-task124-t50-lr1e6-b32-20261202
- Modelo base: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code-merged
- Revisión del modelo base usada como origen: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code-merged/tree/8541d1a1dc6a00f782a402b59dffc4f245aedd9b
- Fuente de la receta (README_sft_start.md, revisión 851c0e5d0a5053bef0c2bb166bf74cf56ea676b1): no disponible como URL pública en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
