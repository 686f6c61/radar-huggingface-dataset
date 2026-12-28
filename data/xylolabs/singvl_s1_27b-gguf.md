# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B es un modelo multimodal de decisión construido sobre Qwen3.5-27B por inclusionAI, distribuido en formato GGUF por Xylolabs. No es un modelo generativo al uso: responde preguntas de elección múltiple, sí/no y puntuación sobre texto o JSON y hasta cuatro imágenes, devolviendo la probabilidad de cada etiqueta candidata en lugar de generar texto libre.

La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal, y emplea un mecanismo de lectura de etiquetas en la última posición de entrada. El modelo tiene 26.895.998.464 parámetros y está pensado para tareas de clasificación y enrutamiento con salida calibrada, lo que lo hace útil en pipelines donde se necesita una decisión con probabilidad asociada.

Esta versión GGUF cuantizada de Xylolabs permite ejecutar el modelo en llama.cpp con cuantizaciones Q4_K_M, Q6_K y Q8_0, reduciendo el peso de 53,8 GB en BF16 a 16,8 GB en Q4_K_M con una pérdida mínima de precisión (90,3% frente a 91,0% del original). Es relevante ahora porque facilita el despliegue local de un modelo multimodal de 27B en GPUs de consumo y estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa y Gated DeltaNet (GDN) causal, basado en Qwen3.5-27B |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en texto y hasta 10.000 en visión según la evaluación pública; en llama.cpp con `-ub` igual a la contextura: 16K con 24 GB, 24K con 32 GB y 32K con 48 GB |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-SingVL_S1_27B-Q8_0.gguf` |

## Arquitectura y entrenamiento

SingVL S1 27B parte de Qwen3.5-27B y se especializa como modelo de decisión multimodal. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada usando atención bidireccional completa combinada con Gated DeltaNet causal. Soporta tres modos de decisión: elección (selecciona una opción y devuelve probabilidad por candidato), sí/no (probabilidad de que una proposición sea verdadera) y puntuación (evalúa la entrada frente a 2-10 niveles ordenados y devuelve la probabilidad de cada nivel y el nivel esperado con base cero).

Los pesos provienen de inclusionAI con fecha de 1 de diciembre de 2026, reemplazados el 10 de diciembre; los archivos de los nuevos pesos están pendientes según la model card. La evaluación pública usa el adaptador Scheme1 v2 con BF16 SDPA, un forward pass por pregunta, orden original de candidatos y temperatura 1. La versión GGUF de Xylolabs emplea cuantización con imatrix y el proyector multimodal en Q8_0.

## Capacidades

- Decisión multimodal sobre texto, JSON y hasta cuatro imágenes por consulta.
- Modo elección: selecciona una opción entre candidatas y devuelve probabilidad por cada etiqueta.
- Modo sí/no: devuelve la probabilidad de que una proposición sea verdadera.
- Modo puntuación: evalúa la entrada frente a 2-10 niveles ordenados y devuelve probabilidad por nivel y nivel esperado.
- Procesamiento de preguntas de opción múltiple con salida de la etiqueta seleccionada y logprobs de todas las opciones.
- Capacidades de visión: comprensión de documentos, infografías, gráficos, capturas de interfaz y comparación de imágenes.
- Capacidades de texto orientadas a clasificación, enrutamiento, detección de intención y evaluación de herramientas.
- No es un modelo de generación libre de texto: la salida es una decisión con probabilidades, no una respuesta conversacional.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica el mensaje del usuario entre etiquetas de equipo (facturación, envío, soporte técnico) devolviendo la probabilidad de cada opción. En el ejemplo de la model card, la etiqueta `AA` (Billing) es la elegida.
- Clasificación de documentos escaneados: con el modo elección sobre imágenes de facturas, formularios o recibos, extrae la categoría o campo solicitado con probabilidad asociada, usando KIE (CORD+FUNSD) como referencia.
- Moderación de contenido multimodal: el modo sí/no permite evaluar si un mensaje o imagen cumple una política, con la probabilidad de que la proposición sea verdadera.
- Evaluación de calidad en pipelines de anotación: el modo puntuación asigna niveles de 2 a 10 a respuestas o anotaciones, devolviendo el nivel esperado para agregación automática.
- Selección de herramienta en agentes: con BFCL y ToolRet como benchmarks de referencia, el modelo puede decidir qué función o API invocar dado un contexto y un conjunto de candidatas.
- Detección de intención en asistentes conversacionales: con CLINC150+OOS y BANKING77, clasifica la intención del usuario y detecta consultas fuera de dominio.
- Verificación de interfaces y flujos web: con Mind2Web, evalúa capturas de pantalla para decidir si un elemento o acción corresponde a lo esperado.
- Análisis de gráficos y documentos científicos: con CharXiv e InfographicVQA, responde preguntas de elección sobre figuras e infografías.

## Benchmarks y rendimiento

La model card publica resultados del modelo base (BF16) y de las cuantizaciones GGUF de Xylolabs. No hay tabla comparativa con modelos similares en la información disponible.

### Precisión de cuantizaciones GGUF (900 decisiones en 8 datasets públicos)

| Cuantizacion | Tamano | KL | Misma eleccion que BF16 | Correcto |
|---|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 16,817 GB | 0,00107 | 99,3% | 90,3% |
| Xylolabs Q6_K | 22,083 GB | 0,00014 | 99,9% | 90,9% |
| Xylolabs Q8_0 | 28,596 GB | 0,00008 | 99,6% | 90,8% |
| BF16 original | 53,8 GB | 0 | 100% | 91,0% |

### Public Decision Index 0.3 (modelo original BF16)

| Panel | Public Index | Peticiones completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 74,50 | 140.178 | 0 |
| Vision | 84,496 | 12.210 | 0 |

### Vision (11 benchmarks, accuracy)

| Benchmark | Accuracy | Skill |
|---|---:|---:|
| CV-Bench | 90,09 | 83,65 |
| BLINK | 89,18 | 83,25 |
| RealWorldQA | 88,62 | 81,41 |
| CharXiv | 88,91 | 85,21 |
| InfographicVQA | 99,18 | 98,91 |
| Mind2Web | 95,68 | 94,24 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,47 | 94,19 |
| Moderation (Hateful Memes) | 85,08 | 70,16 |
| R-Bench-M | 63,16 | 55,78 |
| MMMU-Pro vision | 61,39 | 55,71 |

### Texto (seleccion de 43 benchmarks)

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,40 | 96,49 |
| ToolRet | nDCG@10 | 73,01 | 68,84 |
| API-Bank | accuracy | 86,81 | 86,56 |
| BANKING77 | macro-F1 | 94,79 | 94,72 |
| CLINC150+OOS | macro-F1 | 96,93 | 96,91 |
| RouterBench | selected quality | 79,64 | 52,26 |

## Requisitos de hardware

- VRAM estimada para inferencia con el proyector Q8_0 y `-ub` igual a la contextura:
  - 24 GB: archivo Q4_K_M, contexto 16K.
  - 32 GB: archivo Q6_K, contexto 24K.
  - 48 GB: archivo Q8_0, contexto 32K.
- Tamaño de archivos: Q4_K_M 16,817 GB, Q6_K 22,083 GB, Q8_0 28,596 GB. El original BF16 ocupa 53,8 GB.
- GPU recomendadas: no disponibles en la información proporcionada; los requisitos de VRAM indican GPUs de 24 GB o más (por ejemplo, RTX 4090 para Q4_K_M, A100 40/80 GB o H100 para Q8_0 y contextos mayores).
- Cabe en GPU de consumo: sí, en GPUs con al menos 24 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (servidor `llama-server`, versión b13681 de referencia) y el ecosistema GGUF; el modelo base está en formato Transformers.
- Configuración crítica: el prompt completo debe caber en un solo paso; se deben fijar `-b` y `-ub` iguales a `-c`, y usar `-np 1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos comparativos con otros modelos en la información proporcionada. Se indica como referencia el modelo base sin cuantizar:

