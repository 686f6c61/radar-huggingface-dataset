# shoumenchougou/RWKV7-G1o-7.2B-GGUF

## Resumen
RWKV7-G1o-7.2B-GGUF es la versión cuantizada en formato GGUF del checkpoint RWKV-7 G1o de 7.2B parámetros, publicado por el usuario shoumenchougou a partir del modelo base BlinkDL/rwkv7-g1. RWKV-7, apodado "Goose", es una arquitectura de lenguaje causal recurrente sin atención: sustituye la caché KV que crece con la secuencia por un estado recurrente de tamaño constante, lo que implica un coste de inferencia constante por token generado y una memoria de estado fija independiente de la longitud del contexto.

El paquete incluye cinco archivos GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) con cuantización consciente de activaciones, más un Modelfile.ollama pensado para Ollama 0.33.2 o superior con soporte de RWKV-7. El contexto declarado en el checkpoint original es de 65 536 tokens y la licencia es Apache 2.0, lo que facilita su uso comercial y su despliegue local.

Es relevante porque permite ejecutar un modelo de 7.2B con contexto largo en hardware de consumo sin que la memoria dedicada al estado de secuencia crezca con el contexto, algo que en transformers con atención estándar obliga a recalcular o paginar la caché KV. El modelo cubre doce idiomas y se distribuye como pesos base, no como asistente alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), red recurrente causal sin atención con estado recurrente de tamaño constante |
| Parametros totales | 7 200 194 560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 536 tokens (según nombre del archivo FP16 del checkpoint) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16; Q4_K_M, Q5_K_M, Q6_K y Q8_0 con cuantización consciente de activaciones |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); checkpoint original en .pth |

Tamaños de los archivos publicados:

| Archivo | Tamaño | Bytes |
|---|---:|---:|
| rwkv7-g1o-7.2b-Q4_K_M.gguf | 4,20 GiB | 4 510 370 080 |
| rwkv7-g1o-7.2b-Q5_K_M.gguf | 4,98 GiB | 5 349 230 880 |
| rwkv7-g1o-7.2b-Q6_K.gguf | 5,81 GiB | 6 240 520 480 |
| rwkv7-g1o-7.2b-Q8_0.gguf | 7,39 GiB | 7 930 824 992 |
| rwkv7-g1o-7.2b-20261231-ctx65536-FP16.gguf | 13,48 GiB | 14 473 939 264 |

## Arquitectura y entrenamiento
RWKV-7 combina la paralelización del entrenamiento propia de un transformer con un mecanismo de inferencia recurrente: en lugar de una matriz de atención con caché KV de longitud proporcional al contexto, mantiene un estado recurrente de tamaño fijo que se actualiza token a token. El resultado es un coste computacional por token constante durante la generación y un estado de secuencia que no crece al ampliar la ventana de contexto. El artículo técnico asociado es arXiv:2503.14456v2.

Este repositorio no entrena el modelo: es una conversión y cuantización del checkpoint original BlinkDL/rwkv7-g1, identificado con la revisión G1o. El archivo fuente inmutable es rwkv7-g1o-7.2b-20261231-ctx65536.pth, de 14 400 007 869 bytes y SHA-256 12170b4acbcfdbd252043322fbb9be3a3c81a5938050d0f66015fdd7b2fddc09. Los GGUF cuantizados usan cuantización consciente de activaciones; las variantes Q4_K_M, Q5_K_M y Q6_K conservan los embeddings de tokens en Q6_K y la Q8_0 los conserva en Q8_0. La FP16 se exporta directamente del checkpoint original. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto causal en doce idiomas: inglés, chino, francés, castellano, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Conversación multi-turno mediante plantilla de chat Jinja embebida en `tokenizer.chat_template` y el Modelfile de Ollama, con el formato "Go Bot".
- Modo de razonamiento explícito: la model card menciona modos de pensamiento (*thinking modes*), gestionados por la plantilla.
- Contexto largo de hasta 65 536 tokens con memoria de estado recurrente constante.
- Inferencia local en llama.cpp y Ollama (requiere Ollama 0.33.2 o superior con soporte RWKV-7).
- Uso como modelo base para ajuste fino posterior, dado que se distribuye sin alineación de instrucciones.
- No disponible: soporte de tool calling, function calling, capacidad de agentes, visión, audio y decodificación especulativa; no se documentan en la información proporcionada.

