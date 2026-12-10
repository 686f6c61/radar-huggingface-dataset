# staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin es una distribución en formato GGUF de un modelo de la familia Qwen4 con arquitectura mixta de expertos (MoE), publicada por el usuario staccs como parte de su flota "QwenCoin" y construida sobre la cuantización dinámica de SC117. El modelo parte de una versión "abliterated" del Qwen4-35B-A3B, es decir, una variante a la que se le ha suprimido el comportamiento de rechazo mediante técnicas de edición de pesos, y se ofrece en ocho niveles de cuantización dinámica (UD) que van desde UD-IQ2_XS hasta UD-Q8_K_XL.

La relevancia de esta ficha es doble: por un lado, documenta un caso de empaquetado y cuantización orientado a inferencia local en hardware de consumo y estaciones de trabajo con GPU de gran memoria; por otro, ilustra prácticas de publicación poco ortodoxas (marcas propias, capas de verificación de razonamiento, referencias a "tensor transplant") que conviene leer con cautela. El repositorio ocupa 238,4 GB y acumula más de 6.000 descargas, lo que indica interés real pese a la ausencia de validación independiente.

Los datos disponibles son fragmentarios: la model card describe formatos, tamaños y requisitos de memoria, pero no incluye resultados de benchmarks ni detalles del entrenamiento original del modelo base. Todo lo que sigue distingue explícitamente entre lo declarado por el autor y lo que no está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiquetas del repositorio; detalles no disponibles |
| Parámetros totales | 34.531.328 (dato de config.json reportado en la información); la nomenclatura "35B-A3B" sugiere ~35B totales con ~3B activos |
| Parámetros activos | ~3B según la nomenclatura del nombre; no confirmado en la información |
| Longitud de contexto | No disponible como cifra explícita; la model card usa 8.192 tokens para el cálculo de KV cache y etiqueta el modelo como "long-context" |
| Tipos de cuantización | UD-IQ2_XS, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q8_K_XL |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp); incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un transformer MoE de la familia Qwen4, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (deducido de la nomenclatura "35B-A3B", no confirmado en la model card). El repositorio es una cuantización del modelo `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, que a su vez deriva de un Qwen4-35B-A3B al que se aplicó "abliteration", una técnica de edición de pesos que elimina la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. La model card menciona técnicas de "tensor transplant", "leanify" y "tensorfold", así como una capa LoRA de rango 2, pero no se aportan detalles técnicos verificables sobre ninguna de ellas. El autor también referencia un modo "circuits" que aparece como "pending bake" y un archivo de safetensors de circuitos que ningún manifiesto cubre, lo que sugiere un pipeline de publicación incompleto.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos y modo de pensamiento, según las etiquetas "reasoning" del repositorio; el comportamiento exacto no está documentado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque no se detalla el codificador visual ni la resolución soportada.
- Contexto largo, según la etiqueta "long-context"; la cifra concreta no está disponible.
- Comportamiento "uncensored" por la abliteración, orientado a red-teaming y evaluación de robustez.
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agente autónomo: no disponible; la model card menciona una capa de verificación Leanify/1 para razonamiento de agentes, pero es un componente externo, no una capacidad del modelo.

## Casos de uso

- Evaluación de robustez y red-teaming: la variante abliterated permite estudiar cómo responde el modelo a prompts adversarios sin las negativas del modelo original, útil en equipos de seguridad que necesitan medir sesgos y comportamientos límite de forma controlada.
- Inferencia local en estaciones de trabajo: con cuantizaciones de 22,79 a 33,75 GiB, el modelo cabe en GPUs de 36 GB o en un Strix Halo de 128 GB, lo que permite desplegarlo en un equipo de sobremesa para tareas de generación y análisis sin depender de la nube.
- Procesamiento de documentos largos en inglés o chino: el contexto extendido y la naturaleza MoE permiten resumir y extraer información de informes extensos con un coste de cómputo por token relativamente bajo gracias a los ~3B parámetros activos.
- Asistencia conversacional bilingüe: para productos dirigidos a mercados anglófonos y sinófonos, el modelo cubre los dos idiomas declarados sin necesidad de modelos separados.
- Investigación sobre cuantización dinámica: los ocho niveles UD permiten comparar la degradación de calidad entre IQ2 y Q8 sobre el mismo checkpoint, un caso de estudio útil para quien diseñe pipelines de cuantización.
- Prototipado de pipelines multimodales: el pipeline `image-text-to-text` permite experimentar con entrada de imagen y texto en local, aunque la falta de documentación sobre el componente visual limita su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV en fp16 a 8.192 tokens, 0,16 GiB según el autor):
  - UD-IQ2_XS: 22,95 GiB totales.
  - UD-Q2_K_XL: 25,94 GiB.
  - UD-Q3_K_XL: 28,92 GiB.
  - UD-IQ4_XS: 29,99 GiB.
  - UD-Q4_K_M: 32,92 GiB.
  - UD-Q4_K_XL: 33,91 GiB.
  - UD-Q5_K_XL: 40,39 GiB.
  - UD-Q8_K_XL: 58,17 GiB.
- GPU recomendadas: ninguna de las cuantizaciones cabe en una GPU de 24 GB según la tabla del autor; las de hasta 33,91 GiB caben en 36 GB (por ejemplo, una RTX 5090 de 32 GB queda justo por debajo y no se garantiza); las de 40 y 58 GiB requieren 128 GB de memoria unificada, como el Strix Halo con 107,87 GiB de pool HIP medido.
- Consumer GPU: no cabe en GPUs de 24 GB; en 32 GB solo con cuantizaciones muy agresivas y sin margen para KV.
- Despliegue: llama.cpp en versiones >= b12971 (PR #33626, soporte nativo qwen4), con backends HIP, Vulkan y Metal. TensorFold para ROCm, MLX y MPS está anunciado pero sus loaders siguen en PRs abiertos y, según el propio autor, no se ha generado ningún token desde esos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin | ~35B totales / ~3B activos (según nombre) | No disponible (≥8.192 en cálculos) | Apache-2.0 | GGUF | Ocho cuantizaciones UD; sin benchmarks publicados |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | ~35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF | Modelo base directo de esta ficha; misma familia de cuantizaciones |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | ~35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF | Variante de cuantización de 12–16 GB citada en la model card; no verificada |
| SC117/Qwen4-35B-A3B-abliterated-Strata | ~35B totales / ~3B activos | No disponible | Apache-2.0 | No disponible | Variante "Strata v1.2" citada en la model card; sin datos técnicos |

No se dispone de información sobre modelos comparables de otros autores con datos verificables de rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones de calidad de cuantización publicadas, por lo que no se puede afirmar qué degradación introduce cada nivel UD.
- La abliteración elimina salvaguardas: el modelo está diseñado para no rechazar peticiones, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación externas.
- Sesgos: no documentados; los modelos abliterated suelen conservar y amplificar sesgos del modelo base al eliminar la capa de rechazo.
- Riesgo de alucinación: no cuantificado; sin evaluaciones de fidelidad no se puede estimar.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la cadena de derivaciones deberían verificarse de forma independiente; la model card no aclara la procedencia exacta del Qwen4 original.
- Pipeline de publicación incompleto: el modo "circuits" figura como "pending bake" y hay un safetensors de circuitos sin manifiesto, lo que indica artefactos no validados.
- Componentes externos sin verificar: Leanify/1, TensorFold y las referencias a "tensor transplant" no tienen implementación pública validada; TensorFold no ha generado tokens según el propio autor.
- El tamaño de 238,4 GB del repositorio exige planificación de almacenamiento; descargar una sola cuantización requiere usar el mecanismo de descarga selectiva de Hugging Face.
- La cifra de parámetros totales de config.json (34.531.328) es inconsistente con la nomenclatura "35B" y con el tamaño de los pesos; conviene tratarla como dato dudoso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
