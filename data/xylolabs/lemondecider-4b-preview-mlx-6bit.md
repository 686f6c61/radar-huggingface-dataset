# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No es un modelo generativo al uso: es un clasificador de decisiones que, en una unica pasada hacia adelante y sin texto generado ni bucle de chat, devuelve probabilidades calibradas sobre hasta 255 opciones, una probabilidad si/no (denominada "noul") o una puntuacion ordinal esperada sobre una pregunta tipada que se aplica a un texto o a un estado JSON estructurado.

El modelo base LemonJev 4B toma como esqueleto Qwen3.5-4B hybrid (capas de atencion lineal combinadas con capas de atencion completa periodica) y le anade una cabeza de lectura lineal sobre el ultimo estado oculto del ultimo token no relleno. Cada pregunta recibe el estado completo, con una capacidad declarada de 262.144 tokens por pregunta (incluyendo plantilla), 1-255 opciones por pregunta y hasta 256 preguntas nombradas por solicitud. No admite imagenes ni video; solo texto y JSON estructurado.

La relevancia practica de esta variante concreta esta en el despliegue sobre Apple Silicon: el peso `model.safetensors` ocupa 3,42 GB con 6,51 bits efectivos por peso y esta pensado para equipos con 16 GB de memoria unificada, con un runtime MLX autonomo (`lemondecider_mlx.py`) que no requiere PyTorch. Frente al BF16 de PyTorch, la cuantizacion de 6 bits reporta 100 % de acuerdo top-1 en 75 solicitudes EN/ZH/KO reservadas y un KL de decision de 0,000278.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B hybrid (atencion lineal + atencion completa periodica) con cabeza de lectura lineal para clasificacion de decisiones |
| Parametros totales | No disponible (el identificador indica 4B en el modelo base); recuento de parametros sin verificar |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta, plantilla incluida; sin truncado silencioso: una peticion que excede el limite lanza error |
| Tipos de cuantizacion | MLX 6-bit affine, `group_size=64`, 6,51 bits efectivos por peso; variantes hermanas 8-bit (4,47 GB) y 4-bit (2,53 GB) |
| Idiomas soportados | No disponible en la ficha (la evaluacion de precision cubre EN/ZH/KO) |
| Licencia | Apache 2.0 para los pesos del backbone; MIT para el protocolo de decision (`LICENSE.code`) |
| Formato de pesos | `model.safetensors` (MLX safetensors), 3,42 GB; libreria `mlx`, requiere `custom_code` con `trust_remote_code=True` en el modelo base |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en variante hybrid: alterna capas con atencion completa no causal (implementada con SDPA) y capas de atencion lineal. Sobre el ultimo estado oculto del ultimo token no relleno se aplica una cabeza de lectura lineal que produce, para cada pregunta, una distribucion sobre las opciones definidas en el protocolo. La formulacion de cada pregunta usa una plantilla incluida en el paquete y se responde de forma independiente: nunca se generan tokens de texto ni se mantiene un dialogo.

Los tipos de pregunta soportados son tres: `choice` (objeto de 1 a 255 opciones con nombre; devuelve probabilidades, la opcion seleccionada y una confianza en [0, 1]), `noul` (cola binaria con la probabilidad de respuesta afirmativa, con criterios opcionales que describen el significado de falso y verdadero) y `score` (lista ordenada de 2 a 255 descripciones; devuelve el nivel esperado base cero y su distribucion, que no tiene por que ser entera). El renderizado, la plantilla de chat y la temperatura los aplica el runtime incluido; el autor advierte explicitamente de que no hay que anadir plantilla de chat ni dividir probabilidades por temperatura de forma manual.

Sobre entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la ficha. Si se documenta la evaluacion de la cuantizacion: frente a la referencia en BF16 de PyTorch, el build de 6 bits obtiene un KL de decision de 0,000278, acuerdo top-1 del 100 % (75/75) y correlacion PCC de logits validos de 0,999905; los builds de 8 bits y 4 bits aparecen con las mismas metricas en el archivo comparativo.

## Capacidades

- Clasificacion de decisiones tipada sobre texto o estado JSON estructurado: preguntas de opcion multiple (hasta 255 opciones), binarias con probabilidad calibrada ("noul") y ordinales con escala ordenada.
- Salida de probabilidades en una sola pasada hacia adelante, sin generacion de texto ni bucle de chat; el post-procesado de probabilidades se hace en FP32.
- Evaluacion multi-pregunta: 1-256 preguntas nombradas por solicitud, cada una con la misma vision completa del estado.
- Contexto largo de 262.144 tokens por pregunta, util para documentos extensos o registros JSON voluminosos.
- No soporta imagenes ni video; exclusivamente texto y JSON estructurado.
- Capacidad multilingue: la precision de la cuantizacion se validó sobre solicitudes en ingles, chino y coreano, aunque la lista oficial de idiomas no esta disponible.
- No es un modelo de razonamiento con cadena de pensamiento ni un modelo conversacional; no hay soporte documentado de tool calling ni comportamiento de agente mas alla de la ejecucion del script de inferencia.

## Casos de uso

