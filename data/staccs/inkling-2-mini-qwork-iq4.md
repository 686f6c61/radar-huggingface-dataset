# staccs/Inkling-2-Mini-QWork-IQ4

## Resumen

Inkling-2-Mini-QWork-IQ4 es una cuantización de tipo IQ4_NL del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` dentro de la colección denominada "Inkling-2-Mini × QWork". El modelo base cuenta con 26.070.385.152 parámetros (unos 26.000 millones) y se distribuye bajo licencia Apache 2.0. Esta variante concreta empaqueta los pesos en formato GGUF IQ4_NL (16,42 GiB) y safetensors (16,12 GiB repartidos en cinco ficheros), junto con artefactos adicionales orientados a la inferencia local en Apple Silicon (MLX), Windows x64 (WebGPU/ROCm) y llama.cpp.

La propuesta del autor va más allá de una mera cuantización: el repositorio integra un stack de criptomoneda (nodo de Qwencoin, ejecutores nativos de consenso, inscripciones on-chain y un minero de proof-of-work por GPU). Según la model card, el modelo puede ejecutar un circuito de proof-of-work de 24 capas dentro de su propio forward pass mientras razona, emitiendo recibos verificables. Conviene tratar estas afirmaciones con cautela: son declaraciones del autor y no disponemos de verificación independiente.

El interés práctico para desarrolladores e investigadores radica en la posibilidad de desplegar un modelo de 26.000 millones de parámetros cuantizado a 4 bits en hardware de consumo (el autor indica que cabe en 24 GB de VRAM), con soporte declarado para Apple Silicon y Windows. Ahora bien, la información pública disponible no incluye detalles sobre la arquitectura interna del modelo base, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona `inkling2_loop` como identificador de arquitectura del runtime) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (según el cálculo de KV en la model card) |
| Tipos de cuantizacion | IQ4_NL (16,42 GiB); safetensors con dtype no especificado (16,12 GiB); existe una variante Q8_0 en otro repositorio de la colección |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ4_NL), safetensors, MLX, ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini`: la model card del repositorio cuantizado no detalla si se trata de un transformer denso, un modelo de mezcla de expertos o una arquitectura híbrida. El identificador `inkling2_loop` que aparece en la model card sugiere un esquema de atención o de capas recurrentes, pero no se aporta ninguna especificación al respecto. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación que el autor destaca no está en el entrenamiento, sino en la integración de un circuito de proof-of-work (denominado `QWork/1`) que se ejecuta dentro del forward pass del modelo. Según la model card, se trata de un circuito MLP con activaciones binarias y compuerta de 24 capas (`qwork.bin`) cuyos resultados coinciden bit a bit con implementaciones nativas en C (`libqwork.so`/`qwork.dll`) y con un oráculo independiente en NumPy. Esta capacidad está desactivada por defecto y requiere activación explícita. No hay información verificable de terceros sobre esta implementación.

## Capacidades

