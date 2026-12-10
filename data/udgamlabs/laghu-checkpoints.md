# udgamlabs/Laghu-Checkpoints

## Resumen

Laghu-Checkpoints es un repositorio de estados de entrenamiento intermedios del modelo Laghu, un modelo de lenguaje de 152 millones de parámetros entrenado desde cero por Udgam Labs. No se trata de un modelo listo para usar en producción, sino de un archivo de investigación que contiene los pesos, los estados del optimizador y los registros de las distintas fases del entrenamiento: preentrenamiento, extensión de contexto a 32K, tres ejecuciones de ajuste supervisado (SFT) y una ejecución fallida de aprendizaje por refuerzo.

El modelo base subyacente, Laghu, es un transformer decoder-only de 152M de parámetros con una ventana de contexto original de 2.048 tokens, posteriormente extendida a 32.768 tokens. Se entrenó sobre 40.000 millones de posiciones de token en 8 GPU A100 de 80 GB durante 13,2 horas, con un coste declarado de 146,26 dólares. La relevancia de este repositorio reside en su carácter totalmente abierto: permite reproducir, reanudar o estudiar la dinámica de entrenamiento de un modelo pequeño desde sus estados crudos.

El repositorio tiene un tamaño de 16,4 GB y está publicado bajo licencia Apache-2.0. Los archivos están en formato nativo de nanochat (`torch.save`), no en formato transformers, aunque incluye exportaciones `hf/` para algunas fases. Está orientado a investigadores interesados en dinámicas de entrenamiento, preentrenamiento continuado y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación nanochat) |
| Parametros totales | 152M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (preentrenamiento); 32.768 tokens (extensión 32K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (state dicts de nanochat, `torch.save`); exportaciones transformers en carpetas `hf/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 152M de parámetros implementado en el framework nanochat. El preentrenamiento se ejecutó durante 76.294 pasos con un tamaño de lote de 524.288 tokens por paso, lo que suma 40.000 millones de posiciones de token, con contexto de 2.048 tokens, sobre 8 GPU A100 de 80 GB durante 13,2 horas. Se utilizó el optimizador Muon para las matrices y Adam para embeddings, salida y escalares. Empleó "token bags" durante el primer 25% de los pasos, datos de cool-down a partir del 80% y media móvil exponencial (EMA) desde el 90% con β = 0,998.

La extensión de contexto a 32K se realizó en 1.900 pasos con contexto de 32.768 tokens sobre una única RTX PRO 6000. El ajuste supervisado (SFT) se llevó a cabo sobre 41.467 conversaciones, con secuencia de 16.384 y lote de 262.144 tokens, en tres configuraciones (1, 2 y 3 pasadas); se seleccionó la de 2 pasadas mediante una regla basada en generación (60,0% de tasa de victoria frente a 1 pasada). Hubo además una ejecución de aprendizaje por refuerzo con GRPO y destilación desde Gargi que fracasó su puerta pre-registrada (GSM8K de desarrollo 8,6% → 8,2%, umbral 11,6%) y se publica solo con fines de estudio.

## Capacidades

- Generación de texto y conversación en inglés (modelo de chat tras SFT).
- Razonamiento básico y respuesta a instrucciones tras el ajuste supervisado.
- Capacidad de recuperación de información en contexto largo: la fase 32K reporta una recuperación de código oculto del 96-100% hasta 16K tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de dinámicas de entrenamiento: los estados de preentrenamiento (pasos 76.000 y 76.294) permiten analizar cómo evolucionan los pesos, las métricas de validación y el estado del optimizador en las fases finales del entrenamiento.
- Reanudación de entrenamiento: los checkpoints incluyen los shards del optimizador (8 para preentrenamiento, 1 para la fase 32K), lo que permite continuar el preentrenamiento desde el punto guardado con el código de nanochat.
- Reproducción del ajuste supervisado: las tres carpetas `sft/` contienen pesos, optimizador y exportaciones transformers, lo que permite re-ejecutar o comparar las tres configuraciones de SFT.
- Análisis del fracaso del RL: la carpeta `rl-r1-failed/` incluye exportación, evaluación y registros de una ejecución de GRPO que no superó su umbral, útil para estudiar por qué falla el refuerzo en modelos pequeños.
- Investigación sobre extensión de contexto: los estados de la fase 32K y sus evaluaciones de recuperación permiten estudiar cómo se adapta un modelo de 152M a ventanas de 32.768 tokens.
- Desarrollo de pipelines de conversión: las exportaciones `hf/` y el script `export_hf` sirven para practicar la conversión de checkpoints nativos de nanochat a formato transformers.
- Docencia y experimentación con modelos pequeños: al ser un modelo de 152M totalmente abierto y entrenado desde cero, es adecuado para laboratorios que necesitan un modelo reproducible y de bajo coste.

## Benchmarks y rendimiento

| Checkpoint | Bits por byte en texto nuevo (menor es mejor) | Notas |
|---|---|---|
| Preentrenamiento paso 76.294, EMA (Laghu-Base) | 0,919 | SmolLM2-135M: 0,941; Falcon-H1-Tiny-90M-Base: 0,979 |
| Fase 32K paso 1.900 (Laghu-Base-32K) | 0,921 | Recuperación de código oculto del 96-100% hasta 16K tokens |
| SFT 1 / 2 / 3 pasadas | Pérdida SFT retenida 1,724 / 1,784 / 2,036 | 2 pasadas elegida por regla de generación (60,0% de victoria frente a 1 pasada) |
| RL fallido (GRPO) | GSM8K de desarrollo 8,6% → 8,2% (umbral 11,6%) | No superó la puerta pre-registrada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (152M de parámetros), en fp32 ocuparía aproximadamente 0,6 GB de pesos, y en fp16 alrededor de 0,3 GB, más memoria para activaciones y caché KV.
- GPU recomendadas: el entrenamiento usó 8× A100 80GB para el preentrenamiento y una RTX PRO 6000 para la fase 32K; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: sí, por el reducido tamaño del modelo; cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Opciones de despliegue: el repositorio usa el código de nanochat y `torch.load`; las exportaciones `hf/` permiten usar transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (bits por byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laghu-Base (Udgam Labs) | 152M | 2.048 / 32.768 | 0,919 | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible | 0,941 | no disponible | Hugging Face |
| Falcon-H1-Tiny-90M-Base | 90M | no disponible | 0,979 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La mayor parte de la trayectoria de preentrenamiento falta: se guardaban checkpoints cada 2.000 pasos, pero una limpieza de almacenamiento el 2026-10-21 eliminó las versiones antiguas (pasos 2.000-74.000) y unos seis checkpoints anteriores de la fase 32K; solo sobreviven los estados finales.
- Los estados de la fase 32K tienen un único shard de optimizador (una GPU), mientras que los de preentrenamiento tienen ocho; reanudar con otro número de GPU requiere re-sharding.
- La ejecución de RL es un experimento fallido, no una mejora; no debe usarse como modelo final.
- Los pesos no tienen ajuste de seguridad más allá de un SFT ligero; riesgo de respuestas inapropiadas o sesgadas.
- Riesgo de alucinación inherente a un modelo de 152M entrenado sobre 40.000 millones de tokens.
- Soporte limitado al inglés; sin capacidades multilingües documentadas.
- Los archivos están en formato nativo de nanochat, no en transformers; requieren el código de entrenamiento o conversión previa.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que el uso previsto es la investigación; conviene revisar las créditos de datos de entrenamiento en DATA_LICENSES.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/udgamlabs/Laghu-Checkpoints
- Modelo de chat Laghu: https://huggingface.co/udgamlabs/Laghu
- Modelo base Laghu-Base: https://huggingface.co/udgamlabs/Laghu-Base
- Modelo base con contexto 32K: https://huggingface.co/udgamlabs/Laghu-Base-32K
- Código en GitHub: https://github.com/udgamlabs/laghu
- Página del modelo: https://udgamlabs.com/models/laghu
- Informe técnico: https://udgamlabs.com/research/laghu
- Créditos de licencias de datos: https://github.com/udgamlabs/laghu/blob/main/docs/DATA_LICENSES.md
