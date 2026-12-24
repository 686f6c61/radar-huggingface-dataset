# XiajieGuo/vyutpatti-tangut-4b-sft-v1.2

## Resumen
Vyutpatti-Tangut-4B-SFT-v1.2 es un modelo de lenguajes especializado en filologia tangut (escritura xixia), desarrollado por XiajieGuo. Se construye sobre Qwen3-4B como modelo base y le anade 6.176 tokens unicode atomicos de caracteres tangut, alcanzando 4.574B de parametros. Resuelve un problema muy especifico: la mayoria de los LLM generalistas no saben procesar correctamente el tangut; este modelo lo hace via tokens dedicados y SFT sobre corpus historicos.

La version v1.2 es una actualizacion de colacion filologica continua sobre v1.1-collation, entrenada en BF16 sobre NVIDIA A100-SXM4-80GB. Incorpora manuscritos historicos de Khara-Khoto (Tang. 2892, Tang. 2546, Tang. 5116) con glosado Leipzig Yue Ji y regularizacion por replay. En la benchmark Tangut-Bench (150 items de test sin fuga de datos) obtiene un 43.14% de macro media en cinco tareas, aunque con un ligero retroceso frente a v1.0 en algunas tareas (fonologia y traduccion paralela).

Es relevante para investigadores de linguistica historica y filologia que necesiten herramientas de procesamiento automatico de textos tangut, aunque su ambito de aplicacion es muy reducido y no sustituye a modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con vocabulario extendido con 6.176 tokens unicode de caracteres tangut |
| Parametros totales | 4.574B (segun model card); 4.441.898.496 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | txg (tangut), zh (chino), bo (tibetano), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
Arquitectura transformer de tipo Qwen3-4B, expandida con 6.176 tokens atomicos de caracteres tangut en el vocabulario, lo que eleva el total a 4.574B de parametros. El modelo se inicializa a partir de XiajieGuo/vyutpatti-tangut-4b-sft-v1.1-collation y se entrena en BF16 sobre NVIDIA A100-SXM4-80GB.

El entrenamiento de v1.2 combina CPT continuo (cpt_loss = 1.565) y SFT multitarea (sft_train_loss = 0.2624, sft_eval_loss = 0.3541) con manuscritos historicos de Khara-Khoto (Tang. 2892, Tang. 2546, Tang. 5116), glosado Leipzig GX2024.11 y Yue Ji, y regularizacion por replay. No hay informacion sobre numero de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto en tangut, chino, tibetano e ingles.
- Glosado interlineal segun el estandar Leipzig (incluyendo glosado sin lexico previo).
- Restauracion de texto manuscrito mediante cloze (marcador □).
- Analisis sintactico en formato CoNLL-U (Universal Dependencies).
- Traduccion paralela de tangut a chino e ingles.
- Consulta de fonologia tangut segun GX2024.11 y Wenhai.
- Procesamiento de caracteres tangut a nivel de token unico (6.176 tokens atomicos), lo que evita la tokenizacion fragmentada habitual en LLM generalistas.
- no disponible informacion sobre tool calling, agentes, modo thinking, vision o audio.

## Casos de uso
- Glosado filologico asistido: para investigadores que trabajan con manuscritos tangut, el modelo produce glosado interlineal en formato Leipzig. Su ventaja radica en el vocabulario dedicado de 6.176 tokens tangut, que evita la segmentacion defectuosa de estos caracteres en modelos generalistas.
- Restauracion de manuscritos danados: cuando hay lagunas (marcador □) en textos de Khara-Khoto, el modelo predice los caracteres faltantes. Es adecuado por haberse entrenado con los manuscritos Tang. 2892, Tang. 2546 y Tang. 5116.
- Analisis sintactico de corpus tangut: produce salidas en CoNLL-U compatibles con pipeline de Universal Dependencies, util para construir arboles de dependencias anotados.
- Traduccion tangut-chino e ingles: como apoyo a la traduccion preliminar de textos historicos, especialmente de documentos paralelos tangut-tibetano-chino.
- Consulta de fonologia historica: para responder preguntas sobre la reconstruccion fonologica tangut segun GX2024.11 y Wenhai, util en docencia y publicacion filologica.
- Investigacion linguistica comparada: como generador de hipotesis de correspondencia lexica entre tangut, tibetano y chino, que el investigador luego valida manualmente.

