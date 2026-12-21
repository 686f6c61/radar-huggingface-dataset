# SlayerLab/Wrobel-1.7B-Preview

## Resumen

Wrobel-1.7B-Preview es un modelo de lenguaje base bilingüe polaco/inglés desarrollado por SlayerLab (Fabryka AI) a partir de LiquidAI/LFM3-1.7B-Base mediante entrenamiento continuado (CPT) de parámetros completos sobre 1.000 millones de tokens, con un reparto 50/50 entre polaco e inglés. El objetivo es reforzar las capacidades en polaco del modelo original sin degradar el rendimiento en inglés, un equilibrio difícil de conseguir en modelos pequeños.

El modelo conserva la arquitectura híbrida de LFM3 (Liquid Foundation Model 3), con 1,73 mil millones de parámetros repartidos en 24 capas que combinan convoluciones cortas con compuerta, atención de ventana deslizante y atención global. El entrenamiento emplea un cooldown WSD (warmup-stable-decay) con coseno lento, que reduce la tasa de aprendizaje de 2e-5 a 1e-6.

Es relevante porque demuestra que un CPT bien diseñado con replay de inglés puede mejorar el polaco en más de 5 puntos porcentuales en MultiBLiMP-PL manteniendo o mejorando 8 de 11 benchmarks de inglés. Se publica como checkpoint base de vista previa, sin ajuste de instrucciones, orientado a desarrolladores que quieran evaluar el modelo o continuar su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida LFM3: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parametros totales | 1,73B (1.728.801.536 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | LFM Open License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

Datos adicionales: vocabulario de 128.000 tokens (tokenizador LFM3 sin cambios), tamaño del repositorio 6,9 GB, pipeline text-generation.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y mantiene su arquitectura híbrida de 24 capas: 13 capas de convolución corta con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta combinación busca reducir el coste computacional de la atención completa manteniendo capacidad de modelado de contexto largo, aunque la longitud exacta de contexto no se indica en la información disponible.

El entrenamiento consistió en un CPT de parámetros completos sobre 1.000 millones de tokens con una mezcla 50/50 de polaco e inglés. La parte polaca se compone de `polish-dynaword` (49%) y `technika-i-nauka` (1%); la parte inglesa de `fineweb-edu` (30%), `dolmino` STEM/Math/Code (15%) y `english-technical-1b` (5%). Se aplicó un cooldown WSD con coseno lento que reduce la tasa de aprendizaje de 2e-5 a 1e-6. El entrenamiento se ejecutó en una NVIDIA H200 SXM con 43,5k–44,7k tokens/s (micro=8, 262.144 tokens por paso, maestro en FP32, BF16 y FA3). No se menciona RLHF ni DPO; es un checkpoint base.

## Capacidades

- Generación de texto en polaco e inglés como modelo base (sin ajuste de instrucciones).
- Modelado de lenguaje y continuaciones de texto; no está optimizado para seguir instrucciones ni para conversación, pese a la etiqueta "conversational" del Hub.
- Mejora en conocimiento gramatical y morfológico del polaco (MultiBLiMP-PL: 94,41%).
- Razonamiento social básico (Social IQa: 44,01%).
- Comprensión de lenguaje natural en inglés (BLiMP: 80,51%).
- Soporte de tool calling / function calling: no disponible (no es un modelo instruido).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de CPT en polaco: el modelo sirve como referencia reproducible para medir cuánto mejora el polaco un CPT de 1.000 millones de tokens con replay de inglés, gracias a los scripts publicados en Fabryka-AI/fabryka-experiments.
- Punto de partida para ajuste de instrucciones en polaco: al ser un checkpoint base con buen rendimiento en MultiBLiMP-PL, es adecuado como base para SFT o DPO orientados a asistentes en polaco.
- Generación de texto y autocompletado en aplicaciones polacas: puede usarse en tareas de continuación de texto o generación de borradores en polaco donde no se requiera seguimiento estricto de instrucciones.
- Investigación en arquitecturas híbridas: permite estudiar el comportamiento de capas de convolución corta combinadas con atención deslizante y global en un modelo de 1,73B, y comparar con el base original.
- Procesamiento de documentación técnica bilingüe: la mezcla de entrenamiento incluye `technika-i-nauka` y `dolmino` STEM/Math/Code, lo que lo hace útil para experimentos de modelado de texto técnico en polaco e inglés.
- Benchmarking de retención de inglés tras CPT: útil para validar metodologías de replay (8 de 11 benchmarks de CodeSOTA mejoran respecto al base) en proyectos de adaptación lingüística.
- Prototipado de bajo coste en entornos con recursos limitados: con 1,73B de parámetros, es viable experimentar en GPU de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (CodeSOTA, FP32):

| Benchmark | LFM3-1.7B-Base | Wrobel 754M Plateau | Wrobel 1.00B WSD | Delta vs LFM3 |
|---|---|---|---|---|
| MultiBLiMP-PL | 89,15% | 93,58% | 94,41% | +5,26 pp |
| Social IQa | 42,73% | 43,71% | 44,01% | +1,28 pp |
| BLiMP (EN) | 79,30% | 80,39% | 80,51% | +1,21 pp |
| ARC | No disponible (tabla truncada en la información) | No disponible | No disponible | No disponible |

La model card indica además que 8 de 11 benchmarks de CodeSOTA mejoran respecto al base y que 9 de 11 mejoran respecto al checkpoint plateau de 754,2M tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1,73B en BF16 requiere aproximadamente 3,5 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 1,8 GB y en 4 bits unos 1 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas para inferencia. El entrenamiento se realizó en 1× NVIDIA H200 SXM.
- GPU de consumo: por tamaño, es plausible que quepa en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, pero no hay confirmación oficial.
- Opciones de despliegue: el Hub indica compatibilidad con `transformers` y `endpoints_compatible`, con `custom_code` (requiere confiar en código remoto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia. Durante el entrenamiento se alcanzaron 43,5k–44,7k tokens/s en H200 SXM (micro=8, 262.144 tokens por paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-1.7B-Preview | 1,73B | No disponible | MultiBLiMP-PL 94,41%; BLiMP 80,51% | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,73B | No disponible | MultiBLiMP-PL 89,15%; BLiMP 79,30% | LFM Open License v1.0 | Hugging Face |
| Otros modelos bilingües PL/EN de ~1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es con su modelo base, LFM3-1.7B-Base: Wrobel mejora +5,26 pp en MultiBLiMP-PL, +1,28 pp en Social IQa y +1,21 pp en BLiMP manteniendo la misma arquitectura y licencia. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base de vista previa: no está ajustado para seguir instrucciones ni para conversación, pese a la etiqueta "conversational" del Hub.
- Riesgo de alucinación: al ser un modelo base de 1,73B, puede generar contenido factualmente incorrecto; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documentan sesgos conocidos, pero los datos de entrenamiento (`polish-dynaword`, `fineweb-edu`, etc.) pueden introducir sesgos propios de corpus web.
- Limitaciones de idioma: solo polaco e inglés; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto: no se especifica en la información disponible, lo que dificulta planificar aplicaciones con contexto largo.
- Restricciones de licencia: LFM Open License v1.0 (licencia "other"); es necesario revisar el archivo LICENSE para conocer las condiciones exactas de uso comercial.
- Requiere `custom_code` en transformers (trust_remote_code), lo que implica ejecutar código del autor.
- La tabla de benchmarks está truncada en la información disponible (solo se ven tres benchmarks completos), por lo que no se puede verificar el detalle de los 11 benchmarks mencionados.
- El checkpoint es una vista previa ("Preview") y puede no representar la versión final del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Scripts de entrenamiento: https://github.com/Fabryka-AI/fabryka-experiments/tree/main/projects/lfm3/lfm3-1.7b-cpt-pl-en/scripts
- Licencia: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview/blob/main/LICENSE
- Banner: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview/resolve/main/assets/wrobel_banner.jpg
- Gráfica de progresión MultiBLiMP-PL: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview/resolve/main/assets/wrobel_jump.png
