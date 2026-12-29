# netprojects/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantizacion de 8 bits del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects y empaquetada en formato MLX para ejecutarse en Macs con Apple Silicon. El modelo original es un transformer denso de 30.000 millones de parametros disenado para tareas de programacion y flujos agenticos, con una ventana de contexto de hasta 1 millon de tokens y un nivel de esfuerzo de razonamiento ajustable.

La relevancia de esta build concreta reside en que permite ejecutar un modelo de 30B en un Mac de 64 GB o mas sin recurrir a cuantizaciones agresivas: el autor reporta una coincidencia del 99,1 % en el siguiente token frente al modelo BF16 sobre respuestas propias del modelo y del 97,1 % sobre documentos, con una divergencia KL de 0,001 y 0,011 respectivamente. Ademas, conserva el codificador de vision en bfloat16, por lo que mantiene capacidad image-text-to-text y tool calling.

Segun la model card, la conversion es una cuantizacion afin de 8 bits con grupo de 64 sobre los pesos en precision completa de Meta. El autor mide 193/200 aciertos en GSM8K con decodificacion voraz y un pico de memoria de 34,6 GB durante las pruebas, realizadas en un MacBook Pro M5 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Muse-Glimmer 1.5); codificador de vision en bfloat16 |
| Parametros totales | 30B (segun la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits (afin, grupo 64); el autor publica tambien builds LayerFit de 2 a 6 bits, TCQ y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx), repo de 33,5 GB |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B de Meta, es un transformer denso de 30.000 millones de parametros orientado a programacion y trabajo agentico, con razonamiento de esfuerzo ajustable y contexto de 1M tokens. Esta build concreta no reentrena el modelo: aplica una cuantizacion afin de 8 bits con grupo de 64 sobre los pesos en precision completa y mantiene el codificador de vision en bfloat16 para preservar la entrada de imagenes. Segun el autor, la eleccion del siguiente token coincide con el modelo BF16 en el 97,1 % de las posiciones evaluadas sobre documentos.

Las pruebas reportadas por el autor se realizaron en un MacBook Pro M5 Max de 128 GB entre el 19 y el 21 de diciembre de 2026, comparando siempre contra la version BF16 de Meta ejecutada en MLX. El conjunto "respuestas propias" comprende 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; el conjunto "documentos" abarca 13.845 posiciones de prosa, codigo, matematicas y otros idiomas no usados en la creacion de las builds. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text), con entrada de imagen y texto.
- Programacion y asistencia de codigo.
- Tool calling y function calling, segun los tags y la model card.
- Comportamiento agentico y razonamiento multi-paso.
- Esfuerzo de razonamiento ajustable en el modelo base.
- Matematicas: el autor reporta 193/200 en GSM8K (200 preguntas, decodificacion voraz, respuesta directa sin razonamiento privado).
- Soporte multilingue: no disponible (la lista de idiomas no aparece en la informacion proporcionada; el conjunto de documentos de evaluacion menciona "otros idiomas" sin detallarlos).
- Atencion a contexto muy largo (hasta 1M tokens declarados en el modelo base).

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede autocompletar y revisar codigo en el IDE o en la terminal gracias al soporte de tool calling y al contexto de 1M tokens; la build de 8 bits es la opcion recomendada por el autor cuando hay 64 GB o mas de memoria unificada y se busca maxima fidelidad al BF16.
- Agente de automatizacion de tareas de escritorio: con tool calling y razonamiento multi-paso puede orquestar llamadas a herramientas locales en un entorno macOS sin enviar datos a la nube, aprovechando la ejecucion en Apple Silicon.
- Analisis de documentos largos: la ventana de 1M tokens permite cargar informes extensos, contratos o bases de codigo completas y hacer preguntas sobre ellas; segun el autor, la coincidencia con BF16 sobre documentos es del 97,1 %.
- Extraccion de informacion de capturas y documentos escaneados: el codificador de vision en bfloat16 permite pasar imagenes en el pipeline image-text-to-text para transcribir o resumir contenido visual.
- Prototipado de pipelines de razonamiento con esfuerzo ajustable: util en investigacion para comparar respuestas con distintos niveles de esfuerzo de razonamiento en un entorno local reproducible.
- Evaluacion local de cuantizaciones: los datos de coincidencia de token, KL y GSM8K del autor sirven como referencia para comparar esta build de 8 bits frente a las builds LayerFit de 2 a 6 bits en el mismo hardware.
- Atencion al cliente en macOS on-premise: conversaciones multi-turno con contexto largo en un portatil Apple Silicon, sin dependencia de servidores externos, limitado por la latencia de inferencia local.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles son los publicados por el autor de la build (netprojects), medidos en un MacBook Pro M5 Max de 128 GB y comparados contra el modelo BF16 de Meta en MLX.

