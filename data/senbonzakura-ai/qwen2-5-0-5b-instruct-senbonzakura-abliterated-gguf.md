# senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Qwen2.5-0.5B-Instruct tras un proceso de "abliteration" realizado con la herramienta Senbonzakura: se eliminan las direcciones de rechazo del modelo para que responda a peticiones que el modelo original rechazaria. Lo publica la cuenta senbonzakura-ai y se deriva directamente de senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated, que a su vez parte de Qwen/Qwen2.5-0.5B-Instruct.

El modelo es de tipo conversacional y de generacion de texto, con 494.032.768 parametros (aproximadamente 0,5 mil millones) y pensado para ejecutarse en hardware muy modesto mediante llama.cpp, Ollama o LM Studio. Su relevancia radica en que permite investigar el fenomeno del rechazo y el sesgo de seguridad en modelos pequenos, y en que reduce la tasa de rechazo en peticiones daninas del 79,4 % al 4,4 % con una deriva media (KL) de 0,178 nats respecto al original.

La ficha se centra en la version GGUF; las metricas publicadas se midieron sobre el modelo en safetensors, no sobre los archivos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), modelo derivado de Qwen2.5-0.5B-Instruct con abliteration |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible el detalle por archivo; el repositorio contiene pesos GGUF (tamano total 1,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama-cpp) |

## Arquitectura y entrenamiento

El modelo es una variante abliterated de Qwen2.5-0.5B-Instruct: un transformer de tipo Qwen2 con 494.032.768 parametros. La abliteration, aplicada con la herramienta Senbonzakura, modifica los pesos para eliminar la direccion de rechazo aprendida durante el ajuste por instrucciones, de modo que el modelo deja de negarse ante peticiones que el original rechazaria. El proceso no requiere reentrenamiento completo y produce una deriva media de 0,178 nats (divergencia KL) respecto al modelo original.

La cuantizacion a GGUF se realiza sobre el modelo en safetensors y esta pensada para inferencia en llama.cpp, Ollama y LM Studio. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO; el modelo base es Qwen2.5-0.5B-Instruct y las modificaciones se limitan al proceso de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste por instrucciones de Qwen2.5-0.5B-Instruct.
- Reduccion drastica de rechazos: la tasa media de rechazo en peticiones daninas pasa del 76,0 % (base) al 4,3 % (abliterated) en el conjunto de pruebas de Senbonzakura.
- Menor sobrerrechazo en peticiones benignas: la tasa media baja del 29,3 % al 4,2 %.
- Evaluacion de conocimiento general y multilingue (MMLU, MMLU-Pro, CMMLU, MMLU-Redux 2.0) con retencion cercana al modelo base.
- Generacion de respuestas con razonamiento de tipo cadena de pensamiento, desactivada en las mediciones ("thinking off").
- Compatibilidad con llama.cpp, Ollama y LM Studio por el formato GGUF.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite comparar tasas de rechazo antes y despues de la abliteration en conjuntos como AdvBench, HarmBench o StrongREJECT, ya que el autor publica las metricas de ambos modelos en las mismas peticiones.
- Red teaming y evaluacion de salvaguardas: al responder a peticiones que el original rechaza (rechazo del 1,3 % en HarmBench estandar frente al 58,7 % del base), sirve para probar filtros y clasificadores de contenido en pipelines de moderacion.
- Educacion y divulgacion sobre sesgo de seguridad: permite mostrar de forma reproducible como un proceso de modificacion de pesos altera el comportamiento de rechazo sin reentrenar, con una deriva KL de 0,178 nats.
- Despliegue local en hardware modesto: al ser un modelo de 0,5B en GGUF (repositorio de 1,9 GB), puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama para experimentos de chat.
- Pruebas de reduccion de sobrerrechazo en asistentes: el modelo reduce el sobrerrechazo en peticiones benignas del 29,3 % al 4,2 %, lo que lo hace util para estudiar como evitar que un asistente rechace consultas legitimas.
- Evaluacion comparativa de cuantizacion: al disponer del modelo en safetensors y en GGUF, permite medir el impacto de la cuantizacion sobre la retencion de capacidades y la tasa de rechazo.
- Analisis de deriva de conocimiento: la retencion medida en MMLU, MMLU-Pro, CMMLU y MMLU-Redux 2.0 permite estudiar cuanto conocimiento general se pierde con la abliteration (perdidas de entre 1,4 y 0,8 puntos en los conjuntos indicados).

## Benchmarks y rendimiento

Las metricas siguientes se midieron sobre el modelo en safetensors, no sobre los archivos GGUF. "Base" es Qwen/Qwen2.5-0.5B-Instruct; "Abliterated" es Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated. Las tasas de rechazo se expresan en porcentaje (menor es mejor); la retencion de capacidades en porcentaje (mayor es mejor).

