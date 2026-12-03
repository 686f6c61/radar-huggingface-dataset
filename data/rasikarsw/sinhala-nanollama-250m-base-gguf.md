# rasikarsw/Sinhala-NanoLlama-250M-Base-GGUF

## Resumen

Sinhala-NanoLlama-250M-Base es un modelo de lenguaje fundacional de 243,4 millones de parámetros entrenado desde cero en PyTorch para el idioma cingalés (sinhala). Lo desarrolla el usuario independiente rasikarsw y sigue la arquitectura Llama-3, con 24 capas, dimensión oculta de 896 y atención GQA de 14 cabezas de consulta y 7 de clave/valor. Su propósito es ofrecer una base ligera y abierta para generación de texto en cingalés, un idioma con escasa representación en los grandes modelos multilingües.

El repositorio que nos ocupa contiene únicamente la exportación GGUF en precisión F16 (488 MB) del checkpoint base, pensada para ejecución local con llama.cpp y LM Studio. No es un modelo de chat: está diseñado para continuación de texto, completado de artículos e historias, y como punto de partida para ajuste fino. Para uso conversacional el autor remite a la variante Instruct de la misma familia.

Su relevancia radica en tres factores: es un modelo entrenado íntegramente desde cero (no un ajuste de un modelo mayor), está especializado en un idioma de bajos recursos y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Con una ventana de contexto de 2048 tokens y un tokenizador BPE de 32K vocabulario específico para cingalés, cubre escenarios de generación de texto corto y medio en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3 (transformer decoder-only, GQA, SwiGLU, RMSNorm, RoPE intercalado con theta=500000) |
| Parametros totales | 243.411.840 (243,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 (16 bits sin perdida) en este repositorio; el modelo base en PyTorch admite otras cuantizaciones vía llama.cpp, aunque no se listan en la model card |
| Idiomas soportados | Cingalés (si) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, 488 MB); el modelo base original se distribuye en PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura Llama-3: 24 capas, dimensión de modelo 896, 14 cabezas de consulta y 7 de clave/valor (GQA), FFN SwiGLU de dimensión 2432, normalización RMSNorm y RoPE intercalado con theta de 500000. El tokenizador es un BPE de 32K de vocabulario construido para cingalés, lo que mejora la eficiencia de codificación frente a tokenizadores multilingües genéricos.

El preentrenamiento se realizó sobre 1.570 millones de tokens combinando FineWeb-2 (subconjunto sin_Sinh) tras limpieza y reparación de caracteres ZWJ, más cuatro pasadas sobre Wikipedia en cingalés. El autor reporta una pérdida de validación de 3,496 y una perplejidad de validación de 33,0. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones en este checkpoint base; esas etapas corresponden a la variante Instruct de la familia.

## Capacidades

- Generación y continuación de texto en cingalés: completado de artículos, historias y párrafos a partir de un prefijo.
- Modelo base sin plantilla de chat: no está alineado para diálogo ni para seguir instrucciones de forma fiable.
- Tokenizador específico de cingalés con 32K de vocabulario, que reduce el número de tokens por palabra frente a tokenizadores multilingües.
- Capacidad de servir como punto de partida para ajuste fino supervisado o instruccional en cingalés.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al cingalés; no se documenta competencia en otros idiomas.

## Casos de uso

- Continuación de texto editorial en cingalés: dado un titular o un párrafo inicial, el modelo completa artículos breves o notas de blog. Es adecuado por su entrenamiento específico en el idioma y su bajo coste de ejecución.
- Generación de borradores de contenido web en cingalés: con 2048 tokens de contexto puede producir fragmentos de varios cientos de palabras que un editor humano revisa y corrige, acelerando la redacción en un idioma con pocas herramientas.
- Base para ajuste fino supervisado: investigadores pueden partir de estos pesos para entrenar tareas concretas (clasificación, resumen, extracción) con datasets pequeños en cingalés, gracias a la licencia Apache 2.0 y al formato PyTorch del modelo original.
- Experimentación académica en modelos de bajos recursos: sirve como referencia reproducible de un transformer Llama-3 de 243 M entrenado desde cero para un idioma de bajos recursos, útil en estudios sobre tokenización y calidad de datos.
- Prototipado en dispositivos sin GPU: al ocupar unos 500 MB en RAM, puede ejecutarse en CPU y en equipos modestos para validar ideas de producto antes de escalar a modelos mayores.
- Generación de texto offline en entornos con conectividad limitada: mediante llama.cpp o LM Studio se despliega localmente sin dependencia de servicios en la nube, útil en contextos educativos o de investigación de campo en Sri Lanka.
- Aumento de datos sintéticos en cingalés: el modelo puede generar variaciones de frases para ampliar corpus de entrenamiento de otros sistemas, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación del preentrenamiento: pérdida de validación de 3,496 y perplejidad de validación de 33,0 sobre el corpus de entrenamiento (FineWeb-2 sin_Sinh más Wikipedia en cingalés). No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multilingües.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 500 MB para el archivo GGUF F16 de 488 MB, más el espacio de contexto y el estado de inferencia.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) y también en CPU.
- GPU profesionales (A100, H100) no son necesarias; el modelo está pensado para hardware modesto.
- Opciones de despliegue: llama.cpp (CLI y servidor), LM Studio, y cualquier runtime compatible con GGUF de arquitectura LLM_ARCH_LLAMA. El checkpoint PyTorch original requiere un entorno propio de PyTorch.
- Latencia y throughput: no se publican cifras concretas; el autor indica que funciona con rapidez en CPU y GPU de consumo. Con 243 M de parámetros y contexto de 2048, la generación en CPU es viable para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sinhala-NanoLlama-250M-Base (este) | 243,4 M | 2.048 | Cingalés | Apache 2.0 | GGUF F16, PyTorch | Entrenado desde cero para cingalés; sin benchmarks públicos |
| Sinhala-NanoLlama-250M-Instruct | 243,4 M | 2.048 | Cingalés | Apache 2.0 | GGUF F16, PyTorch | Misma base con ajuste instruccional ChatML; orientado a chat |
| Modelos multilingües pequeños (p. ej. variantes de menos de 1B de parámetros) | Variable | Variable | Multilingüe | Variable | Variable | No disponible en la información proporcionada; comparación no verificable con datos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación más directa y verificable es con la variante Instruct de la propia familia, que comparte arquitectura y tamaño pero añade alineación para diálogo.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene diálogo de forma fiable; para conversación debe usarse la variante Instruct.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo, especialmente más allá de los primeros cientos de tokens; requiere revisión humana en cualquier uso productivo.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en cingalés: no se garantiza un comportamiento correcto en otros idiomas.
- Sesgos potenciales heredados de FineWeb-2 y Wikipedia en cingalés, sin documentación de mitigación ni evaluaciones de sesgo en la información disponible.
- Con 243 M de parámetros y 1,57B de tokens de entrenamiento, su capacidad de razonamiento, matemáticas y conocimiento factual es limitada por diseño.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad o idoneidad del modelo para producción.
- El repositorio solo contiene la cuantización F16; no se listan cuantizaciones de menor precisión (Q4, Q8, etc.) en la información disponible.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base-GGUF
- Modelo base en PyTorch: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base
- Variante Instruct en PyTorch: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct
- Variante Instruct en GGUF: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct-GGUF
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (cingalés): https://huggingface.co/datasets/wikimedia/wikipedia
