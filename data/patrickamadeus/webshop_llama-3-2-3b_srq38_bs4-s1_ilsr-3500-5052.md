# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3500.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación más que de un modelo listo para producción: el nombre codifica el experimento (entorno WebShop, brazo "SRreal", batch size 4, semilla 1, paso 3.500 de un total de 5.052), y la model card indica explícitamente que solo contiene pesos, sin estado del optimizador.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros en su variante Instruct, con 3.606.752.256 parámetros reales almacenados en safetensors (7,2 GB en el repositorio). El ajuste se enmarca en un proyecto de investigación sobre "imagined experience" alojado en github.com/patrickamadeus/imagined-experience, orientado presumiblemente al entrenamiento de agentes en tareas de compra interactiva (WebShop).

Su relevancia es limitada fuera del contexto del experimento: no tiene pipeline declarado, cero descargas ni likes, y la información pública sobre datos de entrenamiento, benchmarks o capacidades específicas es prácticamente nula. Resulta útil como referencia para reproducir el experimento o para estudiar ajustes de agentes sobre Llama 3.2, pero no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, sobre el que se ha aplicado un ajuste fino adicional. El checkpoint corresponde al paso 3.500 de un schedule de 5.052 pasos, con batch size 4 (según la nomenclatura "bs4"), semilla 1 y brazo experimental denominado "SRreal" (run srrwsq38_s1, rama repro/srreal del repositorio imagined-experience).

La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por refuerzo. El nombre "webshop" sugiere entrenamiento sobre el entorno WebShop, un benchmark de agentes para navegación y compra en tiendas web, probablemente con algún esquema de "experiencia imaginada" (imagined experience) como el que da nombre al repositorio. No se documenta ninguna innovación arquitectónica: el checkpoint es un ajuste de pesos estándar sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Capacidad esperada de seguir instrucciones en formato chat (el modelo base es Instruct), aunque no se verifica en la información disponible.
- Posible especialización en tareas de agente sobre entornos tipo WebShop (navegación, selección de productos, acciones de compra), derivada del nombre y del proyecto, no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes multi-paso: no confirmado; el contexto del experimento sugiere entrenamiento orientado a agentes, pero no hay documentación.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 3.500 para comparar curvas de aprendizaje con otros brazos del proyecto imagined-experience.
- Estudio de ajuste fino sobre Llama 3.2 3B: analizar cómo cambian los pesos y el comportamiento tras 3.500 pasos con batch size 4 en un entorno de agentes.
- Evaluación de agentes en WebShop: usar el modelo como política para tareas de navegación y compra en el benchmark, si el entorno y los prompts del experimento están disponibles en el repositorio.
- Punto de partida para nuevos ajustes: continuar el entrenamiento desde este checkpoint (aunque el estado del optimizador no se distribuye, habría que reconstruirlo).
- Docencia y divulgación: ejemplo práctico de cómo se nombran y publican checkpoints intermedios en proyectos de investigación con Llama.
- Comparación de checkpoints intermedios: contrastar el paso 3.500 con el modelo base para medir el efecto del ajuste en tareas específicas del dominio.
- No se recomienda su uso en producción generalista: la falta de documentación, benchmarks y pipeline lo desaconseja para atención al cliente, generación de código o cualquier aplicación comercial sin validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2,5-3 GB (aunque no se distribuyen versiones cuantizadas de este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con al menos 8 GB de VRAM en fp16; en 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF (no se proporcionan archivos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3500.5052 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, documentado y evaluado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint añade un ajuste específico de dominio pero pierde la documentación y las evaluaciones oficiales. Frente a Qwen2.5-3B o Phi-3.5-mini, la licencia Llama 3.2 es más restrictiva y la ausencia de benchmarks impide valorar su rendimiento real.

## Limitaciones y advertencias

- Ausencia total de benchmarks y documentación de evaluación: no hay evidencia pública de su rendimiento en ninguna tarea.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.2, que tampoco se detallan aquí.
- Riesgo de alucinación: no cuantificado; al ser un ajuste de dominio, puede degradar el comportamiento generalista del modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se confirma que mantenga la ventana de 128.000 tokens del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable); conviene revisarla antes de cualquier despliegue.
- Checkpoint intermedio: al ser el paso 3.500 de 5.052, no representa el modelo final del experimento.
- Sin estado del optimizador: no se puede reanudar el entrenamiento de forma exacta desde este repositorio.
- Cero tracción comunitaria (0 descargas, 0 likes): no hay issues, discusiones ni validación externa.
- No apto para producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.3500.5052
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark WebShop (referencia del entorno): https://webshop-pnlp.github.io/
