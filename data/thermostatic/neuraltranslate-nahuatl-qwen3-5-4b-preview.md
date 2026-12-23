# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview

## Resumen

NeuralTranslate Nahuatl Qwen3.5-4B (etapa Stage-2 SFT Base, en estado preview) es un modelo de traduccion automatica neuronal especializado en nahuatl y sus variantes vivas, desarrollado por Thermostatic sobre el modelo base Qwen/Qwen3.5-4B. Resuelve un problema historicamente mal cubierto: la traduccion de calidad entre espanol o ingles y lenguas nahuas (nah, nhe, nhw, azz, nlv, nhn, nci y pipil), un ambito donde los modelos multilingues generalistas como MADLAD-400 obtienen puntuaciones muy bajas.

El modelo tiene 4.539.265.536 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia actual radica en que sirve como columna vertebral ("backbone") compartida de todo un ecosistema de modelos derivados (evaluadores de calidad, jueces y task vectors de EvoMerge) y en que, pese a ser la base limpia de Stage-2 SFT, supera a MADLAD-400-10B-MT en 14,94 puntos de chrF++ en el conjunto de test bloqueado de Meta BOUQuET (3.600 frases). El autor recomienda usar un modelo posterior de la misma familia (klsdoa-preview) para traduccion de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3.5-4B (etiqueta qwen3_5 en el Hub) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl (variantes nahuas y pipil), es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parametros, y se somete a un pipeline de post-entrenamiento documentado como "CPT -> Living Secular Anneal -> 50/50 SFT Soup". El resultado es la base limpia de Stage-2 SFT que sirve como backbone compartido para los evaluadores Tlahtolli-QE-4B y Tlahtolli-Judge-4B, asi como para los task vectors de EvoMerge-4B. La carga en transformers requiere la clase AutoModelForImageTextToText, lo que sugiere que el modelo base Qwen3.5-4B conserva la interfaz multimodal de la familia, aunque la ficha no detalla capacidades de vision.

El entrenamiento se realizo sobre corpus nahuas "vivos y seculares auditados", con un 0% de objetivos sinteticos en nahuatl y un 0% de fuga de benchmarks, verificado mediante LeakGuardV4 con deduplicacion NFKD + INALI contra todos los splits de dev, test y contraste. No se especifica el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El modelo se evalua con decodificacion greedy y con MBR@16, y en la model card se menciona la existencia de variantes especializadas (KL-SDOA v2-318, KL-SDOA v2-337) y de un modelo mayor de 35B-A3B (MoE con 3B activos) dentro de la misma familia.

## Capacidades

- Traduccion automatica neuronal entre espanol o ingles y ocho variedades nahuas y pipil (nah, nhe, nhw, azz, nlv, nhn, nci, ppl), con soporte explicito de indicacion de variante en el prompt.
- Traduccion bidireccional: tanto es/en a nahuatl como nahuatl a es/en.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de plantillas de chat mediante apply_chat_template, con opcion enable_thinking=False.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas a los diez idiomas listados; no hay evidencia de cobertura fuera de ese conjunto.
- El modelo base Qwen3.5-4B se carga con AutoModelForImageTextToText, pero no se documentan capacidades de vision o audio especificas para este fine-tune.

## Casos de uso

