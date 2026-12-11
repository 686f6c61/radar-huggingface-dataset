# staccs/Qwen3.5-0.8B-lecore-assimilated

## Resumen

staccs/Qwen3.5-0.8B-lecore-assimilated es un derivado del modelo Qwen/Qwen3.5-0.8B publicado por el usuario staccs (equipo openzoo) el 16 de agosto de 2026. Se presenta como un "open bake", es decir, un experimento de asimilación de circuitos computacionales sobre los pesos base mediante la herramienta leCore, que aplica filtrado espectral basado en la distribución de Marchenko-Pastur. El modelo conserva la arquitectura y los pesos del Qwen3.5-0.8B original, con 873.438.784 parámetros reales según el safetensors, y se distribuye en precisión completa (bfloat16) bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño (sub-1000M) de la familia Qwen3.5 con capacidades multimodales (image-text-to-text) y contexto propio de la familia; por otro, es un caso de estudio de un intento de modificación de pesos que, según la propia model card, no ha superado su puerta de validación. El autor retira explícitamente las afirmaciones de versiones anteriores (circuitos SHA-256, QWork/1, Leanify/1) y declara el estado del bake como abierto y no probado.

El repositorio ocupa 8,1 GB e incluye safetensors en bfloat16 (1,63 GiB en un solo archivo) y un archivo adicional `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra. No incluye GGUF cuantizados, pese a la etiqueta `gguf` presente en los tags de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`), con capas de atención lineal Gated DeltaNet + SwiGLU según la model card |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16); la etiqueta `gguf` aparece en los tags pero la model card indica que no hay GGUF cuantizado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 1,63 GiB en 1 archivo); repo total 8,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5 y se declara como `Qwen3_5ForConditionalGeneration`, lo que implica una cabeza de generación condicional compatible con entradas de imagen y texto (pipeline `image-text-to-text` en los tags). La model card menciona un host "Gated DeltaNet + SwiGLU" con capas de atención lineal adicionales como sitio ejecutable de los circuitos, lo que sugiere una arquitectura híbrida con mecanismos de atención lineal además de la atención estándar. No se proporcionan detalles sobre el número de capas, dimensión oculta, cabezas de atención ni composición del dataset de entrenamiento original.

Sobre el proceso de modificación: el autor aplica leCore (herramienta MIT de AnOversizedMooseWithSocks) mediante `assimilate.sh --eval` con ajustes por defecto, ejecutado en una RTX 3060 de 12 GB el 2026-08-16. La técnica declarada es filtrado espectral basado en Marchenko-Pastur, orientada a comprimir o aislar componentes espectrales de los pesos. Sin embargo, la propia puerta de validación del repositorio registra fallos en `stock-loader` (el config declara `Qwen3_5ForConditionalGeneration` pero la receta nombra `Qwen3_5ForCausalLM`) y en `forward-reads-circuit` (el checkpoint preparado no tiene mapa de pesos), y deja pendientes las pruebas de identidad base, trazas SHA-256, Leanify y Node. En la práctica, no hay evidencia de que los pesos hayan sido modificados de forma efectiva: el modo declarado es `card revision (no weights changed)`.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-0.8B.
- Procesamiento image-text-to-text según el pipeline declarado y la clase `Qwen3_5ForConditionalGeneration`.
- Soporte de tool calling en sintaxis nativa de la familia (`qwen_hermes` / `qwen35_xml`), con el formato `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` descrito en la model card.
- Capacidad potencial de emitir llamadas `sha256(hex)` y `leanify(fragment)` en el slot de herramientas nativo, según el work list abierto; no verificada en este commit.
- Razonamiento multi-paso y uso como agente: no confirmado en la información disponible para este commit.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con técnicas de filtrado espectral: el repositorio sirve como artefacto reproducible para estudiar la aplicación de Marchenko-Pastur sobre pesos de un transformer pequeño, comparando el checkpoint resultante con el base.
- Investigación sobre validación de modificaciones de pesos: la puerta de validación documentada (filas `stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant`, `card`) es un ejemplo práctico de protocolo de verificación para publicaciones de modelos derivados.
- Prototipado de asistentes conversacionales en inglés de bajo coste: con 873M parámetros y 1,63 GiB en bfloat16, el modelo cabe en GPUs de consumo y permite iterar rápidamente en entornos de desarrollo.
- Evaluación de tool calling en modelos pequeños: la sintaxis nativa `qwen_hermes`/`qwen35_xml` permite probar pipelines de function calling en un modelo sub-1000M sin necesidad de infraestructura grande.
- Docencia y formación: el par base/derivado con una model card que documenta fallos y estados pendientes es útil para enseñar buenas prácticas de trazabilidad y reproducibilidad en IA abierta.
- Pruebas de integración con transformers y vLLM: el repositorio declara compatibilidad con ambos cargadores en safetensors, lo que permite validar pipelines de despliegue antes de escalar a modelos mayores de la familia Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; además, el estado del bake indica que no se ha generado ningún token desde ningún checkpoint de la familia según la sección TensorFold, y la fila `forward-reads-circuit` figura como fallida.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,72 GiB totales según la tabla de la model card (1,63 GiB de pesos más overhead).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; la model card confirma compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (usada para el bake), y en cualquier GPU con 4 GB o más.
- Opciones de despliegue: transformers y vLLM con safetensors según la model card; no hay GGUF en el repositorio, por lo que llama.cpp y Ollama no están soportados directamente con los archivos publicados.
- Soporte ROCm, MLX y MPS: anunciado como "coming" mediante TensorFold, con PRs abiertos (#4, #5, #6) pero sin token generado desde ningún checkpoint según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-lecore-assimilated | 873M | no disponible | Apache-2.0 | Derivado experimental con bake abierto; validación incompleta |
| Qwen/Qwen3.5-0.8B (base) | ~873M (no confirmado en la informacion) | no disponible | Apache-2.0 | Modelo oficial upstream, referencia canónica de la familia |
| Otros derivados de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos sub-1000M multimodales) no está disponible en la información proporcionada. El base Qwen3.5-0.8B es el referente directo y la única alternativa documentada; cualquier comparación de rendimiento carece de datos publicados en este repositorio.

## Limitaciones y advertencias

- El bake no ha superado la puerta de validación: `stock-loader` y `forward-reads-circuit` fallan, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes. El autor declara el modo `card revision (no weights changed)`.
- El config declara `Qwen3_5ForConditionalGeneration` mientras que la receta nombra `Qwen3_5ForCausalLM`, lo que provoca incompatibilidad con el cargador estándar.
- El archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto, lo que dificulta la trazabilidad de su contenido.
- No hay plantilla de chat upstream (`Chat template: none upstream`), lo que complica el uso conversacional directo sin definir una manualmente.
- Idioma limitado al inglés según el campo `language`; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; el modelo base Qwen3.5-0.8B tampoco aporta datos al respecto en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero la falta de validación del derivado traslada al usuario la responsabilidad de verificar el comportamiento real de los pesos.
- No hay GGUF cuantizado pese a la etiqueta `gguf`, lo que limita el despliegue en entornos de bajos recursos vía llama.cpp u Ollama.
- El soporte en ROCm, MLX y MPS está en PRs abiertos y no verificado; no se ha generado ningún token desde ningún checkpoint según el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Herramienta leCore: https://github.com/AnOversizedMooseWithSocks/leCore
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Commit upstream: `2fc06364715b967f1860aea9cf38778875588b17`
- Commit del bake: `831d5cd8aa2ac0ecd7e25d39760af4abde0b26e689929cc15c966fe9c2c44f38`
