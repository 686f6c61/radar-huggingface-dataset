# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465

## Resumen

`patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento de 465 pasos (batch size 32) que forma parte de un experimento de investigación en torno al repositorio `imagined-experience`, cuyo nombre sugiere trabajo sobre aprendizaje por experiencia imaginada o simulación interna. El modelo se distribuye únicamente como pesos, sin estado del optimizador, y está pensado para reproducir el entrenamiento, no como un modelo listo para producción.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los safetensors del repositorio (7,2 GB). La ventana de contexto, los idiomas y las capacidades concretas no se detallan en la model card, por lo que se asumen las del modelo base, pero no se confirman. El interés de esta ficha es documentar un artefacto de investigación reproducible más que un modelo comercial.

La relevancia es limitada: cuenta con 5 descargas y 0 likes, y el autor no publica benchmarks ni evaluación. Es útil como referencia para quienes sigan la línea de trabajo de `imagined-experience` o quieran inspeccionar el efecto de un ajuste fino corto sobre Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponible en la model card (el modelo base soporta 8 idiomas oficiales) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. El ajuste fino se realizó durante 465 pasos con batch size 32 (run `NR_RUN=srrswq38`, brazo `SRreal`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). No se especifican la tasa de aprendizaje, la composición del dataset, el número de tokens vistos ni si hubo RLHF o DPO adicional; el autor solo indica que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

No se documenta ninguna innovación técnica propia del ajuste. El nombre del experimento (`imagined-experience`, `ILSRallturns`) apunta a una línea de investigación sobre experiencia imaginada y turnos completos, pero la model card no aporta detalles metodológicos ni resultados. Al ser un checkpoint intermedio de un schedule de 465 pasos, no hay garantía de que el entrenamiento haya convergido ni de que el modelo supere al base en ninguna tarea.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a instrucciones, sujeto a la posible degradación o especialización introducida por el ajuste fino.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el modelo base lo soporta, pero el ajuste puede haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no confirmadas en la model card; el base cubre inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Modo thinking, visión o audio: no disponibles.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint y el directorio `resume/` permiten replicar el entrenamiento de 465 pasos con la misma configuración y los mismos hashes de dataset, útil para validar resultados de la línea `imagined-experience`.
- Análisis del efecto de ajustes finos cortos: comparar este checkpoint con Llama 3.2 3B Instruct en tareas controladas para medir cuánto cambia el comportamiento tras 465 pasos con batch 32.
- Estudio de dinámica de entrenamiento: al ser un checkpoint final de un schedule corto, sirve para inspeccionar la deriva de pesos y la pérdida respecto al modelo base.
- Base para nuevos ajustes: punto de partida para experimentos posteriores dentro del mismo repositorio, siempre que se respete la licencia llama3.2.
- Docencia y divulgación: ejemplo práctico de artefacto de investigación publicado en Hugging Face con pesos y configuración de reanudación.
- Evaluación de seguridad y sesgos en checkpoints intermedios: comprobar si un ajuste fino breve sobre un modelo alineado introduce regresiones en rechazo de contenido dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con pico total de 6-8 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB de pesos, con pico total de 4-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors, requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465 | 3.606.752.256 | No disponible | llama3.2 | Hugging Face (5 descargas) | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente disponible | Modelo base alineado, con evaluación publicada |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Gemma-2-2B-it | 2.610 millones | 8.192 tokens | Gemma Terms of Use | Hugging Face | Alternativa de Google, contexto más corto |

La comparación directa con el modelo base es la más relevante: este checkpoint no documenta mejoras medibles y su licencia y arquitectura son idénticas. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y la ausencia de evaluación en este fine-tune.

## Limitaciones y advertencias

- No hay evaluación publicada: se desconoce si el ajuste mejora, mantiene o degrada las capacidades del modelo base.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros y potencialmente agravado por un ajuste fino corto sin evaluación de alineación.
- Sesgos conocidos: no documentados en este checkpoint; hereda los del modelo base, que no se detallan en la model card.
- Limitaciones de contexto e idioma: no confirmadas; la model card no especifica ventana ni idiomas, por lo que no se debe asumir el contexto de 128K del base sin verificación.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, obligaciones de atribución y restricciones para entidades con más de 700 millones de usuarios mensuales; conviene revisar el texto completo antes de un uso en producción.
- Es un checkpoint intermedio de un schedule de 465 pasos sin garantía de convergencia; no se recomienda para producción sin una evaluación propia.
- El repositorio no incluye el estado del optimizador, por lo que la reanudación exacta del entrenamiento requiere la configuración de `resume/` y la máquina original.
- Trazabilidad limitada: 5 descargas y 0 likes, sin pipeline declarado ni discusión asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
