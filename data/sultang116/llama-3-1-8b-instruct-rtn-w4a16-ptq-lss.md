# Sultang116/Llama-3.1-8B-Instruct-RTN-W4A16-PTQ-LSS

## Resumen

Este repositorio contiene una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. Se trata de un checkpoint de investigación generado mediante cuantización post-entrenamiento RTN (round-to-nearest, sin calibración) con esquema weight-only W4A16: los pesos se almacenan en enteros de 4 bits agrupados en bloques de 128 con simetría, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` queda excluida de la cuantización.

El objetivo declarado por el autor no es ofrecer un modelo de propósito general, sino servir de material para un estudio sobre cómo la cuantización post-entrenamiento afecta al comportamiento de modelos de lenguaje empleados en simulación social, por ejemplo en tareas de predicción de respuestas a encuestas y de efectos de tratamiento. El checkpoint se compara contra el modelo base en bfloat16.

La relevancia práctica es doble: por un lado, demuestra el coste de calidad de una receta de cuantización agresiva sin calibración (RTN) frente al modelo original; por otro, al estar empaquetado con compressed-tensors y verificado en vLLM 0.25.0, sirve como referencia reproducible para pipelines de despliegue con pesos de 4 bits. El repositorio ocupa 5,7 GB y acumula 21 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados W4A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128k tokens) |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, group size 128, observer memoryless_minmax, RTN sin calibracion; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Llama-3.1-8B-Instruct, un transformer decoder-only de Meta con 8.030 millones de parámetros. Este repositorio no reentrena ni ajusta el modelo: aplica una cuantización post-entrenamiento sobre la revisión `0e9e39f249a16976918f6564b8830bc894c89659` del checkpoint original. La receta RTN asigna 4 bits a los pesos con agrupación de 128 elementos, cuantización simétrica y observador `memoryless_minmax`, sin fase de calibración con datos. Las activaciones no se cuantizan y se mantienen en bfloat16, de ahí la designación A16.

Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0 (según `config.json`), y el autor verificó la carga y generación con vLLM 0.25.0. El repositorio incluye `recipe.yaml` con la receta exacta y `agent30_build.json` con metadatos de construcción. También se publica un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`, lo que permite verificar la integridad de los pesos descargados. No se documentan datos de entrenamiento adicionales, RLHF ni DPO porque el proceso es puramente de compresión.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.1-8B-Instruct, con la pérdida de calidad propia de la cuantización W4A16 (véase la sección de benchmarks).
- Soporte de instrucciones y formato chat del modelo base, incluidas las etiquetas think si el modelo original las emplea en su plantilla.
- Razonamiento multi-turno y contexto largo, sujeto a la ventana del modelo base.
- Capacidades multilingües del modelo original, aunque el autor no documenta evaluación específica por idioma en este checkpoint.
- No se documenta soporte explícito de tool calling, function calling ni modo agente específico para esta versión cuantizada; dichas capacidades dependerían del modelo base y de la plantilla de chat empleada.
- No incluye visión ni audio.

## Casos de uso

- Estudio de robustez frente a cuantización: comparar las respuestas de este checkpoint con las del modelo en bfloat16 en tareas de simulación social (encuestas, efectos de tratamiento) para medir la degradación introducida por RTN W4A16.
- Despliegue con restricciones de memoria: servir el modelo con vLLM en GPUs de 16 GB o menos, aprovechando que los pesos ocupan aproximadamente la mitad que en bfloat16 y que `lm_head` se mantiene en precisión completa.
- Evaluación de pipelines de cuantización: usar `recipe.yaml` y los hashes publicados como referencia reproducible para validar herramientas como llm-compressor y compressed-tensors en entornos de CI.
- Prototipado de asistentes conversacionales de bajo coste: aprovechar el formato instruct y el contexto largo del modelo base para pruebas internas donde la fidelidad absoluta no sea crítica.
- Generación de texto a escala en investigación académica: ejecutar experimentos por lotes con throughput alto gracias a la reducción de memoria de los pesos de 4 bits.
- Verificación de integridad en producción: emplear `SHA256SUMS` y `ckpt_sha` para auditar que los pesos desplegados coinciden con los publicados antes de incorporarlos a un pipeline.
- Referencia negativa en estudios de cuantización: documentar el coste de RTN sin calibración frente a alternativas como GPTQ o AWQ, que el propio autor menciona en su estudio.

## Benchmarks y rendimiento

| Modelo | Perplejidad (WikiText-2 raw, ventanas de 2048) | Incremento de PPL | MMLU 5-shot | Recuperación MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (RTN W4A16) | 7,992 | +10,76 % | 0,6510 | 95,36 % |

Los datos proceden de la model card del autor. La perplejidad se calcula sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, siguiendo la metodología de los artículos de GPTQ y AWQ. La recuperación MMLU indica que el modelo cuantizado conserva el 95,36 % de la precisión del base en esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6-7 GB solo para pesos en W4A16, más overhead de activaciones, caché KV y runtime; con contexto largo la caché KV puede dominar el consumo.
- GPU recomendadas: A100, H100 o L40S para producción con contexto largo; RTX 4090, RTX 4080 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12-16 GB o más, dependiendo de la longitud de contexto y del tamaño de lote.
- Opciones de despliegue: vLLM 0.25.0 es la opción verificada por el autor (`vllm serve Sultang116/...`); el formato compressed-tensors pack-quantized está pensado para este runtime. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 8,03 B | no disponible (heredado del base) | W4A16, RTN sin calibracion | Llama 3.1 Community | Hugging Face, 21 descargas |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128k tokens | ninguna (bf16) | Llama 3.1 Community | Hugging Face, oficial de Meta |
| Versiones GPTQ o AWQ de Llama-3.1-8B-Instruct | 8,03 B | 128k tokens | W4A16 con calibracion | Llama 3.1 Community | Multiples repositorios comunitarios |

La comparación directa con GPTQ y AWQ es pertinente porque el propio autor los cita como alternativas en su estudio; sin embargo, no se aportan resultados numéricos de esos métodos en la información disponible, por lo que no se puede cuantificar la diferencia de calidad.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigación: el autor indica que no está ajustado ni evaluado para otros usos distintos de la simulación social.
- Pérdida medible de calidad: +10,76 % de perplejidad y una recuperación MMLU del 95,36 % frente al base, consecuencia de aplicar RTN sin calibración.
- RTN es la receta de cuantización más simple; es previsible que GPTQ o AWQ con calibración obtengan mejores resultados, aunque no se aportan cifras comparativas.
- Riesgo de alucinación y sesgos: heredados del modelo base Llama-3.1-8B-Instruct; no se documenta ninguna mitigación adicional en este checkpoint.
- Idiomas: no se especifica evaluación multilingüe para esta versión cuantizada.
- Licencia: Llama 3.1 Community License, con obligaciones de atribución ("Built with Llama") y sujeción a la política de uso aceptable de Llama 3.1; conviene revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` antes de cualquier uso comercial.
- Compatibilidad de runtime limitada: verificado en vLLM 0.25.0 con compressed-tensors; otros motores de inferencia no están documentados.
- Repositorio con muy poca tracción (21 descargas, 0 likes) y sin pipeline declarado; no hay garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
