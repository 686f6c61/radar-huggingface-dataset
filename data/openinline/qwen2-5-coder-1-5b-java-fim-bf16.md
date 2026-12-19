# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 es un ajuste fino (finetune) en precision BF16 del modelo base Qwen/Qwen2.5-Coder-1.5B, especializado en completado de codigo Java mediante la tarea de fill-in-the-middle (FIM). Lo desarrolla el proyecto OpenInline, orientado a integraciones de autocompletado en editores como VS Code, y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de sugerir inserciones de codigo en el punto del cursor a partir del prefijo y el sufijo del fichero, sin necesidad de plantillas de chat.

El checkpoint tiene 1.543.714.304 parametros (aproximadamente 1,5B), lo que lo situa en la gama pequena de modelos de codigo, apta para inferencia local en GPU de consumo. La arquitectura subyacente es Qwen2 (transformer causal) y el modelo emplea los tokens especiales de FIM de la familia Qwen2.5-Coder. Se publica en formato safetensors BF16 (3,09 GB de pesos, 6,2 GB de tamano total del repositorio) y existen variantes derivadas en LoRA, MLX-8bit, MLX-4bit y GGUF.

Su relevancia actual radica en que ofrece una alternativa local y sin coste por suscripcion para autocompletado de Java, con un contrato de API concreto (prompts FIM crudos en `/v1/completions`, sin formateo de chat) y documentacion de evaluacion especifica sobre decisiones de insercion en codigo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (base: Qwen/Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); variantes MLX-8bit, MLX-4bit y GGUF disponibles como repositorios separados |
| Idiomas soportados | No disponibles en los metadatos (el modelo esta especializado en codigo Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 3,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer causal de tipo decoder-only de la familia Qwen2, y se ha ajustado mediante finetune (relacion `base_model_relation: finetune`) sobre el dataset OpenInline/OpenInline-FIM. El ajuste incorpora un adaptador Java que en este repositorio aparece fusionado (merged) en el checkpoint BF16, de modo que no es necesario cargar un adaptador LoRA por separado. El repositorio hermano `Qwen2.5-Coder-1.5B-Java-FIM-LoRA` conserva el adaptador en formato LoRA.

La tarea objetivo es fill-in-the-middle: el usuario entrega el codigo Java anterior y posterior al cursor delimitados con los tokens especiales de FIM de Qwen (`fim_prefix`, `fim_suffix` y `fim_middle`), y el modelo genera la insercion que falta. Las instrucciones del autor indican que no se deben usar plantillas de chat, que se debe preservar el espaciado en la insercion devuelta y que la generacion debe detenerse en tokens de control. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Completado de codigo Java en modo fill-in-the-middle (FIM) entre prefijo y sufijo.
- Generacion de inserciones exactas en el punto del cursor, con preservacion del espaciado inicial.
- Decisiones de parada: el modelo puede devolver una insercion valida o una decision vacia cuando no se desea ofrecer sugerencia (medido en la evaluacion del autor como "intact stops" y "missing information stops").
- Generacion de expresiones, continuaciones de linea, identificadores cortos y fixtures independientes dentro de codigo Java.
- Integracion con el contrato de API de servidores compatibles en `/v1/completions` con prompts FIM crudos y sin formateo de chat.
- Compatibilidad con el ecosistema transformers (`Qwen2ForCausalLM`), text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modelo esta disenado para autocompletado inline.

## Casos de uso

- Autocompletado inline en VS Code: mediante la extension OpenInline y un servidor local, el modelo recibe el prefijo y el sufijo del fichero Java y devuelve la insercion sugerida en el cursor; las peticiones no salen de la maquina del desarrollador.
- Servidor de completado local para equipos: desplegando el checkpoint BF16 en un servidor compatible con `/v1/completions` y desactivando el formateo de chat, varios desarrolladores pueden consumir sugerencias FIM desde el editor con latencia local.
- Generacion de cuerpos de metodo a partir de firma y contexto: el modelo completa el interior de metodos Java cuando se le entrega la cabecera como prefijo y el cierre de clase como sufijo, util para esqueletos de clases y utilidades.
- Completado de expresiones y literales: en expresiones como sumas o calculos, el modelo sugiere el operando o literal restante; el ejemplo de la model card devuelve `' b'` para `return a +` con sufijo `;`.
- Evaluacion de calidad de autocompletado en pipelines internos: el autor documenta un conjunto de 1.099 casos historicos Java rejugados con generacion greedy serial y limite de 128 tokens, utilizable como referencia para comparar versiones del modelo.
- Prototipado de asistentes de codigo en entornos sin nube: al ser un modelo de 1,5B en BF16 (3,09 GB de pesos), cabe en GPU de consumo y permite experimentar con FIM en Java sin servicios externos ni suscripciones.
- Fuente para otras formatos de inferencia: el checkpoint BF16 sirve como origen para convertir a GGUF o MLX y desplegar en llama.cpp, Ollama u oMLX segun el hardware disponible.

## Benchmarks y rendimiento

La model card del autor publica una evaluacion propia sobre 1.099 casos historicos Java, rejugados con generacion greedy serial y limite de 128 tokens, comparando v0.1.0 y v0.2.0:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones exitosas | 600 / 1.099 | 631 / 1.099 | +31 |
| Natural gaps | 77 / 210 | 81 / 210 | +4 |
| Supported facts | 26 / 144 | 49 / 144 | +23 |
| Intact stops | 62 / 68 | 65 / 68 | +3 |
| Missing information stops | 1 / 72 | 0 / 72 | -1 |
| Type checks | 35 / 36 | 35 / 36 | 0 |

El exito exige una insercion visible exacta o una decision vacia valida cuando no se desea oferta. Los type checks cuentan los fixtures aceptados por el comprobador de tipos de Java. Ademas, la model card menciona una comparativa de desarrollo con 2.256 casos Java puntuados para la variante MLX 8-bit, pero los resultados BF16 remiten a la tabla anterior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 4-5 GB para contextos moderados.
- VRAM estimada en cuantizaciones derivadas: las variantes MLX-8bit y MLX-4bit reducen el peso a aproximadamente la mitad y a un cuarto del BF16 respectivamente; la variante GGUF permite cuantizaciones adicionales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; en el ecosistema Apple, las variantes MLX estan pensadas para silicio Apple (la model card menciona oMLX con base 8-bit).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060/4060 (8 GB) o superiores; con cuantizacion 4-bit puede ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (`Qwen2ForCausalLM`), servidores compatibles con `/v1/completions` que acepten prompts FIM crudos, text-generation-inference, llama.cpp/Ollama mediante la variante GGUF, y oMLX mediante las variantes MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; la evaluacion del autor uso generacion greedy serial con limite de 128 tokens, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,54B | No disponible | FIM en Java (finetune de Qwen2.5-Coder-1.5B) | Apache 2.0 | Hugging Face; variantes LoRA, MLX y GGUF |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,54B | No disponible en la informacion | Codigo general multilingue | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA | 1,54B (base + adaptador) | No disponible | FIM en Java (adaptador LoRA) | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF | 1,54B | No disponible | FIM en Java, formato GGUF | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de codigo de 1,5B de otros fabricantes no esta disponible en la informacion proporcionada. Frente al base Qwen2.5-Coder-1.5B, la diferencia es el ajuste especifico para FIM en Java y la documentacion de decisiones de insercion; frente a sus variantes hermanas, cambia el formato de distribucion (LoRA, MLX, GGUF) y no el modelo subyacente.

## Limitaciones y advertencias

- El modelo a menudo adivina cuando falta informacion: en la comparativa de desarrollo ofrecio texto en 417 de 432 prompts de ese tipo, por lo que hay que revisar suposiciones, literales, argumentos repetidos y cambios sobre codigo ya completo.
- En 120 comprobaciones emparejadas, el modelo de 1,5B nunca acerto ambas respuestas booleanas cambiadas, ni siquiera admitiendo expresiones constantes equivalentes.
- Se documentan fallos concretos: un bucle sin `return` requerido en una comprobacion Java (la version anterior si pasaba el type check en esa entrada), un argumento de constructor repetido en una expresion corta y una respuesta cruda que continuo hacia un token de control tras la linea util.
- Es necesario detener la generacion en tokens de control y respetar el sufijo; las inserciones pueden incluir espaciado inicial que debe preservarse.
- No se deben usar plantillas de chat: el modelo espera prompts FIM crudos con los tokens especiales de prefijo, sufijo y medio.
- El modelo esta especializado en Java y FIM; su utilidad fuera de ese dominio no esta documentada.
- Riesgo de alucinacion en codigo: las inserciones deben pasar el build y las pruebas habituales antes de aceptarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste imponen sus propias condiciones; no se detallan restricciones adicionales en la informacion disponible.
- El numero de descargas (56) y de likes (0) indica una adopcion muy baja, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de ajuste: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Contrato de API para servidores compatibles: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de conexion con VS Code: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension en VS Code Marketplace: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- OpenInline Quality Score v0.1: https://github.com/OpenInline/OpenInline (referencia citada en la model card; la URL completa no esta disponible)
