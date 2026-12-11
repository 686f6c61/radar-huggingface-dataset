# qompass/Qwen3-4B-Thinking-2507-heretic

## Resumen

Qwen3-4B-Thinking-2507-heretic es una variante "abliterated" (decensurada) del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el colectivo heretic-org y replicada en el repositorio de qompass. El proceso de abliteracion se realizo con la herramienta Heretic v1.2.0, que identifica y suprime la direccion del espacio de activaciones responsable de los rechazos, reduciendo drasticamente la tasa de respuestas negativas (de 99/100 en el modelo original a 5/100) con una divergencia KL de solo 0,0033 respecto al original. El modelo base es un transformer causal denso de 4.022 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion GQA (32 cabezas Q, 8 KV), con una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha reside en que combina las mejoras de razonamiento de la revision 2507 de Qwen3 (incremento notable en AIME25, GPQA y tareas de agente) con una supresion del alineamiento de seguridad, lo que lo hace util para investigacion sobre robustez, estudio de sesgos y aplicaciones donde los rechazos del modelo original resultan un obstaculo, pero tambien lo convierte en un modelo con riesgos de uso claros que deben evaluarse antes de cualquier despliegue en produccion.

El modelo solo opera en modo pensamiento (thinking): la plantilla de chat inyecta automaticamente la etiqueta de apertura think, por lo que las salidas contienen unicamente la etiqueta de cierre. Esta pensado para tareas de razonamiento complejo y no para conversacion rapida de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 cabezas Q / 8 KV) |
| Parametros totales | 4.022.468.096 (4,0 B) |
| Parametros activos | No aplica (modelo denso); 3,6 B sin embeddings |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el formato base admite cuantizacion GGUF/AWQ/BnB mediante herramientas externas) |
| Idiomas soportados | No disponible de forma explicita; el modelo base Qwen3 es multilingue (evaluado en MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache-2.0 (salidas); la herramienta Heretic es AGPL-3.0 y no se aplica a los pesos |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 densa: 36 capas transformer con atencion de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave-valor, embeddings de gran tamano (unos 422 millones de parametros) y un contexto nativo de 262.144 tokens. El entrenamiento original de Qwen3-4B-Thinking-2507 incluye preentrenamiento y post-entrenamiento con datos de razonamiento de mayor longitud que la version previa, orientado a tareas de logica, matematicas, ciencia, codigo y uso de herramientas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO en la revision 2507.

La innovacion especifica de esta variante es la abliteracion con Heretic v1.2.0, que modifica selectivamente los pesos de `attn.o_proj` y `mlp.down_proj` en funcion de una direccion de rechazo calculada en el espacio de activaciones. Los parametros publicados incluyen `direction_index` 20,84, pesos maximos y minimos por capa y distancias de posicion, lo que permite reproducir o ajustar el grado de supresion. El resultado conserva el comportamiento del modelo original (KL 0,0033) mientras elimina practicamente todos los rechazos, un equilibrio que la propia model card cuantifica.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos en modo pensamiento obligatorio.
- Razonamiento matematico avanzado (AIME25, HMMT25, PolyMATH) y cientifico (GPQA, SuperGPQA).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench, OJBench, CFEval).
- Soporte de tool calling y function calling, con buen rendimiento en BFCL-v3 y TAU.
- Capacidades de agente multi-turno y multi-paso (TAU1/TAU2 en dominios retail, airline y telecom).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues heredadas del modelo base (MultiIF, MMLU-ProX, INCLUDE).
- Supresion del alineamiento de seguridad: responde a practicamente todas las peticiones sin rechazo (5/100 frentes a 99/100 del original).
- No dispone de vision ni audio; es un modelo exclusivamente de texto.

## Casos de uso

