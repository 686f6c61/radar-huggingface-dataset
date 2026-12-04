# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano Uncensored MLX 6-bit es una conversión cuantizada a 6 bits en formato MLX del modelo KRAFTON/Raon-1-nano, un transformer de 3.130.797.136 parámetros (aproximadamente 3,13 mil millones) publicado originalmente por KRAFTON. La versión que nos ocupa, mantenida por Xylolabs, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos) y elimina el bloque MTP (multi-token prediction) del modelo base, dejando un modelo de generación de texto conversacional sin los mecanismos de rechazo habituales.

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería `mlx-lm`, con un tamaño de repositorio de 2,7 GB y un contexto declarado de 256K tokens en la tabla de compatibilidad de hardware de la model card. Soporta coreano e inglés, y su licencia es Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa "uncensored" de pequeño tamaño para despliegue local en Mac; por otro, la model card incluye métricas de fidelidad respecto a los pesos BF16 originales (divergencia KL y acuerdo top-1) y tasas de rechazo medidas en HarmBench y Alpaca, lo que permite evaluar el coste de la cuantización y del proceso de abliteration con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano; sin bloque MTP) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes GGUF Q6_K de terceros mencionadas en la card |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano más allá de indicar que la conversión elimina el bloque MTP (multi-token prediction). Se trata, por tanto, de un transformer de aproximadamente 3,13 mil millones de parámetros, del que no se especifican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni el esquema de atención (si es densa o con variantes lineales). Tampoco se documentan los datos de entrenamiento del modelo base: número de tokens, composición del corpus, ni si hubo fases de RLHF o DPO.

La innovación técnica documentada en esta ficha es doble. Primero, el proceso de abliteration: se elimina una "dirección de rechazo" de los pesos, lo que se traduce en tasas de rechazo del 0,5 % en HarmBench y del 0,0 % en Alpaca (con el modo de razonamiento desactivado), frente al 98,5 % y 0,0 % respectivamente del Q6_K GGUF oficial de KRAFTON. Segundo, la cuantización a 6 bits en MLX, que según las métricas de la card mantiene una divergencia KL de 0,009804 en WikiText-2 y un acuerdo top-1 del 93,67 % respecto a los pesos BF16, con 0,021895 de KL y 93,00 % top-1 en el conjunto de chat. El modelo conserva el modo de razonamiento por defecto (etiquetas think), que puede desactivarse mediante configuración de la plantilla de chat.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable para respuestas directas.
- Conversación multi-turno con ventana de contexto declarada de 256K tokens.
- Generación de texto sin mecanismos de rechazo (abliterated), orientada a contenidos que el modelo base declinaría.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado más allá del modo de razonamiento.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Despliegue local en Apple Silicon para asistentes conversacionales: el modelo ocupa 2,7 GB y se ejecuta con `mlx-lm` en Mac con memoria unificada, lo que permite tener un asistente privado sin conexión a servicios externos.
- Investigación sobre alineación y rechazo: las métricas de HarmBench y Alpaca de la card permiten estudiar el efecto de la abliteration sobre el comportamiento del modelo y compararlo con la versión oficial de KRAFTON.
- Generación de texto creativo sin restricciones temáticas: útil en entornos de escritura donde el modelo base rechazaría ciertos contenidos, siempre que el uso cumpla la legalidad aplicable.
- Evaluación de cuantización: la card proporciona KL y top-1 frente a BF16, lo que sirve para medir el impacto de la cuantización a 6 bits en tareas de generación y conversación.
- Procesamiento de documentos largos en coreano e inglés: con contexto de 256K tokens, puede resumir o extraer información de textos extensos en ambos idiomas.
- Prototipado rápido en Mac: la instalación con `pip install mlx mlx-lm transformers` y los comandos `mlx_lm.generate` y `mlx_lm.chat` permiten tener un endpoint local en minutos para pruebas de concepto.
- Fine-tuning posterior sobre la base abliterated: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto a los pesos BF16 originales y tasas de rechazo, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Verificación 7 preguntas | HarmBench rechazado | Alpaca rechazado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 6-bit | 2,69 GB | 0,009804 | 93,67 % | 0,021895 | 93,00 % | 0,010994 | 93,75 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| hletrd GGUF Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| KRAFTON Q6_K GGUF | 2,65 GB | 0,004891 | 95,50 % | 0,006117 | 96,28 % | 0,004853 | 95,35 % | 6/7 (BF16: 6/7) | 98,5 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,7 GB para los pesos en 6 bits; el contexto de 256K requiere memoria adicional para la caché KV, no cuantificada en la card.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- No cabe en GPU consumer NVIDIA mediante MLX; para esas plataformas habría que usar las variantes GGUF Q6_K mencionadas (hletrd o KRAFTON), no este repositorio.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2` según la card. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-6bit | 3,13 B | 256K | MLX safetensors 6-bit | Apache 2.0 | Abliterated, sin bloque MTP, solo Apple Silicon |
| hletrd GGUF Q6_K (mencionado en la card) | 3,13 B (base) | no disponible | GGUF Q6_K | Apache 2.0 (base) | Abliterated, compatible con llama.cpp; KL ligeramente mejor en WikiText-2 |
| KRAFTON Q6_K GGUF (oficial) | 3,13 B (base) | no disponible | GGUF Q6_K | Apache 2.0 | Sin abliteration; rechazo del 98,5 % en HarmBench; mejor KL (0,004891) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que puede facilitar la generación de contenido dañino, ilegal o sexualmente explícito; el despliegue en producción exige filtros externos y revisión legal.
- Riesgo de alucinación inherente a un modelo de 3,13 B; no se han publicado evaluaciones de veracidad en la información disponible.
- La cuantización a 6 bits introduce divergencia respecto a BF16 (KL de 0,009804 en WikiText-2 y 0,021895 en chat), con una pérdida de acuerdo top-1 de aproximadamente 6 puntos porcentuales.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- El contexto de 256K declarado en la tabla de hardware no viene acompañado de evaluaciones de rendimiento en contexto largo (por ejemplo, RULER o Needle-in-a-Haystack).
- El repositorio está diseñado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA, ROCm ni en GPUs consumer NVIDIA.
- Aunque la licencia es Apache 2.0, deben respetarse los avisos de KRAFTON incluidos en `NOTICE` y las licencias de terceros en `LICENSES/`.
- La model card referencia rutas del autor `hletrd` en los comandos de ejemplo, distintas del ID del repositorio (`Xylolabs`), lo que puede causar confusión al ejecutar los comandos tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio MLX: https://github.com/ml-explore/mlx
- Gráfico de KL por tamaño (referenciado en la card): https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Gráfico de top-1 por tamaño (referenciado en la card): https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
