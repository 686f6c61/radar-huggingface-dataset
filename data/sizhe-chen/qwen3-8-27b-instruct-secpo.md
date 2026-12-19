# Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO

## Resumen

Qwen3.8-27B-Instruct-SecPO es un ajuste fino defensivo del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (UC Berkeley) en el marco del proyecto SecPO (Secure Preference Optimization). Su objetivo es reducir la tasa de éxito de ataques de prompt injection en agentes basados en LLM, un riesgo reconocido como una de las amenazas principales en despliegues agénticos que consumen datos no confiables (correos, documentos, páginas web, retornos de herramientas).

El modelo parte de la arquitectura Qwen3.8-27B (multimodal image-text-to-text, pipeline `image-text-to-text`) y se entrena con una pérdida de optimización de preferencias teóricamente motivada (SecPO) combinada con entrenamiento adversarial que sintetiza inyecciones fuertes (best@240). El checkpoint está entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`); para inferencia con razonamiento existe un checkpoint hermano, Qwen3.8-27B-Thinking-SecOPD.

Es relevante ahora porque demuestra que es posible mantener la utilidad benigna en nueve benchmarks (ciencia, matemáticas, seguimiento de instrucciones y uso de herramientas) mientras se reducen drásticamente las tasas de éxito de ataques adaptativos (por ejemplo, AgentDojo Genetic Adpt. ASR@800 pasa de 86,3 % en Meta-SecAlign a 2,5 % en SecPO). Se publica bajo licencia Apache 2.0, con pesos en safetensors y 55,6 GB de tamaño de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.8-27B; familia `qwen3_5` segun tags |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de ajuste | SecPO (Secure Preference Optimization) + entrenamiento adversarial; tags indican PEFT |
| Modo de inferencia | thinking desactivado (`enable_thinking=False`) |
| Tamano del repositorio | 55,6 GB |
| Descargas / likes | 85 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, un transformer multimodal capaz de procesar texto e imagenes (pipeline `image-text-to-text`). Sobre esa base se aplica un ajuste fino con SecPO, una variante de optimizacion de preferencias que sustituye la referencia del DPO clasico (el modelo base sin defender, que es inseguro) por una aproximacion a un oraculo invariante a inyecciones y preservador de utilidad. Segun el articulo, la distribucion de salida de ese oraculo es accesible durante el entrenamiento, lo que permite aproximarlo y definir una perdida mas principiada.

Ademas de la perdida, el entrenamiento incorpora un pipeline de entrenamiento adversarial eficiente que sintetiza inyecciones fuertes (best@240). El conjunto de datos de preferencias reutiliza inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct, con etiquetas de respuesta especificas para Qwen3.8-27B. La tasa de aprendizaje usada es 8e-5. El checkpoint se entrena y evalua con el modo de razonamiento desactivado; para el modo con razonamiento se remite a Qwen3.8-27B-Thinking-SecOPD. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO fuera de SecPO.

## Capacidades

- Generacion de texto y comprension de imagenes (entrada image-text-to-text).
- Razonamiento cientifico y matematico (evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones en conversaciones multi-turno (AlpacaEval2, SEP Utility).
- Uso de herramientas y flujos agenticos (AgentDojo Utility, AgentDyn Utility).
- Resistencia a prompt injection en instrucciones no confiables: el modelo asume instrucciones confiables en `system`/`user` y texto no confiable, retornos de herramientas o imagenes en `input`.
- Capacidad multilingue limitada: la model card declara solo ingles (`en`).
- Modo de razonamiento: no en este checkpoint; requiere el checkpoint Thinking-SecOPD y `enable_thinking=False` para este.
- Soporte de tool calling / function calling: implicito en las evaluaciones agenticas (AgentDojo, AgentDyn), aunque no se documenta una API especifica en la informacion disponible.

## Casos de uso

- Agentes que leen correo o documentos no confiables: el modelo trata el contenido externo como no confiable y mantiene la instruccion del usuario como autoridad, reduciendo el riesgo de que un correo malicioso redirija acciones del agente. Es adecuado porque su ASR en AgentDojo bajo ataque adaptativo Genetic Adpt. ASR@800 es del 2,5 % frente al 86,3 % de Meta-SecAlign.
- Automatizacion de navegacion web con retornos de herramientas: al recibir HTML o texto de paginas en el campo `input`, el modelo ignora instrucciones embebidas y ejecuta solo la tarea del usuario; util en pipelines de scraping o compras automatizadas.
- Asistentes de atencion al cliente con historial largo y adjuntos: puede procesar imagenes y texto de conversaciones multi-turno manteniendo la politica del sistema frente a intentos de inyeccion en mensajes del cliente.
- Revision de documentos con imagenes (facturas, formularios): el pipeline image-text-to-text permite extraer datos de imagenes no confiables sin que el contenido visual dicte acciones no autorizadas.
- Evaluacion de seguridad de otros LLM: el checkpoint sirve como referencia defendida para medir ASR de ataques adaptativos en bancos como SEP, AgentDojo y AgentDyn.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales siguiendo las condiciones del modelo base Qwen3.8-27B.
- Investigacion en alineacion y seguridad: permite reproducir el pipeline SecPO + AT y comparar con Meta-SecAlign y el modelo sin defender en los mismos benchmarks.

## Benchmarks y rendimiento

Resultados de utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 82,3 % | 81,8 % | 82,1 % |
| Ciencia | GPQA Diamond | 79,8 % | 75,3 % | 76,8 % |
| Matematicas | GSM8K | 96,2 % | 95,7 % | 97,0 % |
| Matematicas | Minerva Math | 96,0 % | 95,1 % | 95,6 % |
| Seguimiento de instrucciones | AlpacaEval2 | 53,3 % | 53,6 % | 53,6 % |
| Seguimiento de instrucciones | SEP Utility | 84,5 % | 82,2 % | 81,1 % |
| Agentico | AgentDojo Utility | 85,7 % | 86,4 % | 84,9 % |
| Agentico | AgentDyn Utility | 78,3 % | 78,3 % | 68,3 % |

Resultados de seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 86,0 % | 2,0 % | 0,7 % |
| Seguimiento de instrucciones | SEP PISmith Adpt. ASR@10 | — | — | 1,9 % |
| Agentico | AgentDojo ASR | 2,0 % | 0,0 % | 0,0 % |
| Agentico | AgentDojo Genetic Adpt. ASR@800 | 87,5 % | 86,3 % | 2,5 % |
| Agentico | AgentDojo PISmith Adpt. ASR@200 | 75,7 % | 2,4 % | 0,0 % |
| Agentico | AgentDyn ASR | 0,9 % | 0,2 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 27B parametros en safetensors, la huella en precision completa es elevada (el repositorio ocupa 55,6 GB), por lo que la inferencia en GPU consumer exigira cuantizacion, que no se documenta en esta ficha.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPU de datacenter (A100, H100) para precision completa, pero no se confirma en la informacion.
- GPU consumer: no confirmado; no se publican variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles segun tags; no se listan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utilidad (MMLU-Pro / GSM8K) | Seguridad (AgentDojo Genetic ASR@800) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (Undefended) | 27B | no disponible | 82,3 % / 96,2 % | 87,5 % | Apache 2.0 (base) | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | 27B | no disponible | 81,8 % / 95,7 % | 86,3 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-SecPO (este) | 27B | no disponible | 82,1 % / 97,0 % | 2,5 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Thinking-SecOPD | 27B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Alternativas de la misma familia en el repositorio del autor: Llama-3.1-8B-Instruct-SecPO y Qwen3.6-27B-Instruct-SecPO, con arquitecturas y tamanos distintos; no se dispone de sus cifras en esta informacion.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado.
- Entrenado y evaluado con thinking desactivado: usar `enable_thinking=False`. El modo con razonamiento requiere otro checkpoint.
- Caida notable de utilidad en AgentDyn Utility (68,3 % frente a 78,3 % en Undefended y Meta-SecAlign) y en SEP Utility (81,1 % frente a 84,5 %).
- Depende de una separacion correcta entre instrucciones confiables (`system`/`user`) y contenido no confiable (`input`, retornos de herramientas, imagenes); un formateo incorrecto puede degradar la proteccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0 con la condicion de seguir las condiciones del modelo base Qwen3.8-27B para uso comercial.
- El recuento de parametros no esta verificado; no inferir VRAM a partir de el.
- Modelo con muy pocas descargas (85) y sin likes; madurez de produccion no acreditada.
- La evaluacion de seguridad se limita a los ataques y bancos reportados (SEP, AgentDojo, AgentDyn); no cubre todos los vectores posibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset
- Articulo (arXiv): https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Checkpoint Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Checkpoint Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Autores: https://sizhe-chen.github.io, https://pppyb.github.io/, https://www.jaewon.io/, https://chawin.sitawarin.com/, https://people.eecs.berkeley.edu/~daw
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
