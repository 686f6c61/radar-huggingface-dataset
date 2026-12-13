# webmp3/Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF es una cuantizacion comunitaria, publicada por el usuario webmp3, del modelo Egzakta/Kvark-Sparkle-2.1-35B-A3B. No se trata de un modelo entrenado desde cero, sino de una conversion a formato GGUF pensada para ejecucion local con llama.cpp y sus derivados (LM Studio, Ollama, llama-server). El autor original del modelo base es Egzakta, y esta publicacion se limita a recomprimir los pesos en cuatro niveles de cuantizacion K-quant.

El modelo subyacente declara la arquitectura `qwen4exp` y una nomenclatura de tipo Mixture-of-Experts (35B-A3B sugiere 35 mil millones de parametros totales con unos 3 mil millones activos), aunque el dato real de safetensors del repositorio base asciende a 56.376.690.560 parametros, cifra que no coincide con la etiqueta comercial. El contexto, los datos de entrenamiento y las capacidades exactas no se detallan en la informacion disponible.

La relevancia de esta ficha radica en que permite desplegar un modelo de gran tamano en hardware de consumo mediante cuantizacion agresiva (desde 25 GB en Q2_K), con soporte declarado de entrada de imagen a traves de un proyector vision separado. La licencia Apache 2.0 facilita su uso comercial, si bien el autor advierte que no es una release oficial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (declarada por el autor; presumiblemente transformer con MoE, no confirmado) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); la etiqueta comercial indica 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF); proyector vision en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

La model card declara la arquitectura `qwen4exp`, un identificador que no corresponde a ninguna familia publica conocida y que el autor no describe en detalle. El nombre del modelo (35B-A3B) sugiere una topologia Mixture-of-Experts con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, pero esta informacion no se verifica en la documentacion disponible. El recuento real de parametros del checkpoint safetensors (56.376.690.560) contradice la etiqueta de 35B, lo que anade incertidumbre sobre la configuracion exacta.

Esta publicacion concreta no entrena ni ajusta el modelo: realiza una **recomprimir de un GGUF BF16 existente** (procedente de Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF, fichero `Kvark-Sparkle-2.1-35B-A3B-BF16.gguf` de 112,8 GB), sin calibracion con matriz de importancia. El autor indica que llama.cpp mantiene ciertos tensores en mayor precision (normalizaciones en F32, por ejemplo), de modo que cada fichero contiene una mezcla real de tipos: el Q2_K, por ejemplo, combina 377 tensores Q2_K, 134 Q3_K, 41 Q4_K y 335 F32. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Entrada de imagen mediante el proyector vision `mmproj-Kvark-Sparkle-2.1-35B-A3B-F16.gguf` (0,9 GB), que se carga junto al modelo con `llama-mtmd-cli`. El autor advierte que la entrada de imagen **no ha sido probada** en esta release.
- Soporte multilingue limitado a ingles y chino (tags `en`, `zh`).
- Compatibilidad con API OpenAI a traves de `llama-server` (`/v1`).
- Tool calling, function calling, modo thinking o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en ingles o chino**: el modelo puede desplegarse con `llama-server` y ofrecer una interfaz web y una API compatible con OpenAI, adecuado para prototipos de chatbot sin dependencia de la nube.
- **Procesamiento de documentos con imagen en local**: usando `llama-mtmd-cli` con el proyector vision, se puede describir una imagen o extraer informacion de capturas, siempre que se acepte la advertencia de que esta funcionalidad no ha sido validada por el autor.
- **Despliegue en estaciones de trabajo con una sola GPU de 24 GB**: la variante Q2_K (25 GB) o Q3_K_M (28,9 GB) permite ejecutar el modelo en GPUs consumer de gama alta, aunque con posible offload parcial a RAM.
- **Integracion en pipelines de generacion de texto por lotes**: la API OpenAI de `llama-server` facilita conectar el modelo a frameworks de orquestacion existentes sin cambiar el codigo cliente.
- **Evaluacion comparativa de cuantizaciones**: al ofrecer cuatro niveles K-quant del mismo checkpoint, sirve para medir el impacto de la cuantizacion en calidad y velocidad antes de fijar una variante en produccion.
- **Uso comercial en productos derivados**: la licencia Apache 2.0 permite redistribuir y modificar, siempre que se mantenga la atribucion al autor original Egzakta y se respete el aviso de que no es una release oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de codigo, perplejidad o calidad, y que la unica verificacion realizada es que cada fichero carga en llama.cpp y genera texto una vez.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente el tamano del fichero mas el overhead de contexto y cache KV. Q2_K ~25 GB, Q3_K_M ~28,9 GB, Q4_K_M ~36,1 GB, Q5_K_M ~41,0 GB.
- **GPU recomendadas**: para Q4_K_M y Q5_K_M se necesita una GPU de 48 GB o superior (A6000, A100 80 GB, H100) o reparto entre varias. Para Q2_K y Q3_K_M es viable en una RTX 4090 de 24 GB con offload parcial, o en una RTX 3090/4090 con contexto reducido.
- **Cabe en consumer GPU**: si, en configuraciones de 24 GB con cuantizaciones Q2_K/Q3_K_M y posible offload a RAM del sistema; no cabe entero en Q4_K_M ni Q5_K_M en una sola GPU consumer.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `qwen4exp`; el autor no ha probado LM Studio ni Ollama.
- **Latencia y throughput**: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. La arquitectura `qwen4exp` no es identificable publicamente y el recuento de parametros no coincide con la etiqueta comercial, lo que impide emparejarlo con alternativas conocidas sin especulacion.

## Limitaciones y advertencias

- **No es una release oficial**: es una cuantizacion comunitaria independiente; los errores de conversion o de calidad no deben atribuirse al autor original.
- **Sin calibracion de importancia**: la recomprimir no uso matriz de importancia, por lo que la perdida de calidad en Q2_K y Q3_K_M puede ser mayor que en cuantizaciones calibradas.
- **Entrada de imagen no probada**: el proyector vision se copia sin cambios, pero el autor no ha verificado su funcionamiento en esta release.
- **Idiomas limitados**: solo ingles y chino; no hay soporte declarado de castellano.
- **Contexto no documentado**: el unico dato es el ejemplo con `-c 8192`; no se confirma la ventana maxima real.
- **Riesgo de alucinacion**: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- **Sesgos**: no documentados; al no conocerse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos especificos.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Egzakta y a webmp3.
- **Dependencia de version de llama.cpp**: requiere una build que soporte `qwen4exp`; versiones antiguas no cargaran el modelo.
- **Recuento de parametros inconsistente**: 56,4B reales frente a 35B en la etiqueta, lo que puede afectar a las estimaciones de memoria y a la planificacion de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Repositorio GGUF original: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Model card del commit de origen: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF/blob/306a27333500b073e61e6a057afaf05f07017118/README.md
