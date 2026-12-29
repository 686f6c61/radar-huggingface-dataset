# WrythmAI/Alok-30B-assistant

## Resumen
Alok-30B-assistant es un borrador especulativo (drafter) publicado por Wrythm AI, la organizacion fundada por Shivraj Gurjar, como complemento oficial del modelo objetivo WrythmAI/Alok-30B. No es un modelo de lenguaje autonomo: es un modulo auxiliar que propone bloques de tokens en paralelo para que el modelo de 30B los verifique, acelerando la decodificacion sin alterar la distribucion de salida. Su relevancia radica en que la verificacion paralela contra Alok-30B mantiene paridad sin perdidas (0/226 de deriva codiciosa DTW certificada con alok_metal_decoder_v4.py).

Tecnicamente se trata de un drafter de difusion de bloques paralela DFlash-2 de 5 capas, con block_size = 16 y tomas tempranas de estados ocultos en los indices [1, 13, 25, 37, 49], acompanado de una cabeza de supervivencia D3Tree para estimar que ramas de borrador sobreviven a la verificacion. Los pesos ocupan 1,75 GB en safetensors empaquetados en cuantizacion fractional_q4, mas una cabeza auxiliar de 226.556 bytes.

El modelo se publico el 26 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026, con 81 descargas y 0 likes en el Hub. Su utilidad practica depende por completo del ecosistema de Wrythm AI: el runtime alok_metal_decoder_v4.py y los pesos BF16 de Alok-30B.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo de difusion de bloques paralela DFlash-2 de 5 capas, con cabeza auxiliar D3Tree de supervivencia de ramas |
| Parametros totales | 2.772.159.744 (pesos completos segun metadatos del Hub); 1,75 GB empaquetados en fractional_q4 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Alok-30B, no especificada) |
| Tipos de cuantizacion | fractional_q4 (empaquetado, con metadatos en packed_quant_config.json) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors empaquetado + d3tree_survival_head.safetensors de 226.556 bytes) |

## Arquitectura y entrenamiento
El componente principal es un drafter DFlash-2 de 5 capas que opera como modelo de difusion de bloques en paralelo: propone hasta block_size = 16 tokens simultaneamente en lugar de generar token a token. Para condicionar la propuesta, toma estados ocultos tempranos del modelo objetivo en los indices [1, 13, 25, 37, 49], lo que permite al drafter disponer de representaciones de capas superficiales e intermedias de Alok-30B (tronco hibrido de 52 capas) sin duplicar su coste computacional.

Sobre esa base se anade la cabeza D3Tree (d3tree_survival_head.safetensors, 226,4 KB), un estimador de supervivencia de ramas que predice que candidatos del bloque aceptara la verificacion del modelo objetivo, con una precision de supervivencia del 81,4% segun la certificacion del autor. La verificacion se ejecuta en paralelo contra Alok-30B y los tokens aceptados conservan paridad sin perdidas: el autor certifica 0/226 de deriva codiciosa DTW con alok_metal_decoder_v4.py.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre uso de RLHF o DPO. El repositorio incluye config.json y packed_quant_config.json con la configuracion arquitectonica y los metadatos de desempaquetado de la cuantizacion fractional de 4 bits.

## Capacidades
- Generacion especulativa de hasta 16 tokens por bloque (block_size = 16) para el modelo objetivo Alok-30B.
- Verificacion paralela en destino con paridad sin perdidas respecto a la decodificacion codiciosa del modelo base.
- Estimacion de supervivencia de ramas de borrador mediante la cabeza D3Tree (81,4% de precision certificada).
- Aceleracion de la decodificacion sin modificacion de la distribucion de salida del modelo objetivo.
- No es un modelo de generacion autonoma: no razona, no genera codigo por si mismo ni tiene capacidades multilingues propias; su funcion es servir al modelo objetivo.
- No dispone de tool calling, function calling, modo thinking, vision ni audio por si mismo.
- Rendimiento certificado en el conjunto Unseen-100 del autor: media de 2,36 tokens aceptados por paso (Mean tau) y 77,0% de aceptacion en posicion 1 (Pos-1).

## Casos de uso
- Servicio de inferencia de Alok-30B con latencia reducida: el drafter propone bloques de 16 tokens y el modelo objetivo los verifica en paralelo, con un incremento medio de 2,36 tokens aceptados por paso sobre Unseen-100. Se usa en produccion cuando se necesita mas throughput sin cambiar el modelo base ni aceptar deriva en las salidas.
- Despliegue en GPU de consumo (por ejemplo, RTX 4090 de 24 GB): el drafter ocupa 1,75 GB en fractional_q4, por lo que el presupuesto de VRAM resta en gran medida al modelo objetivo y permite servir Alok-30B en hardware limitado con menor latencia por token.
- Evaluacion comparativa de decodificacion especulativa: el par drafter DFlash-2 mas checkpoint Alok-30B sirve como referencia reproducible para medir aceptacion, longitud media de aceptacion y coste de verificacion con el runtime alok_metal_decoder_v4.py.
- Aplicaciones de generacion interactiva en tiempo real que consumen Alok-30B (chat, asistencia en escritura): la reduccion de la latencia por token mejora la percepcion de fluidez en interfaces de streaming.
- Investigacion sobre difusion de bloques y cabezas de supervivencia: DFlash-2 y D3Tree con tomas tempranas en las capas [1, 13, 25, 37, 49] son una arquitectura concreta para estudiar el equilibrio entre tamano del bloque, tasa de aceptacion y coste de verificacion.
- Integracion en pipelines de inferencia que ya sirven Alok-30B-GGUF o Alok-30B en BF16, como modulo opcional de aceleracion que no exige cambiar el modelo objetivo ni el postprocesado de las salidas.

