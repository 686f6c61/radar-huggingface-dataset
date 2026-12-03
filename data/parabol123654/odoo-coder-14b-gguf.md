# parabol123654/odoo-coder-14b-GGUF

## Resumen

odoo-coder-14b-GGUF es una cuantización GGUF del modelo Qwen2.5-Coder-14B-Instruct con un adaptador LoRA específico para el ERP Odoo fusionado en los pesos. Lo publica el usuario parabol123654 en Hugging Face y su objetivo es generar código Python correcto para la API de Odoo en sus versiones 14.0 a 20.0 (edición Community), un dominio donde los modelos generalistas suelen fallar por mezclar APIs de distintas versiones.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-14B-Instruct (14.770 millones de parámetros) y hereda su ventana de contexto y su plantilla de chat. La aportación del autor es un ajuste fino supervisado con datos generados a partir de hechos del código fuente de Odoo Community (nombres de modelos, campos y vistas), empaquetado en dos artefactos: un GGUF completo en Q4_K_M de 9,0 GB y un LoRA en f16 de 138 MB aplicable sobre cualquier GGUF del modelo base.

Es relevante ahora porque permite ejecutar localmente, con llama.cpp, Ollama o LM Studio, un asistente de desarrollo de Odoo que según la model card mejora al modelo base en tareas de generación de código Odoo (0,906 frente a 0,796 en un holdout de 291 ítems), sin necesidad de infraestructura GPU de datacenter y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), pesos fusionados con adaptador LoRA |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF); LoRA en f16 |
| Idiomas soportados | en, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA en GGUF f16 |
| Modelo base | Qwen/Qwen2.5-Coder-14B-Instruct |
| Tamano del repo | 9,1 GB |
| Fecha de publicacion | 2026-11-29 |

## Arquitectura y entrenamiento

La base es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso de 14.770 millones de parámetros con atención causal estándar y plantilla de chat de Qwen2.5. Sobre esa base se aplicó un adaptador LoRA (referenciado como odoo-coder-14b-lora) entrenado con datos derivados de hechos del código fuente de Odoo Community (nombres de modelos, campos y vistas), sin redistribuir archivos fuente de Odoo. El adaptador se fusionó en bf16 y el resultado se convirtió con llama.cpp a GGUF Q4_K_M, el mismo nivel de cuantización que usa Ollama para qwen2.5-coder:14b.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; la model card remite a la ficha del adaptador LoRA para esos detalles. La innovación destacable no es arquitectónica sino de especialización: el ajuste enseña al modelo a distinguir la sintaxis de cada versión de Odoo (14.0 a 20.0), un problema de consistencia de API más que de conocimiento general de programación. El autor reporta además que la ventaja desaparece con prompting aumentado por recuperación (0,883 frente a 0,874), lo que sugiere que el LoRA internaliza parte del conocimiento que un RAG aportaría.

## Capacidades

- Generación de código Python para Odoo 14.0 a 20.0 (Community): modelos, campos, vistas de lista y formulario, acciones y controladores.
- Generación de texto y razonamiento general heredados de Qwen2.5-Coder-14B-Instruct.
- Conversación multi-turno con plantilla de chat de Qwen2.5 (soporte `-cnv` en llama.cpp).
- Instrucciones en system prompt para fijar la versión objetivo de Odoo y el rol (por ejemplo, "@Odoo-Dev").
- Capacidades de código general del modelo base (Python, otros lenguajes, explicación de código).
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.
- Idiomas declarados: inglés y vietnamita; el castellano no figura entre los idiomas soportados oficialmente.

## Casos de uso

