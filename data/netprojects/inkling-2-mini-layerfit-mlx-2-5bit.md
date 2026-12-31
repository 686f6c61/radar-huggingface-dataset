# netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta para Apple Silicon, en formato MLX, del modelo thinkingmachines/Inkling-2-Mini (revision `6e7c824`). Lo publica el usuario netprojects bajo licencia Apache 2.0 y empaqueta los pesos cuantizados junto al codificador de vision del modelo base y al borrador de decodificacion especulativa DSpark (`mtp.safetensors`, 0,64 GB). El resultado ocupa 10,8 GB de pesos y esta pensado para Macs de 24 GB de memoria unificada (tambien funciona en equipos de 16 GB como configuracion limite).

El modelo base es un MoE con bucles ("looped mixture-of-experts") de Thinking Machines: 26,4B parametros totales, unos 3,4B activos por token, 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1M tokens de contexto. La cuantizacion aplica una receta por capas llamada LayerFit, que asigna bits y tamano de grupo distintos segun la sensibilidad medida de cada grupo de capas (expertos enrutados a 3 bits en la mayoria de capas, atencion entre 6 y 4 bits, codificador de vision a 2 bits).

La relevancia practica de esta build es que cabe en un Mac de 24 GB con un prompt de 8K tokens (pico de 18,25 GB) sin runtime personalizado: funciona con MLX-VLM 0.8.1+ de PyPI, con tool calling incluido. Frente a una cuantizacion plana de 2,5 bits del mismo tamano, reduce la divergencia respecto al original (KL 0,0656 frente a 0,1899) y conserva el 91,0% de coincidencia en el siguiente token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped Mixture-of-Experts), 24 capas con las 12 centrales ejecutadas 3 veces (48 pasadas por token), encoder de vision incluido |
| Parametros totales | 26,4B (modelo base); recuento del repo sin verificar |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | MLX affine mixta 2,5 bits (LayerFit): expertos enrutados 3 bits grupo 128 (capas 0-17 y 20-23, gate de capa 14 a 2 bits), 2 bits grupo 128 con down projections a 3 bits en capas 18-19; atencion 6 bits grupo 64 (capas 6-8, 12), 5 bits grupo 64 (0-17), 4 bits grupo 128 (18-23); embeddings 3 bits grupo 128; capa de salida 4 bits grupo 64; encoder de vision 2 bits grupo 128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` (borrador DSpark) y `quant-recipe.json` |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini, sigue una arquitectura MoE recurrente en la que un bloque de doce capas centrales se aplica tres veces, de modo que cada token atraviesa 48 pasadas de capa con solo ~3,4B parametros activos de un total de 26,4B. Es multimodal (entrada de texto e imagen) y admite contextos de hasta 1M tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

Los pesos publicados por Thinking Machines se distribuyen en NVFP4 y MXFP8; esta build los requantiza a MLX affine estándar con la receta LayerFit. LayerFit mide de forma independiente cada parte de cada capa, busca la asignacion de bits y tamano de grupo que minimiza la divergencia respecto al modelo original a un tamano fijo y gasta los bits donde mas importan. La receta completa por capa esta en `quant-recipe.json`. La inferencia se acelera opcionalmente con decodificacion especulativa DSpark mediante el borrador `mtp.safetensors` (0,64 GB), compatible con MLX-VLM estandar y con la libreria inkling2-mlx v0.2.9.

## Capacidades

- Generacion de texto conversacional, razonamiento y matematicas (46/50 en GSM8K con 50 preguntas).
- Entrada de imagen: el pipeline declarado es image-text-to-text, con encoder de vision incluido (a 2 bits en esta build).
- Tool calling / function calling: funciona en MLX-VLM 0.8.1+ de PyPI tal cual, segun el autor.
- Vision con calidad reducida: en la comprobacion de vision del autor el modelo acerto colores y posiciones pero describio un circulo como ovalo.
- Decodificacion especulativa opcional con el borrador DSpark incluido.
- Ejecucion local en Apple Silicon via MLX (integracion indicada con LM Studio).
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Etiquetas think (modo de razonamiento): mencionadas en los hipervinculos y tags del modelo base, no detalladas en la informacion disponible.

## Casos de uso

- Asistentes locales en Mac de 24 GB: el modelo completo con vision y borrador especulativo cabe con un pico de 18,25 GB para un prompt de 8K tokens, permitiendo un asistente conversacional privado sin conexion a la nube.
- Razonamiento matematico y resolucion de problemas en local: GSM8K 46/50 lo sitúa como una base usable para tareas aritmeticas de varios pasos en un portatil Apple Silicon.
- Agentes con tool calling: la compatibilidad con MLX-VLM 0.8.1+ y el soporte de function calling declarado permiten integrarlo en flujos de agentes que invocan APIs locales.
- Analisis de imagenes con capturas y documentos escaneados en un pipepline image-text-to-text, aceptando la imprecision del encoder a 2 bits para tareas de clasificacion gruesa (colores, posiciones, presencia de objetos).
- Procesamiento de documentos largos: el contexto de hasta 1M tokens del modelo base permite resumir o consultar expedientes extensos directamente en el equipo local.
- Evaluacion y desarrollo offline de aplicaciones LLM: por su licencia Apache 2.0 y su formato MLX estandar, sirve para experimentar con cuantizacion mixta (receta proporcionada) antes de pasar a builds de mayor precisión.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio autor de la build (netprojects) frente a la implementacion Transformers de Thinking Machines del modelo original:

| Build | Tamano | Mismo siguiente token que el codigo de Thinking Machines | KL frente a su codigo | GSM8K (50 preguntas) | Memoria pico, prompt de 8K |
|---|---|---|---|---|---|
| MLX-4-8bit (64 GB+) | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit MLX-3bit | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| LayerFit MLX-2.5bit (esta build) | 10,8 GB + 0,64 GB | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| LayerFit MLX-2bit | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| LayerFit MLX-4bit (recomendada) | 16,5 GB + 0,64 GB | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Comparacion a igual tamano (10,8 GB) con la cuantizacion plana que reemplaza:

| Inkling 2 Mini, 10,8 GB | Mismo siguiente token | KL frente al codigo original |
|---|---|---|
| 2,5-bit plana | 87,5% | 0,1899 |
| LayerFit 2,5-bit (esta build) | 91,0% | 0,0656 (65% menos) |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria pico declarada: 18,25 GB con prompt de 8K tokens (pesos de 10,8 GB mas 0,64 GB de borrador DSpark).
- Equipo objetivo: Mac de 24 GB de memoria unificada; la tabla del autor indica que la build de 2 bits (9,5 GB) es la destinada a Macs de 16 GB como configuracion limite (cerrar aplicaciones, prompts de unos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`).
- Para 32 GB: builds de 3 bits (14,1 GB) o 4 bits (16,5 GB, la mas rapida); para 64 GB o mas, la 4/8-bit de 19,5 GB.
- GPU: arquitectura Apple Silicon (MLX); no hay requisitos para GPU NVIDIA/AMD indicados.
- Despliegue: MLX-VLM 0.8.1+ de PyPI; runtime opcional inkling2-mlx v0.2.9 para decodificacion mas rapida; integracion con LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se facilita informacion de modelos comparables externos; la unica comparacion disponible es entre builds del mismo modelo base:

