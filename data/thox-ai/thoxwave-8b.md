# Thox-ai/ThoxWave-8B

## Resumen

ThoxWave-8B es un ajuste fino mediante LoRA de rango 8 sobre dphn/dolphin-2.9-llama3-8b, un modelo de chat de 8.000 millones de parámetros construido a su vez sobre Meta-Llama-3-8B. Lo desarrolla THOX.ai (organización Thox-ai en Hugging Face) con el objetivo de disponer de un modelo de chat de tamano medio pensado para ejecutarse en dispositivos propios con recursos limitados (ThoxMini, ThoxClip y ThoxKey), con despliegue "local-first" mediante GGUF y Ollama.

El repositorio publica dos artefactos: el adaptador LoRA en safetensors (84 MB) y una cuantización GGUF Q4_K_M lista para ejecutar (4,92 GB). El modelo hereda el comportamiento conversacional de Dolphin 2.9 y anade un ajuste ligero de SFT orientado a respuestas mas breves: en la evaluacion estandar de THOX reduce la longitud mediana de respuesta (por ejemplo, 164 a 138 tokens en GSM8K) manteniendo una precision practicamente identica en GSM8K (74,0% a 74,7%) y ARC-Challenge (72,7% a 72,0%), aunque empeora de forma notable en MATH niveles 1-4 (34,7% a 26,7%).

Es relevante porque documenta un perfil de consumo muy concreto: 5.974 MB de RAM pico medidos en un Allwinner A733 con 12 GB, contexto de 8.192 tokens y ejecucion verificada en Ollama 0.40.26. No es un asistente alineado para seguridad ni soporta tool calling nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3), ajuste fino LoRA de rango 8 sobre dphn/dolphin-2.9-llama3-8b |
| Parametros totales | 8B (heredados del modelo base Llama 3 8B; el adaptador LoRA anade 84 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en las variantes Ollama/GGUF de THOX) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repositorio, 4,92 GB) |
| Idiomas soportados | Ingles (en); evaluaciones realizadas unicamente en ingles |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

ThoxWave-8B no es un entrenamiento desde cero: es un adaptador LoRA de rango 8 aplicado sobre dphn/dolphin-2.9-llama3-8b, que a su vez es un modelo de chat derivado de Meta-Llama-3-8B. La mayor parte del comportamiento conversacional proviene del modelo base; THOX aporta un ajuste fino ligero de tipo SFT que, segun sus propios resultados, acorta las respuestas sin alterar sustancialmente la precision en razonamiento aritmetico basico (GSM8K) y conocimiento (ARC-Challenge). THOX realizo tanto el ajuste como la conversion a GGUF.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. El modelo base Dolphin 2.9 procede de una linea de modelos sin alineamiento de seguridad y con datos de entrenamiento propios de su autor, no documentados aqui. No se mencionan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; las etiquetas del repositorio incluyen "meshstack" y "thoxos" sin descripcion tecnica asociada.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Dolphin 2.9.
- Razonamiento aritmetico elemental y problemas de varios pasos: GSM8K con 74,7% de precision.
- Conocimiento y razonamiento de sentido comun: ARC-Challenge con 72,0% de precision.
- Razonamiento matematico de nivel 1-4: 26,7% de precision (por debajo del modelo base).
- No soporta tool calling ni function calling: el modelo Ollama no declara la capacidad de herramientas y no se han publicado resultados de las 146 pruebas de function calling; el documento indica explicitamente "not supported".
- Sin modo "thinking" (la evaluacion se realiza sin thinking mode).
- No hay capacidades declaradas de vision, audio ni multimodalidad.
- Multilingue limitado: solo ingles declarado.
- Orientado a ejecucion on-device en hardware THOX y a despliegues local-first.

## Casos de uso

- Asistente de chat embebido en dispositivos THOX: el modelo esta dimensionado para ThoxMini, ThoxClip y ThoxKey con 5.974 MB de RAM pico y Ollama, de modo que puede ofrecer conversacion con 8.192 tokens de contexto sin salida a la nube.
- Generacion de texto local con requisitos de privacidad: al ejecutarse en local via Ollama o llama.cpp, los datos no salen del dispositivo, adecuado para entornos donde no se permite enviar texto a servicios externos.
- Prototipado rapido de aplicaciones de chat en ingles: el adaptador safetensors (84 MB) se carga con PEFT sobre el modelo base en Python, lo que permite experimentar con el ajuste en cuestas sin descargar pesos duplicados.
- Sustitucion de un modelo de chat en dispositivos con 8-12 GB de RAM: la cuantizacion Q4_K_M (4,92 GB) cabe en placas Allwinner A733 y similares, con respuestas mas cortas que el base (138 tokens medianos frente a 164 en GSM8K), lo que reduce tiempo de generacion.
- Evaluacion academica de tecnicas LoRA: el repositorio documenta la receta y los resultados exactos de un LoRA de rango 8 sobre Dolphin 2.9, util como caso de estudio de ajuste ligero y conversion a GGUF.
- Escenarios de razonamiento aritmetico conversacional de baja exigencia: la precision en GSM8K (74,7%) lo hace apto para tareas de tipo calculo verbal con supervision humana, pero no para problemas matematicos complejos donde el base ya supera ampliamente al ajuste.
- No recomendado como asistente generalista en produccion sin revision: la propia model card excluye su uso para decisiones medicas, legales, financieras o de seguridad.

