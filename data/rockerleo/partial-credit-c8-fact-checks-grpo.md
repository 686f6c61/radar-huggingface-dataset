# Rockerleo/partial-credit-c8-fact-checks-grpo

## Resumen

partial-credit-c8-fact-checks-grpo es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por Rockerleo como uno de los siete miembros del ensemble "Partial Credit E7" para la competicion White Circle Halo (pista ft-hf, lider de equipo @MohitGoyal09 junto a @isthatananya). El modelo esta especializado en verificacion de hechos (fact-checking) y atribucion de evidencia sobre afirmaciones (claims), una tarea que requiere determinar no solo si una afirmacion esta respaldada por el texto de referencia, sino tambien localizar y citar los pasajes que la sustentan.

Se trata de un transformer denso de 4.022.468.096 parametros (4B), construido sobre la arquitectura de la familia Qwen3, con licencia Apache 2.0. El entrenamiento combina un ajuste supervisado inicial con una ronda de GRPO offline mediante el framework Halo, con una funcion de recompensa disenada especificamente para penalizar la falsa confirmacion (-2 por un "supported" erroneo) y la atribucion parcial incorrecta (-1.5 en afirmaciones no respaldadas). El adaptador LoRA resultante se fusiono en los pesos base.

Su relevancia reside en que aborda uno de los problemas practicos mas criticos de los sistemas RAG y de verificacion automatica: la "falsa seguridad" (false assurance), es decir, confirmar como respaldada una afirmacion que en realidad no lo esta. Con un false assurance de 0.142 y un recall de soporte de 0.829 en el conjunto de test WiCE, el modelo prioriza la precision en la deteccion de evidencia, un comportamiento deseable en pipelines de moderacion y auditoria documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base Qwen3 es multilingue, pero no se confirma para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros de la familia Qwen3. Sobre esa base se realizo un ajuste fino con LoRA que posteriormente se fusiono en los pesos, de modo que el artefacto publicado es un modelo completo, no un adaptador separado. El entrenamiento se llevo a cabo con el framework Halo, en dos fases: primero un ajuste supervisado de verificacion de hechos y despues una ronda de GRPO offline (Group Relative Policy Optimization) con recompensas especificas de la tarea.

La innovacion tecnica principal es el diseno de la funcion de recompensa: se penaliza con -2 la clasificacion "supported" cuando la afirmacion no esta respaldada (falsa confirmacion) y con -1.5 la atribucion parcial sobre una afirmacion no soportada. Este esquema de recompensa asimetrico empuja al modelo a ser conservador ante la evidencia ambigua, reduciendo el false assurance a costa de cierta agresividad en la deteccion. Los datos de entrenamiento derivan de WiCE (Kamoi et al., EMNLP 2023), con anotaciones ODC-BY y texto bajo CC BY-SA y terminos de Common Crawl. El modelo espera un prompt estructurado (via `prompt_messages(..., structured=True)` de `partial_credit/task.py`) y genera hasta 768 tokens nuevos con el formato: comprobaciones por hecho, seguido de la etiqueta JSON final y la evidencia.

## Capacidades

- Verificacion de hechos (fact-checking): clasifica afirmaciones como soportadas, no soportadas o parcialmente soportadas respecto a un texto de referencia.
- Atribucion de evidencia: localiza y cita los pasajes concretos que respaldan o refutan cada afirmacion.
- Salida estructurada: genera comprobaciones por hecho y un JSON final con etiqueta y evidencia, facilitando su integracion en pipelines automaticos.
- Razonamiento multi-paso acotado: el formato de comprobaciones por hecho implica descomposicion de la afirmacion y evaluacion de cada parte.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto conversacional, instrucciones), aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: no disponible; no se menciona en la model card.

## Casos de uso

- Verificacion en pipelines RAG: dado un documento recuperado y una afirmacion generada por otro modelo, este modelo comprueba si la afirmacion esta respaldada y devuelve la evidencia citada, reduciendo alucinaciones antes de mostrar la respuesta al usuario. Su bajo false assurance (0.142) lo hace adecuado como filtro de seguridad.
- Moderacion de contenido factual: en plataformas que publican afirmaciones verificables, el modelo puede clasificar cada claim contra fuentes de referencia y marcar las no soportadas para revision humana.
- Auditoria de informes y documentacion tecnica: comprobar que las afirmaciones de un informe estan respaldadas por las fuentes citadas, generando un JSON con etiqueta y evidencia por cada hecho.
- Ensemble de verificacion: como miembro del ensemble Partial Credit E7, se puede combinar por voto mayoritario con los otros seis modelos (`python -m partial_credit.eval_ensemble`) para obtener una senal mas robusta en produccion.
- Generacion de datasets de verificacion: usar el modelo para preetiquetar pares (afirmacion, evidencia) y acelerar la anotacion humana en la construccion de corpus de fact-checking.
- Evaluacion de calidad de resumenes: verificar que cada frase de un resumen esta soportada por el documento original, detectando afirmaciones no respaldadas antes de su publicacion.
- Investigacion en atribucion: servir como linea base reproducible (pesos abiertos, Apache 2.0) para experimentos sobre recompensas asimetricas y GRPO en tareas de verificacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test WiCE claim (358 afirmaciones, decodificacion greedy, una sola semilla de entrenamiento):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0.765 |
| Accuracy | 0.793 |
| False assurance | 0.142 |
| Recall de soporte (supported recall) | 0.829 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El sistema presentado a la competicion es el voto mayoritario de los siete miembros del ensemble, no este modelo individual.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 4-5 GB; en 4 bits: unos 2,5-3 GB (estimaciones a partir del numero de parametros; no hay variantes cuantizadas publicadas en el repo).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con batching; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante); en FP16 requiere 12 GB o mas (RTX 4070 Ti Super, RTX 4080, RTX 4090).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp si se generan pesos GGUF, aunque no se documentan en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-c8-fact-checks-grpo | 4B | no disponible | Verificacion de hechos y atribucion (WiCE) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de fact-checking especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa. La comparacion con el modelo base es relevante porque este ajuste sacrifica parte de la generalidad del instructivo en favor de la tarea de verificacion.

## Limitaciones y advertencias

- El modelo esta especializado en verificacion de hechos con un formato de prompt concreto; fuera de ese formato (prompt estructurado y salida JSON de hasta 768 tokens) su rendimiento puede degradarse notablemente.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre WiCE, puede heredar los sesgos de dominio y estilo de ese corpus (texto enciclopedico y de noticias en ingles).
- Riesgo de alucinacion: aunque el diseno de recompensa reduce la falsa confirmacion, el modelo puede generar evidencia inexistente o citar pasajes incorrectos; el false assurance de 0.142 implica que aproximadamente 1 de cada 7 afirmaciones no soportadas podria clasificarse como soportada.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto soportada ni los idiomas; el uso en castellano no esta validado.
- Los resultados reportados provienen de una unica semilla de entrenamiento y de un unico conjunto de test (358 afirmaciones); la varianza estadistica es alta y las metricas deben interpretarse con cautela.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto CC BY-SA y terminos de Common Crawl), lo que puede imponer obligaciones adicionales sobre los datos subyacentes.
- El modelo se publico como parte de un ensemble de siete miembros; su uso individual no equivale al sistema presentado a la competicion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockerleo/partial-credit-c8-fact-checks-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la informacion proporcionada
- Repositorio del codigo de evaluacion (`partial_credit/task.py`, `partial_credit.eval_ensemble`): no disponible en la informacion proporcionada
- Web de la White Circle Halo Competition: no disponible en la informacion proporcionada
