# ugmaa/YahLLM-beta-v0.5

## Resumen

YahLLM-beta-v0.5 es una versión prototipo temprana de una familia de modelos de lenguaje en ruso entrenados desde cero por el autor ugmaa sobre la arquitectura Llama. Con 20,45 millones de parámetros totales (17,3M según la model card), está diseñada explícitamente para probar la ejecución local en ordenadores personales, teléfonos móviles y microcontroladores, un nicho donde los modelos convencionales de miles de millones de parámetros no caben.

La arquitectura es un transformer tipo Llama de 8 capas, 6 cabezas de atención, dimensión oculta 384 y una ventana de contexto de solo 512 tokens. Usa un tokenizador BPE a nivel de byte personalizado con un vocabulario de 8192 tokens orientado al ruso, y se distribuye en formato GGUF F16 de unos 35 MB dentro de un repositorio de 0,1 GB.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar y desplegar un modelo conversacional mínimo en hardware extremadamente limitado. No pretende competir en conocimiento factual ni en razonamiento, y el propio autor lo describe como una prueba de concepto de arquitecturas ultraligeras, con planes de escalar a 30M, 60M y 100M de parámetros en versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (8 capas, 6 cabezas de atencion, dimension oculta 384) |
| Parametros totales | 20.453.760 (17,3M segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 en GGUF (unico formato publicado) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16, ~35 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estilo Llama con 8 capas, 6 cabezas de atención y un tamaño oculto de 384. El tokenizador es un Byte-Level BPE personalizado con un vocabulario de 8192 tokens, diseñado específicamente para el ruso en lugar de reutilizar un vocabulario multilingüe grande, lo que reduce el tamaño del embedding y del repositorio.

El entrenamiento consta de dos fases: un preentrenamiento desde cero sobre un corpus ruso limpio de aproximadamente 410 MB y un ajuste supervisado (SFT) básico para conversación. No se menciona en la información disponible el número de tokens procesados, la composición detallada del dataset, ni el uso de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico reside en la escala mínima del modelo.

## Capacidades

- Generación de texto en ruso con frases gramaticalmente coherentes.
- Diálogo conversacional simple de un turno o varios, mediante la plantilla `<|user|> ... <|assistant|>`.
- Seguimiento de instrucciones básicas tras el ajuste SFT.
- Capacidad multilingüe: no disponible (entrenado solo en ruso).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo thinking, visión o audio: no disponible.
- Conocimiento enciclopédico: explícitamente ausente según el autor.

## Casos de uso

- Demostración educativa de entrenamiento de LLM: sirve para ilustrar el ciclo completo de preentrenamiento y SFT en un modelo que se entrena y ejecuta en hardware modesto, útil en cursos y talleres.
- Inferencia embebida en microcontroladores y dispositivos de gama baja: sus 35 MB en F16 permiten cargarlo en entornos con pocos megabytes de RAM, algo imposible con modelos de miles de millones de parámetros.
- Aplicaciones móviles offline de texto en ruso: integrable en apps Android o iOS mediante llama.cpp o PocketPal AI para generar respuestas sin conexión ni servicios en la nube.
- Pruebas de infraestructura y pipelines de despliegue: al ser tan pequeño, permite validar integraciones de GGUF, plantillas de chat y servidores de inferencia (llama.cpp, LM Studio) con tiempos de carga casi instantáneos.
- Generación de texto creativo breve en ruso: borradores de frases, eslóganes o continuaciones cortas donde la coherencia gramatical importa más que la exactitud factual.
- Base para experimentos de ajuste fino: su licencia MIT y su reducido tamaño lo hacen adecuado como banco de pruebas para técnicas de destilación, cuantización o adaptadores LoRA antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (pesos de ~35 MB más overhead de contexto y activaciones); cabe en cualquier GPU con más de 256 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (integrada, GTX 1050, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en muchas integradas.
- Cabe en dispositivos móviles y microcontroladores: sí, es el objetivo declarado del modelo.
- Opciones de despliegue: llama.cpp, LM Studio, PocketPal AI y cualquier runtime compatible con GGUF; los endpoints son compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponible; con 20M de parámetros se espera una generación muy rápida en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YahLLM-beta-v0.5 | 20,45M | 512 | Ruso | MIT | GGUF en Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Ingles (principalmente) | Apache 2.0 | Multiples formatos |
| SmolLM-135M | 135M | 2048 | Ingles | Apache 2.0 | Safetensors, GGUF |
| Qwen2.5-0.5B | 0,5B | 32.768 | Multilingue | Apache 2.0 | Safetensors, GGUF |

La comparativa es orientativa: YahLLM es entre uno y dos órdenes de magnitud menor que los modelos ligeros habituales, lo que explica su menor capacidad de conocimiento y su contexto de 512 tokens. Su ventaja específica es el tamaño extremo y el enfoque monolingüe en ruso; sus alternativas ofrecen mucha mayor calidad y contexto a cambio de requerir más recursos.

## Limitaciones y advertencias

- Conocimiento factual prácticamente nulo: el autor advierte que puede cometer errores factuales y no dispone de conocimiento enciclopédico.
- Riesgo elevado de alucinación, especialmente ante preguntas que requieran datos del mundo real.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ruso: no comprende ni genera otros idiomas de forma fiable.
- Es una versión beta experimental, sin garantías de calidad para producción.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un corpus ruso sin filtrar detalladamente, puede reflejar sesgos del mismo.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas en la información disponible.
- El recuento de parámetros difiere entre la model card (17,3M) y los safetensors (20,45M); conviene verificar antes de dimensionar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ugmaa/YahLLM-beta-v0.5
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