- Enrutado de tickets de soporte: cada ticket se pasa como `state` con un campo de intencion de tipo `choice`, una consulta `noul` sobre dano o defecto y un campo `score` de urgencia; el sistema consume las tres salidas en una sola llamada y decide la cola de escalado.
- Triaje de incidencias en produccion: sobre eventos o registros JSON se pregunta por categoria, severidad ordinal y afirmaciones binarias (impacto al usuario, perdida de datos), lo que permite reglas deterministas aguas abajo a partir de probabilidades calibradas.
- Moderacion y politicas sobre documentos largos: con 262.144 tokens por pregunta, se puede evaluar un contrato, informe o hilo completo frente a una politica codificada como lista de opciones, sin truncar el contenido.
- Extraccion de campos estructurados: uso del tipo `score` junto con `choice` para asignar niveles o etiquetas normalizadas a entradas de un CRM o de un pipeline ETL, evitando la fragilidad de parsear texto generado.
- Clasificacion de intencion multi-pregunta en agentes: un nucleo de agente formula todas las preguntas de una fase en un unico objeto `questions` y obtiene el arbitraje como distribucion de probabilidades, sin gastar tokens en texto libre.
- Inferencia local en Apple Silicon: el paquete de 3,42 GB con runtime MLX sin dependencia de PyTorch permite integraciones offline en portatiles con 16 GB de memoria unificada para tareas de etiquetado y decision.

## Benchmarks y rendimiento

La evaluacion disponible es la de la cuantizacion, medida como fidelidad frente a PyTorch BF16 sobre 75 solicitudes de decision reservadas (EN/ZH/KO) mas `example.json`, no como rendimiento de tarea:

| Build | Tamano | Decision KL | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para metricas por idioma y lineas base.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo de pesos ocupa 3,42 GB; el autor lo recomienda para Apple Silicon con 16 GB de memoria unificada. Los builds hermanos de 8 bits (4,47 GB) y 4 bits (2,53 GB) permiten ajustar segun memoria disponible.
- GPU: el build esta compilado para MLX, es decir, Apple Silicon. No hay GPU NVIDIA (A100, H100, RTX 4090) soportadas por este paquete; para cuantizaciones y entornos CUDA habria que usar el modelo base o convertirlo.
- Consumer: si, es un despliegue de consumidor en Mac con chip serie M y al menos 16 GB de memoria unificada.
- Opciones de despliegue: runtime MLX autonomo incluido (`lemondecider_mlx.py`), con dependencias `mlx>=0.24`, `numpy`, `tokenizers<1`, `jinja2` y `huggingface_hub`; no requiere PyTorch ni. La carga via Hugging Face del modelo base usa `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de archivo | Cuantizacion | Precisión frente a BF16 (acuerdo top-1) | Contexto | Licencia |
|---|---:|---|---|---:|---|
| Xylolabs MLX 8-bit | 4,47 GB | MLX 8-bit | 100 % (75/75), KL 0,000076 | 262.144 por pregunta | Apache 2.0 + MIT (protocolo) |
| Xylolabs MLX 6-bit (esta ficha) | 3,42 GB | MLX 6-bit, `group_size=64` | 100 % (75/75), KL 0,000278 | 262.144 por pregunta | Apache 2.0 + MIT (protocolo) |
| Xylolabs MLX 4-bit | 2,53 GB | MLX 4-bit | 100 % (75/75), KL 0,005883 | 262.144 por pregunta | Apache 2.0 + MIT (protocolo) |
| inclusionAI/LemonDecider-4B-preview (referencia) | No disponible | BF16 | Referencia | 262.144 por pregunta | Apache 2.0 + MIT (protocolo) |

No se dispone en la informacion de modelos alternativos de la misma categoria (clasificacion de decisiones con cabecera tipada) para comparar rendimiento de tarea.

## Limitaciones y advertencias

- El modelo no genera texto: las salidas son distribuciones de probabilidad sobre opciones, probabilidad binaria o nivel esperado. No sirve para tareas generativas.
- Solo admite texto y JSON estructurado; no procesa imagenes ni video.
- Las peticiones que superan los 262.144 tokens lanzan error en lugar de truncar; hay que prever la gestion de ese error en produccion.
- No hay informacion sobre sesgos, idiomas oficialmente soportados ni sobre datos de entrenamiento; la evaluacion disponible cubre solo EN/ZH/KO con 75 solicitudes, muestra pequena para establecer robustez multilingue.
- El paquete requiere confianza en codigo remoto (`trust_remote_code=True` y `lemondecider_mlx.py` propio del autor): conviene auditar y fijar revision esperada.
- La licencia Apache 2.0 cubre los pesos del backbone y MIT el protocolo de decision; el paquete remite a `NOTICE` del modelo base para las atribuciones, que deben conservarse en redistribuciones.
- Exclusivo de MLX/Apple Silicon: no hay paquete equivalente para CUDA, vLLM o llama.cpp en la informacion disponible.
- El recuento de parametros no esta verificado y el tamano nominal "4B" procede del identificador; no debe usarse para estimar memoria de forma independiente al tamano de archivo documentado.
- Al tratarse de una variante `preview` del modelo base, no se garantiza estabilidad del protocolo ni de las metricas entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-6bit/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Repositorio de Xylolabs referenciado en la cabecera: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas y lineas base: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit/blob/main/BENCHMARKS.md
- Precision por tamano: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit/blob/main/accuracy-by-size.csv
