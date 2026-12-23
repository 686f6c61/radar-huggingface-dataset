# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16, un ajuste fino de Qwen2.5-Coder-7B orientado a generacion de codigo Go con relleno de huecos (fill-in-the-middle, FIM). Lo publica el proyecto OpenInline, que mantiene una extension de VS Code para autocompletado inline en local, y esta pensado para ejecutarse en Apple silicon reduciendo el uso de memoria (4,28 GB de pesos en un unico `model.safetensors`).

El modelo resuelve un problema muy concreto: predecir una insercion corta de Go a partir del texto que rodea al cursor, usando las etiquetas especiales de FIM (`fim_prefix`, `fim_suffix`, `fim_middle`). El adaptador LoRA ya viene fusionado en los pesos, de modo que no hace falta cargarlo por separado. Es relevante ahora porque permite autocompletado de codigo sin nube ni suscripcion en equipos Apple, a cambio de una perdida medible de precision frente a la variante de 8 bits.

La ficha se apoya en la documentacion del autor, que incluye evaluaciones propias (OpenInline Quality Score) y comprobaciones especificas de esta cuantizacion. No hay datos publicados de arquitectura, contexto ni benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivada de Qwen2.5-Coder-7B), con adaptador LoRA fusionado; detalles internos no disponibles |
| Parametros totales | 7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en formato MLX; el autor publica tambien BF16, MLX-8bit, GGUF y LoRA |
| Idiomas soportados | No disponibles (el modelo esta especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors` de 4,28 GB; tamano del repo 12,9 GB |
| Libreria | mlx |
| Pipeline | text-generation |
| Revision documentada | v0.3.0 |
| Modelo base | OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B y se ajusta mediante LoRA sobre dos conjuntos de datos: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. El adaptador se ha fusionado en los pesos y despues se ha cuantizado a 4 bits para MLX, de modo que el checkpoint funciona de forma autonoma sin cargar el LoRA. La tarea objetivo es FIM: el prompt se construye con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`, y el modelo genera la insercion intermedia, normalmente muy corta (el ejemplo de la model card limita a 12 tokens).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa de los datasets, ni si hubo etapas de RLHF o DPO. La innovacion practica del proyecto no esta en la arquitectura sino en el flujo de producto: integracion con VS Code a traves de un servidor local compatible con `/v1` (oMLX), plantilla `qwen` y seleccion de modelo por lenguaje. El autor documenta que la decodificacion en streaming de MLX puede perder un espacio inicial en expresiones `return`, por lo que recomienda decodificar los IDs generados en conjunto y revisar los limites de token antes de insertar texto.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: completa inserciones a partir del prefijo y el sufijo del cursor.
- Autocompletado inline en editor (integracion con la extension OpenInline para VS Code y servidor local oMLX).
- Edicion de codigo existente: el autor reporta aciertos en la categoria de ediciones (28/42 en la evaluacion v0.3.0).
- Generacion de texto conversacional segun el pipeline declarado (text-generation, conversational), aunque el ajuste esta orientado a FIM.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el ajuste es especifico de Go.

## Casos de uso

- Autocompletado de Go en VS Code en local: el modelo predice la insercion tras el cursor con las etiquetas FIM y el servidor local expone `/v1`; encaja en equipos Apple porque el checkpoint 4-bit ocupa 4,28 GB de pesos y no requiere nube.
- Asistencia en funciones pequenas y expresiones: el ejemplo de la model card (completar `return a + b` en una funcion `sum`) muestra el caso tipico de inserciones de pocos tokens con decodificacion greedy.
- Relleno de huecos en refactorizaciones menores: la categoria de ediciones del autor (28/42 aciertos) sugiere utilidad para cambios acotados, siempre con revision del desarrollador.
- Entornos con requisitos de confidencialidad: al ejecutarse con oMLX en local, las peticiones de completado no salen de la maquina, lo que sirve para codigo propietario.
- Prototipado de herramientas de edicion: el formato FIM con etiquetas especiales permite construir clientes propios (por ejemplo, scripts con `mlx-lm`) sin depender de la extension.
- Evaluacion comparativa de cuantizaciones: el autor publica comprobaciones sobre 600 prompts de desarrollo, lo que permite contrastar 4-bit frente a 8-bit y BF16 en el mismo flujo antes de decidir el despliegue.
- No es adecuado para generacion de codigo en produccion sin supervision: el autor advierte de alucinaciones en prompts con informacion faltante (72 de 72 casos con conjeturas) y de ofertas no deseadas en codigo ya completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica evaluaciones propias orientadas a la tarea de autocompletado en Go, ejecutadas en MLX con decodificacion greedy y limite de 128 tokens sobre 600 prompts de desarrollo:

| Comprobacion (v0.3.0, 4-bit) | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 95 / 200 | 92 / 200 | -3 |
| Identificadores | 83 / 96 | 88 / 96 | +5 |
| Ediciones | 26 / 42 | 28 / 42 | +2 |
| Hechos soportados | 53 / 144 | 46 / 144 | -7 |
| Ofertas no deseadas (menor es mejor) | 0 / 21 | 3 / 21 | +3 |

En las mismas 507 peticiones soportadas, MLX-4bit recupero 276 inserciones exactas frente a 280 de v0.2.0 y 265 de la base 4-bit sin adaptar. En las 144 peticiones de evidencia, la base sin adaptar obtuvo 63 frente a 46 de este build. Para la comparativa de desarrollo con 8 bits (2.096 casos Go puntuados), el autor reporta OpenInline Quality Score: Qwen2.5-Coder Base 55,6 (OQS-250 33,9), Go v0.2.0 57,7 (37,6) y Go v0.3.0 57,8 (el valor OQS-250 aparece truncado en la informacion disponible).

## Requisitos de hardware

- Pesos: 4,28 GB en un unico `model.safetensors` (4 bits, MLX). El tamano del repo completo es 12,9 GB, por lo que conviene descargar solo la revision necesaria.
- VRAM/unified memory estimada: no disponible de forma oficial; con 4,28 GB de pesos mas overhead de ejecucion, el modelo esta pensado para Apple silicon con memoria unificada, sin cifra confirmada.
- GPU recomendadas: Apple silicon (M-series) es el objetivo declarado (MLX). No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple silicon; no hay confirmacion para GPU NVIDIA consumer con este formato.
- Opciones de despliegue: `mlx-lm` (libreria declarada), servidor oMLX compatible con `/v1` para VS Code. El autor publica ademas variantes GGUF y MLX-8bit para otros flujos.
- Latencia y throughput: no disponibles. El autor menciona un criterio OQS-250 (decision correcta en menos de 250 ms) pero el dato de esta build aparece incompleto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit | 7B (sin verificar) | No disponible | MLX 4-bit | Apache 2.0 | Menor memoria; pierde hechos soportados frente a 8-bit |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit | 7B (sin verificar) | No disponible | MLX 8-bit | Apache 2.0 | Recomendado por el autor para trabajo sensible a correccion |
| OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16 | 7B (sin verificar) | No disponible | BF16 | Apache 2.0 | Version sin cuantizar del mismo ajuste |
| Qwen2.5-Coder Base | 7B | No disponible | No disponible | Apache 2.0 | OQS 55,6 frente a 57,8 de Go v0.3.0 en la evaluacion del autor |

No hay datos en la informacion disponible para comparar con otros modelos de autocompletado FIM de terceros.

## Limitaciones y advertencias

- Alucinacion en informacion faltante: el autor indica que el adaptador Go v0.3.0 conjeturo en los 72 prompts de informacion faltante; hay que verificar identificadores, operandos y condiciones contra el codigo circundante.
- Perdida de precision por cuantizacion: frente a 8-bit, el 4-bit recupero 46 de 144 hechos soportados (53 en v0.2.0) y genero 3 ofertas no deseadas en cursores intactos.
- Errores de tokenizacion: en las pruebas del autor, el stream de MLX perdio un espacio inicial en una expresion `return`; conviene decodificar los IDs en conjunto y revisar limites de token.
- Sesgo de comportamiento: el 4-bit amplio una comprobacion de cadena vacia para tratar los literales `null` y `undefined` como vacios, lo que puede cambiar la semantica aunque el codigo compile.
- Ambito limitado: el ajuste es especifico de Go; no hay informacion sobre otros lenguajes ni sobre capacidades conversacionales generales.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no se han documentado restricciones adicionales.
- Para busquedas de evidencia en el codigo, el autor senala que la base sin adaptar puntuo mejor (63 frente a 46), por lo que puede ser preferible en ese caso concreto.
- No hay datos de contexto maximo, sesgos documentados ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio con VS Code: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
