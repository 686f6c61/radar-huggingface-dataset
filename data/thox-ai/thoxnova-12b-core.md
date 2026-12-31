# Thox-ai/ThoxNova-12B-Core

## Resumen

ThoxNova-12B-Core es un ajuste fino mediante LoRA (rango 8) del modelo google/gemma-4-12b-it, publicado por Thox-ai (THOX.ai). Se trata de un adaptador de chat orientado a un perfil conversacional conservador, distribuido tanto en el formato PEFT (adapter_model.safetensors, 131 MB) como en dos ficheros GGUF listos para ejecutar en llama.cpp y Ollama (Q4_K_M de 7,38 GB y Q5_K_M de 8,55 GB). La arquitectura subyacente es la del modelo base de Google, de 12.000 millones de parámetros, y el repositorio ocupa 16,1 GB en total.

El modelo resuelve el caso de uso de asistentes de chat locales con una huella de memoria moderada y una verbosidad reducida: según la model card, acorta el número mediano de tokens de respuesta en GSM8K (586 a 476), MATH (932 a 810) y, de forma muy marcada, en ARC-Challenge (299 a 2), lo que puede interesar en despliegues on-device y en GPUs de consumo. Es relevante ahora porque introduce un trade-off explícito frente al base: sacrifica precisión en ARC-Challenge (95,3% a 85,3%) y tasa de invocación nativa de herramientas (99,3% a 87,7%) a cambio de respuestas más cortas y un comportamiento de chat más contenido.

La información disponible solo declara inglés como idioma y no detalla la composición del dataset de SFT ni el número de tokens empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del base google/gemma-4-12b-it, adaptado con LoRA de rango 8; detalle arquitectonico especifico del base no disponible en la informacion |
| Parametros totales | 12B (heredados del base; el recuento propio no esta verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF); adaptador PEFT en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 en el repo; el campo license_link apunta a la licencia de Gemma 4 de Google, lo que genera ambiguedad respecto al modelo base |
| Formato de pesos | adapter_model.safetensors (PEFT), thoxnova-12b-core-Q4_K_M.gguf, thoxnova-12b-core-Q5_K_M.gguf |

## Arquitectura y entrenamiento

ThoxNova-12B-Core no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 8 sobre google/gemma-4-12b-it, entrenado por THOX.ai mediante SFT según las etiquetas del repositorio (lora, sft, adapter, chat). THOX ejecutó también la conversión a GGUF; el modelo base pertenece a Google. La arquitectura interna (atención, capas, mecanismos de posición) no se detalla en la información disponible.

El número de tokens de entrenamiento, la composición del dataset, el uso de datos sintéticos o de sistemas de RLHF/DPO no están disponibles. La model card sí describe la metodología de evaluación: una evaluación estándar THOX con GSM8K, MATH niveles 1-4, ARC-Challenge, 146 prompts de function calling reservados y 100 preguntas donde ningún tool aplica, con los mismos elementos y semillas para el modelo y su base, ejecutada el 29 de diciembre de 2026 sobre Ollama 0.40.26 en un Apple M4 Pro con la etiqueta think activada y un system prompt plano.

## Capacidades

- Generación de texto y chat conversacional en inglés con plantilla de chat incluida en los ficheros del modelo.
- Razonamiento matemático: GSM8K y MATH niveles 1-4 con respuestas más breves que el base (mediana de 476 y 810 tokens frente a 586 y 932).
- Razonamiento científico (ARC-Challenge), con respuestas muy cortas (mediana de 2 tokens) y precisión inferior al base.
- Modo de razonamiento con etiquetas think, presente en la evaluación publicada.
- Soporte de function calling / tool calling: 87,7% de llamadas nativas iniciadas y 49,3% de coincidencia exacta en 146 prompts reservados; 100% de no-llamada en las 100 preguntas donde ninguna herramienta aplica.
- Ejecución local mediante conversión a GGUF para llama.cpp y Ollama.
- Adaptador PEFT cargable con Transformers y PEFT sobre el modelo base.
- Capacidades de visión, audio o multilingües distintas del inglés: no disponibles en la información.

## Casos de uso

- Prototipado rápido de asistentes de chat locales: el GGUF Q4_K_M (7,38 GB) se ejecuta directamente con `ollama run`, lo que permite validar el comportamiento conversacional antes de invertir en un fine-tune propio.
- Agentes con llamadas a herramientas en local: el modelo invoca una función cuando procede en el 87,7% de los casos y nunca llama a una herramienta cuando ninguna encaja (100%), una abstinencia útil para evitar disparos falsos de departamentos.
- Resolución de problemas matemáticos con respuestas compactas: para aplicaciones donde importa el coste por token o la latencia (tutores automáticos, validación de ejercicios), el modelo reduce la longitud mediana de respuesta en GSM8K y MATH frente al base.
- Despliegue en PC o estaciones con GPU de consumo: el tamaño de los GGUF y el uso de llama.cpp lo sitúan en máquinas sin infraestructura de servidor, según la propia model card.
- Integración en pipelines sobre Gemma 4: quienes ya usan google/gemma-4-12b-it pueden cargar el adaptador PEFT (131 MB) con Transformers y PEFT y comparar el comportamiento sin cambiar de base.
- Experimentación de alineación y control de estilo: el ajuste LoRA de rango 8 es un punto de partida barato para estudiar el efecto de SFT sobre verbosidad y adherencia a herramientas en un modelo de 12B.
- Evaluación interna de modelos conversacionales: la metodología publicada (mismos elementos y semillas que el base) sirve como plantilla para comparar otros adaptadores con un protocolo reproducible.
- Generación de respuestas cortas en alertas o clasificación basada en chat: la mediana de 2 tokens en ARC reduce el coste de salida cuando solo se necesita una respuesta literal.