## Benchmarks y rendimiento
| Metrica | Valor certificado | Conjunto / condiciones |
|---|---|---|
| Mean tau (tokens aceptados por paso) | 2,36 | Unseen-100 |
| Aceptacion en posicion 1 (Pos-1) | 77,0% | Unseen-100 |
| Precision de supervivencia D3Tree | 81,4% | Unseen-100 |
| Deriva codiciosa DTW | 0/226 | Verificacion con alok_metal_decoder_v4.py |
| Tamanos de bloque | 16 | block_size |
| Tamano de pesos | 1,75 GB | fractional_q4 empaquetado |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es de proposito general y su calidad se hereda del modelo objetivo. No hay datos comparativos frente a otros drafters (EAGLE, Medusa, Lookahead) en la informacion proporcionada.

## Requisitos de hardware
- VRAM del drafter: 1,75 GB en fractional_q4; hay que sumarlo al peso del modelo objetivo Alok-30B (BF16 en el repo principal, variantes GGUF en Alok-30B-GGUF).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor remite a GETTING_STARTED.md del repositorio WrythmAI/Alok-30B para recomendaciones exactas de hardware.
- GPU de consumo: el peso del drafter (1,75 GB) cabe en cualquier GPU consumer con holgura; la viabilidad global depende de si el modelo objetivo Alok-30B entra junto al drafter en la VRAM disponible (no hay cifras publicadas del modelo objetivo en la informacion proporcionada).
- Opciones de despliegue: el autor solo documenta el runtime alok_metal_decoder_v4.py del repositorio wrythmai/Alok-30B (motor Metal, orientado a Apple Silicon); no se referencian vLLM, llama.cpp, Ollama ni TGI para este drafter en la informacion disponible.
- Latencia y throughput: no disponibles de forma absoluta; el unico dato es el metodo de aceptacion (2,36 tokens por paso en Unseen-100), que implica ganancias relativas frente a la decodificacion autoregresiva sin drafter.

## Comparativa con modelos similares
| Modelo | Funcion | Parametros / tamano | Contexto | Licencia | Datos de aceptacion |
|---|---|---|---|---|---|
| Alok-30B-assistant (DFlash-2 + D3Tree) | Drafter de bloques en paralelo para Alok-30B | 2.772.159.744 parametros; 1,75 GB en fractional_q4 | no disponible | Apache 2.0 | Mean tau 2,36; Pos-1 77,0%; D3Tree 81,4% (Unseen-100) |
| WrythmAI/Alok-30B | Modelo objetivo (tronco hibrido de 52 capas) | no disponible | no disponible | Apache 2.0 | no disponible |
| WrythmAI/Alok-30B-GGUF | Distribucion cuantizada del modelo objetivo | no disponible | no disponible | Apache 2.0 | no disponible |
| Otros drafters especulativos del ecosistema (EAGLE, Medusa, etc.) | Drafters de proposito general | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion proporcionada para una comparativa cuantitativa frente a drafters de terceros.

## Limitaciones y advertencias
- Dependencia estricta del ecosistema: el drafter no funciona sin el modelo objetivo WrythmAI/Alok-30B ni sin el runtime alok_metal_decoder_v4.py; no es un modelo de proposito general.
- Rendimiento limitado al conjunto Unseen-100 reportado por el autor: la media de 2,36 tokens aceptados por paso y la aceptacion Pos-1 del 77,0% son cifras certificadas internamente, sin evaluacion independiente disponible.
- La paridad sin perdidas (0/226 de deriva DTW) solo se certifica en decodificacion codiciosa con el decodificador indicado; no hay datos para muestreo con temperatura ni para otros decodificadores.
- Requisito de hardware no especificado: el runtime documentado es Metal (alok_metal_decoder_v4.py), por lo que el soporte en CUDA u otras plataformas no esta confirmado en la informacion disponible.
- Ausencia de datos de idiomas soportados, longitud de contexto y sesgos; al heredar la generacion del modelo objetivo, cualquier sesgo o riesgo de alucinacion de Alok-30B permanece intacto.
- El repositorio tiene una adopcion baja (81 descargas, 0 likes) y se publico apenas unos dias antes de la fecha de esta ficha; la madurez en produccion no esta contrastada.
- La licencia Apache 2.0 permite uso comercial, con la obligacion de incluir NOTICE y atribucion a Wrythm AI y Shivraj Gurjar.
- La nomenclatura "30B" corresponde al modelo objetivo, no a este repositorio, cuyos pesos suman 2.772.159.744 parametros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Modelo objetivo (BF16): https://huggingface.co/WrythmAI/Alok-30B
- Modelo objetivo cuantizado (GGUF): https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Coleccion oficial: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Codigo y runtime: https://github.com/wrythmai/Alok-30B
- Web del autor: https://wrythm.tech
- Perfil en X: https://x.com/wrythmai
- Contacto: ai@wrythm.tech
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
