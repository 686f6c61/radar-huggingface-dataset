# wakamex/redreed-distilroberta-gguf

## Resumen
`wakamex/redreed-distilroberta-gguf` es un modelo de lenguaje pequeno (DistilRoBERTa afinado, 82 M de parametros del backbone) publicado el 23 de diciembre de 2026 bajo licencia Apache 2.0. Su unica tarea es desambiguar la pronunciacion del verbo y sustantivo ingles "read" (presente /riːd/ frente a pasado /rɛd/), una de las formas homografas mas problematicas para los sistemas de sintesis de voz en ingles. El modelo forma parte del proyecto [redreed](https://github.com/wakamex/redreed), un corrector de pronunciacion que combina reglas gramaticales con un clasificador neuronal.

Tecnicamente es un clasificador de relleno (fill-mask) utilizado como puntuador: en lugar de predecir "read", redreed enmascara la palabra y compara la verosimilitud de la forma base ("write") frente a la forma pasada ("wrote") en 53 verbos distintos, lo que permite inferir si el "read" original es presente o pasado. Se distribuye en dos formatos: `model.safetensors` en 16 bits y un archivo GGUF cuantizado a 4 bits (Q4_0) de aproximadamente 48 MB.

Su relevancia es de nicho pero concreta: demuestra como un modelo de 82 M de parametros cuantizado a 4 bits puede sustituir a un heurista de reglas para un problema gramatical puntual, con mejoras medibles de 0,9 a 1,2 puntos porcentuales sobre frases reales de agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilRoBERTa (base: `distilbert/distilroberta-base`), reentrenado como clasificador de fill-mask |
| Parametros totales | 82,1 M (backbone DistilRoBERTa; parametros de la cabeza no detallados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (contexto nativo de RoBERTa/DistilRoBERTa) |
| Tipos de cuantizacion | Q4_0 en GGUF; safetensors en 16 bits (float16/bfloat16 no especificado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`redreed-distilroberta-Q4_0.gguf`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
El backbone es `distilbert/distilroberta-base`, un transformer encoder de 6 capas y 82 M de parametros obtenido por destilacion de RoBERTa. Sobre el se aplica un proceso de entrenamiento adicional (finetuning) para una unica tarea de relleno de huecos: en cada frase se oculta la palabra "read" y como cabezas de comparacion se calcula la probabilidad de las formas base y pasada de 53 verbos ingleses (por ejemplo "write" frente a "wrote"). Si las formas pasadas puntuan mas, el modelo responde que "read" es pasado (/rɛd/); si puntuan las bases, es presente (/riːd/).

El entrenamiento se realizo sobre 1,2 millones de ejemplos en ingles en tres bloques: (1) frases donde se oculta un verbo distinto de "read" y la forma escrita original es la etiqueta de referencia; (2) frases con un "read" real etiquetado automaticamente por `FacebookAI/roberta-large` entrenado con el mismo esquema; (3) 1.280 frases con "read" real etiquetadas por Claude Opus 5.6, seleccionadas precisamente donde una version inicial del modelo y las reglas de redreed discrepaban. El dataset proviene de colecciones publicas, principalmente trazas de agentes de codigo (varios conjuntos SWE-bench, SWE-chat, trazas de Claude Code, etc.) mas C4 de AllenAI. No se menciona RLHF ni DPO. Un detalle tecnico relevante es que los pesos se redondearon a 4 bits en cada paso del entrenamiento (entrenamiento con cuantizacion o QAT), de modo que el desempeño medido corresponde al modelo cuantizado y no a una version en precision completa.

## Capacidades
- Clasificacion de la forma verbal ("read" presente frente a "read" pasado) en ingles, mediante puntuacion de mascaras fill-mask.
- Inferencia local con la CLI `redreed` y con el archivo GGUF cuantizado a 4 bits.
- Integracion con un sistema de reglas gramaticales de respaldo: el modelo solo responde cuando tiene certeza; en caso contrario, redreed usa sus reglas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene modo de razonamiento (thinking), vision ni audio.
- Capacidades multilingues: solo ingles.
- Uso principal: preprocesado lingüistico para pipelines de text-to-speech.

## Casos de uso
- **Sintesis de voz para textos en ingles**: antes de enviar una frase a un TTS, redreed usa el modelo para decidir si cada "read" se pronuncia /riːd/ o /rɛd/, y pasa la frase anotada al sintetizador. El modelo es adecuado porque su unica tarea es exactamente esa desambiguacion y su tamano (48 MB en GGUF) permite ejecutarlo en CPU.
- **Lectura de documentacion tecnica y articulos**: el modelo destaca en frases de agentes de codigo (99,1 % de acierto sobre 6.573 frases de trazas new), por lo que es util para narradores de documentacion, repositorios o logs de conversaciones con asistentes.
- **Accesibilidad para lectores de pantalla**: integrar redreed en un lector de pantalla para evitar errores de pronunciacion en correos, notas o documentos en ingles; la cuantizacion Q4_0 permite empaquetarlo dentro de aplicaciones de escritorio.
- **Generacion de audio para e-learning**: en plataformas de cursos en ingles, anotar textos de ejercicios y transcripciones para que el TTS lea correctamente formas verbales homografas, reduciendo errores de naturalidad en contenido grabado o generado en lote.
- **Preprocesado en batch de corpus**: el modelo puede ejecutarse en pipelines de procesamiento de texto (por ejemplo, anonimizar, etiquetar o preparar audiolibros) usando la CLI redreed sobre ficheros de texto; su bajo coste computacional permite procesar miles de frases por minuto en una maquina sin GPU.
- **Evaluacion de modelos guiados por reglas**: investigadores pueden usar el modelo como referencia para estudiar como un clasificador neuronal pequeno (82 M de parametros) complementa reglas gramaticales en tareas de pronunciacion; el repositorio incluye los conjuntos y scripts para reproducirlo.
- **Investigacion de cuantizacion con entrenamiento a 4 bits**: el proceso de redondeo a 4 bits en cada paso de entrenamiento es un ejemplo practico de QAT que puede servir como referencia para otros modelos pequenos destinados a despliegue en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica, sin embargo, tasas de acierto sobre la tarea especifica de desambiguacion del primer "read" de cada frase:

| Conjunto de frases | Solo reglas | Modelo base sin entrenar | Modelo entrenado |
|---|---|---|---|
| Respuestas recientes de agentes de codigo (6.573) | 95,7 % | 98,3 % | 99,1 % |
| Respuestas antiguas de agentes de codigo (400) | 90,0 % | 94,0 % | 92,0 % |
| Verbos sustituidos por "read" (7.751) | 84,7 % | 90,9 % | 91,4 % |
| Frases cotidianas de Tatoeba (602) | 90,7 % | 95,2 % | 95,5 % |
| Frases de Wikipedia (125) | 94,4 % | 93,6 % | 96,0 % |

En respuestas recientes el entrenamiento corrige 88 errores y empeora 32, con una ganancia de 0,9 puntos (intervalo del 95 % entre 0,4 y 1,2). En las 400 frases antiguas corrige 6 y empeora 14. Las etiquetas de referencia fueron generadas por Claude Opus 5.6.

## Requisitos de hardware
- **VRAM estimada**: al tratarse de un modelo de 82 M de parametros, la inferencia cabe holgadamente en memoria. En Q4_0 el peso del archivo es 48,18 MB; en 16 bits estaría en torno a 328 MB. El modelo puede ejecutarse en CPU sin cuantizar o cuantizado.
- **GPU recomendadas**: funciona en cualquier GPU consumer (integrada o dedicada) y en portatiles sin GPU discreta; no requiere A100, H100 ni RTX 4090.
- **Cabe en GPU consumer**: si, en cualquiera, desde integradas hasta RTX y GPUs de gama baja.
- **Opciones de despliegue**: la CLI `redreed` con el archivo GGUF (formato ggml Q4_0); el autor indica que el GGUF solo se ha probado con redreed. El modelo safetensors puede cargarse con `transformers` (pipeline `fill-mask`). No se documentan soportes especificos para vLLM, Ollama, llama.cpp como servidor ni TGI aunque, al ser GGUF, algunas de esas herramientas podrian cargarlo.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| wakamex/redreed-distilroberta-gguf | 82 M (backbone) | 512 tokens | Desambiguacion de "read" (fill-mask) | Apache 2.0 | GGUF Q4_0, safetensors |
| distilbert/distilroberta-base | 82 M | 512 tokens | Modelo base generalista de embeddings/fill-mask | Apache 2.0 | safetensors |
| FacebookAI/roberta-large | 355 M | 512 tokens | Modelo base generalista | MIT | safetensors |

No se conocen modelos publicos comparables especificos para desambiguacion de homografos verbales en ingles, por lo que la comparativa se limita a los modelos base y al backbone subyacente. `redreed-distilroberta-gguf` es una version afinada y cuantizada de DistilRoBERTa, por lo que no es directamente intercambiable con el base para tareas generales. El modelo base tambien es el primer punto de referencia interno: sin el reentrenamiento especifico, el acierto pasa de 98,3 % a 99,1 % en respuestas recientes de agentes de codigo, pero baja de 94,0 % a 92,0 % en las antiguas.

## Limitaciones y advertencias
- **Alcance muy limitado**: el modelo solo esta entrenado para distinguir la pronunciacion de "read"; no es un modelo generativo ni un traductor.
- **Solo ingles**: no se ha entrenado con otros idiomas, por lo que no debe usarse para otras lenguas ni para variantes regionales de pronunciacion.
- **Contexto de 512 tokens**: las frases largas pueden exceder la ventana y perder informacion; en la model card se evalua frase a frase.
- **Regresion en textos antiguos**: en el conjunto de 400 frases antiguas de agentes de codigo el modelo entrenado cae de 94,0 % a 92,0 % respecto al base sin entrenar; el autor documenta el dato.
- **Riesgo de alucinacion**: al ser un clasificador de fill-mask no genera texto libre; no obstante, puede asignar puntuaciones poco fiables a construcciones gramaticales raras, en cuyo caso redreed recurre a sus reglas. La comparacion de formas verbales asume que las etiquetas de referencia (generadas por RoBERTa large y Claude Opus 5.6) son fiables; en los conjuntos ambiguos la etiqueta puede estar mal.
- **Licencias del dataset**: las trazas de agentes de codigo provienen de conjuntos con licencias mixtas (CC BY 4.0, MIT, ODC-By 1.0 y otras). Aunque el modelo se distribuye como Apache 2.0, en escenarios comerciales conviene revisar las condiciones de los datasets de origen; los datos de C4 (AllenAI) tambien tienen sus propias condiciones.
- **Pruebas limitadas**: el GGUF solo se ha probado con redreed; no hay garantia de compatibilidad con otras herramientas de inferencia GGUF.
- **Sin garantia de generalizacion**: el entrenamiento se ha hecho mayoritariamente con frases de trazas de agentes de codigo; el rendimiento en generos como poesia, jerga o ingles antiguo puede ser peor que el medido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wakamex/redreed-distilroberta-gguf
- Repositorio redreed: https://github.com/wakamex/redreed
- Arquitectura de redreed y benchmark: https://github.com/wakamex/redreed#benchmarks
- Script de conversion a GGUF: https://github.com/wakamex/redreed/blob/main/tools/convert.py
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- `FacebookAI/roberta-large`: https://huggingface.co/FacebookAI/roberta-large
- Tatoeba: https://tatoeba.org/
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Datasets usados en el entrenamiento (seleccion): 
  - https://huggingface.co/datasets/AlinCiocan/fable-5-claude-code-traces
  - https://huggingface.co/datasets/cfahlgren1/SWE-chat
  - https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
  - https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
  - https://huggingface.co/datasets/allenai/c4