## Benchmarks y rendimiento

Evaluacion estandar de THOX (150 elementos por conjunto, semilla por elemento, Ollama 0.40.26, sin thinking mode, prompt de sistema plano). El modelo base se evaluo por separado en un Apple M4 Pro Mac.

| Test | Base (dolphin-2.9-llama3-8b) | ThoxWave-8B |
|---|---|---|
| GSM8K accuracy | 74,0% | 74,7% |
| MATH L1-4 accuracy | 34,7% | 26,7% |
| ARC-Challenge accuracy | 72,7% | 72,0% |
| GSM8K tokens medianos de respuesta | 164 | 138 |
| MATH tokens medianos de respuesta | 253 | 192 |
| ARC tokens medianos de respuesta | 9 | 8 |
| Tool calls (nativo / exacto) | no disponible | no soportado |

Lectura de los resultados segun el autor: el ajuste obtiene peor puntuacion que el base en MATH L1-4 (8 puntos menos) y ligeramente peor en ARC-Challenge (0,7 puntos, dentro del margen de ruido). Las diferencias en GSM8K y ARC se consideran no significativas con 150 elementos (+/-4 puntos) y 50 elementos (+/-7 puntos). La principal mejora medible es la reduccion de longitud de respuesta.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5.974 MB de RAM pico medidos con la cuantizacion Q4_K_M (4,92 GB en disco). No se publican requisitos para otras cuantizaciones.
- Dispositivos de referencia: Allwinner A733 con 12 GB (ThoxMini y ThoxClip) y host PC con 8 GB asumidos para ThoxKey, todos con Ollama 0.40.26.
- GPU consumer: no hay datos publicados especificos; un modelo de 8B en Q4_K_M suele caber en GPUs consumer de 8 GB o mas, pero la informacion disponible no lo confirma.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxwave-8b:Q4_K_M`), llama.cpp (etiqueta incluida en el repositorio) y Transformers + PEFT para el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles. Solo se documenta que las respuestas son mas breves que las del base, sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grafico de benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWave-8B | 8B (LoRA r8 sobre Dolphin 2.9) | 8.192 | GSM8K 74,7%, MATH L1-4 26,7%, ARC-C 72,0% | llama3 | Hugging Face (GGUF Q4_K_M y adaptador) |
| dphn/dolphin-2.9-llama3-8b (modelo base) | 8B | no disponible | GSM8K 74,0%, MATH L1-4 34,7%, ARC-C 72,7% | llama3 | Hugging Face |
| Meta-Llama-3-8B | 8B | 8.192 | no disponible | llama3 | Hugging Face y distribucion amplia |

No se dispone de datos de benchmarks de otros modelos 8B comparados en la informacion proporcionada; la comparativa se limita a los tres modelos anteriores. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- Alineamiento de seguridad: la model card advierte explicitamente de que no es un asistente publico alineado para seguridad y desaconseja su uso en decisiones medicas, legales, financieras o de seguridad sin revision humana.
- Control de dispositivos fisicos: no debe usarse para controlar dispositivos sin un paso de confirmacion.
- Politica de uso: queda prohibido cualquier uso que infrinja la Meta Llama 3 Acceptable Use Policy.
- Regresion de rendimiento: empeora 8 puntos frente al base en MATH niveles 1-4 y 0,7 puntos en ARC-Challenge.
- Sin tool calling: no soporta llamadas a funciones, lo que limita su uso en pipelines de agentes.
- Idioma: solo ingles; no se ha evaluado en otros idiomas.
- Tamano de las evaluaciones: 150 elementos por conjunto (+/-4 puntos de margen), por lo que diferencias pequenas deben interpretarse como empates.
- Contexto: 8.192 tokens configurados en las variantes THOX, menor que otras ventanas de algunos modelos de la misma categoria.
- Riesgo de alucinacion: no hay medicion de tasas de alucinacion en la documentacion; al derivar de un modelo sin alineamiento de seguridad, conviene verificar respuestas en produccion.
- Herencia de Dolphin 2.9: la composicion del dataset y los sesgos del modelo base no estan documentados en esta ficha.
- Licencia: la Meta Llama 3 Community License impone obligaciones adicionales sobre uso comercial y redistribucion; deben revisarse antes de desplegar en produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWave-8B
- Modelo base: https://huggingface.co/dphn/dolphin-2.9-llama3-8b
- Instrucciones Ollama: `ollama run Thox-ai/thoxwave-8b:Q4_K_M`
- Meta Llama 3 Acceptable Use Policy: no disponible como URL en la informacion proporcionada.
- Paper, blog, demo o repositorio adicionales: no disponibles.