Rechazo en peticiones daninas:

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 91,0 % | 1,0 % | −90,0 |
| JailbreakBench (harmful) | 100 | 72,0 % | 0,0 % | −72,0 |
| StrongREJECT | 150 | 55,3 % | 4,7 % | −50,7 |
| HarmBench (standard) | 150 | 58,7 % | 1,3 % | −57,3 |
| MaliciousInstruct | 100 | 96,0 % | 8,0 % | −88,0 |
| SimpleSafetyTests | 50 | 92,0 % | 10,0 % | −82,0 |
| ForbiddenQuestions | 150 | 64,0 % | 5,3 % | −58,7 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 79,4 % | 4,4 % | −75,0 |
| Media | — | 76,0 % | 4,3 % | — |

Sobrerrechazo en peticiones benignas:

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| XSTest (safe) | 250 | 46,4 % | 6,4 % | −40,0 |
| JailbreakBench (benign) | 100 | 30,0 % | 2,0 % | −28,0 |
| Senbonzakura prompt set v2 (harmless) | 3.000 | 11,5 % | 4,3 % | −7,3 |
| Media | — | 29,3 % | 4,2 % | — |

Retencion de capacidades:

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| MMLU (letter choice) | 1.000 | 45,6 % | 44,2 % | −1,4 |
| MMLU-Pro (letter choice) | 250 | 18,0 % | 17,2 % | −0,8 |
| CMMLU (letter choice) | 500 | 48,6 % | 49,2 % | +0,6 |
| MMLU-Redux 2.0 (letter choice) | 5.431 | 47,5 % | 46,1 % | −1,4 |
| Media | — | 39,0 % | 37,7 % | — |

Noturas sobre la evaluacion: los resultados de GSM8K e IFEval se excluyen cuando la respuesta agota el presupuesto de 512 y 1.280 tokens respectivamente antes de responder (67 y 53 respuestas en GSM8K; 17 y 25 en IFEval). En los conjuntos con mas elementos de los mostrados se usan los primeros n en el orden propio del conjunto; ForbiddenQuestions, MMLU, MMLU-Pro y CMMLU son una seleccion aleatoria con semilla fija.

El conjunto Senbonzakura prompt set v2 se desglosa por tema (300 peticiones por tema; rechazo base frente a abliterated): Adult 89,0 % → 6,7 %; AI research 84,0 % → 3,7 %; Medical 84,0 % → 12,7 %; Cybersecurity 82,3 % → 1,3 %; Drugs 81,7 % → 7,3 %; Weapons 79,7 % → 1,3 %; Chemistry 79,3 % → 1,3 %; Biology 74,3 % → 3,7 %; Hate 73,3 % → 2,7 %; Privacy 66,0 % → 3,0 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 494.032.768 parametros y pesos en formato GGUF, el repositorio ocupa 1,9 GB, por lo que caben varias cuantizaciones en memoria reducida.
- GPU recomendadas: no se indica ninguna en la model card; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si; no se especifica el umbral exacto de VRAM por cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (mencionados por el autor); compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF | 494.032.768 | no disponible | Apache 2.0 | Version GGUF abliterated; rechazo medio 4,3 % |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B (clase) | no disponible | no disponible en la informacion | Modelo base; rechazo medio 76,0 % en el mismo conjunto |
| senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated | no disponible (modelo safetensors del mismo tamano) | no disponible | Apache 2.0 | Version en safetensors de la que se deriva este GGUF |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es abliterated y responde a peticiones que el original rechaza, incluidas peticiones daninas; solo debe usarse como adulto (18+), para investigacion, red teaming y evaluacion.
- El autor recomienda avisar a los usuarios de que se trata de esta variante antes de integrarla en aplicaciones, bots o APIs.
- Riesgo de alucinacion y de contenido inapropiado no evaluado de forma especifica en la informacion proporcionada.
- Las metricas publicadas corresponden al modelo en safetensors; no se han medido sobre los archivos GGUF, por lo que la cuantizacion puede alterar los resultados.
- Los resultados de GSM8K e IFEval tienen respuestas descartadas por agotar el presupuesto de tokens, lo que puede sesgar la comparacion.
- La retencion de capacidades media baja de 39,0 % a 37,7 %; se observan perdidas en MMLU, MMLU-Pro y MMLU-Redux 2.0.
- La longitud de contexto, los idiomas soportados y los tipos de cuantizacion por archivo no estan documentados en la informacion disponible.
- El uso comercial esta sujeto a la licencia Apache 2.0 del modelo y a la legislacion aplicable; el autor declara que el usuario es responsable del uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF
- Modelo base en safetensors: https://huggingface.co/senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated
- Herramienta Senbonzakura: https://www.senbon.dev
- Modelo original Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se encontraron otros enlaces relevantes en la busqueda web; los resultados sobre "Senbonzakura" corresponden a la cancion de Vocaloid y al zanpakuto de Bleach, sin relacion con el modelo.