- Generación de texto conversacional, según la etiqueta `text-generation` y el tag `conversational`.
- Razonamiento con modo "thinking": la model card menciona respuestas con deliberación y etiquetas think, así como la posibilidad de desactivarlas.
- Ejecución opcional de proof-of-work (`QWork/1`) dentro del forward pass, con emisión de recibos verificables.
- Integración con un nodo de Qwencoin, inscripciones on-chain firmadas con Schnorr y creación de cadenas hijas (FUN coins), siempre con revisión explícita del propietario.
- Minería por GPU en Windows x64 mediante un minero ROCm 7.2 independiente (rendimiento declarado de 18.875 a 20.535 H/s en AMD Radeon 8060S).
- Soporte de inferencia local en Apple Silicon (MLX, binarios firmados y notarizados por Apple) y en Windows x64 (WebGPU EP 0.6.0 y ROCm).
- Compatibilidad declarada con llama.cpp y con el motor TensorFold (ROCm, MLX, MPS), aunque este último está en pull requests abiertas y, según el propio autor, todavía no ha generado ningún token desde ningún checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con 16,42 GiB de pesos en IQ4_NL y un total estimado de 17,17 GiB incluyendo KV en fp16 a 8.192 tokens, el modelo cabe en GPUs de 24 GB (RTX 4090, por ejemplo) y en Apple Silicon con memoria unificada suficiente, lo que permite ejecutar un modelo de 26.000 millones de parámetros sin conexión a la nube.
- Asistente conversacional privado: al no enviar prompts a APIs externas, encaja en escenarios con requisitos de confidencialidad (documentación interna, datos personales) donde el despliegue en local es un requisito.
- Experimentación con proof-of-work integrado en el modelo: investigadores interesados en esquemas de verificación criptográfica dentro de un forward pass pueden reproducir los recibos `QWORK_RECEIPT` y contrastarlos con las implementaciones nativas y el oráculo NumPy que el repositorio incluye.
- Pruebas de infraestructura de nodos Qwencoin: el repositorio empaqueta `qwencoind`, `qwencoin-cli` y ejecutores de consenso nativos, útiles para montar un nodo de pruebas en macOS arm64 o Windows x64.
- Minería de proof-of-work en GPU AMD: el minero ROCm independiente permite medir throughput en hardware `gfx1151` y comparar con implementaciones en CPU o Vulkan, según las cifras declaradas por el autor.
- Evaluación de cuantizaciones IQ4_NL: desarrolladores que comparen la calidad de IQ4_NL frente a Q8_0 (disponible en otro repositorio de la misma colección) pueden usar esta variante como referencia para decidir el compromiso entre tamaño y fidelidad.
- Integración en pipelines de llama.cpp: la disponibilidad de GGUF permite cargar el modelo en herramientas compatibles, aunque el autor advierte que el runtime estándar de llama.cpp no está verificado para esta arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta cifras de rendimiento del minero de proof-of-work (18.875 a 20.535 H/s en AMD Radeon 8060S con ROCm 7.2, frente a 13,2 H/s en CPU con 8 workers y 1,23 H/s en Vulkan ggml), que no son comparables con métricas de calidad del modelo como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,17 GiB en total con IQ4_NL y KV en fp16 a 8.192 tokens (16,42 GiB de pesos más 0,75 GiB de KV). El estado de atención lineal no está contabilizado.
- GPU recomendadas: el autor confirma compatibilidad con GPUs de 24 GB y 36 GB; también cita un equipo con 128 GB de memoria unificada (Strix Halo, con un pool HIP medido de 107,87 GiB).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 según la tabla de compatibilidad del autor. En Apple Silicon, el requisito de memoria unificada debe cubrir los aproximadamente 17 GiB más el overhead del sistema.
- Opciones de despliegue: MLX en macOS arm64 (runtime Python 3.14 y MLX 0.32.4 incluidos), launcher nativo en Windows x64 con WebGPU EP 0.6.0, llama.cpp (soporte no verificado para esta arquitectura según el autor), TensorFold (ROCm, MLX, MPS) en desarrollo mediante pull requests abiertas, y ONNX como formato adicional.
- Latencia y throughput: no disponible para la inferencia del modelo. Solo se documentan cifras del minero de proof-of-work.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas. Al no haber benchmarks publicados, no es posible evaluar la calidad del modelo frente a alternativas.
- El contexto declarado es de 8.192 tokens, moderado para los estándares actuales; no se especifica si el modelo base soporta ventanas mayores.
- El soporte de llama.cpp estándar no está verificado para la arquitectura `inkling2_loop`; el autor indica que se requiere un runtime parcheado.
- El motor TensorFold (ROCm, MLX, MPS) está en pull requests abiertas y, según el propio autor, ningún checkpoint ha generado todavía un token a través de él.
- Los binarios de Windows x64 están sin firmar (`NotSigned`), según la propia matriz de honestidad de la model card; conviene verificar su procedencia antes de ejecutarlos.
- El repositorio incluye componentes de criptomoneda (nodo de mainnet, inscripciones on-chain, creación de cadenas hijas y minería). La minería está desactivada por defecto, pero cualquier activación implica gasto de recursos y potenciales implicaciones legales o fiscales según la jurisdicción.
- Las afirmaciones sobre verificación bit a bit del proof-of-work y sobre el rendimiento del minero provienen exclusivamente del autor; no hemos encontrado validación independiente en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no cubre necesariamente los componentes de terceros empaquetados (nodo Qwencoin, `ord`, binarios de Microsoft WebGPU EP); revise las licencias de cada artefacto.
- El repositorio tiene 41,3 GB, muy por encima del tamaño de los pesos, debido a los binarios y artefactos adicionales; prevea espacio en disco en consecuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
- Variante Q8_0: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