| Version | Parametros | Tamano | Contexto | Correcto (900 decisiones) | Licencia |
|---|---:|---:|---:|---:|---|
| SingVL S1 27B BF16 (inclusionAI) | 26.895.998.464 | 53,8 GB | 65.536 (texto), 10.000 (visión) | 91,0% | Apache 2.0 |
| SingVL S1 27B Q4_K_M (Xylolabs) | 26.895.998.464 | 16,817 GB | 16K en 24 GB | 90,3% | Apache 2.0 |
| SingVL S1 27B Q6_K (Xylolabs) | 26.895.998.464 | 22,083 GB | 24K en 32 GB | 90,9% | Apache 2.0 |
| SingVL S1 27B Q8_0 (Xylolabs) | 26.895.998.464 | 28,596 GB | 32K en 48 GB | 90,8% | Apache 2.0 |

Otros modelos comparables de la misma categoría: no disponibles.

## Limitaciones y advertencias

- El modelo no genera texto libre: devuelve etiquetas y probabilidades. No es adecuado para tareas de generación abierta, resumen o diálogo sin adaptación.
- Los archivos GGUF se construyeron con los pesos de inclusionAI del 1 de diciembre de 2026, que fueron reemplazados el 10 de diciembre; los archivos de los nuevos pesos están pendientes. Esto implica que esta versión no incorpora las mejoras de los pesos actualizados.
- El 28 de diciembre de 2026 se reemplazaron los tres tamaños; los archivos anteriores usaban atención normal y obtenían 89,2% en lugar de 91,0% en BF16. Es necesario descargar de nuevo las versiones actuales.
- La cuantización Q4_K_M introduce una pérdida de 0,7 puntos porcentuales de precisión y un KL de 0,00107 frente a BF16.
- Limitación de contexto operativa: en llama.cpp, el prompt completo debe caber en un único paso (`-b` y `-ub` iguales a `-c`), lo que restringe la longitud efectiva de contexto según la VRAM disponible.
- En visión, MMMU-Pro y R-Bench-M muestran los valores más bajos (61,39 y 63,16 respectivamente), por lo que la precisión en razonamiento visual complejo es inferior a la de tareas documentales.
- Los idiomas soportados no están confirmados en la información disponible; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible, aunque el formato de salida con etiquetas restringe el espacio de respuestas.
- Licencia Apache 2.0: permitido el uso comercial con atribución y conservación del NOTICE correspondiente.
- Sesgos conocidos no disponibles en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card fijada del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de procesamiento de imágenes de inclusionAI: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF/tree/main/processing
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Repositorio de Xylolabs (imágenes y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
