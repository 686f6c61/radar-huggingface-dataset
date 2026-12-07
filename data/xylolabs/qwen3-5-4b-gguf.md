# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es la conversión a formato GGUF del modelo Qwen3.5-4B desarrollado por el equipo Qwen de Alibaba. Esta versión, publicada por Xylolabs, empaqueta los pesos originales en un único fichero Q4_K_M de 2,910 GB optimizado para inferencia con llama.cpp, junto con una importance matrix (imatrix) de 3,13 MB que mejora la calibración de la cuantización. El modelo base cuenta con 4.205.751.296 parámetros y está pensado para generación de texto conversacional.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3.5 en hardware de consumo: con solo 2,9 GB de pesos cuantizados, cabe holgadamente en GPUs como la RTX 4090 (24 GB) o incluso en equipos con memoria unificada, y el autor declara soporte de contexto de hasta 256K tokens en todas las configuraciones de hardware listadas. La model card reporta una divergencia KL de 0,009382 frente a BF16 en WikiText-2 y un acuerdo top-1 del 95,235%, lo que indica una pérdida de calidad muy contenida respecto al modelo original.

El modelo base Qwen3.5 introduce una arquitectura híbrida con Gated Delta Networks y mezcla de expertos dispersa (MoE), entrenamiento multimodal de fusión temprana y cobertura de 201 idiomas y dialectos. La licencia Apache 2.0 facilita su uso comercial. Esta conversión GGUF está etiquetada con idiomas inglés y coreano, aunque el modelo subyacente declara una cobertura lingüística mucho mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks + mezcla de expertos dispersa (MoE) según la model card del modelo base |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (según tabla de hardware del autor de la cuantización) |
| Tipos de cuantizacion | Q4_K_M (con fichero imatrix asociado) |
| Idiomas soportados | en, ko (etiquetas del repo GGUF); el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina Gated Delta Networks con una mezcla de expertos dispersa, diseñada para obtener alto rendimiento de inferencia con baja latencia y coste reducido. Según la model card upstream, el entrenamiento incorpora fusión temprana sobre tokens multimodales, lo que otorga al modelo capacidades de visión y lenguaje unificadas, y un escalado de aprendizaje por refuerzo sobre entornos multiagente con distribuciones de tareas progresivamente complejas. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

La conversión GGUF realizada por Xylolabs excluye el módulo de predicción multi-token (multi-token prediction) del modelo original. La cuantización Q4_K_M se ha calibrado con una importance matrix propia, y el autor documenta que la sustitución del Q4_K_M anterior redujo la divergencia KL en WikiText-2 de 0,039976 a 0,009382 y en texto held-out de 0,038364 a 0,010765. El fichero imatrix se distribuye por separado (3,13 MB) y se usa para la calibración, no para la inferencia.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5, aunque esta conversión GGUF es solo de texto (excluye el módulo de predicción multi-token y no incluye las capacidades de visión del modelo original).
- Capacidades multilingües: el repo etiqueta inglés y coreano; el modelo base declara 201 idiomas y dialectos.
- Soporte de contexto largo de hasta 256K tokens según la tabla de hardware del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio de generación de texto.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) para esta conversión GGUF.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con 2,9 GB de pesos Q4_K_M, el modelo se ejecuta en una RTX 4090 o en un Mac con memoria unificada, permitiendo un chatbot privado sin dependencia de la nube y con contexto de hasta 256K tokens para conversaciones largas.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite resumir contratos, informes técnicos o expedientes completos en una sola pasada, algo inviable con modelos de contexto corto en hardware de consumo.
- Generación de código en pipelines de desarrollo: el modelo base destaca en benchmarks de código según la model card upstream; la versión GGUF puede integrarse en herramientas de autocompletado o revisión de código ejecutadas localmente en CI/CD.
- Atención al cliente automatizada en coreano e inglés: las etiquetas de idioma del repo (en, ko) lo hacen adecuado para soporte bilingüe en mercados de habla inglesa y coreana, con despliegue en servidores modestos.
- Prototipado e investigación en entornos con recursos limitados: investigadores pueden evaluar el comportamiento de la familia Qwen3.5 en una sola GPU consumer antes de escalar a versiones mayores o a infraestructura cloud.
- Despliegue en dispositivos edge o estaciones DGX Spark: la tabla del autor lista compatibilidad con DGX Spark (128 GB unificados) y Mac Studio, lo que habilita inferencia en entornos de borde con contexto completo.
- Traducción y localización asistida: aunque el repo etiqueta solo en y ko, el modelo base cubre 201 idiomas, por lo que puede emplearse para traducción con validación previa de calidad en idiomas no etiquetados.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas:

| Metrica | Q4_K_M | BF16 (referencia) |
|---|---|---|
| WikiText-2 KL | 0,009382 | 0 (referencia) |
| WikiText-2 top-1 | 95,235% | 100% |
| Chat KL | 0,008959 | 0 (referencia) |
| Chat top-1 | 95,451% | 100% |
| Held-out KL | 0,010765 | 0 (referencia) |
| Held-out top-1 | 95,088% | 100% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta conversión GGUF. La model card upstream incluye una figura de benchmarks del modelo base, pero sus valores numéricos no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para los pesos Q4_K_M; el espacio adicional depende de la longitud de contexto (hasta 256K tokens) y del tamaño de la caché KV.
- GPU recomendadas según el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 5090 y modelos con al menos 24 GB; también en equipos con memoria unificada como Mac Studio M5 Max/Ultra y DGX Spark.
- Opciones de despliegue: llama.cpp (build específico indicado por el autor o superior), con soporte de `llama-cli` y plantilla de chat `--jinja`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF | 4.205.751.296 | 256K (según autor) | GGUF Q4_K_M | Apache 2.0 | Cuantización con imatrix; KL 0,009382 en WikiText-2 |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible en el texto | safetensors | Apache 2.0 | Modelo original con capacidades multimodales |
| Otras cuantizaciones GGUF del mismo base | 4.205.751.296 | no disponible | GGUF | Apache 2.0 | El autor menciona comparaciones con AtomicChat, LocalScribe, Unsloth, bartowski y ggml-org en BENCHMARKS.md |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La conversión GGUF es solo de texto: excluye el módulo de predicción multi-token y no incorpora las capacidades de visión del modelo base Qwen3.5.
- Las etiquetas de idioma del repo (en, ko) son más restrictivas que la cobertura declarada del modelo base (201 idiomas); la calidad en otros idiomas no está validada en esta ficha.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad específicas para esta cuantización.
- La cuantización Q4_K_M introduce una pérdida medible de fidelidad (top-1 del 95,235% en WikiText-2), aceptable para la mayoría de usos pero relevante en tareas de alta precisión.
- El contexto de 256K tokens requiere memoria adicional para la caché KV; la tabla del autor asume hardware con amplio margen de VRAM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base y las licencias de las dependencias (llama.cpp).
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El build de llama.cpp recomendado es concreto (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8); versiones anteriores pueden no cargar correctamente el fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/LICENSE
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks de cuantizaciones: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
