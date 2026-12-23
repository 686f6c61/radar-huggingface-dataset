# Outlier-Ai/Outlier-Compact-27B-MLX-4bit

## Resumen

Outlier-Compact-27B-MLX-4bit es una cuantización en 4 bits para MLX de un checkpoint de la familia Outlier, derivada del modelo base Qwen/Qwen3.6-27B (arquitectura Qwen 3.5/3.6, transformer denso). El autor, Outlier-Ai, la publica como artefacto de investigación orientado a Apple Silicon (M1, M2, M3, M4) para ejecución local y offline de generación de texto. El repositorio ocupa 15,2 GB e incluye pesos en formato safetensors compatibles con la librería `mlx` y la etiqueta `deprecated`.

La model card indica explícitamente que este repositorio precede a la línea Outlier v1.8 y que ya no es la descarga recomendada: ha sido sustituido por los modelos Outlier Nano 4B, Lite 9B, Quick 26B y Core 27B, además de la variante Vision 3.8 27B. Las cifras técnicas que aparecían en revisiones anteriores de la card se describen como provisionales y procedentes de experimentos internos, no de pruebas de release. Por tanto, esta ficha debe leerse como referencia histórica y de reproducibilidad, no como recomendación de producción.

Su relevancia actual es limitada: sirve para entender la evolución de la línea Outlier y para reproducir experimentos sobre cuantización 4-bit en MLX con un modelo de 27B de parámetros, pero no se recomienda para nuevos despliegues dado su estado deprecado y la ausencia de benchmarks verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5/3.6, tag `qwen3_5`, base Qwen/Qwen3.6-27B) |
| Parametros totales | 27B (según el nombre del checkpoint y el modelo base; no verificado en la información disponible) |
| Parametros activos | No disponible (el modelo base no se indica como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantización MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-27B, de la familia Qwen 3.5/3.6, una arquitectura transformer densa de aproximadamente 27B de parámetros. Esta versión concreta aplica una cuantización uniforme de 4 bits para el runtime MLX de Apple, lo que reduce el tamaño del repositorio a 15,2 GB y permite ejecución en memoria unificada de chips Apple Silicon. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias en el modelo base, y la card no documenta ningún pipeline de post-entrenamiento específico para esta variante.

La model card advierte de que el repositorio es un artefacto de investigación que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final. No se describen innovaciones técnicas propias de esta versión (no hay mención a decodificación especulativa, atención lineal ni mecanismos híbridos). Todo lo que se sabe de arquitectura proviene del modelo base Qwen3.6-27B, no de documentación específica del checkpoint cuantizado.

## Capacidades

- Generación de texto conversacional en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Ejecución local y offline en macOS sobre Apple Silicon (etiquetas `on-device`, `offline`, `local-llm`).
- Integración con la librería `mlx` y el ecosistema MLX de Apple.
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen3.6-27B, aunque no se documenta explícitamente en la card.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta explícitamente el uso de etiquetas think en la card.

## Casos de uso

- Reproducción de experimentos de cuantización 4-bit en MLX: el repositorio permite reproducir los resultados internos de Outlier-Ai sobre cuantización de un modelo de 27B en Apple Silicon, útil para investigación sobre técnicas de compresión.
- Evaluación comparativa de la línea Outlier: sirve como referencia histórica para comparar el rendimiento de Compact 27B frente a los modelos posteriores (Nano 4B, Lite 9B, Quick 26B, Core 27B) en el mismo hardware.
- Desarrollo de aplicaciones locales en macOS: al ejecutarse con MLX sobre memoria unificada, puede integrarse en prototipos de asistentes conversacionales offline en Mac con M1 a M4.
- Generación de texto multilingüe en local: los 15 idiomas declarados permiten probar pipelines de traducción o generación multilingüe sin conexión a la nube.
- Estudio de la degradación por cuantización: comparar la salida de esta versión 4-bit con el modelo base Qwen/Qwen3.6-27B en tareas de generación permite medir la pérdida de calidad introducida por la cuantización.
- Base para ajuste fino experimental: al ser un artefacto de investigación, puede servir como punto de partida para probar adaptadores o variantes de cuantización en MLX, siempre que se asuma su estado deprecado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de revisiones anteriores procedían de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 15,2 GB en disco; en ejecución con MLX 4-bit se espera un consumo de memoria unificado del orden de 15-18 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (etiquetas de la card). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) al estar empaquetado para MLX.
- Cabe en equipos consumer Apple con memoria unificada de 16 GB o superior; en configuraciones de 8 GB no es viable por el tamaño del checkpoint.
- Opciones de despliegue: librería `mlx` en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Compact-27B-MLX-4bit | 27B (base Qwen3.6-27B) | No disponible | Apache 2.0 | Deprecado | Hugging Face (MLX 4-bit) |
| Outlier-Core-27B-MLX-4bit | 27B (base Qwen3.6-27B) | No disponible | Apache 2.0 (según modelo base) | Activo (recomendado por el autor) | Hugging Face (MLX 4-bit) |
| Outlier-Quick-26B-MLX-4bit | 26B | No disponible | Apache 2.0 (según modelo base) | Activo | Hugging Face (MLX 4-bit) |
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | Apache 2.0 (según modelo base) | Activo, gratuito | Hugging Face (MLX 4-bit) |
| Qwen/Qwen3.6-27B | 27B | No disponible | Apache 2.0 | Modelo base | Hugging Face |

La comparativa se limita a la propia línea Outlier y al modelo base, ya que la información disponible no incluye benchmarks ni especificaciones detalladas de contexto que permitan contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo deprecado: la model card indica explícitamente que ha sido sustituido por la línea Outlier v1.8 y que no es la descarga recomendada.
- Artefacto de investigación: puede contener adaptadores, overlays o variantes de cuantización experimentales no incorporadas al producto final.
- Sin benchmarks verificados: las cifras técnicas de revisiones anteriores se describen como provisionales y de experimentos internos.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 27B cuantizado a 4 bits, es esperable cierta degradación frente al modelo base, pero no hay mediciones publicadas.
- Sesgos: no documentados.
- Restricción de plataforma: empaquetado para MLX y Apple Silicon; no es directamente usable en GPU NVIDIA ni en entornos Linux estándar sin conversión.
- Licencia Apache 2.0: permite uso comercial, pero el estado deprecado desaconseja su empleo en producción.
- Idiomas: la lista de 15 idiomas es la declarada en los metadatos; no se documenta la calidad por idioma.
- No se documenta soporte de tool calling, agentes ni visión, por lo que no debe asumirse en integraciones que los requieran.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
