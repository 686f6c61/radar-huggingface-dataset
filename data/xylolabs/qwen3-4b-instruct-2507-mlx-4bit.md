# Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs. El modelo base es un transformer denso de 4.022 millones de parámetros desarrollado por el equipo Qwen de Alibaba, y esta versión está empaquetada específicamente para ejecutarse sobre MLX, el framework de Apple para aceleración en chips de la serie M. El repositorio ocupa 2,3 GB y está pensado para inferencia local en equipos Apple silicon con memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B parámetros con calidad conversacional en un portátil o Mac de sobremesa sin GPU dedicada, manteniendo un acuerdo top-1 del 87,95 % respecto a la referencia BF16 en WikiText-2. Frente a la versión de 8 bits (4,27 GB), la de 4 bits reduce el peso a casi la mitad con un incremento medible de la divergencia KL (0,061853 frente a 0,000614), lo que la sitúa como la opción de compromiso para hardware con memoria limitada.

El modelo hereda las capacidades del Qwen3-4B-Instruct-2507 original (generación de texto, razonamiento, código y soporte multilingüe), aunque la model card de esta cuantización no documenta explícitamente los idiomas soportados ni los benchmarks de tareas del modelo base. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits en MLX |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (32K, según la model card) |
| Tipos de cuantización | 4 bits (esta versión); el autor publica también 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de la familia Qwen3, con 4.022 millones de parámetros y una ventana de contexto de 32K tokens. Esta publicación concreta no entrena el modelo desde cero: aplica cuantización de pesos a 4 bits sobre los pesos BF16 originales y los empaqueta en el formato que consume `mlx-lm`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa información corresponde a la ficha oficial de Qwen.

La innovación técnica de esta versión es la cuantización en sí. Xylolabs documenta métricas de fidelidad frente a la referencia BF16: divergencia KL de 0,061853 y acuerdo top-1 del 87,95 % en WikiText-2; 0,051801 y 88,94 % en el conjunto de chat; y 0,055271 y 88,92 % en un conjunto held-out. El 5 de diciembre de 2026 el autor reemplazó los pesos de 4 bits, mejorando la KL de WikiText-2 de 0,112426 a 0,061853, la de chat de 0,103188 a 0,051801 y la held-out de 0,074735 a 0,055271, por lo que conviene descargar la revisión más reciente.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct-2507.
- Razonamiento y resolución de problemas de varios pasos.
- Generación y explicación de código, aunque sin benchmarks publicados en esta ficha.
- Capacidades matemáticas propias de la familia Qwen3.
- Soporte multilingüe (los idiomas concretos no están documentados en esta model card).
- Compatibilidad con `mlx-lm` para inferencia local en Apple silicon.
- No se documenta en esta ficha soporte explícito de tool calling, function calling, agentes, visión, audio ni modo thinking; dichas capacidades deben verificarse en la ficha del modelo base Qwen/Qwen3-4B-Instruct-2507.

## Casos de uso

- Asistente conversacional local en Mac: con 2,3 GB de pesos y 32K de contexto, el modelo cabe en cualquier Apple silicon con 8 GB o más de memoria unificada, lo que permite mantener conversaciones largas sin enviar datos a la nube.
- Generación de código en el editor: integrado vía `mlx-lm` en extensiones de VS Code o similar, sirve para autocompletado y explicación de fragmentos en un portátil sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 32K permite resumir contratos, artículos o informes de decenas de páginas en una sola pasada en hardware de consumo.
- Prototipado de agentes y pipelines: al ser Apache 2.0 y ejecutable localmente, es adecuado para iterar sobre prompts y flujos multi-paso antes de escalar a modelos mayores.
- Educación y tutoría: respuestas conversacionales en local para entornos con requisitos de privacidad, como aulas o laboratorios sin conexión.
- Traducción y reescritura de textos: útil para tareas de post-edición y adaptación de estilo, siempre que se validen los idiomas objetivo, no documentados en esta ficha.
- Clasificación y extracción de información: con contexto largo, puede etiquetar o extraer campos de lotes de documentos en un Mac de sobremesa.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 2,32 GB | 0,061853 | 87,95 % | 0,051801 | 88,94 % | 0,055271 | 88,92 % |
| MLX 6-bit | 3,366 GB | 0,002537 | 97,09 % | 0,002420 | 97,57 % | 0,002365 | 97,41 % |
| MLX 8-bit | 4,274 GB | 0,000614 | 98,627 % | 0,000708 | 98,686 % | 0,000567 | 98,961 % |
| MLX 3-bit | 2,039 GB | 0,115213 | 85,83 % | 0,116386 | 85,57 % | 0,104573 | 86,02 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 2,3 GB de pesos; con overhead de MLX y caché KV para 32K de contexto, se recomienda un mínimo de 8 GB de memoria unificada.
- Hardware objetivo: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card cita configuraciones de 128, 256 y 512 GB de memoria unificada, pero el modelo cabe holgadamente en configuraciones mucho menores.
- GPU dedicadas (NVIDIA, AMD): no soportadas por esta cuantización MLX; para esas plataformas conviene usar el modelo base en safetensors o una cuantización GGUF/AWQ.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate`. No es compatible con vLLM, TGI, llama.cpp ni Ollama en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,02B | 32K | MLX 4-bit (2,3 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,02B | 32K | MLX 8-bit (4,27 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | 32K | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con otras alternativas de la misma categoría (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: el acuerdo top-1 cae al 87,95 % en WikiText-2 frente al 98,627 % de la versión de 8 bits; para tareas sensibles a la precisión conviene usar 6 u 8 bits.
- Riesgo de alucinación inherente a los modelos de 4B parámetros; no se debe confiar en el modelo para datos factuales sin verificación.
- Idiomas soportados no documentados en esta ficha; validar el comportamiento en el idioma objetivo antes de producción.
- La model card no documenta sesgos conocidos del modelo base; deben consultarse en la ficha oficial de Qwen.
- Restricción de plataforma: solo funciona en Apple silicon vía MLX; no es desplegable en servidores NVIDIA/AMD con las herramientas habituales.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- La model card advierte de que los pesos de 4 bits fueron reemplazados el 1 de diciembre de 2026; verificar la revisión descargada para reproducir las métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Versión MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
