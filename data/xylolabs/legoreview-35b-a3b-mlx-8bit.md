# Xylolabs/LegoReview-35B-A3B-MLX-8bit

## Resumen

LegoReview-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo LegoReview-35B-A3B de Lego-X, un revisor de codigo a nivel de repositorio afinado a partir de Qwen3.5-35B-A3B-Base. Lo publica Xylolabs y traduce el checkpoint original de BF16 a un formato de pesos MLX de 37,72 GB, pensado para ejecutarse en Apple Silicon con `mlx-lm`. El modelo base pertenece a la familia Qwen3.5 MoE, lo que se deduce de la etiqueta `qwen3_5_moe` y del propio nombre (35B-A3B).

El modelo resuelve la revision automatizada de cambios y repositorios completos: utiliza herramientas sobre el repositorio para emitir hallazgos priorizados y una decision de revision estructurada. Su relevancia reciente radica en que el entrenamiento se apoyo en verificacion a nivel de hallazgo sobre historiales de pull requests, con 168.000 tareas construidas a partir de 12.891 repositorios en ocho lenguajes, y en que la version cuantizada mantiene una concordancia top-1 del 96,80 % con el modelo BF16 segun la model card.

Esta ficha describe en concreto la cuantizacion MLX 8-bit: el modelo de lenguaje va cuantizado en grupos de 64 pesos y la torre de vision permanece en BF16. El repo pesa 37,7 GB y cuenta con 88 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5, tag `qwen3_5_moe`) con torre de vision |
| Parametros totales | 35B segun la nomenclatura del modelo base; recuento no verificado |
| Parametros activos | 3B segun la nomenclatura del modelo base; recuento no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con cuantizacion en grupos de 64 pesos (el LM); torre de vision en BF16. Existe tambien una version MLX 6-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (`library_name: mlx`); 37,72 GB en el repo |

## Arquitectura y entrenamiento

La cuantizacion deriva de LegoReview-35B-A3B, un fine-tune de Qwen3.5-35B-A3B-Base. La etiqueta `qwen3_5_moe` y el sufijo A3B indican una arquitectura Mixture of Experts con 35.000 millones de parametros totales y del orden de 3.000 millones activos por token, aunque el recuento exacto no esta verificado en la informacion disponible. El checkpoint incluye torre de vision, ya que la model card la menciona explicitamente como parte no cuantizada (BF16).

El entrenamiento del modelo base se realizo sobre trayectorias de revision de codigo verificadas. La construccion de datos parte de historiales de pull requests e incorpora verificacion a nivel de hallazgo, lo que permite comprobar cada defecto individual que reporta un revisor y seleccionar trayectorias informativas. El conjunto resultante comprende 168.000 tareas sobre 12.891 repositorios y ocho lenguajes, con 60.000 trayectorias verificadas empleadas en el ajuste del revisor. No hay informacion disponible sobre la composicion detallada del dataset ni sobre el uso de RLHF o DPO en la model card proporcionada.

La contribucion tecnica de esta variante es la cuantizacion: el modelo de lenguaje se cuantiza en 8 bits por grupos de 64 pesos y se conserva la torre de vision en BF16. La model card cifra la fidelidad frente al checkpoint BF16 en una divergencia KL media de 0,0058 y una concordancia top-1 del 96,80 % sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Revision de codigo a nivel de repositorio, con uso de herramientas sobre el propio repositorio.
- Produccion de hallazgos priorizados y de una decision de revision estructurada (tag `code-review`).
- Capacidad multimodal asociada a la torre de vision preservada en BF16; el detalle de tareas soportadas no esta disponible.
- Soporte multilingue no confirmado: la model card indica 8 lenguajes en los datos de entrenamiento del modelo base, pero no enumera los idiomas soportados en inferencia.
- Soporte de tool calling y agentes: no se documenta de forma explicita en la informacion disponible, mas alla del uso de herramientas de repositorio durante la revision.
- Modos especiales (razonamiento extendido, audio, decodificacion especulativa): no disponible.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo puede analizar el diff junto con el codigo del repositorio mediante herramientas y emitir hallazgos priorizados y una decision de revision, integrarse como step de un pipeline y bloquear fusiones cuando la decision sea negativa.
- Auditoria de codigo heredado en on-premise: al ejecutarse con `mlx-lm` en Apple Silicon, permite revisar repositorios completos sin enviar codigo a servicios externos, una restriccion habitual en entornos regulados.
- Deteccion de defectos en proyectos grandes: la model card vincula el entrenamiento con verificacion de hallazgos a nivel de defecto, lo que encaja con revisiones donde importa mas el recall de bugs concretos que comentarios genericos de estilo.
- Revisiones en entornos de desarrollo en Mac: el flujo `mlx_lm.chat --model Xylolabs/LegoReview-35B-A3B-MLX-8bit` permite usar el modelo localmente desde un portatil o Mac Studio antes de invertir en GPU dedicada.
- Generacion de informes de revision estructurados: la salida de decision estructurada puede consumirse desde scripts para agregar metricas de calidad por repositorio o por autor.
- Formacion de revisores: los hallazgos priorizados sirven como segunda opinion para equipos juniors, contrastando las observaciones del modelo con la revision humana.
- Revision de cambios en repositorios de los ocho lenguajes presentes en los datos de entrenamiento, sujetos a la limitacion de que la model card no enumera los idiomas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) para esta cuantizacion. Si publica la evaluacion de fidelidad frente al checkpoint BF16 y las metricas del modelo base:

| Modelo / metrica | Resultado |
|---|---|
| LegoReview-35B-A3B (base, BF16): LegoReview-Bench F1 | 56,1 |
| Qwen3.5-35B-A3B-Base (base original): LegoReview-Bench F1 | 5,7 |
| LegoReview-35B-A3B (base, BF16): Clean Rate | 90,9 % |
| Escalado de datos verificados de 1k a 60k trayectorias (F1) | 43,1 a 56,1 |
| Xylolabs MLX 8-bit: KL media frente a BF16 | 0,0058 |
| Xylolabs MLX 8-bit: concordancia top-1 | 96,80 % |
| Xylolabs MLX 6-bit: KL media frente a BF16 | 0,0085 |
| Xylolabs MLX 6-bit: concordancia top-1 | 96,03 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para la version MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- Tamano en disco de los pesos MLX 8-bit: 37,72 GB. Es el dato de referencia para estimar memoria; el recuento de parametros no esta verificado.
- La cuantizacion esta pensada para Apple Silicon (MLX). No es compatible directamente con `llama.cpp`, Ollama, vLLM o TGI, que no consumen pesos MLX; para esos entornos habria que usar el checkpoint original BF16 de Lego-X.
- Memoria unificada necesaria: al menos el tamano de los pesos (37,7 GB) mas la cache KV; el valor concreto de la cache no esta disponible porque la longitud de contexto no se publica.
- Equipos Apple Silicon compatibles: Mac Studio con M2 Ultra o M3 Ultra (64 GB o mas) y MacBook Pro de gama alta con 64 o 128 GB de memoria unificada. En configuraciones de 32 GB no cabe con el margen habitual.
- Versiones de software: `mlx-lm==0.32.2` segun la guia de inicio rapido de la model card.
- GPU dedicadas (CUDA): no aplica a esta variante; el modelo base BF16 puede servirse con frameworks CUDA, sin datos de VRAM publicados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-8bit (este) | Cuantizacion MLX 8-bit del revisor | 37,72 GB en disco | Apache-2.0 | Hugging Face, `mlx-lm` | KL 0,0058 y top-1 96,80 % frente a BF16 |
| LegoReview-35B-A3B-MLX-6bit | Cuantizacion MLX 6-bit del mismo revisor | 29,38 GB en disco | Apache-2.0 | Hugging Face, `mlx-lm` | Menor tamano con KL 0,0085 y top-1 96,03 % |
| LegoReview-35B-A3B | Modelo revisor original en BF16 | no disponible | Apache-2.0 | Hugging Face | Referencia de calidad: 56,1 F1 en LegoReview-Bench |
| Qwen3.5-35B-A3B-Base | Modelo base generalista | 35B totales, 3B activos (no verificado) | no disponible | Hugging Face | 5,7 F1 en LegoReview-Bench; no es un revisor |

No se dispone de otros revisores automaticos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medida: 0,0058 de KL media y 3,2 % de desacuerdo top-1 frente a BF16, segun la tabla del autor; en tareas sensibles conviene contrastar con el checkpoint original.
- El modelo base llega a 90,9 % de Clean Rate, lo que implica que en torno al 9 % de las revisiones pueden no alcanzar el criterio de limpieza; conviene fijar umbrales y supervision humana.
- El modelo base es un fine-tune especializado en revision de codigo; su utilidad fuera de esa tarea no esta avalada por datos publicados.
- Riesgo de alucinacion de defectos no documentado de forma explicita para el modelo base; dado que emite hallazgos priorizados con herramientas, una verificacion contra el codigo real es prudente en produccion.
- La longitud de contexto no se publica, lo que impide dimensionar la cache KV y evaluar el soporte sobre repositorios muy grandes.
- La lista de idiomas soportados no esta disponible; los ocho lenguajes mencionados corresponden a los datos de entrenamiento del modelo base.
- Formato MLX exclusivo: no se puede desplegar en GPUs CUDA ni en servidores Linux con vLLM sin recurrir al checkpoint BF16.
- Licencia Apache-2.0, la misma del original, con avisos de cambios en el archivo NOTICE; los derechos se atribuyen a Jiyong Youn (hletrd) y Xylolabs Inc.
- El recuento de parametros del repo no esta verificado por Hugging Face; las cifras 35B y 3B provienen de la nomenclatura, no de una verificacion independiente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Version MLX 6-bit: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/legoreview-35b-a3b-mlx-8bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Paper (arXiv): https://arxiv.org/abs/2612.00862
- Repositorio de codigo: https://github.com/LegoX/LegoReview
- Guia de evaluacion: https://github.com/LegoX/LegoReview/blob/main/docs/evaluation.md#evaluate-a-local-checkpoint
- Blog: https://intellegox.net
- Coleccion de datos y modelos: https://huggingface.co/collections/Lego-X/legoreview-6ae3817be62c45404407dfdb
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
