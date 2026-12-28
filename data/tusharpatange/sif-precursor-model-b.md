# TusharPatange/sif-precursor-model-b

## Resumen

SIF precursor model B es un clasificador de texto multi-etiqueta de tipo DistilBERT, afinado por TusharPatange a partir de distilbert-base-uncased (Apache-2.0), con 66.960.393 parámetros. Forma parte del SIF Precursor Detection Engine presentado al Smart India Hackathon 2026 (SIH26165), y su tarea es asignar a cada narrativa de accidente las 9 IOGP Life-Saving Rules aplicables, como componente de un sistema de detección de precursores de incidentes con consecuencias graves (SIF).

Se trata de un modelo pequeño y ligero, el repo ocupa 0,3 GB, con pesos en safetensors, entrenado con etiquetas de tipo "silver" generadas por reglas de palabras clave sobre resúmenes públicos de investigaciones de accidentes de OSHA (EE. UU.). El autor es explícito sobre el rendimiento: por sí solo no supera a las reglas de palabras clave (micro F1 en conjunto gold de 0,555 frente a 0,606), pero combinado con ellas alcanza 0,615.

Su relevancia en el ecosistema open source es acotada pero útil como ejemplo reproducible de un pipeline de clasificación multietiqueta sobre un encoder compacto, de código abierto y desplegable en CPU. No es una herramienta lista para decisiones reales de seguridad, tal y como advierte la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder), fine-tuning para clasificación de texto multi-etiqueta |
| Parametros totales | 66.960.393 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base distilbert-base-uncased: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, un transformer encoder destilado con 6 capas, dimensión oculta de 768, 12 cabezas de atención y aproximadamente 66,9 millones de parámetros. Sobre esa base se ha añadido una cabeza de clasificación multi-etiqueta para las 9 IOGP Life-Saving Rules. No se documenta en la información disponible si se congelaron capas inferiores ni qué hiperparámetros de fine-tuning se usaron.

Los datos de entrenamiento son resúmenes públicos de investigaciones de accidentes de OSHA (EE. UU.), con narraciones de accidente y registros de lesiones. Las etiquetas de regla se generaron de forma automática mediante reglas de palabras clave (etiquetado "silver"), y las etiquetas SIF se derivaron del desenlace: un informe se marca como SIF si hubo fallecimiento u hospitalización. Antes del entrenamiento se eliminaron las frases que declaraban explícitamente el desenlace, aunque persiste una señal de fuga residual detectada por el autor ("fractur..." aparece en aproximadamente el 9 % de los informes SIF y el 5 % de los no SIF). No se menciona uso de RLHF, DPO ni ninguna innovación técnica de decodificación; el modelo es puramente encoder y no genera texto.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés sobre las 9 IOGP Life-Saving Rules.
- Marcado binario SIF (precursor de incidente con consecuencias graves) derivado del desenlace en el entrenamiento.
- Integración con un motor basado en reglas de palabras clave; el mejor resultado conocido es la combinación de ambos (micro F1 0,615 en conjunto gold).
- Procesamiento de narrativas cortas de accidentes y partes de lesiones (dominio OSHA).
- No soporta generación de texto, razonamiento generativo, código ni matemáticas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo "thinking".
- Monolingüe en inglés; no hay soporte multilingüe declarado.

## Casos de uso

- Triaje preliminar de narrativas de accidentes en entornos de seguridad laboral: el modelo asigna reglas Life-Saving Rules a cada informe para priorizar revisión humana, con la advertencia de que el autor documenta resultados modestos (F1 0,555 por sí solo).
- Componente auxiliar en pipelines de detección de precursores SIF: combinado con reglas de palabras clave eleva el micro F1 a 0,615, por lo que su uso realista es como señal complementaria.
- Investigación reproducible sobre clasificación multi-etiqueta con etiquetado débil: sirve como ejemplo documentado de entrenamiento con etiquetas silver sobre datos públicos de OSHA, incluido el análisis de fugas que el autor publica.
- Clasificación de registros de lesiones y resúmenes de accidentes en inglés con modelos pequeños desplegables en CPU: su tamaño de 66,9 M parámetros permite inferencia local sin GPU.
- Prototipos de análisis de riesgo en marcos hackathon o de portfolio: integrable en el repositorio del proyecto SIF Precursor Detection Engine para pruebas de detección de reglas críticas.
- Filtro de enrutamiento documental en inglés: separar narrativas de accidentes por categoría de regla antes de un análisis más profundo por modelos mayores, siempre con revisión por experto en seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto gold (200 informes, 50 de ellos sintéticos):

