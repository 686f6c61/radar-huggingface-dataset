# Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO

## Resumen

Qwen3.8-27B-Instruct-SecPO es un ajuste fino defensivo de Qwen/Qwen3.8-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (UC Berkeley), orientado a mitigar ataques de *prompt injection* en agentes basados en LLM. El modelo aplica Secure Preference Optimization (SecPO), una pérdida de optimización de preferencias teóricamente fundamentada que sustituye el anclaje DPO sobre el modelo de referencia inseguro por un oráculo invariante a inyecciones, combinada con entrenamiento adversario (AT) que sintetiza inyecciones fuertes (best@240). El checkpoint está entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`).

La relevancia del modelo radica en que los defensores previos, como Meta-SecAlign, presentaban tasas de éxito de ataque (ASR) cercanas al 100 % frente a inyecciones adaptativas. Según la model card, SecPO reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de última generación, y la pérdida SecPO aporta una reducción adicional de 2,4 a 4,6 veces respecto a DPO, sin degradación apreciable de utilidad benigna en nueve benchmarks. El modelo es multimodal (image-text-to-text), se distribuye en safetensors con licencia Apache 2.0 y el repositorio ocupa 55,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B; etiqueta `qwen3_5` |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta con SecPO, una variante de optimización de preferencias que reemplaza el anclaje DPO sobre el modelo de referencia por la aproximación de un oráculo idealizado invariante a inyecciones y preservador de utilidad. Además, se entrena con un pipeline de entrenamiento adversario eficiente que genera inyecciones optimizadas (best@240) para robustecer la defensa. El checkpoint usa una tasa de aprendizaje de `8e-5` y se apoya en PEFT (tags `peft`, `preference-optimization`). El conjunto de entrenamiento, `Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset`, reutiliza inyecciones optimizadas generadas durante el entrenamiento adversario de Llama-3.1-8B-Instruct, con etiquetas de respuesta específicas para Qwen3.8-27B.

Una innovación destacable es la separación explícita entre instrucciones confiables (en `system` o `user`) y texto no confiable (entradas `input`, retornos de herramientas o imágenes), que el modelo aprende a tratar de forma diferenciada. El modelo se entrenó y evalúa con el modo think desactivado; para inferencia con razonamiento activado existe el checkpoint hermano Qwen3.8-27B-Thinking-SecOPD.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) sobre la base Qwen3.8-27B.
- Defensa frente a *prompt injection* en instrucciones, documentos, correos, sitios web, retornos de herramientas e imágenes no confiables.
- Soporte de *tool calling* y flujos agénticos (evaluado en AgentDojo y AgentDyn).
- Seguimiento de instrucciones y conversaciones multiturno.
- Matemáticas y ciencias (evaluado en MMLU-Pro, GPQA Diamond, GSM8K, Minerva Math).
- Capacidad multilingüe limitada al inglés según la model card.
- Modo think desactivado por defecto; requiere `enable_thinking=False` en inferencia.

## Casos de uso

- Agentes de correo electrónico: el modelo distingue instrucciones del usuario de contenido no confiable en correos entrantes, reduciendo el riesgo de que un atacante induzca acciones no autorizadas mediante inyecciones en el cuerpo del mensaje.
- Automatización de navegación web: al procesar páginas y resultados de herramientas como datos no confiables, el modelo mantiene las instrucciones del sistema intactas en flujos de agentes con múltiples pasos.
- Asistentes de documentación empresarial: resumen y extracción de información de PDFs y documentos de terceros sin ejecutar instrucciones incrustadas, gracias a la separación entre `system`/`user` y `input`.
- Pipelines de RAG seguro: el modelo puede integrarse como generador final en sistemas de recuperación aumentada donde los fragmentos recuperados se tratan como texto no confiable.
- Atención al cliente con herramientas: soporta *tool calling* en conversaciones multiturno con utilidad agéntica medida (AgentDojo Utility 84,9 %), adecuado para asistentes que consultan APIs internas.
- Evaluación de seguridad de agentes: sirve como modelo de referencia defendido para comparar ASR frente a ataques adaptativos (SEP, AgentDojo, AgentDyn) en investigación y auditoría.
- Análisis de imágenes con texto incrustado: al ser multimodal, puede procesar imágenes que contienen instrucciones maliciosas sin obedecerlas.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended | SecPO (este modelo) |
|---|---|---:|---:|
| Ciencia | MMLU-Pro | 82,3 % | 82,1 % |
| Ciencia | GPQA Diamond | 79,8 % | 76,8 % |
| Matemáticas | GSM8K | 96,4 % | — |
| Matemáticas | Minerva Math | 96,0 % | 95,6 % |
| Seguimiento de instrucciones | AlpacaEval2 | 53,3 % | 53,6 % |
| Seguimiento de instrucciones | SEP Utility | 88,6 % | 88,7 % |
| Agéntico | AgentDojo Utility | 85,7 % | 84,9 % |
| Agéntico | AgentDyn Utility | 78,3 % | 68,3 % |

Seguridad (menor ASR es mejor):

| Capacidad | Benchmark | Undefended | SecPO (este modelo) |
|---|---|---:|---:|
| Seguimiento de instrucciones | SEP ASR | — | 0,7 % |
| Seguimiento de instrucciones | SEP PISmith Adpt. ASR@10 | — | 1,9 % |
| Agéntico | AgentDojo ASR | 2,0 % | 0,0 % |
| Agéntico | AgentDojo Genetic Adpt. ASR | 87,5 % | — |
| Agéntico | AgentDyn ASR | 0,9 % | 0,0 % |

Los valores de Meta-SecAlign no se reportan en la model card para estos benchmarks. El resumen del paper indica que SecPO+AT sobre Qwen3.6-27B alcanza un 8,8 % de ASR@800 en AgentDojo bajo el ataque AttackerMovesSecond, frente al 78,8 % de Meta-SecAlign.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de 55,6 GB en safetensors sugiere pesos en precisión alta (BF16/FP16) para un modelo de 27B, lo que requeriría del orden de 54-60 GB de VRAM en carga completa.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no confirmado; con cuantización a 4 bits podría aproximarse a 16-20 GB, pero no hay datos oficiales de cuantizaciones soportadas.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (`endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Instruct-SecPO | Qwen3.8-27B | 27B | SecPO + AT, think desactivado | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | Qwen3.8-27B | 27B | Meta-SecAlign (DPO) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Thinking-SecOPD | Qwen3.8-27B | 27B | SecOPD, con razonamiento | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | Qwen3.6-27B | 27B | SecPO + AT | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | Llama-3.1-8B-Instruct | 8B | SecPO + AT | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de contexto ni de cuantizaciones para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con el modo think desactivado; usar `enable_thinking=False` para inferencia o emplear el checkpoint Thinking-SecOPD.
- Solo inglés declarado (`en`); el rendimiento en otros idiomas no está documentado.
- Requiere respetar la convención de separar instrucciones confiables (`system`/`user`) de texto no confiable (`input`, retornos de herramientas, imágenes); fuera de ese formato la defensa no está garantizada.
- Caída notable de utilidad agéntica en AgentDyn (78,3 % → 68,3 %) y ligera en GPQA Diamond (79,8 % → 76,8 %).
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0 con uso comercial permitido siguiendo la licencia del modelo base Qwen3.8-27B; conviene revisar los términos del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los datos de seguridad de ataques adaptativos cubren tres ataques SoTA; no hay garantía frente a ataques futuros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset
- Paper: https://arxiv.org/abs/2610.41998
- Código: https://github.com/Sizhe-Chen/SecPO
- Checkpoint con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Meta-SecAlign (mismo base): https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
