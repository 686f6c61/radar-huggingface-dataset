# rariruluis/llm-jp-4.1-8b-translate-NVFP4

## Resumen

llm-jp-4.1-8b-translate-NVFP4 es una version cuantizada en NVFP4 de un modelo de traduccion automatica especializado, desarrollado por el usuario rariruluis a partir del modelo base llm-jp/llm-jp-4.1-8b-thinking (8.590 millones de parametros). El modelo traduce exclusivamente entre japones y tres idiomas: ingles, chino simplificado y coreano, en ambas direcciones (seis pares en total). No realiza ninguna otra tarea fuera de la traduccion.

La relevancia de esta revision radica en dos cambios respecto a su predecesor: la traduccion al japones se genera casi siempre en estilo cortes (desu-masu) y los datos de entrenamiento se alinearon con la metodologia de construccion de FLORES-200, lo que eleva la puntuacion chrF++ de 31,81 a 33,72 en la version NVFP4. La cuantizacion NVFP4 (pesos y activaciones en coma flotante de 4 bits) permite servir el modelo en una sola GPU con un rendimiento de 244,79 frases por segundo en paralelo 128.

La distribucion es un repositorio de safetensors de 7,2 GB, pensado para despliegue con vLLM 0.33.0 y llama como arquitectura subyacente. La licencia no esta disponible y el modelo solo ha sido verificado en una NVIDIA RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama), modelo base llm-jp-4.1-8b-thinking |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en despliegue (limite de entrenamiento: 1.024 tokens entre original y traduccion) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en 4 bits flotantes; calibrado con 256 ejemplos); existe variante FP8 en otro repositorio |
| Idiomas soportados | japones (ja), ingles (en), chino simplificado (zh-hans), coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de llm-jp-4.1-8b-thinking, un transformer de 8.590 millones de parametros, y se entrena en dos etapas. La primera es un ajuste fino de todos los parametros sobre 467.470 pares originales (Wikipedia y Tatoeba), con traducciones generadas por un modelo maestro y seleccionadas por la mayor chrF++ media frente a otros candidatos (la salida estandar se eligio en el 63,0% de los casos). Se entreno en FP32 con Adafactor, tasa de aprendizaje 1e-5, calentamiento del 3% y decaimiento coseno, durante una epoca (9.425 pasos, 55,4 millones de tokens, perdida final 0,3292). En esta etapa, tanto LoRA como el ajuste completo alcanzaron un chrF++ en devtest de alrededor de 32,2.

La segunda etapa aplica LoRA (r=64, alpha=128, sin dropout) sobre las capas de atencion y MLP, usando 150.000 fragmentos de 1 a 3 frases extraidos de Wikipedia en ingles (version 20231101) y traducidos por dos modelos maestros, uno de ellos Hy-MT3-30B-A3B. Se generaron pares en las seis direcciones (aproximadamente 149.750 y 149.939 ejemplos por direccion), con AdamW, tasa 1e-4, calentamiento del 3%, decaimiento coseno y recorte de gradiente de 1,0 durante una epoca. La cuantizacion NVFP4 se realizo con llm-compressor, sin cuantizar la capa de salida (lm_head).

## Capacidades

- Traduccion entre japones e ingles, chino simplificado y coreano, en las seis direcciones (ja→en, ja→zh, ja→ko, en→ja, zh→ja, ko→ja).
- Generacion de traducciones al japones en estilo cortes (desu-masu) de forma consistente, sin posibilidad de elegir otro registro.
- Entrada mediante un unico mensaje de usuario y el idioma destino especificado en `chat_template_kwargs.target_lang`.
- No soporta mensajes de sistema, historial de conversacion, glosarios, contexto adicional ni instrucciones de estilo.
- No realiza ninguna tarea distinta de la traduccion (sin generacion libre, razonamiento, codigo ni tool calling).
- Deteccion automatica del idioma de origen: no es necesario especificarlo.

## Casos de uso

- Traduccion de documentacion tecnica entre japones e ingles: el modelo maneja fragmentos de 40 a 500 caracteres con calidad medida en FLORES-200 (chrF++ 57,56 en ja→en), adecuado para articulos y manuales de estructura enciclopedica.
- Localizacion de contenidos de Wikipedia o enciclopedias: el entrenamiento se realizo sobre texto enciclopedico, por lo que es el dominio donde el rendimiento esta verificado.
- Traduccion de resenas o textos breves de comercio electronico entre japones y coreano o chino: con temperatura 0 y salidas de hasta 512 tokens, encaja en pipelines de procesamiento por lotes.
- Servicio de traduccion por API con vLLM: el despliegue con `--max-num-seqs 128` alcanza 244,79 frases por segundo, adecuado para volumen alto con latencia de 184 ms por frase en paralelo 1.
- Generacion de subtitulos o transcripciones cortas: fragmentos de 1 a 3 frases, el rango exacto con el que se entreno la segunda etapa.
- Traduccion de correspondencia formal al japones: el estilo cortes (desu-masu) es el apropiado para correos y comunicaciones profesionales, aunque el modelo no permite elegir registro.
- Preprocesamiento multilingue para pipelines de datos: traduccion de corpus en ingles, chino o coreano al japones para tareas posteriores de analisis o indexacion.

