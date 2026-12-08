# NoxNotreve/S5-nano-GDPR-LGPD-ONNX-genai-int4-S1S2

## Resumen

S5-nano GDPR + LGPD es un especialista de clasificación de texto construido sobre el modelo base maritaca-ai/S5-nano (Maritaca AI, licencia Apache-2.0) y adaptado por NoxNotreve para responder preguntas de transparencia sobre políticas de privacidad. Dada una cláusula y un requisito de transparencia (por ejemplo, si se mencionan los destinatarios de los datos), el modelo emite una decisión tipada Yes/No (Sim/Não en portugués) en un único forward pass, acompañada de una probabilidad y un margen de confianza. Está distribuido como grafo ONNX int4 para onnxruntime-genai 0.19 y se ejecuta íntegramente en el navegador mediante WebGPU con la librería s1s2.

La propuesta técnica es un esquema de dos sistemas: un "sistema 1" rápido que produce la decisión tipada mediante una cabeza de clasificación (pointer head) y un "sistema 2" generativo que solo se invoca cuando el margen de la decisión cae por debajo de un umbral calibrado. Ambos comparten el mismo prefill, de modo que la escalada no requiere reprocesar la entrada. El modelo cubre GDPR en inglés y LGPD en portugués, con transferencia zero-shot a CCPA.

El interés práctico reside en su tamaño reducido (repo de 2,5 GB, descarga int4 de 2,44 GB), su ejecución local sin servidor y su enfoque de decisión verificable con registros de fidelidad frente a los pesos fp32. La licencia es GPL-3.0, heredada de los datos de entrenamiento GDPR-Transparency-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base S5-nano (arquitectura con capas GatedDeltaNet, segun la model card) con cabeza de clasificacion tipo pointer head; exportado a ONNX para onnxruntime-genai 0.19 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (build publicado); existen variantes fp32 y bf16 del especialista en PyTorch |
| Idiomas soportados | en (GDPR), pt (LGPD); transferencia zero-shot a CCPA en ingles |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime-genai), con manifiestos JSON (`manifest.en.json`, `manifest.pt.json`) |

## Arquitectura y entrenamiento

El modelo parte de maritaca-ai/S5-nano, un modelo base de Maritaca AI con capas GatedDeltaNet (la model card indica que WebGPU es el unico backend con kernel para esas capas, sin soporte CPU). Sobre el se anade una cabeza de clasificacion (pointer head) entrenada con la receta de Kev para resolver una tarea de eleccion binaria tipada: el modelo lee un pasaje y una instruccion de transparencia y selecciona exactamente una de las palabras de opcion definidas en el manifiesto ("Yes"/"No" en ingles, "Sim"/"Não" en portugues). El entrenamiento se realizo sobre politicas de privacidad GDPR en ingles, politicas LGPD en portugues y datos sinteticos Kev (legacy_policy y composicionales).

La variante principal documentada usa 2 epocas con la regla de learning rate de Kev y merge en fp32; existe una variante alternativa "joint" con 1 epoca y merge en bf16, con rendimiento inferior. La innovacion destacable es el esquema dual system-1/system-2 con puerta por margen: la decision tipada se obtiene en un solo forward pass y, si el margen queda por debajo de un umbral calibrado sobre datos etiquetados propios, se lanza una generacion desde el mismo prefill para obtener justificacion textual, conservando la respuesta tipada original.

## Capacidades

- Clasificacion binaria tipada de requisitos de transparencia en politicas de privacidad (GDPR en ingles, LGPD en portugues).
- Salida estructurada con opcion elegida, probabilidad y margen de confianza por pregunta.
- Multiples preguntas por pasaje en una sola llamada (`decide` con lista de `questions`).
- Generacion de texto condicionada al mismo prefill para justificar o citar la evidencia (sistema 2).
- Escalada condicional por umbral de margen (`escalate`), calibrable con datos propios mediante `thresholdFromQuantile`.
- Ejecucion en navegador con WebGPU mediante la libreria s1s2, sin backend de servidor.
- Transferencia zero-shot a CCPA (ingles), sin entrenamiento especifico en ese corpus.
- Soporte de etiquetas think en el pipeline de generacion conversacional, segun los tags del repositorio.
- No soporta tool calling ni function calling segun la informacion disponible; no se documentan capacidades de vision ni audio.

## Casos de uso

- Auditoria de politicas de privacidad a escala: procesar lotes de clausulas y comprobar si abordan requisitos concretos de transparencia (destinatarios, finalidades, plazos de conservacion), obteniendo una decision tipada y un margen para priorizar revision humana.
- Revision de cumplimiento GDPR en ingles: integrar el modelo en un pipeline de analisis de politicas de sitios web para detectar clausulas que abordan los requisitos exigidos por el articulo 13, con escalada a generacion para extraer la frase probatoria.
- Revision de LGPD en portugues: mismo flujo sobre politicas de organizaciones brasilenas, usando el manifiesto `manifest.pt.json` y las opciones "Sim"/"Não".
- Triaje previo a revision legal: usar el margen de confianza para separar decisiones claras de las dudosas y dirigir solo estas ultimas a un revisor humano, reduciendo el coste de revision manual.
- Demostraciones y herramientas educativas en el navegador: desplegar un analizador de politicas de privacidad que funcione localmente en Chrome con WebGPU, sin enviar textos a un servidor, lo que encaja con el propio dominio de privacidad de la herramienta.
- Evaluacion de transferencia a CCPA: usar el modelo como linea base zero-shot para politicas de California y comparar su balanced accuracy (82,9 % en fp32) con la de un modelo ajustado especificamente.
- Investigacion sobre sistemas duales: emplear el par sistema 1/sistema 2 y la puerta por margen como banco de pruebas para estudiar cuando merece la pena escalar de una decision tipada a una generacion justificativa.