## Casos de uso
- Procesamiento de documentos largos: resumir o extraer información de textos de decenas de miles de tokens aprovechando la ventana de 65 536 y un estado recurrente cuyo tamaño no crece con la longitud de entrada.
- Despliegue local en portátiles y estaciones de trabajo: la variante Q4_K_M ocupa 4,20 GiB y puede ejecutarse en GPU de consumo con Ollama, útil para prototipos sin coste de API.
- Asistentes conversacionales experimentales: la plantilla Jinja de "Go Bot" y el Modelfile permiten montar un chatbot local multi-turno, siempre que se asuma que el modelo es base y no sigue instrucciones de forma fiable.
- Generación de texto multilingüe: cubre doce idiomas, lo que permite redactación y traducción aproximada en entornos con requisitos de soberanía de datos.
- Investigación sobre arquitecturas recurrentes: permite medir latencia por token constante y consumo de memoria de estado frente a transformers equivalentes en tareas de contexto largo.
- Base para ajuste fino: al ser un modelo base con licencia Apache 2.0, es apto para fine-tuning supervisado sobre dominios concretos (documentación técnica, corpus jurídico, atención al cliente) antes de ponerlo en producción.
- Inferencia en streaming con memoria acotada: en escenarios de generación continua donde la RAM disponible es limitada, el estado fijo de RWKV-7 evita el crecimiento de memoria asociado a la caché KV.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada solo para pesos: 4,20 GiB (Q4_K_M), 4,98 GiB (Q5_K_M), 5,81 GiB (Q6_K), 7,39 GiB (Q8_0) y 13,48 GiB (FP16). Hay que sumar el estado recurrente, el búfer de contexto configurado, el lote y el runtime, por lo que el tamaño del archivo no garantiza el consumo total.
- GPU de consumo: Q4_K_M entra con holgura en GPUs de 8 GB (RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 3070, RTX 4070). Q8_0 requiere 12 GB o más (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4070 Ti). FP16 exige 24 GB (RTX 3090, RTX 4090).
- GPU de centro de datos: A100 40/80 GB, H100 80 GB y L40S permiten ejecutar FP16 con contexto completo de 65 536 y lotes grandes.
- CPU: las mismas cuantizaciones Q4_K_M y Q5_K_M pueden correr en CPU con llama.cpp, a velocidades considerablemente menores.
- Despliegue: Ollama (0.33.2 o posterior) con el Modelfile incluido; llama.cpp; conversión propia desde el checkpoint .pth. No se documenta soporte en vLLM ni TGI para la integración específica de RWKV-7.
- Latencia y throughput: no disponible en la información proporcionada. La arquitectura garantiza coste de inferencia constante por token generado, pero no se aportan cifras medidas.
- Ajustes de generación declarados en el Modelfile: num_ctx 65536, temperature 0,96, top_k -1, top_p 0,9, frequency_penalty 0,09, presence_penalty 1,0, repeat_penalty 1, con paradas basadas en "✿" y en los prefijos de turno "> User:" y "> ### User".

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|---|
| RWKV7-G1o-7.2B-GGUF (este) | 7,2B | RWKV-7 recurrente sin atención | 65 536 | Apache 2.0 | Sí | Estado recurrente constante; modelo base |
| BlinkDL/rwkv7-g1 | 7,2B | RWKV-7 recurrente sin atención | 65 536 | Apache 2.0 | No (checkpoint .pth) | Modelo fuente sin cuantizar |
| Alternativas de 7-8B con atención estándar | ~7-8B | Transformer con atención | Variable | Variable | Sí | No se dispone de datos verificados en la información proporcionada |

No hay datos de benchmarks ni de consumo comparado para establecer una comparativa de rendimiento fiable frente a modelos de la misma categoría; la única comparativa sólida disponible es con el checkpoint original BlinkDL/rwkv7-g1, del que deriva.

## Limitaciones y advertencias
- Es un modelo base, no un asistente alineado: la plantilla de chat ofrece interfaz conversacional, pero el modelo puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación propio de un modelo causal de 7,2B sin etapas documentadas de alineación; no hay datos de evaluación que lo acoten.
- No se documenta entrenamiento con RLHF ni DPO, por lo que no hay garantías de seguridad en las respuestas.
- La cuantización reduce calidad respecto a FP16; el propio autor advierte que las cuantizaciones menores sacrifican algo de calidad a cambio de tamaño.
- El tamaño del archivo no es una garantía de RAM o VRAM total: el contexto configurado, el lote y el backend influyen.
- Los modos de pensamiento y la importación deben probarse sobre los artefactos G1o reales antes de publicar o poner en producción, según la propia model card.
- El repositorio es de un usuario tercero (shoumenchougou), sin descargas ni valoraciones en el momento de la consulta: conviene verificar las sumas SHA-256 publicadas antes de usar los archivos.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribución y aviso correspondientes; no se documentan restricciones adicionales.
- No se dispone de información sobre sesgos por idioma ni sobre el equilibrio de los datos de entrenamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1o-7.2B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint fuente (G1o, ctx 65536): https://huggingface.co/BlinkDL/rwkv7-g1/blob/bfad4172c32f2e819e5d03afd160c9ca8ad725f5/rwkv7-g1o-7.2b-20261231-ctx65536.pth
- Artículo RWKV-7: https://arxiv.org/abs/2503.14456v2
- Código RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Web oficial: https://www.rwkv.com/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
