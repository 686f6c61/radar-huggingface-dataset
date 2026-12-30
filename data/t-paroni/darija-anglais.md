# t-paroni/darija-anglais

## Resumen
`t-paroni/darija-anglais` es una conversión a ONNX cuantizada en 8 bits (q8) del modelo `oddadmix/50M-Darija-English-v1`, publicada con el objetivo de ejecutarlo directamente en el navegador mediante transformers.js. Se trata, por tanto, de un artefacto de despliegue y no de un modelo entrenado desde cero: los autores del modelo original son los responsables del entrenamiento y esta ficha refleja únicamente lo que declara la model card y los metadatos de Hugging Face.

El modelo de partida tiene 50 millones de parámetros y está orientado a la generación de texto con foco en dariya (árabe marroquí) e inglés, según se deduce de su nombre. Con este tamaño y esta cuantización, el repositorio ocupa 0,1 GB, lo que lo hace apto para inferencia en cliente web o entornos muy restringidos de memoria.

Su relevancia es limitada y de nicho: sirve como ejemplo de pipeline de conversión y cuantización para transformers.js de un modelo pequeño de bajo recurso, pero no cuenta con descargas ni likes, no declara idiomas soportados y no publica benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (inferida del pipeline text-generation y del tag llama; no detallada en la model card) |
| Parametros totales | 50M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8 (ONNX cuantizado en 8 bits) |
| Idiomas soportados | No disponibles (el nombre del modelo base sugiere dariya e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento
La model card describe únicamente una conversión ONNX comprimida (q8) del modelo `oddadmix/50M-Darija-English-v1` para su uso en navegador. El modelo original fue creado por sus autores; lo único nuevo en este repositorio es la conversión. Los metadatos incluyen la etiqueta `llama` junto a `text-generation`, lo que apunta a una arquitectura de la familia Llama, pero no se especifican número de capas, dimensión oculta, cabezas de atención ni mecanismo de atención.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO, SFT). Tampoco se documenta ninguna innovación técnica más allá de la propia cuantización q8 para transformers.js.

## Capacidades
- Generación de texto autoregresiva en el pipeline `text-generation`.
- Ejecución en navegador mediante transformers.js y pesos ONNX.
- Posible uso bilingüe dariya-inglés, inferido del nombre del modelo base, sin confirmación en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.
- No se documenta capacidad multilingüe más allá de lo sugerido por el nombre.

## Casos de uso
- Prototipado de inferencia en navegador: el modelo puede cargarse con transformers.js en una aplicación web cliente gracias a sus pesos ONNX q8 de 0,1 GB, lo que permite demostraciones sin backend.
- Pruebas de concepto de generación de texto en dariya: útil para experimentar con texto en árabe marroquí en entornos educativos o de investigación, aunque sin garantías de calidad al no haber benchmarks.
- Evaluación de pipelines de cuantización: sirve como referencia para validar el proceso de conversión ONNX q8 de modelos pequeños y comprobar su comportamiento frente al modelo original.
- Aplicaciones offline de baja huella: su tamaño reducido permite incluirlo en entornos con memoria muy limitada donde no caben modelos de miles de millones de parámetros.
- Filtrado o completado de texto sencillo en formularios web: generación de continuaciones cortas en cliente sin llamadas a servidor, aceptando la calidad limitada de un modelo de 50M.
- Banco de pruebas para comparar latencia de ejecución en navegador entre cuantizaciones ONNX, usando este repositorio como caso de estudio reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en ONNX q8; la memoria en tiempo de ejecución es del orden de cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (por ejemplo, RTX 3060 o superiores) y en equipos sin GPU dedicada vía CPU.
- Opciones de despliegue: transformers.js (opción declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque la conversión a GGUF sería teóricamente posible a partir del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t-paroni/darija-anglais | 50M | No disponible | ONNX q8 | apache-2.0 | Hugging Face, 0 descargas |
| oddadmix/50M-Darija-English-v1 | 50M | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables de dariya-inglés de tamaño similar en la documentación proporcionada.

## Limitaciones y advertencias
- Modelo de 50M de parámetros: la calidad de generación será muy inferior a la de modelos de miles de millones, con alta probabilidad de texto incoherente o repetitivo.
- Riesgo elevado de alucinación y de errores gramaticales, agravado por la ausencia de benchmarks y de documentación sobre entrenamiento.
- No se declaran idiomas soportados ni longitud de contexto, por lo que no hay garantías de cobertura lingüística ni de ventana útil.
- Es una conversión de terceros: los posibles sesgos y defectos del modelo original se heredan y no han sido evaluados en este repositorio.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de producción.
- Repositorio sin descargas ni likes y sin documentación técnica: no es apto para producción sin una evaluación previa propia.
- La cuantización q8 puede degradar la calidad respecto al modelo original en FP32/BF16.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/t-paroni/darija-anglais
- Modelo base: https://huggingface.co/oddadmix/50M-Darija-English-v1