## Benchmarks y rendimiento
Resultados publicados en Tangut-Bench (150 items de test sin fuga, 30 por tarea):

| Tarea | Qwen3-4B base | v1.0 | v1.1 | v1.2 |
| --- | ---: | ---: | ---: | ---: |
| Glosado Leipzig sin lexico | 0.00% | 43.05% | 47.07% | 49.53% |
| Cloze manuscrito (□) | 6.00% | 12.33% | 10.50% | 18.67% |
| Universal Dependencies (CoNLL-U) | 0.00% | 24.09% | 25.64% | 25.00% |
| Traduccion paralela Txg → Zh/En | 3.92% | 55.38% | 52.44% | 52.49% |
| Fonologia GX2024.11 y Wenhai | 0.00% | 84.67% | 75.33% | 70.00% |
| Macro media 5 tareas | 1.98% | 43.90% | 42.20% | 43.14% |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de Tangut-Bench.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB (4.574B parametros x 2 bytes/peso + overhead de KV cache y activaciones). En cuantizacion 8-bit (~5-6 GB) y 4-bit (~3-4 GB) segun calculo estandar, aunque no hay cuantizaciones publicadas en el repo.
- GPU recomendadas: A100-SXM4-80GB (la usada en entrenamiento), H100, L40S, A6000.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con holgura en BF16; en tarjetas de 8 GB solo cabe con cuantizacion 4-bit, no disponible oficialmente.
- Opciones de despliegue: transformers (ejemplo oficial), vLLM y TGI como opciones habituales para Qwen3; llama.cpp/Ollama requeriria conversion a GGUF no publicada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tangut-Bench (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B-SFT-v1.2 | 4.574B | no disponible | 43.14% | Apache 2.0 | Hugging Face |
| Vyutpatti-Tangut-4B-SFT-v1.1-collation | 4.574B | no disponible | 42.20% | Apache 2.0 | Hugging Face |
| Vyutpatti-Tangut-4B-SFT-v1.0 | 4.574B | no disponible | 43.90% | Apache 2.0 | Hugging Face |
| Qwen3-4B base | 4B | no disponible | 1.98% | no disponible | Hugging Face |

No se conocen modelos publicos comparables fuera de la propia familia Vyutpatti-Tangut; la mayoria de LLM generalistas obtienen valores cercanos a cero en tangut (segun los datos de Qwen3-4B mostrados). Para tareas generales en chino/ingles son preferibles modelos de proposito general.

## Limitaciones y advertencias
- El rendimiento en Tangut-Bench es bajo en terminos absolutos: 43.14% de macro media. No lo use sin revision humana para publicacion o traduccion final.
- Retroceso en dos tareas respecto a v1.0: fonologia GX2024.11/Wenhai cae de 84.67% a 70.00% y traduccion paralela de 55.38% a 52.49%. Para estas tareas concretas v1.0 puede ser preferible.
- La tarea de restauracion cloze alcanza solo 18.67%, insuficiente para reconstruccion autonoma fiable de manuscritos.
- Riesgo de alucinacion en la transliteracion o glosado de caracteres tangut poco frecuentes en entrenamiento.
- Vocabulario especializado: solo constan cuatro codigos de idioma (txg, zh, bo, en). Cualquier uso fuera de este repertorio debe considerarse no validado.
- La model card no documenta la longitud de contexto, la composicion del dataset ni el numero de tokens de entrenamiento, lo que limita la evaluabilidad del modelo.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ) ni despliegue en Ollama/llama.cpp documentado.
- La licencia Apache 2.0 permite uso comercial sin restricciones en terminos de licencia, aunque el uso practico se limita a un ambito filologico muy especializado.
- Sesgos no evaluados: la model card no reporta analisis de sesgo.

## Enlaces
- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.2
- Modelo base: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.1-collation
- Codigo y pipeline: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench complementario: https://github.com/LeonieGUO/vyutpatti