- Traduccion de documentacion oficial y textos administrativos al nahuatl: el modelo permite generar versiones en variantes especificas (por ejemplo, nhe o azz) indicando la variante en el prompt, lo que resulta util para administraciones y ONG que necesitan material en lenguas indigenas.
- Localizacion de contenido educativo y cultural: traduccion de materiales escolares o divulgativos del espanol al nahuatl con evaluacion automatica de calidad mediante chrF++ y el pipeline de sacrebleu empleado por el autor.
- Preservacion linguistica y corpus digital: generacion de pares de traduccion para ampliar corpus de variedades con pocos recursos (nlv, nhn, nci), partiendo de textos en espanol o ingles.
- Backbone para modelos derivados: carga como pesos base obligatorios para los evaluadores LoRA+head (tlahtolli-qe-4b-preview y tlahtolli-judge-4b-preview) y para calcular task vectors de EvoMerge-4B, lo que permite construir pipelines de evaluacion de calidad de traduccion.
- Investigacion en traduccion de lenguas de bajos recursos: punto de partida reproducible (Apache 2.0) para experimentos de SFT, merging de modelos y comparativas frente a MADLAD-400 o ByT5-Large.
- Traduccion inversa (nahuatl a espanol) para digitalizacion de textos historicos o contemporaneos: el modelo obtiene 37,02 chrF++ en NAH-> en el test bloqueado, lo que lo hace viable para preanotacion de corpus antes de revision humana.
- Integracion en aplicaciones de atencion ciudadana multilingue: aunque el autor recomienda el modelo klsdoa-preview para usuario final, esta base puede servir en entornos de investigacion o prototipado interno con prompts controlados.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron con el mismo pipeline de sacrebleu y prompts por defecto sin modificar. El conjunto de dev sin fuga tiene 14 splits y 2.100 frases (AmericasNLP 2021 dev es<->nah + Meta BOUQuET dev en tres variedades nhe, azz, nlv por es y en). El test bloqueado tiene 12 splits y 3.600 frases de Meta BOUQuET, nunca usado en entrenamiento, merging ni seleccion de hiperparametros.

| Modelo | Parametros | Decodificacion | Dev ALL (14 splits) | Dev ->NAH (Raw / INALI) | Dev NAH-> | Test ALL (3.600 frases) | Test ->NAH (Raw / INALI) | Test NAH-> | AMNLP es->nah (ChrF) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Routed KL-SDOA v2-337 + v2-318 | 2x4B | Greedy | 35,64 | 32,21 / 33,75 | 39,06 | 35,23 | 32,27 / 33,37 | 38,18 | 31,37 |
| KL-SDOA v2-318 (monolitico) | 4B | Greedy | 35,33 | 31,61 / 33,09 | 39,06 | 35,06 | 31,95 / 32,91 | 38,18 | 30,54 |
| KL-SDOA v2-337 (especialista ->NAH) | 4B | Greedy | 35,12 | 32,21 / 33,75 | 38,03 | 34,84 | 32,27 / 33,37 | 37,41 | 31,37 |
| EvoMerge-4B Round-2 | 4B | Greedy | 35,01 | 30,92 / 32,96 | 39,09 | no disponible | no disponible | no disponible | 30,72 |
| NeuralTranslate 35B-A3B Preview | 35B (3B) | MBR@8 | 34,44 | 29,34 / 32,85 | 39,53 | 33,34 | 28,45 / 32,13 | 38,24 | 34,93 |
| EvoMerge-4B Round-1 | 4B | Greedy | 34,33 | 30,31 / 33,45 | 38,35 | no disponible | no disponible | no disponible | 32,20 |
| RL11-4B Preview (Wave-3 GSPO) | 4B | Greedy | 34,22 | 29,90 / 33,15 | 38,54 | 33,72 | 29,71 / 32,92 | 37,74 | 32,42 |
| NeuralTranslate 35B-A3B Preview | 35B (3B) | Greedy | 33,94 | 28,58 / 32,15 | 39,30 | 32,84 | 27,84 / 31,47 | 37,84 | 33,94 |
| Este modelo (Qwen3.5-4B Preview, Stage-2 Soup) | 4B | Greedy | 32,16 | 26,18 / 29,27 | 38,15 | 32,12 | 27,22 / 30,00 | 37,02 | no disponible |
| ByT5-Large Preview (byte-level) | 1,23B | beam=5 | 29,36 | 25,47 / 27,90 | 33,25 | 29,07 | 25,15 / 27,42 | 32,99 | 28,80 |
| SOTA publicado AmericasNLP 2023 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 27,25 |
| google/madlad400-3b-mt | 3B | beam=4 | 18,34 | 15,19 / 17,16 | 21,49 | 17,54 | 14,16 / 16,40 | 20,92 | 18,69 |
| google/madlad400-10b-mt | 10B | beam=4 | 17,75 | 16,09 / 17,84 | 19,41 | 17,18 | 15,45 / 17,34 | 18,91 | 17,95 |

