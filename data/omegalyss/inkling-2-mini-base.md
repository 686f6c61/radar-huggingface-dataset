# omegalyss/Inkling-2-Mini-Base

## Resumen

Inkling 2 Mini Base es un modelo multimodal de base (texto e imagen de entrada, texto de salida) desarrollado por Thinking Machines Lab, Inc. y publicado bajo la cuenta de Hugging Face `omegalyss`. Se trata de un checkpoint de preentrenamiento liberado antes de cualquier fase de post-entrenamiento (SFT, RLHF o DPO), pensado como material de investigación y como punto de partida para ajuste fino: entrenamiento de personajes, experimentos controlados de midtraining, investigación de interpretabilidad y exploración directa del modelo base. No está pensado como asistente listo para producción; para ese caso el autor remite a la versión post-entrenada Inkling 2 Mini.

Arquitectura y escala: transformer decoder-only de 24 capas con capas feed-forward de mezcla dispersa de expertos (MoE), con un mecanismo de *looping* en el que las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de parámetros. El modelo tiene 26,4B parámetros totales y 5,4B activos por token (contando el bucle; 3,4B en una sola pasada, con ~1,0B adicional por pasada extra). Es nativamente multimodal: las imágenes se codifican con un vision transformer y se proyectan junto al texto en un espacio oculto compartido.

Su relevancia ahora radica en que ofrece pesos abiertos (Apache 2.0) de un modelo MoE multimodal con ventana de contexto de hasta 512K tokens y un tamaño de checkpoint (~20 GB en NVFP4/MXFP8) que cabe en hardware local como una NVIDIA DGX Spark o GPUs con 32 GB o más de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas centrales en bucle (looped transformer) |
| Parametros totales | 26,4B |
| Parametros activos | 5,4B por token (con 3 pasadas del bucle); 3,4B en una pasada |
| Longitud de contexto | Hasta 512K tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint distribuido en precision mixta); tag de 8-bit / modelopt |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modalidades de entrada | Texto (UTF-8) e imagen (dimensiones recomendadas entre 40px y 4096px) |
| Modalidades de salida | Texto |
| Tamano del repo | 19,6 GB |
| Fecha de publicacion | 11 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal con 24 capas decoder-only y capas feed-forward de Mixture-of-Experts disperso. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces compartiendo los mismos pesos, de modo que por token se aplican 48 capas efectivas a partir de 24 capas de parámetros; el recuento de parámetros activos incluye este bucle (3,4B en una pasada, ~5,4B con las tres pasadas). La atención combina capas locales y globales de forma híbrida. La multimodalidad es nativa: un vision transformer codifica las imágenes y tanto imagen como texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder.

El entrenamiento se realizó con una ventana de contexto de hasta 512K tokens sobre datos de tipos muy diversos, incluyendo texto, imágenes y vídeo. Los datos proceden de fuentes públicas (internet público y repositorios accesibles públicamente), de terceros, de generación interna y de datos sintéticos o aumentados. La curación incluye limpieza, procesado y modificación por tipo de dato, con deduplicación y filtrado para eliminar contenido basura o de baja calidad y para objetivos de seguridad. Al ser un checkpoint previo al post-entrenamiento, no ha pasado por SFT, elicitación de razonamiento ni RL, ni por post-entrenamiento de seguridad.

## Capacidades

- Generación de texto autoregresiva como predictor de siguiente token (modelo base, sin formato de asistente).
- Comprensión conjunta de imagen y texto: entrada de imágenes (40px–4096px por dimensión) junto a texto, con salida en texto.
- Razonamiento y conocimiento general heredados del preentrenamiento, sin elicitación específica de razonamiento.
- Soporte multilingüe general, con inglés como idioma principal.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y múltiples imágenes.
- Capacidad de ajuste fino con LoRA en la plataforma Tinker y recetas en Tinker Cookbook.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la model card; al ser un modelo base, estas capacidades no están incorporadas.

## Casos de uso

- Investigación de interpretabilidad: el modelo base permite analizar representaciones internas, enrutamiento de expertos y el efecto del bucle de capas compartidas sin la contaminación del post-entrenamiento.
- Ajuste fino para personajes o personas no-asistente: el checkpoint base es el punto de partida recomendado por el autor para entrenar personajes y personas no-asistente con LoRA en Tinker o con recetas propias.
- Experimentos controlados de midtraining y post-entrenamiento: al no tener SFT ni RL, sirve como línea base limpia para comparar métodos de post-entrenamiento sobre una misma arquitectura.
- Exploración directa de modelo base: generación de completados crudos y muestreo a nivel de token mediante la API `/v1/completions` de Tinker y el SDK de Python.
- Procesamiento multimodal de documentos largos: con 512K tokens de contexto y entrada de imagen, se puede usar como base para tareas de comprensión de documentos extensos con múltiples imágenes tras el ajuste correspondiente.
- Investigación de arquitecturas con bucle y MoE: el diseño de capas centrales repetidas con pesos compartidos y 8/128 expertos por capa lo convierte en un objeto de estudio para eficiencia de parámetros activos.
- Base para modelos especializados: partiendo de los pesos Apache 2.0, se pueden construir modelos de dominio (científico, legal, técnico) sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no publica una suite de benchmarks independiente para Inkling 2 Mini Base, al ser un checkpoint de investigación y ajuste fino y no un asistente listo para usar; remite a la model card de Inkling 2 Mini para evaluaciones downstream de la arquitectura y linaje.

## Requisitos de hardware

- Checkpoint distribuido de ~20 GB en precisiones mixtas NVFP4 y MXFP8.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark.
- VRAM recomendada: 32 GB o más para otras GPUs y plataformas.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, RTX 5090 de 32 GB); no se garantiza en GPUs de 24 GB con el checkpoint tal cual.
- Frameworks de despliegue soportados para NVIDIA: SGLang, vLLM y Hugging Face (con sus librerías de dependencias).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a los datos de arquitectura y licencia del propio modelo frente a la versión post-entrenada del mismo linaje:

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Inkling 2 Mini Base | 26,4B totales / 5,4B activos | 512K tokens | Base (sin post-entrenamiento) | Apache 2.0 |
| Inkling 2 Mini | No disponible | No disponible | Post-entrenado (asistente) | No disponible en la informacion |

Para alternativas de la misma categoría (MoE multimodal de ~25-30B totales con pesos abiertos), no disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint previo al post-entrenamiento, no ha recibido post-entrenamiento de seguridad: se comporta como predictor de siguiente token y continúa prompts sobre temas sensibles, dañinos o de rol sin rechazarlos.
- No está pensado para despliegue directo como chatbot o asistente en producción; el autor recomienda usar Inkling 2 Mini para ese fin.
- Riesgo de alucinación propio de un modelo base sin alineación: no hay garantías de veracidad ni de formato de respuesta.
- Sesgos heredados de los datos de preentrenamiento (internet público, terceros, sintéticos) sin mitigación posterior.
- Idiomas: inglés como idioma principal y soporte multilingüe general; no se detalla la cobertura por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Model Acceptable Use Policy del proveedor que debe revisarse.
- El checkpoint está en precisiones NVFP4/MXFP8; ejecutarlo en otros formatos o cuantizaciones adicionales no está documentado.
- El recuento de parámetros activos depende del número de pasadas del bucle (3,4B en una pasada, 5,4B con tres), lo que afecta a las estimaciones de coste por token.

## Enlaces

- Hugging Face (repo citado en la informacion): https://huggingface.co/omegalyss/Inkling-2-Mini-Base
- Hugging Face (repo oficial del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Documentacion de Tinker: https://tinker-docs.thinkingmachines.ai/
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
