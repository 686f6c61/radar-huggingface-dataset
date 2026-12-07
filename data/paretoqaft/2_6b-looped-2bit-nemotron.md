# ParetoQaft/2_6B-looped-2bit-nemotron

## Resumen

2_6B-looped-2bit-nemotron es una cuantizacion de precision extrema (W2A16, pesos en int2 simetrico con grupo de 128) del modelo ByteDance/Ouro-2.6B, un transformer con arquitectura "looped" en el que un conjunto de 48 capas compartidas se recorre 4 veces. Lo desarrolla el usuario ParetoQaft como artefacto de investigacion sobre cuantizacion de arquitecturas no convencionales, y se distribuye en formato AutoGPTQ empaquetado para transformers.

El interes tecnico esta en el metodo de calibracion: AutoRound 0.9.2 fue parcheado para que cada bloque compartido se calibre conjuntamente con las entradas de las cuatro iteraciones del bucle (propagacion de entradas cuantizadas), de modo que un unico juego de pesos sirva para todos los pasos del loop. Es un detalle relevante porque los esquemas de cuantizacion habituales asumen que cada capa se ejecuta una sola vez.

El modelo ocupa 1,1 GB en el repositorio y cuenta con 2.667.974.657 parametros. Su relevancia practica es limitada: la propia model card reporta una caida severa de calidad frente al BF16 (32,8 % frente a 86,5 % en GSM8k), por lo que debe entenderse como una pieza de estudio sobre los limites del int2 en modelos pequeños, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (48 capas compartidas, 4 iteraciones del bucle), codigo de modelado Ouro incluido en el repo |
| Parametros totales | 2.667.974.657 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W2A16: pesos int2 simetrico, grupo de 128, activaciones en 16 bits; formato AutoGPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato AutoGPTQ (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base, ByteDance/Ouro-2.6B, emplea una arquitectura de transformer recurrente: en lugar de apilar 48 capas distintas, define un bloque de 48 capas que se ejecuta cuatro veces sobre la misma entrada, reutilizando pesos en cada iteracion. Esta comparticion reduce el numero de parametros unicos y es la razon por la que la cuantizacion resulta especialmente delicada: un mismo tensor debe responder bien a distribuciones de activacion distintas en cada vuelta del bucle.

La cuantizacion se realizo con AutoRound 0.9.2 parcheado. La calibracion uso 512 muestras de 2048 tokens del dataset ParetoQaft/nemotron_calib, 1000 iteraciones, tamano de lote 8, semilla 42, con `enable_alg_ext=True` y `enable_quanted_input=True`, lo que propaga entradas ya cuantizadas durante el ajuste. No se dispone de informacion sobre el entrenamiento original del modelo base (composicion del dataset, numero de tokens, si hubo RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Ouro-2.6B.
- Razonamiento aritmetico basico: la model card evalua GSM8k en modo 3-shot, aunque con una precision muy degradada (32,8 % de exact match).
- Razonamiento multi-paso mediante el mecanismo de bucle interno de la arquitectura, no mediante tool calling.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion de arquitecturas recurrentes: el modelo sirve como caso de estudio reproducible para medir como se degrada un transformer con capas compartidas al bajar a int2; el bundle de reproduccion permite repetir el experimento con otros datasets de calibracion.
- Analisis de propagacion de error en bucles: al calibrar conjuntamente las cuatro iteraciones, se puede comparar el error acumulado por vuelta y estudiar donde conviene mantener precision alta (por ejemplo, las primeras iteraciones).
- Pruebas de despliegue de bajo consumo en entornos con memoria muy restringida: con 1,1 GB de pesos, el modelo cabe en dispositivos con 2 GB de RAM o VRAM, util para validar pipelines de inferencia AutoGPTQ en hardware limitado.
- Evaluacion comparativa de metodos de cuantizacion: sirve como referencia W2A16 frente a alternativas como GPTQ clasico, AWQ o GGUF Q2_K sobre el mismo modelo base, midiendo exact match en GSM8k como metrica comun.
- Docencia y divulgacion: ejemplo concreto de por que la cuantizacion extrema no es gratuita, con una tabla de resultados publicada (32,8 % frente a 86,5 %) que ilustra la perdida de calidad.
- Generacion de texto exploratoria sin requisitos de fidelidad: prototipos de chat o completado donde el coste computacional prima sobre la exactitud, aceptando la tasa de error documentada.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W2A16, int2) | BF16, 4 loops |
|---|---|---|
| GSM8k, 3-shot, 1319 preguntas, exact match | 32,8 % | 86,5 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2,5 GB considerando pesos (1,1 GB), overhead del runtime AutoGPTQ y cache KV; el valor exacto depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers con AutoGPTQ y `trust_remote_code=True` (ruta soportada por el autor). vLLM, llama.cpp, Ollama y TGI no estan confirmados para este checkpoint; el formato AutoGPTQ y el codigo custom de Ouro complican la integracion directa.
- Latencia y throughput estimados: no disponibles. La arquitectura de 4 bucles implica ejecutar 192 bloques efectivos por token, por lo que la latencia sera mayor que la de un transformer denso de 2,6B parametros con 48 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2_6B-looped-2bit-nemotron | 2,67B (int2) | no disponible | 32,8 % (3-shot) | no disponible | Hugging Face, 69 descargas |
| ByteDance/Ouro-2.6B (BF16) | 2,67B | no disponible | 86,5 % (3-shot) | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (cuantizado 4-bit) | 1,54B | 32 768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, amplia adopcion |

La comparacion con Ouro-2.6B en BF16 es la mas directa y muestra una perdida de 53,7 puntos porcentuales en GSM8k. Frente a alternativas densas de tamano similar en 4 bits, este checkpoint no ofrece ventajas de calidad y su licencia sin especificar limita su uso comercial.

## Limitaciones y advertencias

- Degradacion severa de calidad: 32,8 % de exact match en GSM8k frente al 86,5 % del modelo base en BF16; no es apto para tareas que requieran exactitud aritmetica o factual.
- Riesgo elevado de alucinacion y de errores de formato, consecuencia directa de la cuantizacion a 2 bits.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base ByteDance/Ouro-2.6B.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles.
- Longitud de contexto no documentada, lo que impide planificar el uso en conversaciones largas o tareas de recuperacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de modelado incluido en el repositorio; conviene auditar ese codigo antes de desplegarlo.
- Ecosistema de despliegue limitado: al ser un checkpoint AutoGPTQ con arquitectura custom, no hay garantia de soporte en vLLM, llama.cpp u Ollama.
- Modelo de investigacion con 69 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParetoQaft/2_6B-looped-2bit-nemotron
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset de calibracion: https://huggingface.co/datasets/ParetoQaft/nemotron_calib
- Bundle de reproduccion (parche AutoRound 0.9.2, script de entrada, desquantizacion): https://huggingface.co/ParetoQaft/looped-autoround-ouro
