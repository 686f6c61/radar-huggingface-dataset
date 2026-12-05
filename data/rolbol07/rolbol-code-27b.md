# Rolbol07/RolBol-Code-27B

## Resumen

RolBol Code 27B es un modelo de lenguaje causal de 27.781.427.952 parámetros (27,78 B) publicado por RolBol Systems en Hugging Face bajo licencia Apache 2.0. Está especializado en programación autónoma ("agentic coding"), razonamiento algorítmico y arquitectura de sistemas, y se presenta como el modelo insignia de la compañía. Según su model card, deriva del modelo base Qwen/Qwen3.8-27B y emplea una arquitectura híbrida de atención lineal con Conv1D y atención recurrente con compuertas (gated recurrent linear attention), con una ventana de contexto de 32.768 tokens.

El modelo se distribuye en formato safetensors para la librería transformers, con un repositorio de 62,6 GB, y declara soporte para inglés y multilingüe. Su propuesta de valor se centra en el uso de herramientas (tool calling), la depuración en terminal y la refactorización multi-turno, además de una "alineación de identidad" que hace que el modelo se identifique explícitamente como RolBol Code y no como Qwen ni Alibaba.

La información pública disponible es escasa: 223 descargas, 1 like y una model card con afirmaciones cualitativas pero sin resultados de benchmarks, detalles del dataset de entrenamiento ni datos de rendimiento medidos. Esta ficha refleja únicamente lo que el autor declara y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Conv1D y atención lineal recurrente con compuertas (gated recurrent linear attention), según la model card |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible (el repo solo contiene safetensors en bfloat16 según el ejemplo de la model card) |
| Idiomas soportados | Inglés y multilingüe (según etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Tipo de pipeline | text-generation (etiquetas adicionales: image-text-to-text) |
| Librería | transformers |
| Tamaño del repositorio | 62,6 GB |
| Fecha de creación | 2026-11-20 |
| Última actualización | 2026-11-22 |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida que combina convoluciones Conv1D con atención lineal recurrente con compuertas, un diseño que se aleja del transformer denso clásico y que, sobre el papel, reduce el coste computacional de la atención a contextos largos. El modelo tiene 27,78 B de parámetros y una ventana de 32.768 tokens. El ejemplo de código oficial carga el modelo con `AutoModelForCausalLM`, `torch_dtype=torch.bfloat16` y `trust_remote_code=True`, lo que implica que parte de la implementación requiere código remoto del autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otra fase de alineación, ni sobre innovaciones como decodificación especulativa. La model card menciona una "alineación de identidad" que se manifiesta tanto en el espacio de razonamiento (etiquetas think) como en la salida final, pero no detalla el método empleado para conseguirlo. Tampoco se especifica si el ajuste se hizo por fine-tuning completo o por técnicas parametralmente eficientes sobre el modelo base Qwen.

## Capacidades

- Generación de texto y razonamiento general orientado a tareas de ingeniería de software.
- Programación autónoma: uso de herramientas, depuración en terminal y refactorización multi-turno según la model card.
- Razonamiento algorítmico: optimizaciones de criba, recorridos de grafos y programación dinámica.
- Desarrollo full-stack declarado para React, Next.js, Node.js, Python, C++, Rust y Go.
- Modo de razonamiento con etiquetas think en el espacio de borrador antes de la respuesta final.
- Soporte multilingüe (etiqueta "multilingual"), aunque la model card solo garantiza inglés.
- Etiqueta image-text-to-text en Hugging Face, lo que sugiere capacidades multimodales de entrada, aunque la model card no las detalla ni las demuestra.
- Alineación de identidad: el modelo se presenta como RolBol Code y niega ser Qwen, Alibaba o Tongyi.

## Casos de uso

- Refactorización multi-archivo en producción: el modelo puede recibir un conjunto de ficheros y devolver parches coherentes entre ellos, aprovechando su contexto de 32.768 tokens para mantener visibles las interfaces compartidas durante la edición.
- Agente de terminal para depuración: integrado en un bucle de agente, puede leer la salida de comandos, proponer correcciones y volver a ejecutar pruebas, lo que encaja con la capacidad declarada de "terminal debugging".
- Generación de código algorítmico: útil para implementar estructuras de datos y algoritmos clásicos (cribas, recorridos, programación dinámica) donde la model card declara especialización.
- Asistente full-stack en el IDE: con soporte declarado para React, Next.js, Node.js, Python, C++, Rust y Go, puede emplearse para generar componentes, endpoints y migraciones dentro de un mismo proyecto.
- Automatización de pipelines CI/CD: mediante tool calling, el modelo puede invocar linters, ejecutar tests y proponer correcciones automáticas a partir de los fallos reportados.
- Migración de código entre lenguajes: su cobertura declarada de varios lenguajes permite traducir módulos entre, por ejemplo, Python y Go o C++ y Rust, manteniendo la semántica.
- Documentación técnica y explicación de código: puede resumir repositorios y generar documentación a partir de fragmentos largos gracias al contexto de 32k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, SWE-bench ni de ningún otro conjunto de evaluación, y tampoco se han encontrado datos de rendimiento en la búsqueda web.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos (27,78 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 64 GB de VRAM para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 28 GB de pesos, con margen para activaciones; requiere GPUs de 40-48 GB para contextos medios.
- VRAM estimada en cuantización de 4 bits: en torno a 14-16 GB de pesos, lo que podría permitir su ejecución en GPUs de consumo con 24 GB, aunque no se han publicado pesos GGUF ni cuantizaciones oficiales.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 con contexto completo; A6000/L40S de 48 GB para cuantización de 8 bits.
- GPU de consumo: no cabe en bfloat16 en ninguna GPU de consumo actual; en 4 bits podría intentarse en RTX 4090 (24 GB) o RTX 5090, pero sin pesos cuantizados oficiales disponibles.
- Opciones de despliegue: transformers con `trust_remote_code=True` (único método documentado). No se han publicado instrucciones ni pesos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RolBol Code 27B | 27,78 B | 32.768 | Apache 2.0 | Hugging Face, safetensors | Sin benchmarks publicados; requiere `trust_remote_code` |
| Qwen3.8-27B (modelo base declarado) | 27 B (aprox.) | No disponible en esta ficha | No disponible | Hugging Face | Base sobre la que se ajusta RolBol Code; sin datos verificados aquí |
| Alternativas de código de ~30 B | No disponible | No disponible | No disponible | No disponible | No se dispone de información verificable para comparar |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con modelos de la misma categoría. La única referencia concreta es el modelo base declarado por el autor, Qwen/Qwen3.8-27B, del que esta ficha no tiene especificaciones verificadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia medida de rendimiento en código, razonamiento o matemáticas.
- La model card contiene afirmaciones cualitativas ("elite", "flagship") sin datos que las respalden; conviene tratarlas como marketing.
- Riesgo de alucinación no evaluado: no se han publicado estudios de fidelidad ni tasas de error.
- Sesgos desconocidos: no se documenta la composición del dataset ni los procesos de alineación, por lo que no se pueden evaluar sesgos de género, idioma o dominio.
- Cobertura lingüística incierta: la etiqueta indica "multilingual", pero la model card solo garantiza inglés y no especifica qué idiomas adicionales están soportados ni con qué calidad.
- Requiere `trust_remote_code=True`: ejecutar código remoto del autor implica un riesgo de seguridad que debe revisarse antes de usarlo en producción.
- No hay pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- La etiqueta image-text-to-text sugiere multimodalidad, pero no se documenta ni se demuestra; no debe asumirse soporte de visión en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye un aviso de copyright ("All rights reserved") en la model card que podría entrar en tensión con los términos de la licencia; conviene revisarlo con asesoría legal.
- El modelo base es Qwen/Qwen3.8-27B, por lo que hereda las limitaciones y sesgos de dicho modelo, no documentados en esta ficha.
- Repositorio con muy poca tracción (223 descargas, 1 like) y sin comunidad que haya validado su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Rolbol07/RolBol-Code-27B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B (referencia citada por el autor, no verificada en esta ficha)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (repositorio microsoft/sample-app-aoai-chatGPT e issue de VS Code sobre gpt-4.1) no guardan relación con RolBol Code 27B.