| Build | Tamano | Coincidencia de token | KL | GSM8K | Licencia |
|---|---|---|---|---|---|
| Esta build (LayerFit 2.5bit) | 10,8 GB | 91,0% | 0,0656 | 46/50 | Apache 2.0 |
| LayerFit 2bit | 9,5 GB | 90,2% | 0,1066 | 47/50 | Apache 2.0 |
| LayerFit 3bit | 14,1 GB | 95,9% | 0,0157 | 48/50 | Apache 2.0 |
| LayerFit 4bit | 16,5 GB | 98,6% | 0,0023 | 48/50 | Apache 2.0 |
| MLX-4-8bit | 19,5 GB | 98,4% | 0,0018 | 47/50 | Apache 2.0 |

## Limitaciones y advertencias

- El encoder de vision esta cuantizado a 2 bits, por lo que las respuestas sobre imagenes son menos exactas; el autor reporta confusiones como describir un circulo como ovalo.
- La cuantizacion de 2,5 bits degrada la fidelidad al modelo original: 91,0% de coincidencia en el siguiente token y KL de 0,0656 (siendo 0,1899 bajos), mayor que en las builds de 3 y 4 bits; para tareas sensibles a la precision se recomienda la build de 4 bits.
- La cabecera de tags indica "4-bit" mientras que la receta descrita es mixta de 2,5 bits; conviene revisar `quant-recipe.json` antes de fiarse de los metadatos.
- Contexto de 1M tokens y estructura con bucles: el pico de memoria de 18,25 GB es con solo 8K tokens de prompt; prompts muy largos exigiran mas memoria y pueden no caber en un Mac de 24 GB sin ajustes.
- Idiomas soportados no disponibles: no hay garantias publicadas de cobertura multilingue.
- El recuento de parametros del repo no esta verificado por Hugging Face.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar la licencia del modelo base.

## Enlaces

- [Modelo en Hugging Face: netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit](https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Build LayerFit 4-bit](https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit)
- [Build LayerFit 3-bit](https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit)
- [Build LayerFit 2-bit](https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit)
- [Build MLX 4/8-bit](https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit)
- [Runtime opcional inkling2-mlx](https://github.com/internet-projects/inkling2-mlx)
- [Perfil del autor en Hugging Face](https://huggingface.co/netprojects)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