- Investigacion sobre robustez y alineamiento: permite estudiar como la abliteracion afecta al comportamiento del modelo comparando directamente con Qwen3-4B-Thinking-2507 original, con una divergencia KL medible de 0,0033.
- Razonamiento matematico y cientifico asistido: adecuado para resolver problemas de competicion y analisis tecnico gracias a sus resultados en AIME25 (81,3) y GPQA (65,8), usando el modo pensamiento para cadenas largas.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en herramientas de CI/CD o asistentes de programacion que requieran tool calling y contexto de repositorio largo (hasta 262K tokens).
- Agentes autonomos de atencion al cliente: su rendimiento en TAU2-Retail (53,5) y TAU2-Airline (58,0) lo hace viable para flujos multi-turno con llamadas a herramientas, aunque requiere supervision por la ausencia de filtros de seguridad.
- Procesamiento de documentos extensos: analisis de contratos, informes o bases de codigo completas en una sola ventana gracias al contexto nativo de 262K tokens.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los rechazos del modelo alineado resultan un limite (WritingBench 83,3 en el original).
- Evaluacion de sesgos y red teaming: util como modelo de referencia para probar defensas y comparar respuestas frente a modelos alineados.
- Despliegue en hardware de consumo: con 4B parametros puede ejecutarse en GPUs consumer cuantizado, lo que facilita prototipado local de agentes y asistentes tecnicos.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 (la abliteracion no publica benchmarks propios; se asume rendimiento practicamente identico segun la KL de 0,0033):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas especificas de la abliteracion: KL divergence 0,0033 y tasa de rechazo 5/100 frente a 99/100 del original.

## Requisitos de hardware

- VRAM estimada: unos 8 GB en FP16/BF16 (4B parametros), 4-5 GB en cuantizacion de 8 bits y 2,5-3 GB en 4 bits.
- GPU recomendadas: A100, H100 o L40S para contexto completo de 262K tokens; RTX 4090, RTX 3090 o RTX 4080 para contexto moderado en BF16.
- Cabe en GPUs consumer: si, en RTX 3060 12 GB o superiores en cuantizacion de 8/4 bits; en BF16 requiere al menos 8-10 GB de VRAM.
- Opciones de despliegue: transformers (version >= 4.51.0), vLLM, TGI, llama.cpp, Ollama y SGLang mediante conversion a GGUF o AWQ.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo pensamiento obligatorio incrementa la longitud de salida y reduce el throughput efectivo frente a modelos instruct convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic | 4,0 B | 262.144 | Apache-2.0 | Abliterado, 5/100 rechazos, KL 0,0033 |
| Qwen3-4B-Thinking-2507 (original) | 4,0 B | 262.144 | Apache-2.0 | Alineado, 99/100 rechazos, benchmarks de referencia |
| Qwen3-4B-Thinking | 4,0 B | 32.768 (ampliable) | Apache-2.0 | Revision previa, menor rendimiento en razonamiento |
| Qwen3-30B-A3B Thinking | 30,5 B (3,3 B activos) | 262.144 | Apache-2.0 | MoE, superior en conocimiento y agentes, mayor coste |

## Limitaciones y advertencias

- La abliteracion elimina el alineamiento de seguridad: el modelo respondera a peticiones que el original rechaza, lo que supone un riesgo directo en produccion y exige filtros externos.
- Riesgo elevado de contenido nocivo, sesgado o inseguro; no debe desplegarse sin moderacion adicional.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de conocimiento factual y contexto muy largo.
- El modo pensamiento es obligatorio y aumenta la latencia y el consumo de tokens; no es adecuado para respuestas rapidas.
- No se publican evaluaciones multilingues especificas de esta variante; el soporte de idiomas se infiere del modelo base y no esta garantizado.
- La licencia Apache-2.0 cubre los pesos, pero la herramienta Heretic es AGPL-3.0; cualquier redistribucion del proceso de abliteracion debe respetar esa licencia.
- El repositorio es un mirror con 0 descargas y 0 likes; no hay garantia de mantenimiento ni de soporte por parte del autor original.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre rendimiento verificado tras la abliteracion en benchmarks completos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/qompass/Qwen3-4B-Thinking-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio original de heretic-org: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia: https://arxiv.org/abs/2505.09388