- Desarrollo de módulos Odoo: generar esqueletos de módulos con modelos, campos y vistas para una versión concreta (por ejemplo, Odoo 17.0), indicando la versión en el system prompt para evitar APIs obsoletas.
- Migración entre versiones de Odoo: pedir al modelo la reescritura de un fragmento de Odoo 14.0 a 18.0 y revisar los cambios de API propuestos, aprovechando que fue entrenado con las siete versiones.
- Asistencia en el IDE con ejecución local: desplegar el GGUF Q4_K_M con Ollama o LM Studio en un portátil o estación de trabajo para autocompletar y explicar código Odoo sin enviar código propietario a la nube.
- Generación de vistas XML: producir definiciones de list view y form view para modelos como res.partner con los campos indicados, un caso que la propia model card usa como ejemplo.
- Formación y onboarding: usar el modelo como tutor que responde preguntas sobre la API de Odoo con ejemplos ejecutables, con la salvedad de revisar la salida.
- Prototipado rápido de personalizaciones: generar borradores de código para extensiones de Odoo que luego un desarrollador valida, reduciendo el tiempo de arranque en tareas repetitivas.
- Ajuste adicional: reutilizar el LoRA f16 de 138 MB con `--lora` sobre otros GGUF de Qwen2.5-Coder-14B-Instruct para probar el efecto del adaptador sin descargar el modelo completo fusionado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación automática, modelo solo):

| Prueba | Qwen2.5-Coder-14B Q4_K_M | odoo-coder-14b |
|---|---:|---:|
| Holdout, 7 versiones (291 ítems) | 0,796 | 0,906 |
| Tareas manuscritas no vistas (49 ítems) | 0,867 | 0,891 |
| Con prompting aumentado por recuperación (RAG) | 0,883 | 0,874 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 9,0 GB en disco; en inferencia necesita del orden de 10-11 GB de memoria considerando contexto y overhead (estimación, no publicada por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto amplio; A100 o H100 si se necesita mayor contexto o varias instancias.
- GPU de consumo: cabe en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) con contexto moderado; en 8 GB habría que recurrir a cuantizaciones menores no publicadas en este repo.
- Despliegue: llama.cpp (`llama-cli`), Ollama (con el Modelfile incluido), LM Studio; también es posible usar el LoRA f16 con `--lora` sobre un GGUF del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| odoo-coder-14b-GGUF | 14,77 B | no disponible | Código Odoo 14.0-20.0 | Apache-2.0 | GGUF en HF |
| Qwen2.5-Coder-14B-Instruct | 14,77 B | no disponible | Código general | Apache-2.0 | safetensors y GGUF en HF |
| qwen2.5-coder:14b (Ollama) | 14,77 B | no disponible | Código general | Apache-2.0 | Ollama registry |
| Adaptador odoo-coder-14b-lora | adaptador | no aplica | Código Odoo (LoRA) | Apache-2.0 | LoRA en HF |

La comparación directa de rendimiento solo está disponible frente al modelo base en la tarea específica de Odoo (ver tabla de benchmarks); no hay datos frente a otros modelos especializados en Odoo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés y vietnamita; el rendimiento en castellano no está evaluado y puede degradarse.
- Riesgo de alucinación de APIs: aunque el ajuste reduce errores de versión, el autor recomienda indicar siempre la versión objetivo de Odoo y revisar la salida antes de llevarla a producción.
- La ventaja frente al modelo base desaparece con prompting aumentado por recuperación (0,883 frente a 0,874), por lo que en pipelines con RAG sobre la documentación de Odoo el beneficio puede ser marginal.
- Solo se publica cuantización Q4_K_M; no hay versiones Q8, Q5 o f16 en el repo, lo que limita el equilibrio calidad/memoria.
- El repositorio tiene 730 descargas y 0 likes en el momento de la consulta: es un artefacto de autor individual sin validación comunitaria amplia.
- Los datos de entrenamiento se generaron a partir de hechos del código fuente de Odoo (LGPL-3); el autor afirma no redistribuir archivos fuente, pero conviene revisar la ficha del LoRA para detalles de procedencia.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales para uso comercial conocidas.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parabol123654/odoo-coder-14b-GGUF
- Adaptador LoRA (ficha con datos de entrenamiento y evaluación): https://huggingface.co/parabol123654/odoo-coder-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct/blob/main/LICENSE
