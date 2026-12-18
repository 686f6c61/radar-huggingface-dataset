# StephenDev/qwen35-4b-bpy-lora

## Resumen

`StephenDev/qwen35-4b-bpy-lora` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `unsloth/Qwen3.5-4B`, publicado por el usuario StephenDev en Hugging Face. El repositorio ocupa 0,3 GB, lo que confirma que se trata de pesos de adaptador y no de un modelo completo, y fue entrenado con TRL (1.20.0) sobre el stack de Unsloth, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. El sufijo "bpy" del nombre sugiere un dominio de especializacion concreto (posiblemente Blender Python), aunque la model card no lo explicita.

El modelo resuelve el caso de uso de especializar un LLM de 4.000 millones de parametros en una tarea o dominio acotado mediante un adaptador ligero, reduciendo el coste de entrenamiento y almacenamiento frente a un fine-tuning completo. Es relevante ahora porque el ecosistema de adaptadores LoRA permite a desarrolladores individuales publicar especializaciones sobre modelos base recientes con muy poca infraestructura.

La informacion disponible es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de entrenamiento, ni resultados de benchmarks. Esta ficha documenta lo que se puede verificar y marca explicitamente el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA no declara su rango ni numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador LoRA, 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el checkpoint `unsloth/Qwen3.5-4B`. El entrenamiento se realizo con TRL 1.20.0 y el stack de Unsloth, lo que indica un flujo de ajuste eficiente en memoria (tipicamente con cuantizacion en 4 bits durante el entrenamiento y adaptadores de bajo rango). No se especifica el rango del adaptador, la tasa de aprendizaje, el numero de pasos, el tamano del dataset ni la composicion de los datos.

No hay informacion sobre si se aplicaron tecnicas adicionales como DPO, RLHF, decodificacion especulativa o atencion lineal. Tampoco se documenta si el adaptador modifica solo las capas de atencion, las MLP o ambas. La unica innovacion tecnica verificable es el uso de LoRA sobre un modelo de 4B, lo que permite entrenar y distribuir la especializacion en un archivo de 0,3 GB.

## Capacidades

- Generacion de texto condicionada por el ajuste SFT, heredando las capacidades del modelo base Qwen3.5-4B.
- Razonamiento y generacion de codigo: depende del modelo base; no hay evidencia especifica en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentado.
- El ejemplo de la model card muestra un uso generico de `pipeline("text-generation")` con una pregunta abierta, lo que sugiere que el adaptador mantiene el formato conversacional del modelo base.

## Casos de uso

- Especializacion de dominio sobre Qwen3.5-4B: el adaptador permite aplicar el ajuste SFT a un modelo base de 4B sin reentrenar todos los pesos, util para equipos que quieren una variante afinada en un dominio concreto (por ejemplo, generacion de scripts de Blender Python, si "bpy" se refiere a ello) manteniendo el modelo base intacto.
- Prototipado rapido de asistentes conversacionales: el ejemplo de la model card usa `pipeline("text-generation")` con `device_map="auto"`, por lo que se puede desplegar en una GPU consumer con el modelo base en cuantizacion 4 bits y el adaptador cargado encima.
- Investigacion academica sobre SFT con LoRA: el repo documenta el stack exacto (TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130), lo que lo convierte en una referencia reproducible para experimentos de ajuste eficiente.
- Integracion en pipelines de generacion de codigo: si el ajuste se centro en un lenguaje o framework especifico, el adaptador puede usarse como capa de especializacion sobre el modelo base en herramientas de autocompletado o generacion de scripts.
- Evaluacion comparativa de adaptadores: al ser un LoRA pequeno (0,3 GB), se puede cargar y descargar rapidamente para comparar el efecto del SFT frente al modelo base en tareas concretas.
- Despliegue en entornos con VRAM limitada: al combinar el adaptador con el modelo base cuantizado (por ejemplo, GGUF Q4_K_M), el conjunto cabe en GPUs consumer de 8-12 GB, aunque no hay datos de latencia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base de 4B, en cuantizacion 4 bits se estiman aproximadamente 3-4 GB de VRAM, en 8 bits unos 5-6 GB y en fp16 unos 8-9 GB, mas el overhead del adaptador y del contexto.
- GPU recomendadas: no especificadas. Por tamano del modelo base, una RTX 4090 (24 GB) o una A100/H100 permiten fp16 con contexto amplio; una RTX 3060/4060 de 8-12 GB seria suficiente en cuantizacion 4 bits.
- Cabe en GPU consumer: previsiblemente si, en cuantizacion 4 u 8 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: `transformers` con `pipeline` y `device_map="auto"` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador, aunque el modelo base Qwen3.5-4B suele tener soporte en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StephenDev/qwen35-4b-bpy-lora | 4B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador SFT sobre Qwen3.5-4B |
| unsloth/Qwen3.5-4B | 4B | No disponible | No disponible | Hugging Face | Modelo base sin ajustar |
| Qwen3.5-4B (oficial) | 4B | No disponible | No disponible | Hugging Face | Checkpoint original de Qwen |

No se dispone de datos de rendimiento ni de licencia de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo base, los sesgos de Qwen3.5-4B se trasladan al adaptador.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de contexto o idioma: no documentadas; se desconoce la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en la model card (`licence: license` sin contenido), por lo que no se puede asumir uso comercial sin consultar al autor y a la licencia del modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no hay pipeline declarado y el autor no documenta el dataset de entrenamiento ni el dominio objetivo; el sufijo "bpy" sugiere especializacion en Blender Python pero no esta confirmado. No se recomienda su uso en produccion sin evaluacion previa.
- El adaptador requiere cargar el modelo base `unsloth/Qwen3.5-4B` para funcionar; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/qwen35-4b-bpy-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- TRL: https://github.com/huggingface/trl
