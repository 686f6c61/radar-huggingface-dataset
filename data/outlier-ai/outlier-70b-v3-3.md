# Outlier-Ai/Outlier-70B-V3.3

## Resumen

Outlier-70B-V3.3 es un checkpoint de investigación publicado por Outlier-Ai que se presenta como una mezcla de expertos (MoE) ternaria y cuantizada, construida como adaptador/overlay sobre el modelo base Qwen/Qwen2.5-32B-Instruct. El nombre comercial sugiere 70.000 millones de parámetros, pero la información disponible no desglosa el reparto entre parámetros totales y activos, ni el mecanismo exacto del overlay (tag "overlay", "sparse", "ternary"). Está orientado a inferencia local y en dispositivo (Mac con Apple Silicon, Windows), con etiquetas de eficiencia energética y edge-ai.

Su relevancia actual es limitada: la propia model card lo declara un artefacto histórico superado ("Superseded"), no incluido en la aplicación Outlier y preservado solo por reproducibilidad. El autor recomienda las series actuales Nano 4B, Lite 9B, Quick 26B y Core 27B. Con apenas 108 descargas y 1 "like", su interés es principalmente académico para estudiar adaptadores MoE de cuantización ternaria sobre modelos densos.

El repo tiene un tamaño de 0.0 GB y la librería declarada es transformers con código personalizado (`outlier_moe`), lo que implica que no es cargable con un `AutoModel` estándar sin el paquete específico. La licencia declarada es Apache 2.0 y cubre 15 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) ternaria sobre Qwen2.5-32B-Instruct, vía adaptador/overlay (código personalizado `outlier_moe`) |
| Parametros totales | 70.000 millones (según el nombre; desglose no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (quantized según tags); niveles disponibles no detallados |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamaño de repo 0.0 GB; no se listan artefactos safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `mixture-of-experts`, `moe`, `ternary`, `quantized`, `sparse` y `overlay`, con relación de base `adapter` respecto a Qwen/Qwen2.5-32B-Instruct. Esto indica un diseño que no redescribe un transformer desde cero, sino que superpone expertos dispersos de precisión ternaria sobre los pesos del Qwen2.5-32B-Instruct. Sin embargo, los detalles técnicos del overlay (número de expertos, estrategia de routing, criterio de poda, tamaño efectivo de los expertos) no están documentados en la información disponible.

No hay datos de entrenamiento: el campo `datasets` aparece vacío, no se declara número de tokens ni composición del corpus, y no se menciona RLHF, DPO ni métodos de alineación. El autor advierte explícitamente que las cifras técnicas de revisiones previas de la ficha deben tratarse como provisionales y que el checkpoint puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto. Las métricas reportadas proceden de experimentos internos, no de pruebas de liberación.

## Capacidades

- Generación de texto en 15 idiomas, con ejemplos en la card orientados a matemáticas y razonamiento lógico (problemas de proporciones, grids lógicas, problemas de cinemática).
- Razonamiento paso a paso habilitado por prompting ("Show reasoning step by step"), aunque no se documenta un modo "thinking" nativo.
- Resolución de problemas aritméticos verbales y lógica deductiva elemental, según los widgets de ejemplo.
- Soporte de conversación multi-turno en formato chat (mensajes con roles `user`/`assistant`).
- Etiqueta `mmlu-verified`, que sugiere evaluación sobre MMLU, si bien no se aportan cifras.
- No se documenta tool calling, function calling, uso de agentes, visión, audio ni capacidad de ejecución de código.
- Diseño orientado a despliegue local en Apple Silicon (macOS) y Windows vía aplicación de escritorio, con etiquetas de eficiencia energética.

## Casos de uso

- Reproducibilidad de investigación: reejecutar los experimentos internos de la línea Outlier V3.3 sobre un Qwen2.5-32B-Instruct base fijado, útil para validar adaptadores MoE ternarios con código personalizado.
- Estudio de cuantización ternaria en MoE: analizar cómo se comporta un overlay de precisión ternaria frente a un modelo denso completo en términos de tamaño y calidad de salida.
- Docencia en arquitectura de modelos: mostrar en clase la estructura de un adaptador sparsely routed sobre un transformer denso de 32B.
- Asistencia matemática básica con razonamiento explícito: problemas de regla de tres, lógica de eliminación y cinemática elemental, tal como se proponen en los ejemplos de la card.
- Prototipos de inferencia local en Mac: validar el pipeline de la app Outlier sobre Apple Silicon antes de migrar a los modelos recomendados (Nano 4B, Lite 9B).
- Evaluación comparativa de eficiencia energética: usar el checkpoint como referencia para medir consumo y latencia de un MoE ternario frente a alternativas de cuantización estándar (4/8 bits).
- Generación multilingüe en prototipos: aprovechar los 15 idiomas declarados para pruebas de traducción y redacción breve antes de adoptar una tier superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card solo incluye la etiqueta `mmlu-verified` sin cifras y advierte de que los números mencionados en revisiones anteriores eran provisionales y procedentes de experimentos internos.

## Requisitos de hardware

- VRAM estimada: no disponible. Con un tamaño de repo declarado de 0.0 GB no hay cifras de pesos almacenados; un MoE ternario de 70B teóricamente podría rondar decenas de GB si los parámetros activos son dispersos, pero no hay datos que lo confirmen.
- GPU recomendadas: no disponible. Las etiquetas apuntan a Apple Silicon (Mac) como plataforma objetivo, no a GPUs CUDA específicas.
- Cabe en consumer GPU: no disponible por falta de peso efectivo documentado; presuntamente no en GPUs con menos de 24 GB salvo que el overlay ternario reduzca drásticamente el footprint.
- Opciones de despliegue: la librería declarada es `transformers` con código personalizado (`outlier_moe`), lo que descarta en principio vLLM, llama.cpp u Ollama sin conversión previa; no se documenta soporte para TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-70B-V3.3 | 70B (activos no disponibles) | No disponible | Apache-2.0 | Investigación superada |
| Qwen2.5-32B-Instruct (base) | 32B densos | 128K (estándar Qwen2.5) | Apache-2.0 | Soporte activo de Alibaba |
| Outlier Nano 4B / Lite 9B | 4B / 9B | No disponible | No disponible | Recomendados por el autor |
| Outlier Quick 26B / Core 27B | 26B / 27B | No disponible | No disponible | Recomendados por el autor |

No hay datos públicos de rendimiento de V3.3 para una comparación cuantitativa; las alternativas procedurales son las tiers actuales del propio autor.

## Limitaciones y advertencias

- Artefacto histórico: la card declara explícitamente que está superado y que no debe usarse como recomendación de producción.
- Procedencia de métricas: los números reportados internamente pueden no reproducirse y la card pide tratar toda afirmación técnica de revisiones anteriores como provisional.
- Código personalizado: requiere `trust_remote_code` y el módulo `outlier_moe`, con el riesgo de seguridad y mantenimiento que ello conlleva.
- Estado del repo: tamaño 0.0 GB, sin artefactos de pesos listados, lo que impide verificar cuantizaciones disponibles ni formato real.
- Riesgo de alucinación: no evaluado; con arquitectura MoE sobre un modelo de 32B cuantizado en ternario, los errores de razonamiento puntual son plausibles.
- Idiomas: 15 declarados, pero sin evaluación por idioma publicada; el rendimiento en idiomas minoritarios del listado (nl, pl, th, vi) no está verificado.
- Uso comercial: la licencia Apache-2.0 lo permite en teoría, pero la card no cubre garantías sobre el código personalizado ni sobre la naturaleza experimental del overlay.
- Sin datos de contexto: no se aclara si hereda el contexto de Qwen2.5-32B-Instruct ni si el overlay lo altera.
- Riesgo de sesgos: no documentado; hereda los sesgos del modelo base y del corpus de entrenamiento de Qwen2.5.
- No se documenta tool calling ni uso en agentes, por lo que no es apto para orquestación automatizada sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-70B-V3.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Aplicación Outlier: https://outlier.host/
