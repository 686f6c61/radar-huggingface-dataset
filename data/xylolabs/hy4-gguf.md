# Xylolabs/Hy4-GGUF

## Resumen

Hy4 es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, distribuido originalmente en formato BF16 y aquí convertido a GGUF por Xylolabs para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) de gran escala, con 769.907.408.797 parámetros totales según los metadatos de safetensors, orientado a tareas conversacionales y de razonamiento multimodal en inglés y chino.

La relevancia de esta ficha concreta radica en que Xylolabs publica cuantizaciones GGUF listas para producción, con calibración mediante imatrix y una tabla de divergencia KL frente al modelo BF16 que permite evaluar la pérdida de calidad de cada nivel de compresión. El repositorio incluye también los proyectores de visión (`mmproj`) en BF16 y Q8_0, lo que habilita inferencia multimodal completa con llama.cpp.

El modelo base pertenece a la familia Hy de Tencent y se distribuye bajo la Tencent Hy License 1.0, una licencia «other» con condiciones específicas de uso que conviene revisar antes de un despliegue comercial. El tamaño del repositorio (2477,3 GB) y el hecho de que cada cuantización se reparta en 13 partes reflejan la magnitud del modelo: incluso la cuantización más agresiva (IQ2_XXS) ocupa 219,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 769.907.408.797 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens según configuración de hardware (32K, 64K, 256K, 512K, 1M en tablas del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyectores de visión BF16 y Q8_0; calibración imatrix |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp), 13 partes por cuantización |

## Arquitectura y entrenamiento

Hy4 es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal: el pipeline declarado es image-text-to-text, y el repositorio incluye proyectores de visión separados (`mmproj-Hy4-BF16.gguf` de 2,7 GB y `mmproj-Hy4-Q8_0.gguf` de 1,6 GB) que se cargan junto al modelo de texto. Los metadatos confirman el tag `moe` y un total de 769.907.408.797 parámetros; no se dispone del número de parámetros activos por token ni del detalle de la composición del dataset de entrenamiento.