| Metrica | 8-bit (esta build) | 6-bit LayerFit | 4-bit LayerFit | 2-bit LayerFit TCQ |
|---|---|---|---|---|
| Tamano | 33,4 GB | 24,3 GB | 17,4 GB | 9,2 GB |
| Mismo siguiente token (respuestas propias) | 99,1 % | 98,1 % | 94,0 % | 83,5 % |
| Mismo siguiente token (documentos) | 97,1 % | 95,4 % | 88,4 % | 76,6 % |
| KL (respuestas propias) | 0,001 | 0,004 | 0,037 | 0,260 |
| KL (documentos) | 0,011 | 0,021 | 0,086 | 0,322 |
| GSM8K (200 preguntas) | 193/200 | 193/200 | 193/200 | 187/200 |
| Pico de memoria en las pruebas | 34,6 GB | 25,6 GB | 18,8 GB | 10,6 GB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 33,4 GB de pesos; el autor mide un pico de 34,6 GB durante las pruebas, por lo que se necesita un Mac con 64 GB de memoria unificada o mas.
- Hardware probado: MacBook Pro M5 Max de 128 GB (autor). No hay datos de otros chips Apple Silicon.
- Cabe en GPU de consumo: no aplica directamente, ya que la build es de MLX para Apple Silicon; para GPU NVIDIA o AMD existen ficheros GGUF del mismo modelo publicados por el autor (enlace en la seccion de enlaces).
- Opciones de despliegue: libreria mlx y MLX-VLM (a partir de la version 0.8.6, segun la model card, porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto a 1.0). Para texto y tool calls, las builds text-only del autor usan mlx-lm. Para llama.cpp, la serie GGUF.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo en la informacion proporcionada.
- Memoria adicional: el codificador de vision va en bfloat16 dentro de esta build; existe ademas un add-on de vision de 1,7 GB para las builds text-only.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (esta build) | 30B (8 bits) | 1M | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 2383 descargas, 8 likes |
| Muse-Glimmer-1.5-30B-MLX-4bit del mismo autor | 30B (4 bits) | 1M | MLX safetensors | Apache 2.0 | 16,5 GB, coincide al 93,3 % en respuestas propias |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit del mismo autor | 30B (6 bits) | 1M | MLX safetensors | Apache 2.0 | 24,3 GB, coincide al 98,1 % en respuestas propias |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B denso | 1M | BF16 | No disponible | Modelo de referencia |

La comparativa se limita a las variantes del mismo modelo y a la referencia BF16, porque la informacion proporcionada no incluye modelos externos comparables de la misma categoria. No disponible para otras alternativas.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (netprojects) del modelo de Meta; la fidelidad reportada la mide el propio autor y no hay verificacion independiente en la informacion disponible.
- La coincidencia con BF16 del 97,1 % sobre documentos y la KL de 0,011 implican divergencias en una pequeña parte de las posiciones; para tareas sensibles conviene validar salidas frente al BF16.
- La licencia Apache 2.0 consta en la model card de la build y de la tarjeta de Hugging Face; el modelo base figura como "no disponible" en la comparativa de licencias de esta ficha, por lo que conviene verificar la licencia de meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El pico de memoria medido de 34,6 GB supera el tamano de pesos, por lo que un Mac de 32 GB no es suficiente para esta build; el propio autor recomienda builds de 6 bits o menos para equipos de 48 GB o menos.
- Requiere MLX-VLM 0.8.6 o superior para el modo vision; versiones anteriores no leen correctamente las posiciones de imagen de Muse Glimmer 1.5.
- No hay datos de idiomas soportados ni benchmarks estandar (MMLU, HumanEval) en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero caracteristicos de modelos generativos de esta escala.
- El recuento de parametros del repositorio de Hugging Face esta marcado como no verificado en la informacion proporcionada; el tamano de 30B procede de la model card del autor.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Build 2-bit LayerFit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 2,5-bit LayerFit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de vision para builds text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Perfil del autor: https://huggingface.co/netprojects
