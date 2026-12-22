# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects y orientada a Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros disenado para programacion y flujos de trabajo con agentes, con una ventana de contexto de 1 millon de tokens y capacidad de razonamiento ajustable. Esta build concreta aplica la receta LayerFit v3, que busca el rango de redondeo de cada grupo de pesos y ajusta las escalas contra las respuestas del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con vision y tool calling en un Mac de 32 GB de memoria unificada, algo que no seria viable con los pesos en BF16 (unos 60 GB). El artefacto pesa 17,4 GB, usa cuantizacion de 4 bits en todas las capas y conserva el codificador visual con los pesos 4 y 8 bits originales de Meta. Se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema mlx-vlm sin runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5) |
| Parametros totales | 30B (segun model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits (LayerFit v3) en el decodificador; codificador visual con pesos 4 y 8 bits originales de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de descarga 17,4 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Pico de memoria medido | 18,8 GB (MacBook Pro M5 Max, 128 GB) |
| Repo en Hugging Face | 34,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros, sin mezcla de expertos, orientado a tareas de codigo y agentes. La model card indica que el "esfuerzo de razonamiento" es ajustable y que la ventana de contexto alcanza 1 millon de tokens. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta build es LayerFit v3, una receta de cuantizacion de netprojects que, para cada grupo de pesos, busca el rango de redondeo en funcion de la importancia de cada entrada sobre texto de muestra, redondea los pesos y despues ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. La model card reporta una KL sobre documentos de 0,086 frente a 0,142 de una conversion 4 bits estandar, y una coincidencia de siguiente token del 94,0% sobre las respuestas propias del modelo y del 88,4% sobre documentos. El codificador visual no se recuantiza con LayerFit: usa los pesos 4 y 8 bits de Meta sin cambios. La build es MLX estandar y no requiere runtime personalizado.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo ajustable.
- Generacion y comprension de codigo, orientada a tareas de programacion.
- Entrada de imagen (image-text-to-text) mediante el codificador visual incluido; el soporte de imagenes se activa en MLX-VLM.
- Tool calling / function calling, segun los tags y la model card.
- Flujos de agente y razonamiento multi-paso, con contexto de hasta 1M tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento privado (etiquetas think) en el modelo base; la evaluacion GSM8K de esta build se hizo sin razonamiento privado.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un portatil con 32 GB de memoria unificada gracias a la cuantizacion a 4 bits (17,4 GB de descarga, 18,8 GB de pico medido).
- Agente autonomo con tool calling: la ventana de 1M tokens permite mantener el historial completo de una sesion de agente con muchas llamadas a herramientas sin truncar el contexto.
- Analisis de documentos largos con imagenes: al combinar contexto de 1M tokens y entrada visual, puede procesar informes extensos con graficos o capturas y responder preguntas sobre ellos.
- Automatizacion de atencion al cliente multi-turno: el modelo gestiona conversaciones largas con contexto persistente y puede invocar funciones para consultar sistemas internos.
- Prototipado de pipelines de vision-lenguaje en local: investigadores pueden probar tareas image-text-to-text en Apple Silicon sin GPU dedicada, usando mlx-vlm.
- Evaluacion de cuantizaciones: esta build sirve como referencia practica para medir el impacto de LayerFit v3 frente a la cuantizacion 4 bits estandar de Meta en tareas de codigo, matematicas y documentos.

## Benchmarks y rendimiento

La model card publica resultados comparativos de las distintas builds de netprojects frente al modelo BF16 de Meta ejecutado en MLX. Las metricas son coincidencia de siguiente token, KL sobre documentos y GSM8K con 200 preguntas en decodificacion greedy y sin razonamiento privado, medidos en un MacBook Pro M5 Max de 128 GB.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200) | Pico de memoria |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit (esta build) | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible. Las comparaciones de la tabla son con el BF16 de Meta en MLX; no se comparan con modelos de terceros.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: pico medido de 18,8 GB en las pruebas del autor; la model card recomienda esta build para Macs de 32 GB.
- GPU recomendadas: Macs con Apple Silicon. Las pruebas se realizaron en un MacBook Pro M5 Max (128 GB); la tabla de builds sugiere 32 GB para la version 4-bit, 24 GB para la 3-bit y 36 GB para la 5-bit.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato es MLX (Apple Silicon). Para GPUs NVIDIA/AMD existe una version GGUF del mismo modelo para llama.cpp.
- Opciones de despliegue: mlx-vlm para imagen y texto; mlx-lm para builds solo texto; llama.cpp mediante la build GGUF. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Instalacion: requiere la version de mlx-vlm del commit fe418e09cfbade5e3629ef0c4b3961571c6c8ebf, mas torch y torchvision solo para el procesador de imagen.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de terceros en la informacion proporcionada. La unica comparativa disponible es entre builds del mismo modelo base, resumida en la seccion de benchmarks: frente a la cuantizacion INT4 de Meta (16,5 GB), esta build LayerFit 4-bit (17,4 GB) reduce la KL en documentos de 0,133 a 0,086 y mejora la coincidencia de siguiente token sobre documentos del 84,4% al 88,4%, con un pico de memoria 0,9 GB mayor. Frente a la build 4-bit LayerFit TCQ (16,2 GB, requiere trust-remote-code), esta build es 1,2 GB mayor y obtiene peor KL (0,086 frente a 0,061).

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: 94,0% de coincidencia de siguiente token sobre respuestas propias y 88,4% sobre documentos, con KL de 0,086 frente a 0,011 de la build 8-bit.
- El recuento de parametros de 30B proviene de la model card del modelo base; el recuento de parametros del repositorio en Hugging Face figura como no verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta por si anaden restricciones adicionales; la informacion disponible no detalla la licencia del modelo base.
- El soporte de imagen requiere usar MLX-VLM con una version concreta de mlx-vlm (commit fe418e09cfbade5e3629ef0c4b3961571c6c8ebf); versiones anteriores no leen las posiciones de imagen de Glimmer 1.5 correctamente.
- Las builds solo texto y las builds TCQ requieren --trust-remote-code; esta build 4-bit LayerFit no lo necesita.
- La model card menciona un parche propio para un token de inicio duplicado en Muse Glimmer; el texto esta cortado en la informacion disponible y no se puede verificar su alcance.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Uso en produccion: el modelo esta pensado para Apple Silicon; para servidores con GPU se recomienda la build GGUF o los pesos originales.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 2-bit LayerFit TCQ (solo texto): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- mlx-vlm (commit probado): https://github.com/Blaizzy/mlx-vlm/commit/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