## Benchmarks y rendimiento

Resultados publicados en la model card. La primera tabla corresponde a los pesos fp32 de PyTorch de la variante fiel a Kev (2 epocas, merge fp32) sobre el conjunto de test reservado; la segunda, al build int4 medido en navegador (Chrome WebGPU, Mac M2 Pro), con caracter preliminar sobre el split de desarrollo.

| Conjunto | fp32 PyTorch, balanced accuracy (%) | int4 navegador, balanced accuracy (%) |
|---|---|---|
| GDPR (ingles), n = 558 | 89,4 | 90,4 (desarrollo) |
| LGPD (portugues), n = 802 | 83,4 | 87,3 (desarrollo) |
| CCPA (ingles, zero-shot), n = 420 | 82,9 | 82,4 (desarrollo) |

El build int4 "joint" medido en navegador sobre el test reservado obtiene GDPR 87,8 / LGPD 80,8 / CCPA 81,9. La variante joint en bf16 obtiene GDPR 87,1 / LGPD 80,5 / CCPA 81,2 frente a 89,4 / 83,4 / 82,9 de la variante principal. Las decisiones que difieren de los pesos fp32 en el build int4 son del 3,1 % (GDPR), 2,2 % (LGPD) y 2,6 % (CCPA).

Registros de fidelidad: sobre 1.112 preguntas de desarrollo de GDPR y LGPD en Chrome con WebGPU, la decision coincide con el modelo fp32 de PyTorch en el 97,4 % de los casos con lectura por cabeza (intervalo del 95 %: 96,3 a 98,2) y en el 97,4 % con lectura por logits.

## Requisitos de hardware

- Descarga del build int4: 2,44 GB; tamano del repositorio: 2,5 GB.
- Inferencia exclusivamente en WebGPU: la model card indica que no hay kernel CPU para las capas GatedDeltaNet del modelo.
- Verificado en Chrome WebGPU sobre Apple M2 Pro; no se documentan otras GPU.
- No se dispone de estimaciones de VRAM para GPU de escritorio ni de cifras de latencia o throughput mas alla de la viabilidad en navegador.
- Opciones de despliegue documentadas: libreria s1s2 (`@s1s2/web`) con onnxruntime-genai 0.19. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Para uso fuera del navegador, la model card remite al adaptador PyTorch y las cabezas en eduardoworrel/S5-nano-GDPR-LGPD-LoRA.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de la misma categoria en la informacion proporcionada. Como referencia interna, la model card compara las propias variantes del especialista:

| Variante | Licencia | Formato | GDPR (%) | LGPD (%) | CCPA (%) |
|---|---|---|---|---|---|
| Kev-faithful fp32 (2 epocas) | GPL-3.0 | PyTorch | 89,4 | 83,4 | 82,9 |
| int4 navegador (desarrollo, preliminar) | GPL-3.0 | ONNX int4 | 90,4 | 87,3 | 82,4 |
| int4 joint (test reservado) | GPL-3.0 | ONNX int4 | 87,8 | 80,8 | 81,9 |
| joint bf16 (1 epoca) | GPL-3.0 | PyTorch bf16 | 87,1 | 80,5 | 81,2 |

## Limitaciones y advertencias

- El modelo indica si un pasaje aborda un requisito de transparencia, no si una politica cumple la normativa; no constituye asesoramiento legal.
- Entrenado solo con politicas GDPR (ingles) y LGPD (portugues); CCPA nunca se entrena y su rendimiento es de transferencia zero-shot.
- Las palabras de opcion estan fijadas por el manifiesto ("Yes"/"No", "Sim"/"Não"); traducciones u otras palabras cambian el prompt leido por la cabeza y no funcionan.
- Ejecucion limitada a WebGPU por la ausencia de kernel CPU para las capas GatedDeltaNet.
- Los resultados del build int4 en navegador son preliminares y medidos sobre el split de desarrollo, no sobre test.
- Los registros de fidelidad se calcularon solo sobre elementos de desarrollo, sin test.
- Licencia GPL-3.0 por los datos GDPR-Transparency-200: restringe el uso comercial que no cumpla las condiciones de la GPL; hay que conservar las atribuciones de Claudinha (CC BY 4.0), Kev y el modelo base (Apache-2.0).
- No se documentan sesgos especificos, riesgos de alucinacion en la fase generativa ni limites de contexto; no disponible.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoxNotreve/S5-nano-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/S5-nano-GDPR-LGPD-LoRA
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- Datos GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Receta Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
