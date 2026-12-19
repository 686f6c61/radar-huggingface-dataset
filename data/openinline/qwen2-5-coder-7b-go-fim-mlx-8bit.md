# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit es un checkpoint cuantizado en 8 bits para MLX (Apple silicon) derivado de Qwen2.5-Coder-7B y especializado en autocompletado de codigo Go mediante fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica modelos y una extension de VS Code orientada a completado inline local, sin servicios en la nube. El modelo parte de un ajuste fino con LoRA sobre Qwen2.5-Coder-7B, fusionado en el checkpoint BF16 base, y aqui convertido a MLX 8-bit.

El problema que resuelve es concreto: completar huecos en codigo Go en el editor respetando el contexto a ambos lados del cursor. Para ello usa los tokens FIM de Qwen (prefijo, sufijo y medio) en lugar de plantillas de chat, y esta pensado para servirse localmente con oMLX y consumirse desde VS Code. La version documentada es v0.3.0, con 8,09 GB de pesos repartidos en dos ficheros safetensors.

Es relevante porque muestra un patron de despliegue de modelos de codigo en portatiles y equipos Apple: cuantizacion MLX de 8 bits, adaptador ya fusionado y evaluacion publicada orientada a latencia de editor (OQS y OQS-250), no solo a benchmarks academicos. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), con adaptador LoRA fusionado |
| Parametros totales | 7B (denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (existe tambien variante MLX-4bit y GGUF del mismo proyecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 ficheros: 5,32 GB y 2,78 GB; 8,09 GB totales |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-Coder-7B ajustado con LoRA para completado FIM en Go. El adaptador esta fusionado en el checkpoint BF16 base (OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16), y esta version aplica cuantizacion MLX de 8 bits. El entrenamiento del ajuste se apoya en los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft, segun las etiquetas del repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion practica es el formato de uso: el modelo consume codigo Go partido en prefijo y sufijo mediante los tokens FIM de Qwen y devuelve la insercion intermedia, sin plantilla de chat. La model card insiste en preservar espacios en blanco y en decodificar los IDs generados de forma conjunta para no perder espacios iniciales en expresiones como `return a + b`. Se publica una evaluacion propia (OpenInline Quality Score) con 2.096 casos Go puntuados, que mide decisiones correctas del editor y la variante OQS-250 con limite de 250 ms.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: completa huecos entre un prefijo y un sufijo dados.
- Autocompletado inline orientado a editor: sugerencias de identificadores, expresiones y ediciones sobre codigo existente.
- Integracion con VS Code mediante la extension OpenInline y un servidor local oMLX con endpoint `/v1`.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, `conversational`), aunque el uso previsto es FIM sin plantilla de chat.
- Ejecucion local en Apple silicon sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor para desarrolladores Go: el modelo recibe el codigo antes y despues del cursor con tokens FIM y devuelve la insercion; encaja en flujos de VS Code con latencia objetivo de 250 ms (metrica OQS-250).
- Relleno de funciones incompletas en refactorizaciones: al conocer prefijo y sufijo, puede proponer el cuerpo intermedio de una funcion respetando firmas y tipos ya escritos.
- Generacion de tests unitarios en Go a partir de codigo existente: colocando el cursor tras una funcion y un sufijo de fichero de test, el modelo completa casos de prueba.
- Asistencia offline en equipos Apple: al ejecutarse con MLX en un Mac, permite completado local sin enviar codigo a terceros, util en entornos con requisitos de confidencialidad.
- Prototipado de extensiones y herramientas de edicion: el formato FIM documentado y el ejemplo con `mlx-lm` permiten integrar el modelo en pipelines propios de generacion de codigo.
- Evaluacion de calidad de completado en CI interno: los scripts de comparacion por versiones (v0.2.0 frente a v0.3.0) sirven de base para medir regresiones al actualizar el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card para la comparacion de desarrollo en MLX 8-bit (2.096 casos Go puntuados; OQS de 0 a 100, mayor es mejor; OQS-250 exige completar en 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55,6 | 33,9 |
| Go v0.2.0 | 57,7 | 37,6 |
| Go v0.3.0 | 57,8 | 36,9 |

Comparacion entre versiones sobre 600 prompts de desarrollo con decodificacion greedy y limite de 128 tokens:

| Comprobacion | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 89 / 200 | 93 / 200 | +4 |
| Identificadores | 85 / 96 | 88 / 96 | +3 |
| Ediciones | 30 / 42 | 28 / 42 | -2 |
| Hechos soportados | 55 / 144 | 54 / 144 | -1 |
| Sugerencias no deseadas (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

La propia model card concluye que no hay ganador claro entre v0.2.0 y v0.3.0: la diferencia es de +0,09 puntos OQS y -0,70 puntos OQS-250, con intervalos de confianza del 95% que incluyen cero. No se publican resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 8,09 GB de pesos en 8 bits; el repo ocupa 24,3 GB en total, por lo que conviene descargar solo la revision v0.3.0.
- Hardware objetivo: Apple silicon (MLX); la evaluacion se realizo en un Mac Studio M5 Ultra con oMLX 0.8.5.
- GPU consumer: no aplica en el sentido habitual; en tarjetas NVIDIA habria que usar la variante GGUF o el checkpoint BF16, no este MLX.
- Despliegue: `mlx-lm` para inferencia directa, oMLX como servidor local con endpoint `/v1`; existe variante GGUF para llama.cpp/Ollama y variante MLX-4bit para equipos con menos memoria.
- Latencia: la metrica OQS-250 indica que solo una parte de las decisiones correctas se completa en 250 ms; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM MLX-8bit (este) | 7B | no disponible | FIM en Go, MLX 8-bit | Apache 2.0 | Hugging Face, v0.3.0 |
| OpenInline Go FIM MLX-4bit | 7B | no disponible | FIM en Go, MLX 4-bit | Apache 2.0 | Hugging Face, v0.3.0 |
| OpenInline Go FIM GGUF | 7B | no disponible | FIM en Go, GGUF | Apache 2.0 | Hugging Face, v0.3.0 |
| Qwen2.5-Coder Base | 7B | no disponible | Codigo general, sin ajuste FIM en Go | Apache 2.0 | Hugging Face |

La comparativa interna de la model card sitúa al modelo ajustado por encima del Qwen2.5-Coder Base en OQS (57,8 frente a 55,6) y en OQS-250 (36,9 frente a 33,9). No hay datos publicados que comparen este checkpoint con otros modelos de 7B especializados en Go.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: la model card indica que el adaptador v0.3.0 acerto en 0 de 72 prompts con informacion faltante, es decir, propuso codigo inventado en todos ellos; hay que verificar identificadores, operandos y condiciones.
- Espacios en blanco: algunas secuencias MLX pierden un espacio inicial en expresiones de retorno; conviene revisar el espacio en el cursor.
- Sin ganador claro entre versiones: v0.3.0 mejora huecos naturales e identificadores pero empeora ediciones y hechos soportados frente a v0.2.0.
- Uso restringido a FIM: no debe aplicarse plantilla de chat; el modelo esta pensado para completar codigo Go entre prefijo y sufijo.
- Cobertura de idiomas no documentada; el ajuste se centra en Go.
- Longitud de contexto no disponible en la informacion proporcionada.
- Dependencia de Apple silicon para esta variante concreta; en otras plataformas debe usarse GGUF o BF16.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan clausulas adicionales del proyecto OpenInline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.3.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.3.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.3.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.3.0
- Documentacion: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodologia de evaluacion (OQS): https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
