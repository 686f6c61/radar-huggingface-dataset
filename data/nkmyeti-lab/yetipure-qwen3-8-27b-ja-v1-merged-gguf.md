# nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1-merged-gguf

## Resumen

yetipure-qwen3.8-27b-ja-v1-merged-gguf es un modelo de generacion de texto derivado de Qwen3.8-27B (27.320.697.856 parametros) al que se le ha incorporado un ajuste fino supervisado (SFT) en japones mediante QLoRA y cuyo adaptador se ha fusionado en los pesos base, distribuyendose como un unico fichero GGUF sin necesidad de aplicar el adaptador en tiempo de ejecucion. Lo desarrolla el usuario independiente nkmyeti-lab como proyecto personal experimental, y su objetivo no es anadir conocimiento nuevo sino mejorar la naturalidad del japones y la consistencia del razonamiento y la respuesta final en ese idioma.

El modelo parte del GGUF UD-Q4_K_M de Unsloth para Qwen3.8-27B y se publica en dos variantes: una version fusionada de 25,5 GB (que requantiza a Q8_0 los tensores afectados por el LoRA y no cabe entera en 24 GB de VRAM) y una version recompactada a Q4_K_M de 16,8 GB que si cabe en una GPU de 24 GB y que el autor recomienda para uso practico. La longitud de contexto declarada en las pruebas es de 32.768 tokens.

Es relevante ahora porque ejemplifica el flujo de trabajo de ajuste fino de sub-10B parametros activos sobre modelos abiertos de gran tamano con cuantizacion GGUF, un patron cada vez mas comun entre desarrolladores que quieren adaptar un modelo a un idioma concreto sin infraestructura de entrenamiento a gran escala. No obstante, se trata de un experimento sin garantias de calidad ni seguridad, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B); no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion usada en la evaluacion; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (version requantizada, 16,8 GB); UD-Q4_K_M con tensores objetivo en Q8_0 (version fusionada, 25,5 GB); distribucion de tipos en la requantizada: Q4_K 439 / Q6_K 67 / F32 360 (866 tensores) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 para los pesos fusionados; el modelo base Qwen3.8-27B permanece bajo Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer decoder-only de 27.320.697.856 parametros del que la model card no detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion. Sobre el se aplico un ajuste QLoRA con rango 16, alpha 32, learning rate 5e-5, 600 pasos y 1 epoca, entrenando las proyecciones de atencion y MLP (512 tensores LoRA, 79.700.000 parametros entrenables aproximadamente). El entrenamiento se ejecuto sobre `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` en dos GPU Kaggle T4.

El dataset de entrenamiento suma 2.400 ejemplos: 2.230 de datos japoneses de la familia llm-jp (magpie-sft-v1.0 con 1.130, oasst2-33k-ja con 500, oasst1-21k-ja con 300 y databricks-dolly-15k-ja con 300) mas 170 ejemplos de FineTome como lastre para preservar capacidades en ingles. Se aplicaron filtros mecanicos (presencia obligatoria de hiragana, exclusion de caracteres exclusivos del chino simplificado, limite de proporcion de caracteres latinos, control de longitud y deduplicacion). Se excluyo deliberadamente el dataset llm-jp-4.1-thinking-sft-data por conflicto entre su formato de canales y la plantilla de razonamiento de Qwen3.8.

La innovacion tecnica principal es el proceso de fusion manual: mediante gguf-py se aplico el LoRA GGUF (r16/alpha32, 256 tensores) con escala 1.0 sobre el modelo base UD-Q4_K_M, dequantizando los tensores objetivo, sumando el delta y requantizando a Q8_0, mientras el resto se copia sin cambios. Como consecuencia, el fichero fusionado crece unos 9 GB hasta 25,5 GB. La variante requantizada se obtuvo con `llama-quantize --allow-requantize` a Q4_K_M, reduciendo a 16,8 GB. Ambas variantes incorporan ruido de requantizacion, por lo que su comportamiento difiere ligeramente de la aplicacion del LoRA en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento en japones con aterrizaje en respuesta final en japones (objetivo declarado del ajuste).
- Modo de razonamiento con `reasoning_effort` configurable (las pruebas se hicieron con `reasoning_effort low`); la model card menciona plantilla de razonamiento con etiquetas think.
- Capacidades heredadas del modelo base Qwen3.8-27B: no se detallan en la informacion disponible (codigo, matematicas, tool calling, agentes, vision).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a japones e ingles segun los metadatos.
- Sin modo vision ni audio declarado.

## Casos de uso

