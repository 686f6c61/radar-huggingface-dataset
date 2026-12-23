# Xylolabs/Speed-2-Decider-NVFP4

## Resumen

Speed-2-Decider-NVFP4 es una version cuantizada en NVFP4 (W4A16, formato ModelOpt con block size 16) del modelo Speed-2-Decider de sKT-Ai-Labs, publicada por Xylolabs. El modelo original es un Mixture-of-Experts ligero entrenado desde cero para tomar decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la mejor alternativa junto con probabilidades calibradas. Xylolabs convierte el modelo de `Speed2CausalLM` al layout estandar `MixtralForCausalLM` y cuantiza los expertos, manteniendo sin cuantizar embeddings, atencion y routers.

El archivo ocupa 0,625 GB y esta pensado para servir con vLLM usando `--quantization modelopt_fp4`. La relevancia practica del modelo no esta en la generacion de texto general, sino en tareas de clasificacion y decision con probabilidades calibradas, donde el modelo base ya obtiene perplejidades altas en texto ordinario por su entrenamiento especifico.

La ficha se basa en la informacion disponible en Hugging Face; muchos datos tecnicos del modelo base (parametros totales, contexto, composicion del dataset) no estan publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), layout `MixtralForCausalLM` tras conversion desde `Speed2CausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt, block size 16); tambien disponibles GGUF, MLX 8-bit, 6-bit, 4-bit y 3-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La version de Xylolabs convierte el modelo original (`Speed2CausalLM`) al layout estandar `MixtralForCausalLM` y cuantiza unicamente los expertos en NVFP4 con block size 16; embeddings, atencion y routers permanecen en precision original. El embedding y el `lm_head` comparten una misma matriz, igual que en el original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La model card indica que el modelo esta entrenado para decisiones, por lo que su perplejidad en texto ordinario es alta incluso en BF16 (485,5 en WikiText-2 y 2000,3 en held-out). La cuantizacion NVFP4 mantiene una divergencia KL media de 0,02580 y un acuerdo top-1 del 87,57% frente a BF16; en 180 preguntas de decision, el archivo NVFP4 elige la misma opcion que BF16 en 161 casos.

## Capacidades

- Toma de decisiones tipadas: selecciona la mejor opcion de un conjunto dado un estado y unas instrucciones.
- Probabilidades calibradas sobre las opciones candidatas (la model card incluye una funcion `decide` que normaliza log-probabilidades sobre todas las opciones).
- Generacion de texto basica (pipeline `text-generation`), aunque no orientada a preguntas generales.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking.
- Idiomas soportados no disponibles.

## Casos de uso

- Enrutamiento de tickets o solicitudes: el modelo recibe el estado de la solicitud y un conjunto de opciones (equipo, categoria, prioridad) y devuelve la opcion mas probable con su probabilidad, util para triaje automatizado.
- Decisiones de negocio binarias: por ejemplo, decidir si procede un reembolso (`true: yes / false: no`) tal como aparece en el ejemplo de la model card.
- Clasificacion con umbral de confianza: al devolver probabilidades calibradas, permite derivar a revision humana los casos con baja confianza.
- Sistemas de recomendacion de acciones: dado un estado y varias acciones candidatas, elegir la mas adecuada en flujos de automatizacion.
- Filtrado o moderacion de contenido: usar las opciones como etiquetas y aprovechar la calibracion de probabilidades.
- Despliegue en hardware con memoria limitada: el archivo de 0,625 GB permite servir el modelo en entornos con poca VRAM (la model card lo prueba en una NVIDIA DGX Spark) usando vLLM con `--quantization modelopt_fp4`.

## Benchmarks y rendimiento

Datos publicados en la model card (comparacion frente a BF16):

| Metrica | Valor NVFP4 (W4A16) |
|---|---|
| Tamano | 0,625 GB |
| WikiText-2 KL | 0,03104 |
| Chat KL | 0,02728 |
| Held-out KL | 0,01907 |
| Mean KL | 0,02580 |
| Top-1 agreement | 87,57% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---|
| NVFP4, NVIDIA DGX Spark | solo pesos | 489,7 | 2026,8 |
| BF16, NVIDIA DGX Spark | - | 485,5 | 2000,3 |

En 180 preguntas de decision en vLLM, el archivo NVFP4 coincide con BF16 en 161 casos. Con activaciones tambien en 4 bits, la perplejidad fue 496,8 y 2128,6, y el acuerdo con BF16 bajo a 154 de 180.

## Requisitos de hardware

- Tamano del repo: 0,6 GB (archivo NVFP4 de 0,625 GB).
- Inferencia validada en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499.
- Al ser un archivo de 0,625 GB, cabe en practicamente cualquier GPU consumer; no se especifican modelos concretos recomendados.
- Despliegue: `vllm serve Xylolabs/Speed-2-Decider-NVFP4 --quantization modelopt_fp4`. La model card enlaza tambien formatos GGUF y MLX para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna, la model card compara el archivo NVFP4 con la version BF16 del mismo modelo (perplejidad 489,7 frente a 485,5 en WikiText-2; 161/180 decisiones coincidentes).

## Limitaciones y advertencias

- El modelo esta entrenado para decisiones; no responde preguntas generales (por ejemplo, la capital de un pais) ni en BF16.
- Perplejidad alta en texto ordinario incluso en BF16, lo que lo hace inadecuado para generacion de texto general.
- La cuantizacion NVFP4 introduce divergencia respecto a BF16 (87,57% de acuerdo top-1; 161 de 180 decisiones coincidentes).
- La version con activaciones en 4 bits reduce el acuerdo con BF16 a 154 de 180; la model card indica que se eliminaron las escalas de activacion porque costaban precision en GPUs Blackwell.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial.
- La actualizacion del 2026-12-22 reemplazo los pesos: las capas que vLLM fusiona comparten una unica escala y se eliminaron las escalas de activacion. Conviene verificar la version descargada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/speed-2-decider-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
