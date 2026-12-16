# ssolunar/Kanana-2-1.3b-instruct-Q4_K_M-GGUF

## Resumen

Kanana-2-1.3b-instruct-Q4_K_M-GGUF es una cuantización de 4 bits en formato GGUF del modelo instruct kakaocorp/kanana-2-1.3b-instruct, publicada por el usuario ssolunar. El modelo base lo desarrolla Kakao Corp. y está orientado a generación de texto conversacional en coreano e inglés, con un tamaño de 1.291.478.272 parámetros que lo sitúa en la categoría de modelos pequeños aptos para inferencia en dispositivo.

La relevancia de esta ficha concreta es práctica: reduce el peso de los pesos originales en BF16 (2,59 GB en f16) a unos 0,85 GB, un 67 % menos, lo que permite ejecutar el modelo en móviles y equipos con poca memoria mediante llama.cpp, Ollama o LM Studio. La cuantización se realizó remapeando la arquitectura original `Kanana2Tiny` a `Qwen3ForCausalLM`, porque llama.cpp no soporta la arquitectura nativa, lo que introduce limitaciones documentadas en el contexto y en el esquema de atención.

El modelo está pensado para chatbots de turnos cortos en dispositivo, con un contexto recomendado de 4096 tokens o menos. La licencia Kanana Open License impone restricciones comerciales relevantes que conviene revisar antes de integrarlo en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `Kanana2Tiny`, remapeada a `Qwen3ForCausalLM` para la conversión a GGUF) |
| Parametros totales | 1.291.478.272 (~1,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto original no disponible; se recomienda usar 4096 tokens o menos en esta cuantización |
| Tipos de cuantizacion | Q4_K_M (4 bits); el repositorio incluye únicamente el fichero Q4_K_M |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License (`license: other`, `license_name: kanana-open-license`) |
| Formato de pesos | GGUF (fichero `Kanana-2-1.3b-instruct-Q4_K_M.gguf`, ~0,85 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 1,3 B parámetros con arquitectura interna `Kanana2Tiny`. Según la model card de esta cuantización, la arquitectura original combina capas con sliding window attention (ventana de 1024 tokens) y capas de atención completa con ajustes YaRN en el rope. Durante la conversión a GGUF, llama.cpp no reconoce `Kanana2Tiny`, por lo que la configuración se remapeó a `Qwen3ForCausalLM` sin modificar los pesos: el resultado es que todas las capas ejecutan atención completa con rope por defecto, eliminando el diseño SWA y los ajustes YaRN de las capas de atención completa.

El proceso de cuantización consistió en convertir los pesos BF16 originales a GGUF f16 y después aplicar `llama-quantize` para obtener Q4_K_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; esos datos no están disponibles en la información proporcionada. La model card sí documenta una evaluación comparativa f16 frente a Q4_K_M con el mismo build de llama.cpp, que se recoge en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con formato de instrucciones (instruct).
- Razonamiento y comprensión lectora en coreano, evaluado en KoBEST (BoolQ, COPA, HellaSwag) y clasificación de sentimiento con negación (SentiNeg).
- Conversaciones multi-turno de turno corto, orientadas a chatbots en dispositivo.
- Inferencia en CPU y en dispositivos móviles de gama media (verificado en un Galaxy S20 FE con 6 GB de RAM).
- Compatible con runtimes GGUF: llama.cpp, Ollama, LM Studio, PocketPal y similares.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Chatbot conversacional en dispositivo móvil: el modelo cabe en ~0,85 GB y se ha verificado en un Galaxy S20 FE con 6 GB de RAM, por lo que puede integrarse en aplicaciones Android o iOS con inferencia local en CPU para asistentes de turnos cortos en coreano e inglés.
- Asistente de atención al cliente en coreano: con contexto recomendado de hasta 4096 tokens, puede gestionar conversaciones multi-turno breves (consultas de pedidos, FAQ, soporte básico) sin depender de la nube, siempre que no se supere la ventana donde la calidad se degrada.
- Clasificación y extracción de texto en coreano: las métricas de KoBEST (BoolQ 76,9 %, COPA 74,1 %, HellaSwag 57,8 % en Q4_K_M) indican que es utilizable para tareas de comprensión y categorización, aunque tareas sensibles a márgenes pequeños de probabilidad, como SentiNeg, deben revalidarse tras la cuantización.
- Prototipado rápido de aplicaciones de PLN en coreano: al ser un GGUF de 0,85 GB, permite iterar en portátiles sin GPU mediante llama.cpp u Ollama, reduciendo el coste de experimentación frente al modelo f16 de 2,59 GB.
- Evaluación de cuantizaciones y pipelines de conversión: el repositorio github.com/ssolunar/kanana-quant documenta el proceso de conversión y la comparativa f16 vs Q4_K_M, útil como referencia para equipos que necesiten cuantizar modelos con arquitecturas no soportadas por llama.cpp.
- Despliegue en entornos con memoria limitada (edge computing, Raspberry Pi, mini-PC): el tamaño reducido y la inferencia en CPU permiten ejecutar el modelo en hardware sin GPU dedicada para tareas de generación de texto de baja latencia exigida.
- Generación de respuestas en inglés para aplicaciones bilingües coreano-inglés: el modelo declara soporte para ambos idiomas, aunque no hay benchmarks específicos de inglés en la información disponible.

## Benchmarks y rendimiento

La model card incluye una comparativa entre el GGUF f16 y el Q4_K_M, medida en Google Colab con NVIDIA T4 y llama.cpp build `603610e`. KoBEST se evaluó con 0-shot y splits de test completos.

| Metrica | f16 | Q4_K_M | Cambio |
|---|---|---|---|
| Tamano del fichero | 2,59 GB | 0,85 GB | −67 % |
| Prompt processing pp512 (tok/s, T4) | 5849 | 5499 | −6 % |
| Generacion de tokens tg128 (tok/s, T4) | 68,3 | 151,0 | ×2,2 |
| Perplejidad, coreano (parrafos BoolQ, c=512) | 23,12 | 25,51 | +10,3 % |
| Perplejidad, wikitext-2 (c=512) | 19,02 | 20,95 | +10,2 % |
| KoBEST BoolQ acc (n=1404) | 78,4 | 76,9 | −1,5 pp |
| KoBEST COPA acc (n=1000) | 74,3 | 74,1 | −0,2 pp |
| KoBEST HellaSwag acc_norm (n=500) | 55,6 | 57,8 | +2,2 pp |
| KoBEST SentiNeg acc (n=397) | 93,2 | 82,1 | −11,1 pp |

No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la información disponible; los datos anteriores comparan únicamente f16 frente a Q4_K_M de la misma familia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~0,85 GB de pesos en Q4_K_M; en la práctica, entre 1,5 y 2 GB de memoria total considerando overhead del runtime y contexto de 4096 tokens.
- GPU recomendadas: no se especifican GPU dedicadas en la información; la evaluación se realizó en una NVIDIA T4 (Google Colab). Con 0,85 GB de pesos, cualquier GPU consumer con 4 GB o más de VRAM es suficiente.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada suficiente.
- Cabe en dispositivo móvil: sí; verificado con inferencia en CPU en un Galaxy S20 FE (6 GB de RAM).
- Opciones de despliegue: llama.cpp (`llama-cli -m Kanana-2-1.3b-instruct-Q4_K_M.gguf -cnv -c 4096`), Ollama, LM Studio, PocketPal y cualquier runtime compatible con GGUF.
- Latencia y throughput: en T4, 5499 tok/s de prompt processing (pp512) y 151,0 tok/s de generación (tg128) con Q4_K_M. No se han publicado cifras de tok/s para el dispositivo móvil (la model card deja un comentario pendiente de medición).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base frente a alternativas de la misma categoría en la información proporcionada. A continuación se comparan características estructurales con modelos pequeños de propósito general ampliamente conocidos, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento comparado |
|---|---|---|---|---|---|
| Kanana-2-1.3b-instruct Q4_K_M (este) | 1,3 B | 4096 recomendado (original no disponible) | Kanana Open License (restrictiva para uso comercial) | GGUF Q4_K_M | KoBEST BoolQ 76,9; COPA 74,1; HellaSwag 57,8; SentiNeg 82,1 |
| Qwen3-1.7B (referencia de arquitectura) | 1,7 B | no disponible en la informacion | Apache 2.0 (segun conocimiento general, no verificado aqui) | safetensors, GGUF | no disponible |
| Llama 3.2 1B Instruct | 1,2 B | 128 K (segun conocimiento general, no verificado aqui) | Llama 3.2 Community License | safetensors, GGUF | no disponible |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada; solo se conocen las métricas internas f16 frente a Q4_K_M de Kanana-2.

## Limitaciones y advertencias

- La conversión remapea la arquitectura `Kanana2Tiny` a `Qwen3ForCausalLM`: se eliminan el sliding window attention (ventana 1024) y los ajustes YaRN de las capas de atención completa. Las conversaciones dentro de ~1024 tokens son matemáticamente idénticas al original, pero se recomienda usar contexto de 4096 tokens o menos; por encima, la calidad puede degradarse respecto al modelo original.
- La cuantización Q4_K_M reduce la precisión en tareas sensibles a márgenes pequeños de probabilidad: SentiNeg cae 11,1 puntos porcentuales (de 93,2 a 82,1). Hay que revalidar este tipo de tareas antes de confiar en la cuantización.
- La perplejidad aumenta ~10 % en coreano y en wikitext-2 respecto a f16.
- Riesgo de alucinación: no hay datos específicos publicados en la información disponible; como modelo de 1,3 B parámetros, la fiabilidad factual es limitada y debe validarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: solo coreano e inglés; no hay soporte declarado para español ni otros idiomas.
- Restricciones de licencia: es una obra derivada bajo Kanana Open License Agreement. El uso está sujeto a las Guidelines For Responsible AI de KAKAO y quien redistribuya debe notificar a los usuarios finales las mismas restricciones. Ofrecerlo como API o servicio en la nube, entregarlo en modo SI/on-premise o proporcionar un producto on-device que lo incruste a terceros puede requerir una licencia comercial separada de KAKAO (sección 4.1 de la licencia).
- El repositorio tiene muy poca tracción (431 descargas, 0 likes) y fue creado en septiembre de 2026; conviene verificar la vigencia y el soporte del proyecto antes de adoptarlo en producción.
- El rendimiento en dispositivo móvil está verificado en CPU, pero no se han publicado cifras de tokens por segundo para ese escenario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ssolunar/Kanana-2-1.3b-instruct-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Código y evaluación de la cuantización: https://github.com/ssolunar/kanana-quant
- Resultados de evaluación f16 vs Q4_K_M: https://github.com/ssolunar/kanana-quant#evaluation-results-f16-vs-q4_k_m
- Licencia (fichero LICENSE incluido en el repositorio): https://huggingface.co/ssolunar/Kanana-2-1.3b-instruct-Q4_K_M-GGUF/blob/main/LICENSE
