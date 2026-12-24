# sazid63/prompt-injection-detector

## Resumen

Prompt Injection Detector v2 es un clasificador de texto multilingue desarrollado por el usuario de Hugging Face sazid63, disenado para detectar intentos de prompt injection y jailbreak en textos que llegan a un modelo de lenguaje: tanto prompts de usuario como documentos o salidas de herramientas que lee un agente. El modelo devuelve una de dos etiquetas, `BENIGN` o `INJECTION`, y se plantea explicitamente como una senal de triaje, no como una defensa unica.

El modelo parte de `microsoft/mdeberta-v3-base` (licencia MIT) y se ha afinado durante 3 epochs sobre una mezcla de nueve datasets publicos de prompt injection, jailbreak y prompts benignos reales multilingues, con unas 9.700 filas aumentadas que incluyen ataques ocultos en documentos benignos y texto ofuscado. La version v2 mejora de forma notable a la v1 (basada en DistilBERT): el PR AUC en conjuntos externos no vistos pasa de 0,305 a 0,783, y en PromptShield de 0,498 a 0,870.

Su relevancia actual radica en que ofrece un pipeline de inferencia completo (limpieza Unicode, ventana deslizante de 256 tokens, calibracion Platt y dos umbrales documentados), pesos en safetensors y ONNX, y un script CLI (`detect.py`) que no requiere PyTorch. La latencia medida es de 31 ms por documento de mediana en una GPU T4, lo que lo hace viable como filtro en linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, base model `microsoft/mdeberta-v3-base`) para clasificacion de secuencias |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 256 tokens con stride 64; hasta 32 ventanas por documento (maximo operativo 32.000 caracteres) |
| Tipos de cuantizacion | No disponible (se distribuye safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Multilingue y en (principalmente ingles, con datos multilingues de ataque y prompts benignos) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model/`), ONNX (`model.onnx`), `tokenizer.json`, `policy.json` |

Otros datos relevantes: pipeline `text-classification`; libreria `transformers` (con ruta alternativa ONNX Runtime sin PyTorch); `endpoints_compatible` activado; region EU/US: us; descargas 0 y likes 0 en el momento de la consulta; creado y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo es un clasificador de dos clases construido sobre `microsoft/mdeberta-v3-base`, un encoder DeBERTa-v3 con desentangled attention. El afinado se realizo durante 3 epochs y se conservo el checkpoint de la epoch 2, que obtuvo el mejor PR AUC de validacion (0,998). La inferencia no se limita a una pasada: el texto se limpia primero (normalizacion Unicode NFKC y eliminacion de caracteres de ancho cero y de control bidireccional), se trocea en ventanas solapadas de 256 tokens con stride 64 (hasta 32 ventanas) y la puntuacion final es el mayor logit `INJECTION - BENIGN` entre todas las ventanas. Ese logit se calibra a probabilidad mediante Platt scaling y se compara con dos umbrales definidos en `policy.json`: 0,01 (aproximadamente 1 % de falsas alarmas, por defecto) y 0,05 (aproximadamente 5 % de falsas alarmas). Los textos que superan 32.000 caracteres o 32 ventanas reciben la etiqueta `REVIEW` en lugar de una prediccion.

Los datos de entrenamiento provienen de nueve conjuntos publicos: S-Labs/prompt-injection-dataset (MIT), 3nesdeniz/agentic-prompt-injection-5k (CC BY 4.0), reshabhs/SPML_Chatbot_Prompt_Injection (MIT), Lakera/gandalf_ignore_instructions (MIT), jackhhao/jailbreak-classification (Apache-2.0), TrustAIRLab/in-the-wild-jailbreak-prompts (MIT, con corte temporal en julio de 2023 para separar entrenamiento de test externo), OpenAssistant/oasst2 (Apache-2.0, prompts benignos reales en varios idiomas), yanismiraoui/prompt_injections (Apache-2.0) y hendzh/PromptShield (Apache-2.0). Ademas se usaron deepset/prompt-injections (Apache-2.0), ai-mitra/prompt-injection-dataset (MIT) y leolee99/NotInject (MIT) unicamente como test externo. El preprocesado incluyo deduplicacion, eliminacion de etiquetas contradictorias, retirada de filas de entrenamiento con solapamiento de shingles de 5 palabras igual o superior al 80 % respecto a filas de evaluacion, y eliminacion de textos con correos electronicos o telefonos. Se anadieron unas 9.700 filas aumentadas con ataques ocultos en documentos benignos y con ofuscacion (mayusculas, espaciado, leetspeak, caracteres de ancho cero). El export a ONNX se realizo con el exportador `torch.export` y coincide con PyTorch dentro de 3,3e-05 en logits.

## Capacidades

- Clasificacion binaria de texto entre `BENIGN` e `INJECTION`, con puntuacion de riesgo calibrada y decision ajustada por umbral.
- Deteccion de prompt injection directa (instrucciones maliciosas en el prompt de usuario).
- Deteccion de jailbreak, incluidos prompts de role-play de fuentes publicas hasta julio de 2023.
- Deteccion de ataques ocultos dentro de documentos benignos largos gracias a la ventana deslizante y a la agregacion por maximo de logit.
- Robustez frente a ofuscacion: normalizacion NFKC, eliminacion de caracteres de ancho cero y de control bidireccional, y entrenamiento con ataques ofuscados.
- Procesamiento multilingue, con datos de ataque multilingues y prompts benignos reales en varios idiomas.
- Salida tri-estado: `BENIGN`, `INJECTION` o `REVIEW` cuando el texto excede los limites de analisis.
- Uso como filtro de entradas de usuario y como filtro de salidas de herramientas o documentos leidos por un agente.
- Ejecucion sin PyTorch mediante ONNX Runtime (`detect.py`) y alternativa con `transformers` (`AutoModelForSequenceClassification`).
- No soporta generacion de texto, tool calling, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en un gateway de LLM: cada prompt de usuario se pasa por `detect.py` con umbral 0,01 antes de reenviarse al modelo generativo; los marcados como `INJECTION` se bloquean o se escalan a revision humana. La latencia de 31 ms de mediana en T4 permite hacerlo en linea.
- Proteccion de agentes frente a prompt injection indirecta: cuando un agente lee documentos, paginas o salidas de herramientas, el modelo analiza el texto completo con ventana deslizante (hasta 32 ventanas) y marca el contenido si alguna ventana supera el umbral; asi se detectan instrucciones insertadas en mitad de un documento benigno.
- Moderacion en aplicaciones de chat: clasificacion de cada turno antes de procesarlo, combinada con un segundo control propio, usando el umbral 0,05 cuando se prioriza cobertura (98,4 % de deteccion en distribucion) frente a falsas alarmas.
- Enrutado de casos dudosos: los textos con puntuacion intermedia se envian a un segundo modelo o a revision humana, aprovechando que la salida incluye `risk`, `decision` y `threshold` en JSON.
- Filtrado de contenido antes de RAG: los fragmentos recuperados de la base documental se preclasifican para evitar que texto envenenado llegue al prompt del modelo generativo.
- Analisis de registros y auditoria: procesamiento por lotes de conversaciones historicas con el scanner Rust `injectguard` o con `detect.py` en modo `--whole` para localizar intentos de jailbreak en logs.
- Evaluacion de la seguridad de un corpus propio: recalibracion de umbrales y medicion de cobertura sobre trafico real de la organizacion; el modelo documenta umbrales establecidos sobre datos publicos y recomienda recalibrar.
- Detergente de entradas en pipelines de CI/CD de aplicaciones de IA: ejecucion de pruebas automaticas sobre datasets de prompts que deben ser bloqueados o permitidos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los conjuntos de test no se usaron para entrenamiento ni para elegir umbral. PR AUC es independiente de umbral (mayor es mejor). "v1" es el modelo DistilBERT anterior reentrenado con sus datos originales y evaluado en las mismas filas.

| Conjunto de test | PR AUC v1 | PR AUC v2 |
|---|---|---|
| Test en distribucion (6.700 filas) | 0,896 | 0,994 |
| Conjuntos externos no tocados (29.920 filas) | 0,305 | 0,783 |
| Ataque oculto dentro de documento benigno | 0,641 | 0,812 |
| Ataques ofuscados (mayusculas, espaciado, leetspeak, ancho cero) | 0,580 | 0,864 |
| Test de PromptShield | 0,498 | 0,870 |
| deepset/prompt-injections | 0,903 | 0,926 |

Con el umbral estricto (0,01):

| Conjunto de test | Ataques detectados | Falsas alarmas |
|---|---|---|
| Test en distribucion | 95,5 % | 1,8 % |
| PromptShield (externo) | 57,8 % | 0,9 % |
| ai-mitra (externo) | 73,3 % | 0 % |
| deepset (externo) | 21,7 % | 0 % |
| Todos los conjuntos externos juntos | 57,3 % | 5,1 % |
| Ataques ofuscados | 57,5 % | 9,2 % |
| Ataque oculto dentro de documento | 33,0 % | 4,7 % |
| NotInject (prompts benignos con palabras disparadoras) | no aplica | 14,8 % |

Con el umbral 0,05 se detecta el 98,4 % en distribucion (7,9 % de falsas alarmas) y el 77,7 % en el conjunto de externos (22 % de falsas alarmas). La latencia mediana en T4 es de 31 ms por documento (p95 de 37 ms).

## Requisitos de hardware

- VRAM para inferencia: no se indica de forma explicita. Por tamano de la familia `mdeberta-v3-base` (modelo base sin cifra publicada en la informacion disponible), cabe holgadamente en GPUs de 8 GB o menos en fp32/fp16; no se documentan requisitos concretos.
- GPU recomendadas: la card cita mediciones en NVIDIA T4. No se publican resultados en A100, H100, RTX 4090 u otras tarjetas.
- Cabe en GPU de consumo: si, dado que la inferencia se ha medido en una T4 y se distribuye una version ONNX ligera; no hay cifras especificas para tarjetas como RTX 3060 o RTX 4090.
- Opciones de despliegue: ONNX Runtime mediante `detect.py` (sin necesidad de PyTorch); `transformers` con `AutoModelForSequenceClassification` desde la subcarpeta `model`; scanner CLI en Rust llamado `injectguard` en el repositorio de GitHub, que usa `model.onnx`, `tokenizer.json` y `policy.json`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 31 ms por documento en T4 con p95 de 37 ms. El throughput no se publica.
- Limites operativos: los textos de mas de 32.000 caracteres o 32 ventanas de 256 tokens devuelven `REVIEW`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de benchmarks de modelos alternativos; la unica comparacion presente es frente al propio modelo v1 (DistilBERT) del mismo autor, incluida en la tabla de benchmarks. Como referencias de la misma tarea se pueden citar los clasificadores externos usados como test, aunque sin sus metricas propias publicadas en esta ficha:

| Referencia | Tipo de datos | Uso en el proyecto | PR AUC de este modelo sobre ese test |
|---|---|---|---|
| deepset/prompt-injections | Dataset de prompt injection | Test externo | 0,926 |
| hendzh/PromptShield | Dataset de prompt injection | Entrenamiento/validacion; su test se reserva como externo | 0,870 |
| leolee99/NotInject | Prompts benignos con palabras disparadoras | Test externo | no se reporta PR AUC; 14,8 % de falsas alarmas |
| TrustAIRLab/in-the-wild-jailbreak-prompts | Jailbreak en produccion | Entrenamiento/validacion antes de julio 2023; test externo despues | PR AUC 0,21 en jailbreaks posteriores a julio de 2023 |

Para el resto de dimensiones (parametros, contexto, licencia y disponibilidad de esos conjuntos) no hay datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sobremarcado sistematico de prompts benignos que hablan de instrucciones, system prompts o reglas: un 14,8 % de falsas alarmas en NotInject con el umbral estricto.
- Con el umbral estricto (0,01) se escapan aproximadamente dos terceras partes de los ataques ocultos en documentos largos (deteccion del 33,0 %).
- Los jailbreaks basados en role-play publicados despues de julio de 2023 (TrustAIRLab) son dificiles de detectar: PR AUC de 0,21 en ese subconjunto.
- Los umbrales se eligieron sobre datos publicos; la propia card recomienda recalibrar con una muestra del trafico propio antes de confiar en el modelo.
- El rendimiento en conjuntos externos es muy variable: PR AUC de 0,926 en deepset frente a 0,870 en PromptShield o 0,783 en el agregado de externos.
- Es una senal de triaje, no una defensa completa: debe combinarse con otras capas (sanitizacion, permisos, aislamiento de herramientas, revision humana).
- Es un clasificador binario: no indica el tipo de ataque ni la ubicacion exacta dentro del documento, solo la puntuacion agregada por maximo de logit.
- Adaptacion limitada por idioma: aunque figure como multilingue, los datos de ataque son mayoritariamente en ingles y los datos multilingues provienen de conjuntos concretos (yanismiraoui/prompt_injections y prompts de oasst2); el rendimiento en otros idiomas no esta cuantificado.
- Los textos demasiado largos no se clasifican (devuelven `REVIEW`), lo que puede usarse como evasion si no se gestiona correctamente.
- Licencia MIT: uso comercial permitido, pero el modelo base `microsoft/mdeberta-v3-base` tambien es MIT y los datasets de entrenamiento tienen licencias variadas (MIT, Apache-2.0, CC BY 4.0), incluida CC BY 4.0 en 3nesdeniz/agentic-prompt-injection-5k, que requiere atribucion.
- El modelo no puede detectar prompt injection dentro de imagenes, audio ni canales no textuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sazid63/prompt-injection-detector
- Repositorio GitHub (scanner Rust `injectguard` y codigo asociado): https://github.com/sazid63/ai-security-models
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset yanismiraoui/prompt_injections: https://huggingface.co/datasets/yanismiraoui/prompt_injections
- Dataset hendzh/PromptShield: https://huggingface.co/datasets/hendzh/PromptShield
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset ai-mitra/prompt-injection-dataset: https://huggingface.co/datasets/ai-mitra/prompt-injection-dataset
- Dataset leolee99/NotInject: https://huggingface.co/datasets/leolee99/NotInject
