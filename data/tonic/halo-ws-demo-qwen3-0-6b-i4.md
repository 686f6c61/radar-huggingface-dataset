# Tonic/halo-ws-demo-qwen3-0.6b-i4

## Resumen

`Tonic/halo-ws-demo-qwen3-0.6b-i4` es un checkpoint derivado de `Qwen/Qwen3-0.6B` publicado por el usuario Tonic en el marco de la White Circle Halo Competition (Track 2, ft-hf). No es un modelo entrenado desde cero: parte de los pesos públicos de Qwen3-0.6B y aplica una codificación verificada en el espacio de pesos (weight-space encoding) en int4 con bloques de 64 elementos y `pin=true` sobre todas las matrices de pesos 2-D del modelo base.

El artefacto resultante almacena códigos int8 junto con escalas fp32 en `model.safetensors`, más un fichero `quant_meta.json` que describe la dequantización (`q * scale` por bloque). El objetivo declarado es demostrar que es posible reducir el tamaño del checkpoint manteniendo la perplejidad dentro de un margen controlado (delta de +0,2998 sobre un slice de WikiText-2, con un límite de guarda de 0,5).

Es relevante ahora porque ejemplifica una línea de trabajo de compresión de pesos orientada a competiciones y a despliegue eficiente de modelos pequeños (0,6 B de parámetros) con licencia Apache 2.0, aunque el propio autor reconoce que la "emit-skill" aún no ha sido demostrada por un modelo entrenado y que el artefacto se construyó con el esquema de referencia verificado por el verificador de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-0.6B); codificacion weight-space int4, block=64, pin=true |
| Parametros totales | 751.632.384 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 con bloques de 64 (codigos int8 + escalas fp32 por bloque) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (+ quant_meta.json para dequantizacion) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3-0.6B`, un transformer decoder-only de 0,6 B de parámetros. Sobre ese modelo base, el checkpoint aplica una codificación en el espacio de pesos: todas las matrices 2-D se cuantizan a int4 con bloques de 64 elementos y `pin=true`, almacenando los códigos como int8 y las escalas como fp32. La dequantización se realiza multiplicando cada código por la escala de su bloque (`q * scale`). El tamaño del repositorio pasa de 1503,3 MB a 997,6 MB (66,4 % del original).

No se documenta un proceso de entrenamiento adicional (ni LoRA ni fine-tune completo) más allá de la propia codificación; la model card indica que el checkpoint es un "LoRA/adapter or full fine-tune produced by Halo" dentro de la competición, pero no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La evaluación se realizó sobre un slice sembrado de 256 muestras del conjunto de test de WikiText-2.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código heredados del modelo base Qwen3-0.6B, aunque no se documentan evaluaciones específicas en esta ficha.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- La model card menciona "etiquetas think" como parte del ecosistema Qwen3, pero no se confirma su comportamiento en este checkpoint.

## Casos de uso

- Demostración de compresión de pesos en competición: el checkpoint sirve como artefacto de referencia para validar el esquema de codificación int4 block=64 con `pin=true` dentro de la White Circle Halo Competition, reproduciendo medidas de tamaño y perplejidad con `python -m competition.ws_demo`.
- Despliegue en entornos con memoria limitada: al reducir el repo de 1503,3 MB a 997,6 MB, permite servir un modelo de 0,6 B en GPUs consumer o incluso en CPU con cuantización adicional, manteniendo una perplejidad de 3,9108 frente a 3,6111 del base.
- Evaluación de pipelines de cuantización: útil como caso de estudio para medir el impacto de la codificación int4 por bloques sobre la perplejidad (delta +0,2998) antes de aplicar la técnica a modelos mayores.
- Generación de texto conversacional ligera: el pipeline `text-generation` y el tag `conversational` permiten integrarlo en demos de chat o asistentes de bajo coste, siempre que se acepte la pérdida de calidad frente al base.
- Integración con TGI y endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` facilitan su despliegue en infraestructuras de inferencia estándar para pruebas de latencia y throughput.
- Reproducibilidad de experimentos: el fichero `quant_meta.json` y el comando de evaluación permiten reproducir las mediciones de tamaño y perplejidad en un slice sembrado de WikiText-2, útil para auditorías de competición.

## Benchmarks y rendimiento

| Metrica | Base Qwen/Qwen3-0.6B | Tonic/halo-ws-demo-qwen3-0.6b-i4 |
|---|---|---|
| Tamano del checkpoint | 1503,3 MB | 997,6 MB (66,4 %) |
| Perplejidad (WikiText-2, 256 muestras sembradas) | 3,6111 | 3,9108 (delta +0,2998) |
| Emit-skill check | no superado (rel=None) | no demostrado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6 B con pesos int4 (códigos int8 + escalas fp32), el checkpoint ocupa ~997,6 MB en disco; en memoria de GPU se puede estimar en torno a 1-2 GB incluyendo overhead de activaciones y KV cache, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs consumer (RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, por el tamaño del checkpoint (0,6 B de parámetros).
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`); no se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tonic/halo-ws-demo-qwen3-0.6b-i4 | 751.632.384 | no disponible | apache-2.0 | Hugging Face (1411 descargas, 1 like) | Codificacion int4 block=64 sobre Qwen3-0.6B; ppl 3,9108 en WikiText-2 |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | apache-2.0 | Hugging Face | Modelo base; ppl 3,6111 en el mismo slice |
| Otros modelos de 0,6 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La model card indica explícitamente que la "emit-skill" aún no ha sido demostrada por un modelo entrenado y que el artefacto se construyó con el esquema de referencia verificado por el verificador.
- La perplejidad empeora respecto al base (3,9108 frente a 3,6111, delta +0,2998), lo que implica una pérdida de calidad medible en generación de texto.
- No se documentan idiomas soportados ni evaluaciones multilingües; no asumir cobertura más allá de lo que herede Qwen3-0.6B.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en este checkpoint.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de 0,6 B, el riesgo es inherentemente alto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de competición sin garantías de producción.
- El estado de entrenamiento/evaluación figura como "in progress" en la model card, por lo que los resultados pueden cambiar.
- El checkpoint requiere dequantización explícita (`q * scale` por bloque) usando `quant_meta.json`; no es un safetensors estándar cargable directamente por `transformers` sin el flujo de dequantización.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-demo-qwen3-0.6b-i4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio Halo (competición): https://github.com/whitecircle/halo
- Resultados en vivo de la competición: https://huggingface.co/Tonic/halo-demo-v1
