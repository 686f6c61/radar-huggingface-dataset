# netprojects/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una conversión a 4 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecutarse en Macs con Apple Silicon. El modelo original es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con una ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build repaqueta los pesos INT4 que Meta entrenó específicamente para uso en 4 bits (destilación con conciencia de cuantización), sin volver a redondear, y los almacena en el formato propio de MLX con escalas en bfloat16.

El interés práctico de esta ficha radica en que permite ejecutar un modelo de 30B con capacidades de visión y tool calling en equipos Apple Silicon de gama alta (a partir de unos 32 GB de memoria unificada), ocupando 16,5 GB en disco. Frente a una conversión 4-bit convencional (19,5 GB), es más pequeña y mantiene una fidelidad ligeramente superior respecto al modelo BF16 (KL 0,133 frente a 0,142 en documentos). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun la model card del modelo base; no se detalla variante) |
| Parametros totales | 30B (segun la model card; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits (pesos INT4 originales de Meta repaquetados a MLX, escalas en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un modelo denso de 30B parámetros desarrollado por Meta, diseñado para programación y flujos de trabajo de agente, con esfuerzo de razonamiento configurable y una ventana de contexto de 1M tokens. La model card de esta build no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO. Sí se indica que los pesos INT4 fueron entrenados por Meta mediante destilación con conciencia de cuantización, de modo que los códigos de peso 4-bit y 8-bit son idénticos a los de la release INT4 de Meta.

La innovación de esta build es de empaquetado, no de arquitectura: se repaquetan los pesos INT4 de Meta al formato MLX sin redondeo adicional, con escalas en bfloat16. Meta desaconseja recuantizar a grupos más pequeños porque el redondeo adicional degrada la precisión, y este enfoque lo evita. El autor publica además una familia de builds alternativas (LayerFit, TCQ) con distintas tasas de compresión y métricas de fidelidad (KL, coincidencia del siguiente token, GSM8K) medidas frente al modelo BF16 en MLX.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo ajustable.
- Programación y tareas de agente (la model card describe el modelo base como orientado a código y agentes).
- Tool calling / function calling (confirmado en la model card de esta build).
- Entrada de imágenes: pipeline image-text-to-text; la build incluye visión según la model card ("Image input and tool calls work"). Para imágenes en MLX-VLM se recomienda el add-on de visión de 1,7 GB.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de programación local en Mac: con 1M tokens de contexto y tool calling, el modelo puede mantener conversaciones largas sobre un repositorio completo, invocar herramientas de edición de código y ejecutar tareas multi-paso en un Mac con 32 GB o más de memoria unificada.
- Agentes autónomos de desarrollo: la combinación de razonamiento ajustable, tool calling y contexto extendido permite orquestar pipelines de agente (lectura de ficheros, ejecución de comandos, corrección de errores) sin salir del equipo del desarrollador.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite describir capturas, diagramas o documentación escaneada e integrar el resultado en flujos de código o documentación, usando MLX-VLM con el add-on de visión.
- Atención al cliente automatizada en local: conversaciones multi-turno con contexto largo para consultar historiales extensos sin truncar, ejecutándose íntegramente en Apple Silicon.
- Procesamiento de documentos largos: resúmenes, extracción de información y preguntas y respuestas sobre corpus de cientos de miles de tokens gracias al millón de tokens de ventana.
- Prototipado de investigación sin GPU: investigadores con Mac pueden evaluar capacidades de razonamiento y agente en 4 bits con una degradación medida (KL 0,133 en documentos, 194/200 en GSM8K) respecto al BF16.
- Despliegue off-line en entornos sin conectividad: al ejecutarse localmente con Apache 2.0, es apto para flujos con requisitos de privacidad o sin acceso a la nube.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; sí publica métricas de fidelidad frente al modelo BF16 de Meta medido en MLX, calculadas sobre respuestas propias del modelo (5.142 tokens de 32 prompts de chat) y sobre documentos (13.845 posiciones de texto, código, matemáticas y otros idiomas). Se muestran para esta build y las alternativas más cercanas de la misma familia:

| Build | Tamano | Mismo siguiente token (respuestas) | Mismo siguiente token (documentos) | KL (respuestas) | KL (documentos) | GSM8K (200) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta (esta build) | 16,5 GB | 93,3% | 84,4% | 0,053 | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |

Medido en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026. No hay datos de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la model card indica 17,9 GB de memoria pico en las pruebas realizadas; el fichero de pesos ocupa 16,5 GB. Para ejecutarlo con comodidad se recomienda un Mac con al menos 32 GB de memoria unificada; el autor sugiere 4-bit LayerFit para 32 GB, 5-bit para 36 GB, 6-bit para 48 GB y 8-bit para 64 GB o más.
- GPU recomendadas: Apple Silicon (Mac equipados con chip M-series; pruebas sobre M5 Max). No aplica a GPU NVIDIA ni AMD: la build es específica de MLX.
- Consumer GPU: no cabe en GPU de consumo tradicionales por el formato MLX; en Apple Silicon, cualquier Mac con 32 GB o más de memoria unificada es candidato.
- Opciones de despliegue: MLX (mlx-lm y MLX-VLM). Para imágenes se requiere MLX-VLM y el add-on de visión de 1,7 GB. Existen ficheros GGUF del mismo modelo para llama.cpp en otro repositorio del autor, pero no son esta build.
- Latencia y throughput: no disponibles en la información proporcionada; solo se reporta memoria pico de 17,9 GB en las pruebas del autor.
- Para Macs con menos memoria, el autor ofrece builds alternativas: 2-bit text-only (7,5 GB, requiere `--trust-remote-code`), 3-bit LayerFit (13,9 GB, para 24 GB) y 4-bit LayerFit (17,4 GB, para 32 GB).

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos de otras familias. La única comparación disponible es interna a la familia de builds del mismo autor sobre el mismo modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (MLX 4-bit INT4 de Meta) | 30B | 1M | 4 bits | Apache 2.0 | Mac Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B | 1M | 4 bits | Apache 2.0 | Mac Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B | 1M | 4 bits (TCQ, requiere `--trust-remote-code`) | Apache 2.0 | Mac Apple Silicon |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B | 1M | 8 bits | Apache 2.0 | Mac Apple Silicon (64 GB+) |
| Muse-Glimmer-1.5-30B-GGUF | 30B | 1M | GGUF | Apache 2.0 | llama.cpp |

## Limitaciones y advertencias

- Fidelidad inferior a las builds LayerFit: en documentos, esta build pierde aproximadamente un 15,6% de coincidencia del siguiente token respecto al BF16 (84,4% frente a 99,1% del 8-bit) y tiene un KL de 0,133; las builds LayerFit de 4 bits y 4-bit TCQ son más fieles (KL 0,086 y 0,061) a tamaño similar.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA/AMD ni a servidores x86 sin GPU Apple; requiere el stack MLX.
- Los pesos están en 4 bits y no deben recuantizarse a grupos más pequeños: Meta advierte de pérdida de precisión, y este repaquete está pensado precisamente para evitar el redondeo adicional.
- Las mediciones del autor se hicieron en un M5 Max de 128 GB; el rendimiento y la memoria en otros chips Apple pueden variar.
- Algunas builds alternativas (TCQ, 2-bit text-only) requieren `--trust-remote-code`; esta build en concreto no lo especifica, pero conviene revisar el código de ejemplo.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- No hay datos publicados de sesgos, tasas de alucinación ni benchmarks estándar; se debe validar el modelo en el dominio de uso antes de llevarlo a producción.
- La licencia Apache 2.0 permite uso comercial y modificación; hay que conservar el aviso de licencia y atribución.
- La model card no está en castellano; esta ficha resume y traduce la información disponible sin añadir datos no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 3.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2.5-bit LayerFit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit LayerFit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Página del autor con el selector de builds: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
