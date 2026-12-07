# wesjos/Qwen3.8-27B-GrumpyCoder-LoRA

## Resumen

Qwen3.8-27B-GrumpyCoder-LoRA es un adaptador PEFT LoRA de estilo entrenado sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario wesjos. Su proposito no es ampliar el conocimiento del modelo, sino modificar su registro conversacional para adoptar una personalidad de "ingeniero senior gruñon": respuestas tecnicas directas, sin preambulos, con un tono seco y cierta sardoneria. El adaptador ocupa unos 42 MB (41.962.216 bytes en 128 tensores) y contiene 10.485.760 parametros entrenables, apenas el 0,038% de los 27.780 millones del modelo base.

Tecnicamente se trata de un LoRA de rango 16 con alpha 32 y dropout 0 (escala en tiempo de ejecucion de 2,0), aplicado exclusivamente a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atencion completa del modelo base (capas 3, 7, 11 hasta 63). No toca MLPs, embeddings, la torre de vision ni las proyecciones de atencion lineal, de modo que las capacidades de conocimiento y multimodalidad del modelo original quedan intactas.

El adaptador se entreno contra la version pre-cuantizada en NF4 `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` y se distribuye bajo licencia Apache-2.0. El autor ofrece tres formatos de uso: el adaptador PEFT de este repositorio, una version GGUF para llama.cpp y una version fusionada en BF16 (55,6 GB) verificada tensor a tensor. Su relevancia es la de un ejemplo practico de personalizacion de estilo mediante LoRA de bajo rango sobre un modelo grande, con un coste de almacenamiento minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B con atencion hibrida (capas de atencion completa y lineal) y torre de vision |
| Parametros totales | 10.485.760 parametros entrenables (adaptador); 27.780 millones en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenado sobre NF4 4-bit (bitsandbytes); adaptador en safetensors; version GGUF disponible para llama.cpp |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado; BF16 fusionado en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.8-27B, un transformer con atencion hibrida que combina 16 capas de atencion completa con capas de atencion lineal, e incluye una torre de vision que lo habilita para entrada de imagen y texto. El LoRA utiliza rango 16, alpha 32 y dropout 0, lo que resulta en una escala de 2,0 en tiempo de ejecucion. Los modulos objetivo son unicamente las cuatro proyecciones de atencion de las capas de atencion completa, lo que explica el reducido numero de parametros entrenables y preserva el resto de la red.

El entrenamiento se realizo contra la build pre-cuantizada en NF4 de Unsloth, lo que permite cargar el adaptador sobre esa variante sin pasos adicionales de cuantizacion. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el autor describe el objetivo como "style-only", es decir, un ajuste de estilo que no aporta conocimiento nuevo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional con un registro directo, seco y sin preambulos, orientado a respuestas tecnicas.
- Razonamiento tecnico y explicaciones por capas sobre arquitectura de modelos, segun los ejemplos de la model card.
- Soporte de tool calling y uso de agentes en entornos de terminal, con recuperacion ante errores (por ejemplo, correccion de rutas en Windows durante la ejecucion de scripts).
- Capacidades multilingues limitadas a ingles y chino, segun los tags del repositorio.
- Conservacion de las capacidades multimodales del modelo base (torre de vision intacta), aunque no se documentan ejemplos de uso con imagen.
- No se documenta un modo de razonamiento extendido ni etiquetas think especificas del adaptador.

## Casos de uso

- Asistencia tecnica a desarrolladores: el modelo responde con explicaciones directas y sin rodeos sobre que capas tocar al entrenar un LoRA, como muestran los ejemplos de la model card, lo que encaja en herramientas de soporte interno para equipos de ML.
- Agentes de codigo en terminal: el adaptador mantiene el tool calling del modelo base y un tono conciso, adecuado para harnesses de agentes que ejecutan scripts y corrigen errores de entorno de forma autonoma.
- Revision de codigo con feedback sin adornos: util en pipelines de CI/CD donde se quiere un comentario tecnico breve y critico en lugar de explicaciones extensas.
- Chat de acompanamiento para ingenieros: la personalidad gruñona y sardonica puede emplearse en asistentes internos con tono marcado, siempre que el equipo acepte ese registro.
- Prototipado de personajes para roleplay tecnico: sirve como base para experimentar con personalizacion de estilo mediante LoRA de bajo rango sin reentrenar el modelo completo.
- Demostraciones de bajo coste de adaptacion: con 42 MB de adaptador, es util para ensenar el flujo PEFT sobre un modelo de 27.780 millones de parametros en entornos docentes o de investigacion.
- Despliegue ligero en llama.cpp: la version GGUF permite probar el estilo en hardware modesto sin cargar los pesos completos en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo ocupa unos 42 MB, pero requiere cargar el modelo base Qwen3.8-27B para funcionar.
- La model card no especifica requisitos de VRAM; como referencia, la variante fusionada en BF16 pesa 55,6 GB, lo que exige al menos una GPU con 80 GB (A100, H100) o reparto multi-GPU.
- La build NF4 de Unsloth reduce el peso del modelo base y puede permitir inferencia en GPUs de 24 GB (RTX 4090) con cuantizacion adicional, aunque no se documentan cifras oficiales.
- Opciones de despliegue: transformers con PEFT, llama.cpp mediante el repositorio GGUF y la version fusionada en BF16 para servidores de inferencia.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GrumpyCoder-LoRA | 10,49 M entrenables sobre base de 27,78 B | no disponible | Adaptador de estilo LoRA | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Modelo generalista multimodal | apache-2.0 | Hugging Face |
| wesjos/Qwen3.8-27B-GrumpyGuy | 27,78 B fusionado | no disponible | Mismos pesos en BF16 sin adaptador | apache-2.0 | Hugging Face |
| wesjos/Qwen3.8-27B-GrumpyGuy-LoRA-GGUF | Adaptador en GGUF | no disponible | Mismo adaptador para llama.cpp | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador modifica solo el estilo; no aporta conocimiento nuevo y hereda todos los sesgos y limitaciones del modelo base.
- Riesgo de alucinacion propio de un modelo de 27.780 millones de parametros, sin mitigaciones documentadas en la model card.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte de castellano.
- El tono gruñon y sardonico puede resultar inadecuado en atencion al cliente o contextos donde se espere cortesia; conviene evaluarlo antes de produccion.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de la build NF4 de Unsloth empleada en el entrenamiento.
- No se documentan la longitud de contexto efectiva, el dataset de entrenamiento ni evaluaciones cuantitativas, lo que dificulta estimar su robustez en produccion.
- El repositorio registra 64 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyCoder-LoRA
- Version GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy-LoRA-GGUF
- Version fusionada en BF16: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build NF4 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
