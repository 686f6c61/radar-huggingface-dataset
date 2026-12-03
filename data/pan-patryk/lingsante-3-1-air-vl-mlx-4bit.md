# pan-patryk/LingSante-3.1-air-VL-MLX-4bit

## Resumen

LingSante-3.1-air-VL-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo vision-lenguaje LingSante-3.1-air-VL, desarrollado originalmente por inclusionAI (Ant Group) y cuantizado por el usuario pan-patryk. El modelo base es un MoE de 124.000 millones de parametros totales con 5.500 millones activos, orientado al ambito sanitario, que acepta texto e imagenes como entrada y soporta una ventana de contexto de 131.072 tokens. Esta version cuantizada ocupa 72 GB en disco y esta pensada para ejecutarse en Apple Silicon mediante mlx-serve.

La relevancia de esta ficha radica en que permite desplegar un modelo vision-lenguaje de gran tamano en hardware de consumo de gama alta (Mac con memoria unificada de 128 GB), algo impensable con los pesos en bf16. La cuantizacion uniforme a 4 bits con group size 64 y esquema affine reduce el peso manteniendo la torre de vision, los embeddings, la cabeza de salida y los routers del MoE en precision completa.

Cabe destacar que esta publicacion es unicamente una cuantizacion: no se ha entrenado ni ajustado nada. La licencia es MIT, heredada del modelo original, y el autor advierte explicitamente de que el modelo es de investigacion y no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE con torre de vision) |
| Parametros totales | 124.000 millones (124B) |
| Parametros activos | 5.500 millones (5,5B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4 bits uniforme, group size 64, affine (vision tower, embeddings, output head y routers MoE en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailing_moe_v3_vl`, un transformer con mezcla de expertos (MoE) y una torre de vision integrada para entrada multimodal imagen-texto. Con 124B parametros totales y solo 5,5B activos por token, el coste computacional por inferencia es comparable al de un modelo denso de ~5,5B, mientras que la capacidad efectiva de representacion es mucho mayor. La ventana de contexto alcanza los 131.072 tokens, lo que permite procesar documentos extensos o conversaciones muy largas.

Esta version concreta no ha sido entrenada ni ajustada: es una cuantizacion uniforme a 4 bits del release en bf16. Los campos de escalado de contexto necesarios para la entrada de imagen ya estan configurados correctamente en `config.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, por lo que esos datos se indican como no disponibles.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto combinados en la misma conversacion.
- Comprension de imagenes en el ambito sanitario (el modelo base esta orientado a healthcare), incluyendo interpretacion de contenido visual junto con instrucciones textuales.
- Modo thinking activable por peticion (`enable_thinking`), que genera contenido de razonamiento (`reasoning_content`) antes de la respuesta final.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de mlx-serve, con soporte de partes de contenido `image_url` / `image`.
- Conversacion multi-turno con contexto largo de hasta 131.072 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia clinica documental: el modelo puede procesar informes, analiticas o imagenes medicas junto con preguntas en lenguaje natural, aprovechando la ventana de 131.072 tokens para adjuntar historiales extensos en una sola peticion.
- Triaje de imagenes medicas en investigacion: dado su origen sanitario y su torre de vision, sirve para prototipar sistemas de descripcion o clasificacion asistida de imagenes en entornos de investigacion, siempre con supervision profesional.
- Analisis de documentacion tecnica con figuras: al aceptar imagenes y texto, puede extraer informacion de diagramas, tablas escaneadas o capturas junto con el texto circundante en un unico flujo.
- Despliegue local en Apple Silicon: gracias a la cuantizacion a 4 bits y a mlx-serve, permite ejecutar un modelo de 124B en un Mac con 128 GB de memoria unificada, sin depender de GPUs de centro de datos.
- Prototipado de asistentes multimodales: la API compatible con OpenAI permite conectar cualquier cliente o SDK existente para experimentar con entrada de imagen y texto en local.
- Investigacion en cuantizacion: sirve como referencia practica para estudiar el impacto de la cuantizacion 4-bit en un MoE multimodal, ya que mantiene routers y torre de vision en precision completa.
- Generacion de respuestas estructuradas con razonamiento: activando el modo thinking y con `max_tokens` de al menos 1500, puede producir respuestas razonadas paso a paso para tareas de analisis complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: 72 GB de pesos; se recomienda un Mac Apple Silicon con 128 GB de memoria unificada. El minimo es 96 GB, aunque en ese caso hay que reducir el contexto.
- Disco: 80 GB libres.
- GPU recomendadas: Apple Silicon con memoria unificada (no aplica a A100, H100 ni RTX 4090, ya que el runtime es MLX).
- Cabe en GPU de consumo: si, en Mac de gama alta con 128 GB de memoria unificada; no en GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: mlx-serve (runtime previsto). Alternativa: la build GGUF de bartowski para otros entornos. No hay implementacion en Python para `transformers` ni `mlx-lm`.
- Latencia y throughput: no disponibles. El autor advierte de que esta arquitectura sirve una conversacion a la vez, por lo que la segunda peticion concurrente sera lenta.
- Nota critica: el pack usa la arquitectura `bailing_moe_v3_vl`, que solo cargan las builds de mlx-serve que incluyan el PR #1334 (no fusionado en el momento de la publicacion). Se puede verificar con `strings "$(which mlx-serve)" | grep -c bailing_moe_v3_vl`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LingSante-3.1-air-VL-MLX-4bit (esta ficha) | 124B | 5,5B | 131.072 | MLX 4-bit | MIT | Hugging Face, requiere mlx-serve con PR #1334 |
| LingSante-3.1-air-VL (base, bf16) | 124B | 5,5B | 131.072 | safetensors bf16 | MIT | Hugging Face (inclusionAI) |
| LingSante-3.1-air-VL-GGUF | 124B | 5,5B | 131.072 | GGUF | MIT | Hugging Face (bartowski) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre ellas es el formato y el runtime: MLX para Apple Silicon, GGUF para llama.cpp y bf16 para servidores con GPUs de centro de datos.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: el autor advierte de que la salida puede ser erronea y no debe sustituir el consejo, diagnostico o tratamiento medico profesional.
- Riesgo de alucinacion: inherente a los modelos generativos; en el ambito sanitario el riesgo es especialmente critico.
- Compatibilidad de runtime: las builds estandar de mlx-serve rechazan el pack con "Unsupported" hasta que se fusione el PR #1334; hay que verificar la build antes de descargar 72 GB.
- Sin implementacion en Python: `transformers` y `mlx-lm` no pueden cargar esta arquitectura, lo que limita la integracion en pipelines habituales.
- Concurrencia limitada: la arquitectura sirve una conversacion a la vez, lo que la hace inadecuada para produccion con multiples usuarios simultaneos.
- Modo thinking: si se activa con `max_tokens` inferior a 1500, la respuesta final puede volver vacia porque el contenido se consume en `reasoning_content`.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento uniforme en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero las advertencias sobre uso medico siguen aplicando.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/pan-patryk/LingSante-3.1-air-VL-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Build GGUF alternativa: https://huggingface.co/bartowski/LingSante-3.1-air-VL-GGUF
- mlx-serve (repositorio): https://github.com/ddalcu/mlx-serve
- PR #1334 de mlx-serve (soporte de bailing_moe_v3_vl): https://github.com/ddalcu/mlx-serve/pull/1334
- inclusionAI (organizacion): https://huggingface.co/inclusionAI
