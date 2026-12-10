# tjarvis91/vfaix-vpa-options-trader

## Resumen

VFAi-X VPA / Franken-B es un checkpoint de investigación multimodal (image-text-to-text) derivado de Qwen3.5-9B mediante un merge de pesos con el modelo tjarvis91/vfai-x-3.5-9b-options. Lo publica tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon) y está orientado a experimentos de análisis de gráficos financieros y contexto de mercado. El autor lo clasifica explícitamente como un artefacto histórico y congelado, no como un producto operativo.

El modelo resuelve la tarea de clasificación experimental de señales sobre opciones (etiquetas como BUY, SELL, HOLD, NO_TRADE o etiquetas de régimen VPA), partiendo de una base Qwen3.5 de 9.400 millones de parámetros con capacidades de visión. La relevancia actual es limitada y fundamentalmente documental: la model card de diciembre de 2026 declara que la verificación sobre cadenas de opciones reales, sin precios sintéticos de Black-Scholes, no demostró ninguna ventaja estadísticamente fiable, y que el trading autónomo asistido por IA queda en pausa permanente.

Es, por tanto, un caso de estudio sobre merges de adaptadores y auditoría de regresiones más que un modelo para producción. El autor advierte que las etiquetas de salida son tokens de clasificación experimentales y nunca una señal de trading validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), resultante de un merge de pesos |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en shards; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante multimodal, con la clase `Qwen3_5ForConditionalGeneration`, que combina un decoder de lenguaje con un encoder de visión para entrada image-text-to-text. El checkpoint no se entrena desde cero: es un merge de los pesos de Qwen/Qwen3.5-9B con el modelo tjarvis91/vfai-x-3.5-9b-options, según la relación `base_model_relation: merge` declarada en la model card. El autor subraya que usa pesos fundacionales de Qwen de terceros y que es distinto de las bases entrenadas desde inicialización aleatoria de Qovaryx.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El contexto de los experimentos es el análisis de gráficos y contexto de mercado de mayo de 2026, con registros de auditoría asociados (manifiesto de merge, matriz de torneos de adaptadores y auditorías de regresión). El autor indica que la inferencia no se volvió a ejecutar durante la actualización de la model card de diciembre de 2026, por lo que el comportamiento del checkpoint no está revalidado con la versión actual de transformers.

## Capacidades

- Generación de texto conversacional en inglés sobre la base Qwen3.5.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), orientado a la lectura de gráficos financieros.
- Clasificación experimental con etiquetas como BUY, SELL, HOLD, NO_TRADE y etiquetas de régimen VPA.
- Razonamiento sobre contexto de mercado dentro de los experimentos originales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales: no se documentan modo thinking, audio ni otras modalidades más allá de visión.

## Casos de uso

- Investigación sobre merges de adaptadores: el checkpoint sirve para reproducir y auditar el proceso de fusión de pesos entre un modelo fundacional y un adaptador financiero, usando los informes de auditoría incluidos en el repositorio.
- Estudio de evaluación de modelos financieros: permite analizar por qué un modelo con etiquetas de clasificación aparentemente útiles no supera una verificación sobre datos reales de cadena de opciones, como documenta el autor.
- Docencia y divulgación sobre riesgos en IA financiera: el caso ilustra la diferencia entre una etiqueta de clasificación y una señal de trading validada, con una barra de preparación declarada de antemano.
- Análisis de visión sobre gráficos en entornos controlados: se puede emplear para probar la extracción de patrones visuales de velas o indicadores en un pipeline de investigación, sin uso operativo.
- Referencia de compatibilidad de transformers: útil para verificar el soporte de la clase `Qwen3_5ForConditionalGeneration` en builds concretos de la librería.
- Reproducción de experimentos históricos: los manifiestos y auditorías de mayo de 2026 permiten reconstruir el linaje del checkpoint y comparar resultados de la matriz de torneos de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la verificación histórica sobre cadenas de opciones reales, sin precios sintéticos de Black-Scholes, no demostró una ventaja de trading estadísticamente fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.400 millones de parámetros, en fp16 se requieren aproximadamente 19 GB solo para pesos, más overhead de activaciones y del encoder de visión; en cuantización de 8 bits bajaría a unos 10-11 GB y en 4 bits a unos 5-6 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto amplio; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: una RTX 4090 de 24 GB podría alojar los pesos en fp16 de forma ajustada, con margen limitado para contexto largo; una RTX 3090 de 24 GB quedaría al borde. En 8 o 4 bits cabría en GPUs de 16 GB o menos, pero requeriría cuantización propia.
- Opciones de despliegue: transformers con una build compatible con `Qwen3_5ForConditionalGeneration`; vLLM, llama.cpp, Ollama o TGI solo si existe soporte para la arquitectura qwen3_5 y para el componente de visión, dato no confirmado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| VFAi-X VPA / Franken-B | 9,4 B | no disponible | imagen + texto | apache-2.0 | checkpoint de investigación congelado |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | texto (y visión según variante) | no disponible en esta ficha | modelo fundacional upstream |
| tjarvis91/vfai-x-3.5-9b-options (adaptador) | ~9 B | no disponible | no disponible | no disponible en esta ficha | modelo base del merge |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que no se ha demostrado ninguna ventaja de trading estadísticamente fiable sobre cadenas de opciones reales.
- Las etiquetas BUY, SELL, HOLD, NO_TRADE y los tags de régimen son tokens de clasificación experimentales, nunca señales validadas ni autorización para operar.
- El trading autónomo y asistido por IA está en pausa permanente hasta cumplir la barra de preparación declarada por el autor.
- Los nombres de fichero con términos como SHIP o PRODUCTION corresponden a hitos internos de mayo de 2026 y no a cualificación operativa.
- Riesgo de alucinación no cuantificado; la inferencia no se revalidó en diciembre de 2026.
- Idioma limitado al inglés, lo que restringe su uso en castellano sin evaluación adicional.
- Requiere una build de transformers que soporte qwen3_5; versiones sin ese soporte no cargarán el modelo.
- Licencia apache-2.0 según metadatos, con obligación de conservar los avisos upstream de Qwen.
- Tamaño de repositorio de 52,3 GB, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base del merge: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- Registro de superficie y autoridad: https://jehorizon.com/status/
- Barra de preparación para IA de trading: https://jehorizon.com/research/trading-readiness-bar/
- Aplicación Qovaryx (rebalanceador de ETFs): https://jehorizon.com/qovaryx/
- Metodología de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
