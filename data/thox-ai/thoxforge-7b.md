# Thox-ai/ThoxForge-7B

## Resumen

ThoxForge-7B es un ajuste fino mediante LoRA de rango 8 sobre Mistral-7B-Instruct-v0.3, publicado por Thox-ai (THOX.ai) como adaptador en safetensors junto con un GGUF Q4_K_M empaquetado para uso directo. El modelo se presenta como asistente orientado a codigo dentro del ecosistema THOX (ThoxOS, MeshStack), pensado para ejecucion local-first en hardware de clase host y para servir superficies de chat y agentes a traves de un endpoint local de Ollama.

Al tratarse de un adaptador sobre una base de 7.248.023.552 parametros, hereda la arquitectura transformer densa de Mistral-7B-Instruct-v0.3, incluida su ventana de contexto de 32.768 tokens y su tokenizador. El repositorio incluye tanto el adaptador (83,9 MB en safetensors) como el GGUF cuantizado en Q4_K_M (4.372.812.160 bytes), de modo que el artefacto ejecutable se distribuye en un unico repositorio sin necesidad de conversion adicional.

La relevancia actual del modelo radica en su enfoque de despliegue: pesos abiertos bajo licencia Apache-2.0, sin gating, con dos rutas de carga (Transformers + PEFT o llama.cpp/Ollama) y una orientacion explicita a la inferencia en dispositivo. No obstante, la informacion publicada no incluye detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni resultados de evaluacion, lo que limita la comparacion objetiva con otras alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M empaquetado; adaptador en safetensors (precision original del adaptador no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA de rango 8 sobre Mistral-7B-Instruct-v0.3, un transformer denso con atencion de ventana deslizante y contexto de 32.768 tokens en su version base. El adaptador se publica en safetensors (83.945.296 bytes) y se aplica sobre la base mediante PEFT; el repositorio incluye ademas el tokenizador y el GGUF Q4_K_M resultante de la fusion y cuantizacion del adaptador con la base.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens de SFT, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican hiperparametros del ajuste LoRA mas alla del rango 8. La unica innovacion tecnica documentada es la distribucion conjunta de adaptador y GGUF en un mismo repositorio, que elimina el paso de conversion manual para el despliegue en llama.cpp u Ollama.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Mistral-7B-Instruct-v0.3.
- Asistencia orientada a codigo: el modelo se presenta como "code-oriented assistant", aunque no se documentan benchmarks que cuantifiquen esta capacidad.
- Ejecucion local en dispositivo mediante GGUF Q4_K_M (Ollama, llama.cpp).
- Carga como adaptador PEFT sobre la base para inferencia en precision completa o cuantizacion alternativa.
- Integracion con el stack THOX: superficies de chat y agentes de ThoxOS a traves del endpoint local de Ollama, y comparticion entre nodos de una malla MeshStack.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no documentadas explicitamente; la model card menciona superficies de agentes en ThoxOS pero no detalla el comportamiento del modelo en ese rol.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistencia de codigo en local: el GGUF Q4_K_M permite ejecutar el modelo en una maquina de desarrollo sin GPU dedicada mediante Ollama, ofreciendo autocompletado y explicacion de fragmentos de codigo sin enviar datos a la nube.
- Chat integrado en ThoxOS: el modelo sirve las superficies conversacionales del sistema operativo THOX a traves del endpoint local de Ollama, manteniendo los datos del usuario en el dispositivo.
- Despliegue en malla MeshStack: al poder compartirse desde un unico nodo, el modelo actua como servicio de inferencia centralizado para varios dispositivos de la malla, reduciendo la duplicacion de pesos.
- Prototipado rapido con PEFT: el adaptador en safetensors permite a desarrolladores evaluar el ajuste sobre la base Mistral con Transformers, comparar contra la base sin ajustar y experimentar con merges o cuantizaciones propias.
- Pipelines de CI/CD para pruebas de codigo: el modelo puede integrarse como generador de parches o explicaciones en entornos con requisitos de privacidad, al ejecutarse completamente en infraestructura propia.
- Educacion y formacion en programacion: al ser un modelo pequeno y ejecutable en hardware de consumo, sirve para entornos docentes donde no se dispone de acceso a APIs comerciales.
- Investigacion sobre ajustes LoRA: el par adaptador + GGUF facilita estudiar el efecto del rango 8 sobre una base conocida y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: aproximadamente 4,4 GB de pesos mas overhead de contexto; en la practica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada para el adaptador sobre la base en fp16: alrededor de 14,5 GB (7.248 millones de parametros a 2 bytes por parametro) mas overhead de activaciones y cache KV.
- GPU recomendadas: para Q4_K_M, cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070); para fp16, A100 40 GB, H100 o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en configuracion Q4_K_M con 8 GB o mas de VRAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxforge-7b`), llama.cpp (`llama-cli`), Transformers + PEFT para el adaptador. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxForge-7B | 7,25 B | no disponible en la card (base: 32.768) | Apache-2.0 | safetensors (LoRA) + GGUF Q4_K_M | Ajuste LoRA rango 8 sobre Mistral-7B-Instruct-v0.3; sin benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | Apache-2.0 | safetensors, GGUF (comunidad) | Modelo base; ampliamente evaluado y con soporte en vLLM, TGI y llama.cpp |
| CodeLlama-7B-Instruct | 6,74 B | 16.384 | Llama 2 Community License | safetensors, GGUF | Especializado en codigo; licencia con restricciones para uso comercial a gran escala |
| Qwen2.5-Coder-7B-Instruct | 7,62 B | 32.768 | Apache-2.0 | safetensors, GGUF | Orientado a codigo con benchmarks publicados (HumanEval, MBPP); alternativa directa en el mismo rango de tamano |

## Limitaciones y advertencias

- No se publican resultados de evaluacion, por lo que no es posible verificar la mejora del ajuste frente a la base Mistral-7B-Instruct-v0.3 en tareas de codigo.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de la base.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en generacion de codigo y APIs inexistentes; requiere validacion en produccion.
- La model card incluye notas del fundador sobre "libertad creativa" y ausencia de restricciones artificiales, lo que sugiere que el ajuste puede no incluir capas adicionales de alineamiento o filtrado; conviene evaluar el comportamiento en dominios sensibles.
- Al ser un adaptador LoRA, el rendimiento depende de la version exacta de la base Mistral-7B-Instruct-v0.3 y de la correcta aplicacion del chat template `<s>[INST] {prompt} [/INST]`.
- La licencia Apache-2.0 cubre el ajuste y las adiciones del repositorio, pero el uso comercial debe verificar tambien los terminos de la base Mistral.
- El repositorio ThoxForge-7B-GGUF separado es un placeholder sin pesos; el artefacto valido es el GGUF incluido en este repositorio.
- No se documenta soporte de tool calling ni de modo de razonamiento explicito, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxForge-7B
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio placeholder GGUF: https://huggingface.co/Thox-ai/ThoxForge-7B-GGUF
- Perfil de Ollama: Thox-ai/thoxforge-7b (referenciado en la model card)
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
