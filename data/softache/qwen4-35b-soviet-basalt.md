# softache/Qwen4-35B-Soviet.basalt

## Resumen

Qwen4-35B-Soviet.basalt es un ajuste fino del modelo Qwen/Qwen4-35B-A3B orientado a mejorar la calidad del dialogo en ruso, distribuido por el usuario softache en Hugging Face. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos, segun la nomenclatura A3B del identificador. El proyecto combina el ajuste del cabezal de salida (LM Head) con una correccion de idioma contextual basada en Rank-1 LoRA y regresion Ridge, ambos metodos integrados directamente en los pesos sin necesidad de adaptadores adicionales.

Esta publicacion es una conversion del modelo al motor de inferencia basalt, con el cabezal de salida modificado convertido a INT8. El objetivo declarado es mejorar el ruso sin degradar otros idiomas ni habilidades, aunque el propio autor reconoce que la mejora practica en textos rusos largos es limitada. Es relevante como ejemplo de tecnica de adaptacion linguistica de bajo coste centrada unicamente en el LM head, y como caso de estudio de un proyecto con pocos recursos (tres personas) frente a modelos MoE de escala media. El repositorio ocupa 34,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags `moe` y nomenclatura del modelo base |
| Parametros totales | 35B (segun identificador Qwen4-35B-A3B) |
| Parametros activos | 3B (segun sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cabezal de salida convertido a INT8; otras cuantizaciones no disponibles |
| Idiomas soportados | Ruso (tag `ru`); el autor indica preservacion de ingles y otros idiomas, sin lista formal |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato del motor basalt (no se especifica si safetensors o GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 35B de parametros totales y 3B activos. El ajuste no modifica el cuerpo del modelo: entrena unicamente el cabezal de salida (`lm_head`) con el resto de pesos congelados. Se utilizaron tres enfoques en paralelo: una base de tipo Russian-Fix (incremento ciego de la probabilidad de tokens cirilicos y reduccion del resto, con probabilidades rebalanceadas para preservar terminologia inglesa) combinada con un detector de idioma contextual; un balanceo limitado del detector via ejemplos negativos; y un ajuste estilistico completo del cabezal sobre ejemplos en ruso. El autor integra ademas una correccion linguistica contextual basada en Rank-1 LoRA y regresion Ridge directamente en los pesos.

La mezcla de entrenamiento asciende a 1.481.506 tokens por epoca, con casi la mitad de peso procedente de literatura (clasica rusa, moderna, novelas japonesas y ciencia ficcion), mas bloques de juego de rol, dialogos tecnicos, historia y filosofia, y un conjunto de dialogos de varias etapas sobre videojuegos, cine y anime de hasta 50.000 tokens. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre el cabezal. El modelo base utilizado para esta conversion basalt es la version del 8 de diciembre, y el cabezal modificado proviene de los pesos oficiales de Qwen4 convertidos a INT8.

## Capacidades

- Generacion de texto y dialogo conversacional en ruso.
- Escritura creativa (literatura, narrativa, estilismo) segun la mezcla de entrenamiento.
- Razonamiento matematico y programacion: segun el autor, resolvio correctamente 5 de 5 tareas de matematicas y 10 de 10 de programacion en modo xhigh.
- Reduccion de mezclas de escritura (cirilico con tokens latininos): 1 de 24 ejecuciones en sus pruebas.
- Preservacion de terminos tecnicos en ingles mediante el rebalanceo del detector de idioma.
- Soporte de etiquetas think: la model card menciona el modo xhigh, asociado al modo de razonamiento extendido.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio; el autor califica como dudoso el uso fuera de escenarios agénticos.

## Casos de uso

- Dialogo conversacional en ruso: el ajuste del LM head esta disenado especificamente para mejorar la naturalidad multirrunda en ruso, reduciendo mezcla de alfabetos en textos tecnicos con terminologia inglesa.
- Escritura creativa en ruso: la mezcla de entrenamiento con cerca de 50% de literatura clasica y moderna lo hace adecuado para generacion narrativa y practicas estilisticas, aun con la advertencia de acumulacion de errores en textos largos.
- Asistencia tecnica bilingue ruso-ingles: el balanceo preserva terminos ingleses, util en entornos de desarrollo donde los nombres de API y librerias no deben traducirse.
- Simulacion de rol y dialogos interactivos: la card menciona bloques de juego de rol y dialogos multietapa sobre juegos, cine y anime de hasta 50.000 tokens, utiles en prototipos de personajes.
- Generacion de codigo y resolucion de problemas matematicos en ruso: util como asistente local para desarrolladores rusoparlantes, dado el resultado perfecto declarado en las pruebas xhigh.
- Evaluacion de tecnicas de adaptacion linguistica: util como caso de estudio para investigadores interesados en ajuste de LM head con Rank-1 LoRA y Ridge, por ser un metodo de bajo coste y sin adaptadores.
- Despliegue local de texto conversacional: un MoE de 3B activos permite inferencia con requisitos de computo moderados en comparacion con densos de 35B, si se dispone del peso completo (34,4 GB).

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Matematicas xhigh | 5/5 | Segun informa el autor; conjunto de 5 preguntas |
| Programacion xhigh | 10/10 | Segun informa el autor; conjunto de 10 preguntas |
| Mezcla de escritura latinino/cirilico | 1 de 24 ejecuciones | Autoensayo del autor |
| Estilio y gramatica (evaluador Gemini 3.1 Pro) | 7 de 12 victorias para Soviet | Test ciego de evaluacion |
| Ajuste a ejemplos de referencia frente a basalt | +0,2% a +18% | Depende del tipo de pregunta |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas anteriores son autoinformadas por el autor y no proceden de suites publicas.

## Requisitos de hardware

- Repositorio de 34,4 GB, compatible con estimaciones de MoE en formato de 8-16 bits; la VRAM de inferencia en INT8 se aproxima a 35 GB mas el contexto, y con el cabezal en INT8 aproximadamente 35-36 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o A6000 48 GB para inferencia holgada; dos GPU de 24 GB en tensor parallel como alternativa para INT8 con contexto moderado.
- No cabe en GPU de consumo de 16 GB ni, con seguridad, en RTX 4090 de 24 GB en precision completa; cabria en 24 GB solo con cuantizaciones agresivas (4 bits o menos), que no estan documentadas en la model card.
- Opciones de despliegue: el autor distribuye bajo el motor basalt; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; un MoE de 3B activos de 35B totales suele ser favorable en throughput con batches grandes, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idioma principal | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-Soviet.basalt | 35B | 3B | No disponible | Apache-2.0 | Ruso | Hugging Face, formate basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | No disponible | No disponible | Multilingue | Hugging Face, repositorio oficial |
| Modelos rusos ajustados sobre Qwen (genericos) | Variable | Variable | No disponible | Variable | Ruso | Hugging Face, no disponibles dados concretos |

No se dispone de datos publicados de los modelos comparados en esta informacion, por lo que la comparativa numerica de rendimiento no esta disponible.

## Limitaciones y advertencias

- El propio autor reconoce que la mejora practica en ruso es poco apreciable y que en textos largos la acumulacion de errores impide una conclusion clara a favor del ajuste.
- El entrenamiento es muy reducido (1,48 M tokens por epoca) y el autor advierte de que el conjunto puede ser demasiado pequeno para obtener mejoras robustas.
- El ajuste solo modifica el LM head: sesgos y fatiga de contexto del cuerpo del modelo base se mantienen.
- Riesgo de mezcla de alfabetos y de alucinacion por la manipulacion de probabilidades de tokens cirilicos (enfoque Russian-Fix), incompatible con un control telefonico perfecto.
- El contexto maximo no esta documentado, lo que puede provocar truncamientos imprevistos en produccion.
- El modelo esta orientado al ruso; no se documenta cobertura de espanol ni de otras lenguas europeas.
- Licencia Apache-2.0 compatible con uso comercial, pero las pruebas del autor no estan replicadas por terceros.
- Depende del motor basalt para su formate de pesos; la portabilidad a vLLM, llama.cpp u otros sigue sin documentarse.
- Página con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- En pruebas de agentes el propio autor advierte de que el modelo base Qwen4-35b tiene rendimiento dudoso fuera de escenarios no agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/softache/Qwen4-35B-Soviet.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