Datos adicionales del modelo: en dev obtiene 32,16 chrF++ en greedy, 33,69 en MBR@16 y 40,43 en Oracle@16. En el test bloqueado de Meta BOUQuET logra 32,12 chrF++ en greedy, superando a MADLAD-400-10B-MT (17,18) en 14,94 puntos. El modelo klsdoa-preview alcanza 35,33 en dev y 35,06 en test, 2,94 puntos por encima de esta base con el mismo tamano de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por tamano (4,54B parametros) y formato bfloat16 (el quickstart usa dtype=torch.bfloat16), una estimacion razonable ronda los 9-10 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV. El tamano del repo es de 9,1 GB.
- GPU recomendadas: no se especifican en la model card. El ejemplo de carga usa cuda con bfloat16, lo que implica GPUs con soporte bfloat16 (Ampere o posteriores: A100, H100, RTX 30xx/40xx).
- GPU de consumo: el modelo cabe en GPUs consumer con 12 GB o mas en bfloat16, y previsiblemente en GPUs de 8 GB si se aplica cuantizacion de 8 o 4 bits, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: la model card solo documenta transformers >= 5.0 con AutoModelForImageTextToText, AutoTokenizer y trust_remote_code=True. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que el modelo klsdoa-preview tiene el mismo tamano y velocidad que esta base de 4B, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test bloqueado ALL) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (NeuralTranslate Nahuatl Qwen3.5-4B Preview) | 4,54B | no disponible | 32,12 chrF++ | Apache 2.0 | Hugging Face (Thermostatic) |
| neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview | 4B | no disponible | 35,06 chrF++ | no disponible en la informacion | Hugging Face (Thermostatic) |
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | no disponible | 33,34 chrF++ (MBR@8) / 32,84 (greedy) | no disponible en la informacion | Hugging Face (Thermostatic) |
| ByT5-Large Preview (byte-level) | 1,23B | no disponible | 29,07 chrF++ | no disponible en la informacion | Hugging Face |
| google/madlad400-10b-mt | 10B | no disponible | 17,18 chrF++ | no disponible en la informacion | Hugging Face / Open NMT |
| google/madlad400-3b-mt | 3B | no disponible | 17,54 chrF++ | no disponible en la informacion | Hugging Face / Open NMT |

La comparativa muestra que, dentro de la familia NeuralTranslate, esta base de Stage-2 SFT queda por debajo de las variantes klsdoa y EvoMerge en chrF++ (32,12 frente a 35,06 en test bloqueado), pero supera ampliamente a los modelos genericos MADLAD-400 (17,18-17,54) y a ByT5-Large (29,07). Frente al modelo MoE de 35B-A3B de la misma familia, la base de 4B rinde ligeramente por debajo en test (32,12 frente a 32,84 en greedy), con un coste computacional mucho menor.

## Limitaciones y advertencias

- Es un modelo en estado preview y, segun el propio autor, no es el recomendado para traduccion de usuario final: para ese caso indica usar neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview.
- Su funcion principal documentada es servir de backbone para evaluadores y task vectors, no como traductor de produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de fidelidad o alucinacion; en traduccion automatica de lenguas de bajos recursos, la generacion de formas inexistentes o mezcla de variantes es un riesgo conocido.
- Sesgos conocidos: no se documentan en la informacion proporcionada. El entrenamiento usa corpus "vivos y seculares auditados", pero no se detalla la composicion demografica ni dialectal.
- Cobertura limitada a diez idiomas (nah, nhe, nhw, azz, nlv, nhn, nci, ppl, es, en); no hay garantia fuera de ese conjunto.
- La variante debe indicarse explicitamente en el prompt (por ejemplo, "variante: nahuatl de la Huasteca Oriental (nhe)"), lo que implica que el modelo no infiere la variante de forma automatica de manera fiable.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda el modelo klsdoa-preview para aplicaciones de usuario final; no se detallan restricciones adicionales.
- La carga requiere transformers >= 5.0 y trust_remote_code=True, lo que introduce dependencia de codigo remoto y de una version concreta de la libreria.
- No se distribuyen pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin GPUs de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Modelo recomendado para usuario final (klsdoa-preview): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