- Asistencia conversacional en japones: el ajuste SFT sobre datos japoneses de instrucciones (magpie, oasst, dolly) busca respuestas mas naturales y consistentes en registro conversacional, adecuado para prototipos de chatbots en japones.
- Razonamiento con respuesta final en japones: el modelo esta disenado para pensar y concluir en japones, lo que encaja en tareas de analisis o explicacion donde la salida debe ser idiomatica y no una traduccion del ingles.
- Despliegue local en GPU de consumo: la variante requantizada de 16,8 GB cabe en una RTX 4090 (24 GB) y permite ejecutar el modelo con llama.cpp sin infraestructura en la nube.
- Generacion de texto en ingles con calidad preservada: los 170 ejemplos de FineTome actuan como lastre para mantener capacidades en ingles, util para entornos bilingues ja/en.
- Evaluacion comparativa de tecnicas de fusion de LoRA: el repositorio documenta el proceso de merge manual y requantizacion, sirviendo como referencia tecnica para quien quiera reproducir el flujo.
- Filtrado de contaminacion linguistica: el modelo mantiene cero inserciones de caracteres exclusivos del chino simplificado en las pruebas, relevante para productos japoneses donde ese ruido es un defecto visible.
- Prototipado rapido con llama-server: los comandos documentados (`llama-server -m ... -c 32768`) permiten levantar un endpoint compatible con la API de OpenAI para pruebas internas.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre un examen de contratacion de 26 preguntas y 130 puntos, con temperature 0, contexto 32.768, KV cache q8_0, `reasoning_effort low`, llama.cpp y layer split. Los problemas y la rubrica no son publicos.

| Modelo | Puntuacion | Tamano | Decode mediano | Cabe en 24 GB VRAM |
|---|---|---|---|---|
| Qwen3.8-27B UD-Q4_K_S (base) | 119 / 130 | ~15,4 GB | no disponible | Si |
| LoRA en tiempo de ejecucion (UD-Q4_K_S) | 127 / 130 | base + 159 MB | ~11,86 tok/s | Si |
| Fusionado (este repositorio) | 128 / 130 | 25.530.403.776 B | ~9,55 tok/s | No |
| Requantizado (este repositorio, recomendado) | 125 / 130 | 16.810.716.096 B | ~12,98 tok/s | Si |

Desglose por categoria (maximos: M20, L20, K20, C20, R10, I15, P15, S10):

| Variante | M | L | K | C | R | I | P | S |
|---|---|---|---|---|---|---|---|---|
| Fusionada (128) | 20 | 20 | 19 | 20 | 10 | 15 | 15 | 9 |
| Requantizada (125) | 20 | 20 | 17 | 20 | 10 | 14 | 15 | 9 |

Observaciones del autor: la version fusionada completo las 26 preguntas sin terminaciones por longitud y sin inserciones de caracteres simplificados; la requantizada pierde 3 puntos, principalmente por un error en un plazo y una clausula legal, y mejora la velocidad. En una prueba de idioma con la version LoRA se mantuvo cero contaminacion de caracteres simplificados y la proporcion de mezcla de ingles a temperature 0,8 bajo del 4,8 % al 2,8 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16,8 GB para la variante requantizada Q4_K_M; unos 25,5 GB para la variante fusionada (requiere offload parcial).
- GPU recomendadas: RTX 4090 (24 GB) para la variante requantizada; A100 40/80 GB o H100 para la fusionada sin offload.
- Cabe en GPU de consumo: si, la variante requantizada en RTX 4090 o GPUs de 24 GB; la fusionada no cabe entera en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`); no se documentan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput medidos (llama.cpp, layer split): ~12,98 tok/s de decode mediano en la requantizada y ~9,55 tok/s en la fusionada; ~11,86 tok/s para el LoRA en tiempo de ejecucion.
- Contexto de ejecucion probado: 32.768 tokens con KV cache q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetipure-qwen3.8-27b-ja-v1-merged-gguf | 27.320.697.856 | 32.768 (probado) | 125-128 / 130 en examen propio del autor | CC BY-SA 4.0 (pesos fusionados) | GGUF en Hugging Face, 0 descargas |
| Qwen3.8-27B (base, UD-Q4_K_S) | 27.320.697.856 | no disponible | 119 / 130 en el mismo examen | Apache-2.0 | GGUF via Unsloth |
| yetipure-qwen3.8-27b-ja-v1 (adaptador LoRA) | base + 159 MB | no disponible | 127 / 130 en el mismo examen | no disponible | Hugging Face, repositorio separado |

No se dispone de comparaciones con otros modelos japoneses de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de proyecto personal: el autor declara explicitamente que no garantiza calidad ni seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el examen propio no mide este aspecto.
- Limitacion de idioma: solo japones e ingles declarados; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: 32.768 tokens es el valor probado, no necesariamente el maximo nativo del modelo base.
- Licencia: los pesos fusionados se publican bajo CC BY-SA 4.0 por las condiciones share-alike de los datos de entrenamiento, lo que impone obligaciones de atribucion y comparticion derivada para uso comercial; el modelo base mantiene Apache-2.0.
- Ruido de requantizacion: las dos variantes GGUF difieren ligeramente del LoRA aplicado en tiempo de ejecucion; la requantizada pierde 3 puntos frente a la fusionada.
- La variante fusionada no cabe en 24 GB de VRAM, lo que limita su despliegue en GPU de consumo.
- Los datos de evaluacion (problemas y rubrica) no son publicos, por lo que la puntuacion no es verificable de forma independiente.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1-merged-gguf
- Adaptador LoRA separado: https://huggingface.co/nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Base de entrenamiento: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Pagina de detalle de benchmarks: https://muse.ai/s/du-zi-bentimakuxiang-xi-xlxm6xmtxwo03vj/6dfgP08MpsTN8SLa_Sy7-4HEl6NkiElQozkoMGyfC1Q
