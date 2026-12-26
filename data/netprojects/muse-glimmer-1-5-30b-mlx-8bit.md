# netprojects/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Muse-Glimmer-1.5-30B de Meta, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El modelo original es un transformer denso de 30.000 millones de parámetros orientado a programación y flujos agénticos, con una ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build concreta mantiene el codificador de visión en bfloat16 y aplica cuantización afín de 8 bits con grupo 64 sobre el resto de los pesos.

La relevancia de esta versión radica en que permite ejecutar un modelo de 30B con capacidades de visión y tool calling en hardware Apple Silicon de gama alta, manteniendo una fidelidad muy cercana al modelo de precisión completa: según la model card, reproduce el mismo siguiente token que la versión BF16 en el 97,1 % de las posiciones evaluadas sobre documentos y en el 99,1 % sobre las respuestas propias del modelo. El repositorio ocupa 33,5 GB y está publicado bajo licencia Apache 2.0.

La ficha describe la build MLX 8-bit de `netprojects`; los datos de arquitectura, entrenamiento y capacidades del modelo base provienen de la información disponible en la model card y del repositorio del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card del modelo base) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 8-bit afín, grupo 64; codificador de visión en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 33,5 GB |
| Libreria | mlx (mlx-vlm) |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros diseñado para tareas de programación y trabajo agéntico, con esfuerzo de razonamiento configurable y una longitud de contexto de 1 millón de tokens. La build descrita aquí no modifica la arquitectura: aplica una cuantización afín de 8 bits con tamaño de grupo 64 a los pesos de precisión completa de Meta, dejando el codificador de visión en bfloat16 para preservar la calidad de la entrada de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La model card de esta build documenta únicamente el proceso de cuantización y las métricas de fidelidad frente al modelo BF16, medidas en un MacBook Pro M5 Max de 128 GB entre el 19 y el 21 de diciembre de 2026.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo ajustable (modo de razonamiento configurable).
- Generación y edición de código.
- Entrada de imagen (image-text-to-text) mediante el codificador de visión en bfloat16.
- Tool calling / function calling.
- Flujos agénticos y razonamiento multi-paso.
- Contexto extenso de hasta 1 millón de tokens.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede generar, revisar y refactorizar código desde una Mac con Apple Silicon, aprovechando el contexto de 1M tokens para incluir repositorios completos o varios ficheros en la misma ventana.
- Agente de automatización con tool calling: integrado en MLX-VLM, el modelo puede invocar funciones y encadenar pasos para tareas como consulta de APIs, ejecución de scripts o gestión de ficheros locales.
- Análisis de documentos largos: con 1M tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas.
- Procesamiento de imágenes con texto: al soportar image-text-to-text, puede describir capturas, extraer texto de diagramas o responder preguntas sobre figuras técnicas en un flujo local.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, ejecutado íntegramente en el equipo del usuario.
- Evaluación y prototipado de agentes en investigación: permite probar flujos agénticos con un modelo de 30B sin depender de infraestructura en la nube, con fidelidad del 97,1 % respecto al BF16 en documentos.

## Benchmarks y rendimiento

La model card de esta build publica métricas de fidelidad frente al modelo BF16 de Meta, no benchmarks estándar del modelo base. Los datos disponibles son:

| Metrica | Valor (build 8-bit) |
|---|---|
| Mismo siguiente token, respuestas propias | 99,1 % |
| Mismo siguiente token, documentos | 97,1 % |
| KL en documentos | 0,011 |
| GSM8K (200 preguntas, greedy) | 193/200 |
| Memoria pico en pruebas | 34,6 GB |

Las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB. "Respuestas propias" corresponde a 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" corresponde a 13.845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados para construir las builds. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval u otros) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 34,6 GB de pico medidos en las pruebas de la model card.
- Hardware recomendado: Macs con Apple Silicon de 64 GB o más de memoria unificada; la model card indica "64 GB and up" para esta build.
- Cabe en GPU de consumo: no aplica directamente, ya que está empaquetada para Apple Silicon (MLX); para GPUs NVIDIA/AMD se ofrece una build GGUF separada para llama.cpp.
- Opciones de despliegue: MLX-VLM (con la versión específica indicada en la model card) para imagen y texto; mlx-lm para builds solo de texto; llama.cpp mediante los ficheros GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor memoria de la misma familia: builds LayerFit de 2 a 6 bits, desde 7,5 GB (2-bit TCQ solo texto) hasta 24,3 GB (6-bit), con memorias pico medidas entre 9,1 GB y 25,6 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría en la información proporcionada. La comparativa interna disponible es entre builds de cuantización del mismo modelo base:

| Build | Tamano | Mismo token (documentos) | KL documentos | GSM8K | Memoria pico |
|---|---|---|---|---|---|
| 8-bit (esta build) | 33,4 GB | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 4-bit LayerFit | 17,4 GB | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 76,6 % | 0,322 | 187/200 | 10,6 GB |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una divergencia del 2,9 % en el siguiente token sobre documentos respecto al BF16; para tareas sensibles a la fidelidad exacta conviene validar frente al modelo completo.
- El codificador de visión se mantiene en bfloat16, por lo que las builds solo de texto no soportan imágenes sin descargar el complemento de visión (1,7 GB).
- Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la versión 1.0; es necesario usar la versión concreta de MLX-VLM indicada en la model card.
- Las builds basadas en TCQ requieren `--trust-remote-code`; esta build de 8 bits no lo indica, pero conviene verificar la configuración de carga.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la evaluación de documentos menciona "otros idiomas", pero sin listado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Builds GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de visión MLX: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Repositorio de builds del autor: https://huggingface.co/netprojects
- MLX-VLM (versión probada): https://github.com/Blaizzy/mlx-vlm
- PR de corrección de token de inicio duplicado: https://github.com/Neywa-Labs/mlx-vlm/pull/3026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