| Sistema | Micro F1 (gold) |
|---|---|
| Modelo B por sí solo | 0,555 |
| Reglas de palabras clave | 0,606 |
| Combinación modelo B + reglas | 0,615 |

No se han publicado otros resultados de benchmarks en la información disponible. La model card indica además que, sobre informes sintéticos de campo petrolífero, el modelo SIF marcó como de riesgo el 80 % de los informes de bajo riesgo (alta tasa de falsos positivos).

## Requisitos de hardware

- Inferencia en CPU sin problema: 66,9 millones de parámetros, repositorio de 0,3 GB en safetensors (FP32) y menos de 1 GB de RAM típicamente para una sola inferencia batch pequeña.
- VRAM en GPU: aproximadamente 0,3-0,5 GB en FP32; inferior a 0,2 GB en FP16. Cabe en cualquier GPU consumer (por ejemplo GTX 1650, RTX 2060, RTX 4090) y también en entornos sin GPU.
- Opciones de despliegue: transformadores Hugging Face (AutoModelForSequenceClassification), TorchScript/ONNX, y servidores de inferencia de Hugging Face (TGI para transformers). No se publican pesos GGUF, por lo que llama.cpp u Ollama no están soportados de forma documentada.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIF precursor model B | 66,9 M | no disponible (base: 512) | Clasificación multi-etiqueta de reglas de seguridad (en) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| distilbert-base-uncased | 66,9 M | 512 | Encoder generalista de texto (en) | Apache 2.0 | Hugging Face |
| Reglas de palabras clave del proyecto SIF | no aplica (sistema basado en reglas) | no aplica | Etiquetado de reglas y SIF | Código en repositorio GitHub del proyecto | GitHub |

Comparativa con otros clasificadores multi-etiqueta específicos de seguridad industrial: no disponible.

## Limitaciones y advertencias

- Dominio distinto: entrenado con narrativas de accidentes de OSHA (EE. UU.) y no con informes de cuasi-accidente de campo petrolífero. Sobre informes sintéticos de campo petrolífero, el modelo SIF marcó el 80 % de los casos de bajo riesgo.
- La etiqueta SIF depende del desenlace (hubo o no fallecimiento u hospitalización) y no del potencial del incidente; algunos "falsos positivos" confiados son precursores reales que terminaron bien.
- Etiquetas de regla ruidosas: aprendidas de palabras clave ("silver"). El conjunto gold tiene 200 informes, 50 de ellos sintéticos, y sus etiquetas de regla se redactaron con ayuda de IA y aún requieren revisión de un experto en seguridad.
- Fuga de señal residual: "fractur..." aparece en aproximadamente el 9 % de los informes SIF y el 5 % de los no SIF del entrenamiento.
- El propio autor indica que no debe usarse para decisiones reales de seguridad; es un proyecto de investigación y portfolio.
- Monolingüe en inglés: sin soporte para español ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado en producción y sus métricas son bajas (micro F1 0,615 combinado).
- Riesgo de sobreinterpretación de sus predicciones: el rendimiento por sí solo es inferior a reglas de palabras clave.

## Enlaces

- Hugging Face: https://huggingface.co/TusharPatange/sif-precursor-model-b
- Repositorio GitHub del proyecto: https://github.com/tusharpatange18-beep/sif-precursor-engine
- Modelo base: https://huggingface.co/distilbert-base-uncased