En cuanto al proceso de cuantización, Xylolabs emplea calibración imatrix (archivos `Hy4.imatrix.gguf` y `Hy4.imatrix.ub12288.gguf`, ambos de 2,4 GB) y publica métricas de fidelidad frente al BF16: divergencia KL media y acuerdo top-1 sobre WikiText-2, datos de chat y texto reservado. La conversión requiere una versión específica de llama.cpp (PR #32517) que aún no está fusionada en la rama principal. No se han publicado detalles sobre RLHF, DPO ni composición del corpus en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes combinada con texto (image-text-to-text) mediante los proyectores de visión incluidos.
- Razonamiento y respuesta a instrucciones en formato chat (soporte de plantilla Jinja con `--jinja`).
- Inferencia cuantizada con llama.cpp, incluyendo offload de expertos a RAM del sistema (`--n-cpu-moe`).
- Soporte de contextos largos escalables según hardware: desde 32K hasta 1M tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre tool calling, function calling, modo thinking explícito ni capacidades de audio.

## Casos de uso

- Asistente conversacional multimodal en local: con la cuantización IQ3_S (328 GB) en una Mac Studio M5 Ultra de 512 GB se puede servir un chatbot que acepte imágenes y texto con 512K de contexto, útil para análisis de documentos escaneados y capturas.
- Análisis de documentación técnica con imágenes: el modelo puede recibir diagramas, esquemas de arquitectura o capturas de pantalla junto a preguntas en inglés o chino, aprovechando el proyector de visión Q8_0 (1,6 GB) para reducir memoria.
- Procesamiento de corpus largos en chino e inglés: con Q8_0 en 8×H200 y 1M de contexto se pueden resumir o extraer información de expedientes completos sin trocear, algo relevante para revisión legal o auditoría documental.
- Despliegue en infraestructura con memoria unificada: en un DGX Spark o Mac Studio de 128 GB no cabe el modelo de texto, pero la tabla del autor permite planificar el salto a 256 GB (IQ2_XXS) o 512 GB (IQ3_S) según el presupuesto.
- Servicio de inferencia con llama-server: el flag `--n-cpu-moe 78` permite mantener los pesos de expertos en RAM del sistema y reservar la VRAM para atención y KV cache, habilitando despliegues en una sola H100 (80 GB) con 32K de contexto.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL publicados (por ejemplo, Q4_K_M con KL 0,0920 en WikiText-2 frente a 0,0336 del BF16) permiten elegir el nivel de compresión en función del presupuesto de calidad, útil en pipelines de investigación que necesitan reproducibilidad.
- Investigación en multimodalidad open source: al ser un GGUF ejecutable en llama.cpp, sirve para experimentar con modelos MoE multimodales de gran escala sin depender de infraestructura propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (flash attention off) | 1541,7 GB | 0,0336 | 95,1% | — | — | — | — |
| Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 | 92,8% | 0,0188 | 95,5% |
| Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 | 91,3% | 0,0408 | 93,8% |
| AngelSlim Q4_K_M | 470,2 GB | 0,1464 | 88,3% | 0,2315 | 88,8% | 0,0713 | 91,9% |
| IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 | 87,3% | 0,1535 | 88,1% |
| AngelSlim IQ2 | 332,4 GB | 0,5673 | 76,9% | 0,4303 | 83,5% | 0,2802 | 83,8% |
| IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 | 80,7% | 0,4522 | 80,3% |

## Requisitos de hardware

- VRAM/RAM estimada: la cuantización más pequeña (IQ2_XXS) ocupa 219,4 GB; Q4_K_M 464,1 GB; Q8_0 818,5 GB. A esto hay que sumar el proyector de visión (1,6-2,7 GB) y la KV cache según contexto.
- GPU consumer: una RTX 4090 o RTX 3090 (24 GB) no puede alojar el modelo. Una RTX 5090 (32 GB) solo permite offload parcial con 32K de contexto.
- GPU profesional: una H100 (80 GB) o RTX PRO 6000 Blackwell (96 GB) permiten offload con 32K de contexto; una H200 (141 GB) o B200 (192 GB) también con 32K; una B300 (288 GB) admite IQ2_XXS con 256K.
- Configuraciones multi-GPU: 2×H200 (282 GB) con IQ2_XXS y 256K; 4×H200 (564 GB) con Q4_K_M y 256K; 8×H200 (1128 GB) con Q8_0 y 1M; 4×B200 (768 GB) con Q6_K y 64K; 8×B200 (1536 GB) con Q8_0 y 1M.
- Memoria unificada: Mac Studio M5 Ultra de 256 GB admite IQ2_XXS con 64K (requiere elevar el límite de memoria GPU de macOS); la de 512 GB admite IQ3_S con 512K. DGX Spark y Mac Studio M5 Max (128 GB) no admiten el modelo.
- Despliegue: llama.cpp (PR #32517, pendiente de fusión) con `llama-cli` o `llama-server`. Para offload de expertos: `llama-server -m FILE --n-cpu-moe 78`.
- Restricción conocida: mantener `--ubatch-size` en 8192 o menos; valores superiores pueden producir salidas incorrectas en esta build.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única comparación publicada es interna, frente a cuantizaciones alternativas de AngelSlim (Q4_K_M e IQ2), que se recoge en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy4 (este) | 769,9 B (MoE) | hasta 1M según hardware | Tencent Hy License 1.0 | GGUF, BF16 |
| AngelSlim Q4_K_M (referencia del autor) | no disponible | no disponible | no disponible | GGUF |
| AngelSlim IQ2 (referencia del autor) | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Licencia: Tencent Hy License 1.0 con condiciones específicas; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Calidad en cuantizaciones agresivas: IQ2_XXS cae a 70,1% de acuerdo top-1 en WikiText-2 y KL 0,8881, lo que supone una degradación notable frente al BF16; IQ3_S también muestra un salto significativo (KL 0,3237).
- Soporte incompleto en llama.cpp: requiere el PR #32517, no fusionado; la API y el comportamiento pueden cambiar.
- Restricción de ubatch: valores superiores a 8192 pueden generar salidas incorrectas en la build indicada.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo generativo, debe validarse la salida en producción.
- Sesgos: no documentados en la información proporcionada.
- Huella de hardware: incluso la cuantización mínima exige 219,4 GB, lo que excluye GPU de consumo y limita el despliegue a clústeres o estaciones con memoria unificada grande.
- El repositorio no incluye resultados de benchmarks de capacidad (razonamiento, código, matemáticas), por lo que la evaluación cualitativa queda pendiente de pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
- PR de llama.cpp con soporte Hy4: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/Hy4-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/Hy4-GGUF/resolve/main/accuracy-top1-dark.png
