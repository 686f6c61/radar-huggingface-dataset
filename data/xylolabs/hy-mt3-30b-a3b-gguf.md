# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B es un modelo de traducción automática desarrollado por Tencent, publicado originalmente bajo el identificador `tencent/Hy-MT3-30B-A3B`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales y 3.000 millones de parámetros activos por token, diseñado específicamente para tareas de traducción multilingüe entre más de 90 idiomas.

La versión aquí descrita es una cuantización GGUF elaborada por Xylolabs, pensada para su ejecución en llama.cpp sobre CUDA, Metal o CPU. Esta cuantización permite desplegar el modelo en hardware de consumo y en servidores sin GPU de gama alta, manteniendo una calidad de traducción muy cercana a la del modelo original en precisión completa, según las métricas KL y chrF++ publicadas por el autor de la cuantización.

El modelo resulta relevante porque combina la eficiencia de un MoE de solo 3.000 millones de parámetros activos con una cobertura lingüística extraordinaria (más de 90 idiomas, incluidos muchos de bajos recursos como ceb, war, mg, bo o ug), y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La cuantización GGUF amplía aún más su accesibilidad al permitir inferencia local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer |
| Parametros totales | 30.064.725.888 |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con importance matrix) |
| Idiomas soportados | Más de 90 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, yue, ceb, war, bo, ug, mg, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los 30.064 millones de parámetros totales, solo aproximadamente 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia de forma sustancial frente a un modelo denso del mismo tamaño. Esta configuración permite obtener la capacidad representacional de un modelo grande con un coste de cómputo por token comparable al de un modelo de 3B.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio de cuantización no incluye esa información; solo se indica que el modelo base es `tencent/Hy-MT3-30B-A3B` y que la cuantización se ha realizado con una importance matrix (`Hy-MT3-30B-A3B.imatrix`, 240,99 MB) para mejorar la fidelidad de los niveles cuantizados. El token EOS de fin de turno es 120025.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, con especial cobertura de lenguas de bajos recursos (cebuano, waray, tibetano, uigur, mongol, malgache, entre otras).
- Traducción bidireccional y multidireccional, incluyendo pares poco habituales que no implican el inglés.
- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Instrucciones de traducción con formato natural: el modelo acepta prompts del tipo "Translate the following text into Korean..." y devuelve únicamente el resultado traducido.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp en CUDA, Metal y CPU.
- Soporte de plantilla Jinja (`--jinja`) para el formateo de conversaciones.

## Casos de uso

- Traducción de documentación técnica y científica: el modelo puede traducir manuales, papers y guías entre idiomas europeos y asiáticos con un único prompt, aprovechando su cobertura de más de 90 lenguas y su capacidad de mantener terminología consistente en fragmentos largos.
- Localización de productos de software: integrado en pipelines de CI/CD mediante llama.cpp o llama-server, permite generar traducciones de cadenas de interfaz y ficheros de recursos a decenas de idiomas en una sola pasada, reduciendo la dependencia de servicios de traducción en la nube.
- Atención al cliente multilingüe: el modelo puede traducir en tiempo real conversaciones de soporte entre el cliente y el agente, funcionando como capa de traducción intermedia en sistemas de chat multi-turno.
- Traducción de contenido editorial y periodístico: adecuado para traducir artículos y notas de prensa entre pares como es-zh, fr-ja o de-ko, con la ventaja de ejecutarse en local para contenidos sensibles que no deben salir de la infraestructura propia.
- Subtitulado y transcripción multilingüe: combinado con un sistema de reconocimiento de voz, el modelo puede traducir transcripciones a decenas de idiomas, incluyendo lenguas minoritarias que otros modelos no cubren.
- Investigación lingüística y preservación de lenguas minoritarias: su cobertura de idiomas como ceb, war, mg, bo o ug lo hace útil para proyectos de documentación y traducción de lenguas con pocos recursos digitales.
- Traducción de correspondencia y documentos legales internos: al ejecutarse en local con llama.cpp, permite procesar documentos confidenciales sin enviarlos a APIs externas.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs corresponden a métricas de fidelidad de la cuantización respecto al modelo original, no a benchmarks de traducción estándar (como WMT o FLORES). Se presentan a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado resultados de benchmarks estándar de traducción (MMLU, HumanEval, GSM8K, WMT, FLORES) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,10 GB (Q2_K) y 29,50 GB (Q8_0), según el fichero GGUF elegido.
- GPU recomendadas: para Q8_0 y Q6_K se recomienda una GPU con 32 GB o más (A100 40GB, H100, RTX 5090 o similar). Para Q4_K_M (18,98 GB) basta una RTX 4090 (24 GB) o una RTX 3090. Para Q3_K_M (15,33 GB) y Q2_K (12,10 GB) cabe en GPUs de 16 GB como la RTX 4080 o la RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080, RTX 4060 Ti 16 GB y modelos con 12-16 GB para las cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion) con soporte CUDA y Metal; requiere la versión `5a09582d80600fb5b0a8966e870061bddc8a3732` o superior. También es compatible con endpoints según la etiqueta del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (este) | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Más de 90 idiomas, cuantizaciones de 12 a 29 GB |
| tencent/Hy-MT3-30B-A3B (original) | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Otros modelos de traducción de la familia Hy-MT | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores (por ejemplo, NLLB, SeamlessM4T o MADLAD) en cuanto a parámetros, contexto o rendimiento, ya que la model card no incluye dichos datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado sobre corpus multilingües, es probable que herede sesgos culturales y de género presentes en los datos, aunque no se cuantifican.
- Riesgo de alucinación: en tareas de traducción, el riesgo se manifiesta como omisiones, adiciones o cambios de sentido en textos ambiguos o muy especializados; las cuantizaciones bajas (Q2_K, Q3_K_M) incrementan la divergencia respecto al original (KL de 0,30 y 0,13 en WikiText-2, respectivamente).
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la información disponible; el rendimiento en idiomas de muy bajos recursos (por ejemplo, ceb, war, mg) puede ser inferior al de los pares mayoritarios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y el fichero NOTICE.
- Caveats para producción: es necesario usar una versión concreta de llama.cpp (commit `5a09582d...`) o superior; el token EOS de fin de turno es 120025 y debe configurarse correctamente; para tareas sensibles a la fidelidad se recomienda Q5_K_M o superior.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la herramienta de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos de la cuantización: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF/blob/main/BENCHMARKS.md