## Benchmarks y rendimiento

Resultados sobre FLORES-200 devtest (1.012 frases por direccion, 6.072 en total), medidos con sacrebleu `CHRF(word_order=2)` sin segmentacion, en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con vLLM 0.33.0:

| Modelo | Paralelo 128: frases/s | Paralelo 1: ms/frase | chrF++ |
|---|---|---|---|
| Maestro Hy-MT3-30B-A3B (BF16) | 58,53 | 325 | 32,77 |
| Modelo anterior BF16 (no publico) | 172,29 | 394 | 32,24 |
| Modelo anterior FP8 | 256,94 | 244 | 32,12 |
| Modelo anterior NVFP4 | 231,42 | 182 | 31,81 |
| Este modelo BF16 (no publico) | 179,54 | 395 | 33,77 |
| Este modelo FP8 | 280,10 | 246 | 33,69 |
| Este modelo NVFP4 | 244,79 | 184 | 33,72 |

Desglose por direccion (chrF++):

| Modelo | ja→en | ja→zh | ja→ko | en→ja | zh→ja | ko→ja | Media |
|---|---|---|---|---|---|---|---|
| Maestro Hy-MT3-30B-A3B | 55,43 | 21,82 | 30,07 | 33,33 | 27,82 | 28,16 | 32,77 |
| Modelo anterior NVFP4 | 54,69 | 20,53 | 28,29 | 33,25 | 26,25 | 27,83 | 31,81 |
| Este modelo NVFP4 | 56,95 | 23,33 | 29,35 | 34,44 | 29,22 | 29,01 | 33,72 |

Cada condicion se midio una sola vez; la variacion al repetir la medida es inferior a 0,1. La mejora respecto al modelo anterior se atribuye en gran parte al cambio en la construccion de los datos de entrenamiento, no necesariamente a una mayor exactitud de traduccion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,2 GB en NVFP4; con cache KV para 4.096 tokens y 128 secuencias concurrentes se recomienda al menos 16-24 GB, aunque la verificacion oficial se hizo en una GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (unica configuracion verificada); por el formato NVFP4 se requiere hardware Blackwell para aprovechar la aceleracion nativa.
- GPU de consumo: no hay verificacion en RTX 4090 ni en GPUs Ampere o anteriores; el soporte de NVFP4 en esas arquitecturas es limitado o inexistente.
- Despliegue: vLLM 0.33.0 con imagen `vllm/vllm-openai:v0.33.0`, `--trust-remote-code` (tokenizador de clase propia), `--chat-template-content-format string` y `--max-model-len 4096`.
- Latencia y throughput: 184 ms por frase en paralelo 1 y 244,79 frases por segundo en paralelo 128, medidos en RTX PRO 6000 Blackwell con `--gpu-memory-utilization 0.9 --max-num-seqs 128` y `temperature=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4) | 8,59 mil millones | 4.096 tokens | 33,72 | no disponible | Hugging Face |
| Modelo anterior NVFP4 (mismo autor) | 8,59 mil millones | 4.096 tokens | 31,81 | no disponible | Hugging Face |
| Hy-MT3-30B-A3B (maestro, BF16) | 30 mil millones (MoE) | no disponible | 32,77 | no disponible | no disponible en la informacion |
| Version FP8 de este modelo | 8,59 mil millones | 4.096 tokens | 33,69 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo traduce; no admite ninguna otra tarea ni instruccion.
- El mensaje debe ser un unico turno de usuario; no acepta mensajes de sistema, historial, glosarios ni especificaciones de estilo.
- Si falta `target_lang` o su valor no es ja, en, zh-hans o ko, la API devuelve error 400.
- El texto de entrada no puede contener la secuencia `<|`.
- La longitud de entrenamiento esta limitada a 1.024 tokens entre original y traduccion; no se ha verificado la calidad con textos mas largos.
- La traduccion al japones se genera siempre en estilo cortes; no se puede seleccionar el registro.
- Solo se admite chino simplificado, no tradicional.
- La segunda etapa se entreno exclusivamente con frases de Wikipedia en ingles; la calidad en conversacion u otros generos no esta verificada.
- La licencia no esta disponible, por lo que el uso comercial queda sin regularizar hasta consultar al autor.
- El modelo solo se ha probado en NVIDIA RTX PRO 6000 Blackwell con vLLM 0.33.0; otros entornos no estan verificados.
- Riesgo de alucinacion y de omision de contenido en textos largos o especializados, no cuantificado en la informacion disponible.
- La salida incluye un espacio inicial que debe eliminarse.
- No se publica la version BF16, lo que limita la reproducibilidad y la comparacion directa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rariruluis/llm-jp-4.1-8b-translate-NVFP4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Version FP8: https://huggingface.co/rariruluis/llm-jp-4.1-8b-translate-FP8
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
