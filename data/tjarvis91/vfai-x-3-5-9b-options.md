# tjarvis91/vfai-x-3.5-9b-options

## Resumen

VFAi-X 3.5 9B Options es un checkpoint de investigación archivado, derivado por fine-tuning de Qwen/Qwen3.5-9B, orientado a clasificación de contexto de mercado y lectura de gráficos financieros en un pipeline de imagen-texto. Lo desarrolla Thomas D. Jarvis (JE Horizon LLC) bajo el paraguas del proyecto Qovaryx, y se distribuye con licencia Apache-2.0. El modelo conserva la arquitectura multimodal de su base (`Qwen3_5ForConditionalGeneration`) con 9.409.813.744 parámetros totales en pesos safetensors.

Su relevancia actual es más documental que operativa: el propio autor lo marca como linaje legacy congelado en investigación exploratoria y sin ventaja de trading demostrada. La model card declara explícitamente que las etiquetas de salida (`BUY`, `SELL`, `HOLD`, `NO_TRADE`, regímenes o patrones) son convenciones de formato de prompt y no señales de trading validadas. La evaluación se limita a comprobaciones de coincidencia de prompts sobre conjuntos estáticos, sin validación forward-disjoint ni sobre cadenas de opciones reales.

Para un desarrollador o investigador, el interés está en examinar cómo se comporta un fine-tuning multimodal de Qwen3.5-9B sobre datos financieros y en reutilizar el formato de clasificación, no en desplegarlo como sistema de decisión de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de `Qwen3_5ForConditionalGeneration` (Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF declaradas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 99,8 GB, pesos sharded) |

## Arquitectura y entrenamiento

El modelo parte de los pesos fundacionales de Qwen/Qwen3.5-9B y se presenta como un fine-tuning de tipo `image-text-to-text`, con configuración multimodal (`qwen3_5`) y ficheros de tokenizer y processor incluidos. El pipeline declarado es imagen-texto, lo que encaja con la tarea objetivo de interpretar gráficos y clasificar contexto de mercado.

No se publican detalles del dataset de fine-tuning: ni número de tokens, ni composición, ni si hubo RLHF, DPO o preferencias. La model card indica que las comprobaciones históricas se basaron en coincidencia de prompts sobre conjuntos estáticos, y que esas pruebas no sobreviven a spreads bid-ask reales, compresión de volatilidad implícita, comisiones ni restricciones de tamaño de lote de contratos. El autor también señala que las rutas de carga en `transformers` y de servicio con vLLM no se revalidaron en la actualización de documentación de diciembre de 2026.

## Capacidades

- Generación de texto conversacional en inglés sobre la base Qwen3.5-9B.
- Entrada multimodal imagen-texto: lectura de gráficos y contexto visual de mercado.
- Clasificación con etiquetas de convención de prompt (`BUY`, `SELL`, `HOLD`, `NO_TRADE`, etiquetas de régimen o patrón).
- Razonamiento multi-turno conversacional heredado del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según metadatos.
- Modo thinking, visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre fine-tuning multimodal financiero: reproducir el pipeline de ajuste de Qwen3.5-9B sobre pares imagen-texto de gráficos para estudiar qué señales aprende y cuáles no, usando el checkpoint como referencia archivada.
- Análisis de formato de clasificación: emplear las etiquetas de régimen y patrón como esquema de anotación en experimentos de etiquetado de contexto de mercado, sin interpretarlas como señal operativa.
- Evaluación de robustez de modelos financieros: servir el modelo en un banco de pruebas para medir cómo degrada su clasificación ante ruido visual, cambios de escala o gráficos sintéticos frente a reales.
- Docencia y divulgación: ilustrar los límites de los modelos vision-language aplicados a finanzas, contrastando las salidas del modelo con datos de mercado reales.
- Auditoría de linajes de modelos: comparar este fine-tuning con los bases Qovaryx inicializados desde cero para estudiar el efecto de partir de pesos Qwen frente a inicialización aleatoria.
- Reutilización del formato de prompt: extraer el esquema de clasificación y el processor para integrarlo en un pipeline propio de extracción de contexto de mercado con un modelo base distinto y validación externa.
- Referencia de empaquetado: usar la estructura del repo (safetensors sharded, configuración, tokenizer y processor) como plantilla para publicar checkpoints de investigación con trazabilidad de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente `n = 0` pruebas de net-edge sobre cadenas de opciones reales y ninguna afirmación de precisión predictiva o rentabilidad forward-disjoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): en torno a 19 GB solo para pesos, más overhead de activaciones y del codificador visual; presupuesto práctico de 24 GB o más.
- GPU recomendadas para servicio en precisión completa: A100 40/80 GB, H100, L40S.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado; para contextos largos o batch mayor conviene cuantización, que no está publicada en el repo.
- Opciones de despliegue: `transformers` con soporte de configuración multimodal `qwen3_5`; vLLM no fue revalidado según la model card. No hay variantes GGUF ni Ollama declaradas.
- Latencia y throughput: no disponible. El repo ocupa 99,8 GB, lo que sugiere múltiples revisiones o artefactos adicionales además de los pesos principales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| VFAi-X 3.5 9B Options | 9,41 B | no disponible | imagen-texto | Apache-2.0 | Archivado, sin benchmarks |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | texto (y multimodal en variantes) | según upstream Qwen | Activo, upstream |
| Bases Qovaryx scratch | no disponible | no disponible | no disponible | no disponible | Inicialización aleatoria, linaje separado |

La comparación relevante es contra su propio modelo base: VFAi-X añade el ajuste financiero y el empaquetado de investigación, pero no publica métricas que permitan afirmar mejora sobre Qwen3.5-9B en ninguna tarea medible.

## Limitaciones y advertencias

- Checkpoint archivado y congelado: el autor lo etiqueta como legacy y no mantiene afirmaciones de rendimiento ni de readiness.
- Sin evidencia de ventaja operativa: la auditoría sobre cadenas de opciones reales no mostró edge estadísticamente fiable; las etiquetas de salida son convenciones de prompt, no señales de inversión.
- Riesgo de alucinación: al ser un modelo generativo multimodal sin validación sobre datos reales, puede producir clasificaciones plausibles pero incorrectas.
- Sesgos: no documentados; el entrenamiento se limita a inglés y a un dominio financiero estrecho, con posible sobreajuste a los formatos de prompt usados en las pruebas internas.
- Limitaciones de idioma: solo inglés según metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos y la atribución de Qwen upstream y del autor del fine-tuning.
- Caveat de producción: las rutas de carga en `transformers` y de servicio en vLLM no se revalidaron en diciembre de 2026; verificar compatibilidad de versión antes de desplegar.
- No debe usarse como sistema de recomendación de inversión ni para trading autónomo; el propio autor declara esa actividad en pausa permanente hasta cumplir su barra de readiness predeclarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- Revisión archivada: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options/tree/33b66dadbd93ef77702ebf3a0fbc7454dd805a3f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección de investigación: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigación: https://jehorizon.com/research/
- Barra de readiness para IA de trading: https://jehorizon.com/research/trading-readiness-bar/
- Repositorio de resúmenes y citas: https://github.com/jarvist0254/research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Aplicación Qovaryx: https://jehorizon.com/qovaryx/
- Metodología Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