## Benchmarks y rendimiento

| Prueba | Base (google/gemma-4-12b-it) | ThoxNova-12B-Core |
|---|---|---|
| Precisión GSM8K | 90,7% | 88,7% |
| Precisión MATH L1–4 | 72,7% | 74,7% |
| Precisión ARC-Challenge | 95,3% | 85,3% |
| Llamada a herramienta nativa | 99,3% | 87,7% |
| Coincidencia exacta de llamada | 49,3% | 49,3% |
| Sin llamada cuando no aplica herramienta | 100,0% | 100,0% |
| Mediana de tokens de respuesta en GSM8K | 586 | 476 |
| Mediana de tokens de respuesta en MATH | 932 | 810 |
| Mediana de tokens de respuesta en ARC | 299 | 2 |

| Fichero | Tamaño | GSM8K | MATH L1–4 | ARC-C | Tool calls (nativa / exacta) |
|---|---|---|---|---|---|
| Q4_K_M | 7,38 GB | 88,7% | 74,7% | 85,3% | 88% / 49,3% |
| Q5_K_M | 8,55 GB | No disponible | No disponible | No disponible | No disponible |

La model card advierte que las diferencias de GSM8K y MATH se consideran empatadas (conjuntos de 150 elementos, margen de ±4 puntos) y que la brecha de ARC-Challenge es de diez puntos a favor del base. Los resultados de Tool calls provienen de 146 prompts reservados con el modelo Q4_K_M publicado el 29 de diciembre de 2026.

## Requisitos de hardware

- Se recomienda partir de las cifras del autor: el GGUF Q4_K_M necesita 9.442 MB en el contexto más corto probado y el Q5_K_M ocupa 8,55 GB en disco; no se debe estimar VRAM por el nombre del modelo.
- El autor indica que **no es apto para los dispositivos THOX** (ThoxMini y ThoxClip dejan 7 GB para el modelo); está pensado para PC o GPU mediante Ollama.
- Cualitativamente (no verificado en la información): con Q4_K_M se espera uso de entorno de 9-10 GB de VRAM/GB de memoria unificada; con Q5_K_M, cifras superiores. No se especifican GPU concretas como A100, H100 o RTX 4090.
- Ejecutable en GPU de consumo con suficiente VRAM (por ejemplo, tarjetas de 12 GB o más, no verificado) y en Apple Silicon; la evaluación se realizó en un Apple M4 Pro.
- Opciones de despliegue confirmadas: Ollama (probado en 0.40.26), llama.cpp, conversión a GGUF y carga PEFT con Transformers y PEFT.
- Latencia y throughput: no disponibles; solo se conoce la mediana de tokens por respuesta, que influye en el tiempo total de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxNova-12B-Core | 12B (LoRA rango 8 sobre Gemma 4 12B IT) | No disponible | GSM8K 88,7%, MATH 74,7%, ARC 85,3%, tool calls 49,3% exactas | apache-2.0 en el repo; licencia Gemma 4 enlazada | HF, GGUF, Ollama, PEFT |
| google/gemma-4-12b-it (base) | 12B | No disponible | GSM8K 90,7%, MATH 72,7%, ARC 95,3%, tool calls 49,3% exactas | Licencia de Gemma 4 | HF |
| Thox-ai/ThoxNova-12B-Agent | 12B (adaptador distinto sobre el mismo base) | No disponible | No disponible | No disponible | HF |

La model card aclara que ThoxNova-12B-Agent usa un adaptador distinto y ficheros de modelo distintos, corrigiendo una afirmación previa. No se han encontrado otras alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Rinde por debajo de su base en precisión GSM8K, precisión ARC-Challenge y tasa de llamadas nativas a herramientas; la ARC pierde diez puntos porque tiende a responder solo con la letra.
- El modelo no está alineado como asistente público seguro por sí mismo: el autor desaconseja su uso en decisiones médicas, legales, financieras o de seguridad sin revisión humana, y en el control de dispositivos físicos sin paso de confirmación.
- Solo inglés; no hay datos sobre otros idiomas.
- Idiomas, longitud de contexto y dataset de entrenamiento no están documentados; el contexto real es desconocido.
- Ambigüedad de licencia: el campo del repo declara apache-2.0, pero el enlace de licencia remite a la Gemma 4 License, que rige el modelo base. Hay que verificar las condiciones antes de uso comercial.
- Tamaño de datos de evaluación reducido (150 elementos por conjunto, ±4 puntos; 146 prompts de herramientas), lo que limita la significancia de diferencias pequeñas.
- No cabe en los dispositivos THOX con 7 GB disponibles para el modelo.
- La etiqueta de idioma del repositorio solo incluye `en`; el autor no garantiza comportamientos en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxNova-12B-Core
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Variante hermana: https://huggingface.co/Thox-ai/ThoxNova-12B-Agent
- Licencia enlazada: https://ai.google.dev/gemma/docs/gemma_4_license
- Uso con Ollama: `ollama run Thox-ai/thoxnova-12b-core`
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
