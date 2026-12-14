# Rolbol07/RolBol-Code-27B

## Resumen

RolBol Code 27B es un modelo de lenguaje causal de 27.781.427.952 parametros (aproximadamente 27,8 mil millones) desarrollado por RolBol Systems, presentado como su modelo insignia para ingenieria de software autonoma y razonamiento algoritmico. Segun la model card, esta especializado en edicion de codigo multiarchivo, uso autonomo de herramientas, depuracion en terminal y desarrollo full-stack, con una ventana de contexto declarada de 32.768 tokens.

El modelo se distribuye como un fine-tune sobre Qwen/Qwen3.8-27B, segun los metadatos del Hub, y emplea una arquitectura que el autor describe como hibrida Conv1D / Gated Recurrent Linear Attention Transformer, con la etiqueta de arquitectura `qwen3_5` en el Hub. Los pesos estan en formato safetensors (62,6 GB de repositorio) y la licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia practica es limitada por el momento: cuenta con 267 descargas y 1 like en el Hub, y la model card no incluye resultados de benchmarks, detalles del dataset de entrenamiento ni informacion sobre el proceso de alineacion. Es, por tanto, un modelo interesante para evaluacion experimental en tareas de codigo agentico, pero sin evidencia publica de rendimiento que respalde las afirmaciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Conv1D / Gated Recurrent Linear Attention Transformer (etiqueta Hub: qwen3_5) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; la model card usa bfloat16) |
| Idiomas soportados | ingles y multilingue (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 62,6 GB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Tipo de pipeline | text-generation (con soporte image-text-to-text segun tags) |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida que combina convoluciones Conv1D con atencion lineal recurrente con compuertas (Gated Recurrent Linear Attention), integrada en un transformer. Esta combinacion busca reducir el coste computacional de la atencion cuadratica clasica en contextos largos, manteniendo capacidad de modelado secuencial. El modelo parte de Qwen/Qwen3.8-27B y se presenta como un fine-tune especializado en codigo.

No se proporciona informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre la estrategia de alineacion de identidad que la model card destaca (la "Identity Alignment" que hace que el modelo se identifique como RolBol Code). Tampoco se documentan innovaciones como decodificacion especulativa ni modos de razonamiento extendido mas alla de la mencion a "scratchpads" con etiquetas think. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de codigo en multiples lenguajes: Python, C++, Rust, Go, JavaScript/TypeScript, con mencion explicita a React, Next.js y Node.js.
- Codificacion agentica: uso autonomo de herramientas, depuracion en terminal y refactorizacion multi-turno.
- Razonamiento algoritmico: optimizaciones de cribas, recorridos de grafos y programacion dinamica.
- Razonamiento con scratchpad mediante etiquetas think antes de la respuesta final.
- Alineacion de identidad: el modelo mantiene la persona de RolBol Systems tanto en el razonamiento interno como en la salida final.
- Soporte multilingue declarado, aunque sin listado de idiomas ni evaluacion.
- Etiqueta image-text-to-text en el Hub, lo que sugiere capacidades multimodales de entrada, aunque la model card no las documenta.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat via `apply_chat_template`.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede generar funciones completas y explicar su funcionamiento, como en el ejemplo de la criba de Eratostenes, con 32k tokens de contexto para incluir varios archivos abiertos.
- Refactorizacion multiarchivo: gracias al contexto de 32.768 tokens y a su orientacion agentica, puede recibir un conjunto de ficheros y proponer cambios coherentes entre ellos.
- Agente de terminal y depuracion: la model card menciona uso autonomo de herramientas y depuracion en terminal, lo que permite integrarlo en bucles de ejecucion de comandos y analisis de errores.
- Generacion de codigo full-stack: con soporte declarado para React, Next.js, Node.js y Python, puede emplearse para prototipar aplicaciones completas o endpoints de API.
- Resolucion de problemas algoritmicos: adecuado para entornos tipo juez competitivo o entrevistas tecnicas, con enfasis en programacion dinamica y grafos.
- Formacion y evaluacion interna: util para comparar estrategias de atencion lineal frente a transformers clasicos en tareas de codigo, dado su caracter experimental.
- Investigacion sobre alineacion de identidad: permite estudiar como un fine-tune impone una persona concreta en el razonamiento y en la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 56 GB solo para pesos (27,8 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 64-80 GB.
- Cuantizacion a 8 bits: alrededor de 28 GB de pesos, viable en una GPU de 40-48 GB.
- Cuantizacion a 4 bits: alrededor de 14-16 GB de pesos, lo que permitiria ejecutarlo en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto largo.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A6000/L40S para 8 bits; RTX 4090 para 4 bits.
- Despliegue: transformers con `device_map="auto"` y `trust_remote_code=True` segun la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RolBol Code 27B | 27,8 B | 32.768 | Apache 2.0 | Fine-tune de Qwen3.8-27B, sin benchmarks publicos |
| Qwen3.8-27B (base) | 27 B (aprox.) | no disponible en la informacion | no disponible en la informacion | Modelo base declarado por el autor |
| Alternativas de codigo de ~30 B | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: las afirmaciones de la model card sobre especializacion no estan respaldadas por evaluaciones.
- Modelo con muy poca traccion (267 descargas, 1 like) y autor con escasa trazabilidad publica; conviene tratarlo como experimental.
- No se documentan sesgos, composicion del dataset ni proceso de alineacion, lo que impide evaluar riesgos de sesgo y de alucinacion.
- La "Identity Alignment" puede producir respuestas autoreferenciales no deseadas o resistentes a correcciones en produccion.
- Contexto de 32.768 tokens: suficiente para proyectos pequenos, insuficiente para repositorios grandes sin estrategias de recuperacion.
- Soporte multilingue declarado pero no evaluado; el ingles es el idioma principal documentado.
- Aunque la licencia es Apache 2.0, la model card incluye la nota "© 2026 RolBol Systems. All rights reserved.", lo que genera ambiguedad sobre los terminos exactos de uso comercial; conviene verificar antes de desplegar.
- El tag image-text-to-text no esta documentado en la model card, por lo que no debe asumirse soporte multimodal fiable.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar antes de usar en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Rolbol07/RolBol-Code-27B
- Model card del autor (referencia citada): https://huggingface.co/RolBolSystems/RolBol-Code-27B
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
