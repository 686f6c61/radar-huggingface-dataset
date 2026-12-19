# OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit

## Resumen

OpenInline Java FIM 7B MLX-8bit es un checkpoint cuantizado en 8 bits del modelo Qwen2.5-Coder-7B ajustado por OpenInline para la tarea de fill-in-the-middle (FIM) sobre codigo Java. El modelo esta disenado especificamente para autocompletado inline en editores como VS Code: recibe el codigo Java anterior y posterior al cursor mediante tokens FIM crudos y devuelve la insercion exacta, incluyendo el espaciado. La cuantizacion es de tipo afina en grupos de 64 pesos, con un total de 8,09 GB de pesos en dos ficheros safetensors, y se ejecuta sobre Apple silicon mediante la libreria MLX.

El modelo deriva de Qwen2.5-Coder-7B, un transformer de 7B parametros de la familia Qwen2.5, sobre el que se aplico un ajuste LoRA (ya fusionado en este checkpoint) entrenado con el dataset OpenInline/OpenInline-FIM. La version v0.2.0 mejora respecto a v0.1.0 en decisiones correctas de editor (733/1.099 frente a 709/1.099) y en hechos soportados (99/144 frente a 76/144), aunque pierde cinco coincidencias naturales (89/210 frente a 94/210). Su relevancia radica en ofrecer autocompletado local de Java sin servicios en la nube, con licencia Apache 2.0 y un formato optimizado para inferencia en equipos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-Coder-7B |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afina en grupos de 64 pesos (MLX) |
| Idiomas soportados | No disponible (el modelo esta orientado a codigo Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 ficheros: model-00001-of-00002.safetensors (5,32 GB) y model-00002-of-00002.safetensors (2,78 GB); 8,09 GB de pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer de la familia Qwen2, y ha sido ajustado mediante LoRA para la tarea de fill-in-the-middle en Java. El adaptador LoRA esta fusionado en los pesos del checkpoint, de modo que el modelo se usa directamente sin cargar adaptadores adicionales. El entrenamiento se realizo con el dataset OpenInline/OpenInline-FIM, y el checkpoint base en precision completa es OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16.

La cuantizacion a 8 bits emplea cuantizacion afina con grupos de 64 pesos, lo que reduce el peso total a 8,09 GB manteniendo la precision suficiente para autocompletado. El modelo espera los tokens FIM crudos (`fim_prefix`, `fim_suffix`, `fim_middle`) en lugar de plantillas de chat, y devuelve la insercion con el espaciado original; el ejemplo de la model card advierte que algunos decodificadores en streaming eliminan el espacio inicial, por lo que conviene decodificar los IDs generados en conjunto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Java mediante fill-in-the-middle: completa inserciones exactas entre un prefijo y un sufijo de codigo.
- Autocompletado inline para editores: disenado para el flujo de VS Code con la extension OpenInline, con soporte de decisiones de parada (no ofrecer sugerencia cuando no procede).
- Preservacion de espacios en blanco y formato en la insercion devuelta.
- Generacion de texto y modo conversacional (segun los tags del repositorio), aunque el uso previsto es FIM sin plantilla de chat.
- Soporte de inferencia local en Apple silicon mediante MLX y mlx-lm.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado inline en VS Code: el modelo recibe el codigo Java antes y despues del cursor con tokens FIM y devuelve la insercion; la extension OpenInline lo conecta a un servidor local en `/v1` con plantilla `qwen`, manteniendo las peticiones en la maquina del desarrollador.
- Completado de expresiones y metodos en proyectos Java: en el ejemplo de la model card, el modelo completa `return a +` con `' b'` (incluyendo el espacio inicial) en una funcion `sum(int a, int b)`, lo que lo hace adecuado para sugerencias de una linea en tiempo real.
- Generacion de fixtures y codigo de pruebas: la evaluacion del autor incluye fixtures independientes y comprobaciones de tipos con el type checker de Java (36/36 en v0.2.0), por lo que el modelo puede asistir en la creacion de codigo auxiliar que compile.
- Integracion en pipelines de revision de codigo: al soportar decisiones de parada (66/68 paradas intactas y 3/72 paradas ante informacion faltante), puede usarse para sugerir cambios solo cuando hay contexto suficiente, reduciendo sugerencias no deseadas.
- Desarrollo sin conexion y con privacidad: al ejecutarse en local sobre Apple silicon con MLX, es adecuado para entornos donde el codigo no puede salir a servicios en la nube.
- Evaluacion comparativa de modelos de autocompletado: el modelo publica la metrica OQS (OpenInline Quality Score) sobre 2.256 casos Java, lo que permite usarlo como referencia en experimentos de calidad de autocompletado.
- Prototipado de asistentes de codigo Java en investigación: su licencia Apache 2.0 y su formato MLX facilitan experimentos reproducibles en equipos Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

El autor publica una comparativa de desarrollo sobre 2.256 casos Java puntuados con OpenInline Quality Score (OQS, de 0 a 100) y OQS-250 (decision correcta completada en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 61,6 | 57,3 |
| Java v0.1.0 | 62,8 | 58,3 |
| Java v0.2.0 | 67,2 | 62,7 |

Ademas, se publican comprobaciones sobre 1.099 casos historicos reproducidos con OpenInline 0.11.0, generacion greedy serial y limite de 128 tokens:

| Comprobacion | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones correctas | 709 / 1.099 | 733 / 1.099 | +24 |
| Huecos naturales | 94 / 210 | 89 / 210 | −5 |
| Hechos soportados | 76 / 144 | 99 / 144 | +23 |
| Paradas intactas | 64 / 68 | 66 / 68 | +2 |
| Paradas ante informacion faltante | 1 / 72 | 3 / 72 | +2 |
| Comprobaciones de tipos | 36 / 36 | 36 / 36 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 8,09 GB de pesos en 8 bits; el ejemplo de la model card indica que el checkpoint esta pensado para Apple silicon con MLX.
- GPU recomendadas: Apple silicon (el autor no especifica modelos concretos de chip); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos especificos; el formato MLX esta orientado a Apple silicon, no a CUDA.
- Opciones de despliegue: MLX y mlx-lm (ejemplo oficial con `snapshot_download`, `load` y `stream_generate`); servidor oMLX con endpoint `/v1` y plantilla `qwen` para VS Code; existe tambien una variante GGUF del mismo modelo para otros entornos.
- Latencia y throughput: no se publican cifras de latencia o throughput; la metrica OQS-250 mide la tasa de decisiones correctas dentro de 250 ms (62,7 en v0.2.0), pero no es un benchmark de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Java FIM MLX-8bit (v0.2.0) | No disponible (base Qwen2.5-Coder-7B) | No disponible | OQS 67,2 / OQS-250 62,7 | Apache 2.0 | Hugging Face, formato MLX 8 bits |
| Qwen2.5-Coder Base | 7B (familia) | No disponible | OQS 61,6 / OQS-250 57,3 | Apache 2.0 | Hugging Face |
| OpenInline Java FIM v0.1.0 | No disponible (base Qwen2.5-Coder-7B) | No disponible | OQS 62,8 / OQS-250 58,3 | Apache 2.0 | Hugging Face |
| OpenInline Java FIM BF16 | No disponible (base Qwen2.5-Coder-7B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| OpenInline Java FIM MLX-4bit | No disponible (base Qwen2.5-Coder-7B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| OpenInline Java FIM GGUF | No disponible (base Qwen2.5-Coder-7B) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo tiende a adivinar cuando falta informacion: en la comparativa del autor, ofrecio texto en 422 de 432 prompts de ese tipo; en 432 grupos relacionados, ambos variantes fueron exactas en 225 grupos y solo dos de ellos se detuvieron al eliminar el hecho decisivo.
- Riesgo de alucinacion en literales, argumentos repetidos y cambios sobre codigo ya completo; el autor recomienda revisar las suposiciones y ejecutar la compilacion y las pruebas habituales.
- La v0.2.0 gana hechos soportados (+23) pero pierde cinco coincidencias naturales respecto a v0.1.0, por lo que la calidad depende del tipo de caso.
- Requiere usar los tokens FIM crudos y omitir plantillas de chat; un uso incorrecto del prompt degrada los resultados.
- Algunos decodificadores en streaming eliminan el espacio inicial de la insercion; hay que decodificar los IDs generados en conjunto.
- El checkpoint esta en formato MLX y orientado a Apple silicon; no se documenta soporte directo para CUDA ni para vLLM o TGI.
- No se dispone de datos sobre sesgos, idiomas soportados, longitud de contexto ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Dataset: OpenInline/OpenInline-FIM (referenciado en la model card)
- Documentacion de OpenInline: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
