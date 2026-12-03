# Xylolabs/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer de aproximadamente 26.900 millones de parámetros (26.895.993.856 según los pesos en safetensors) que se distribuye bajo licencia Apache 2.0. La conversión conserva únicamente los pesos de texto y omite explícitamente la torre de visión del modelo original, por lo que esta variante es exclusivamente de generación de texto y conversación.

El interés de esta ficha radica en dos aspectos. Primero, ofrece una alternativa de despliegue local en hardware de Apple con una fidelidad respecto a BF16 muy alta: la divergencia KL media frente al modelo en BF16 es de 0,001034 en WikiText-2 y la concordancia top-1 alcanza el 97,89 %. Segundo, el repositorio incluye una comparativa detallada frente a otras cuantizaciones (4 bits de MLX, 8 y 4 bits de netprojects, 4 bits de mlx-community) que resulta útil para decidir qué fichero cargar según la memoria unificada disponible.

La relevancia actual es práctica: permite ejecutar un modelo de ~27B en un Mac Studio con 64 GB de memoria unificada manteniendo una ventana de contexto de hasta 256K tokens, algo que con cuantizaciones de 4 bits se limita a 128K en configuraciones de 32 GB. El modelo está pensado para desarrolladores que quieren inferencia local sin GPU dedicada y con una pérdida de calidad muy contenida respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags del repo); pesos de texto, sin torre de vision |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens (segun tabla de hardware del autor); 128K en configuraciones de 32 GB |
| Tipos de cuantizacion | 8 bits (este repo); el autor publica tambien una variante 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B es un transformer de aproximadamente 27B parámetros, etiquetado en el repositorio como perteneciente a la familia `qwen3_5`. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa información correspondería al repositorio del modelo base y no se incluye aquí. Tampoco se documenta si emplea innovaciones como decodificación especulativa o atención lineal.

Lo que sí documenta el autor es el proceso de conversión: los pesos de texto del modelo original se convierten al formato MLX y se cuantizan a 8 bits, omitiendo la torre de visión. La cuantización se evalúa con dos métricas objetivas frente a BF16: divergencia KL media (menor es mejor) y concordancia top-1 en WikiText-2, en datos de chat y en texto reservado. Los resultados indican que la versión de 8 bits es prácticamente indistinguible del original en estas métricas, mientras que las versiones de 4 bits degradan notablemente la fidelidad, especialmente la de netprojects (KL de 0,047142 en WikiText-2 frente a 0,001034 del 8 bits).

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base, aunque no se detallan capacidades específicas en la model card.
- Contexto largo de hasta 256K tokens en configuraciones de memoria suficientes, lo que habilita tareas de resumen y análisis de documentos extensos.
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión recomendada 0.32.2), con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidades de visión: no disponibles en esta variante, ya que la conversión omite la torre de visión.
- Soporte de tool calling, agentes, modo thinking, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: se puede lanzar con `mlx_lm.chat` y mantener diálogos multi-turno aprovechando la ventana de contexto extendida, sin enviar datos a servicios externos.
- Análisis de documentos largos: con hasta 256K tokens de contexto en un Mac Studio de 64 GB o más, el modelo puede resumir contratos, informes o bases de código extensas en una sola pasada.
- Prototipado de aplicaciones de generación de texto: al ser Apache 2.0 y ejecutarse en local, sirve para iterar sobre prompts y flujos sin coste de API ni dependencia de proveedores.
- Investigación sobre cuantización: el repositorio incluye métricas KL y top-1 frente a BF16 y frente a otras cuantizaciones, lo que lo convierte en un caso de estudio útil para evaluar el impacto de 8 bits frente a 4 bits en modelos de ~27B.
- Despliegue en entornos con restricciones de privacidad: al correr íntegramente en hardware local, es adecuado para procesar texto sensible que no puede salir de la máquina.
- Generación de texto en pipelines de CI o scripts: la CLI de `mlx-lm` permite integrar el modelo en tareas por lotes de redacción, clasificación o extracción sobre textos, siempre que el hardware sea Apple Silicon.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 28,58 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |
| MLX 4-bit | 15,49 GB | 0,019141 | 93,52 % | 0,030330 | 94,82 % | 0,037781 | 93,60 % |
| netprojects 8-bit | 29,03 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |
| netprojects 4-bit | 15,37 GB | 0,047142 | 89,73 % | 0,051893 | 93,01 % | 0,073584 | 90,22 % |
| mlx-community 4-bit | 15,13 GB | 0,047091 | 89,87 % | 0,050570 | 92,92 % | 0,072811 | 90,09 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria necesaria para inferencia: 28,58 GB para la cuantización de 8 bits; 15,49 GB para la variante de 4 bits del mismo autor.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor recomienda:
  - Mac Studio M5 Max (32 núcleos GPU, 36 GB): usar 4 bits (15,49 GB), contexto 128K.
  - Mac Studio M5 Max (40 núcleos GPU, 48 GB): 4 bits, contexto 256K.
  - Mac Studio M5 Max (40 núcleos GPU, 64 GB): 8 bits (28,58 GB), contexto 256K.
  - Mac Studio M5 Ultra (96 GB), M5 Max 128 GB, M5 Ultra 256 GB y M5 Ultra 80 núcleos GPU 512 GB: 8 bits, contexto 256K.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este formato; el modelo está empaquetado para MLX y requiere Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La comparación más directa es entre cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

| Modelo / cuantizacion | Parametros | Contexto | Fidelidad (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DaisyRose-27B MLX 8-bit (este) | ~26,9B | hasta 256K | 0,001034 | Apache 2.0 | Hugging Face, MLX |
| DaisyRose-27B MLX 4-bit (Xylolabs) | ~26,9B | 128K–256K segun memoria | 0,019141 | Apache 2.0 | Hugging Face, MLX |
| DaisyRose-27B netprojects 8-bit | ~26,9B | no disponible | 0,001034 | Apache 2.0 (heredada) | Hugging Face |
| DaisyRose-27B netprojects 4-bit | ~26,9B | no disponible | 0,047142 | Apache 2.0 (heredada) | Hugging Face |
| DaisyRose-27B mlx-community 4-bit | ~26,9B | no disponible | 0,047091 | Apache 2.0 (heredada) | Hugging Face |

Comparativa con modelos de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta variante no incluye la torre de visión; cualquier tarea multimodal no es posible con estos pesos.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni evaluación de seguridad; se debe asumir el comportamiento del modelo base, no auditado aquí.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe equilibrado.
- El contexto de 256K solo es alcanzable con memoria unificada suficiente (64 GB o más en la tabla del autor); en configuraciones de 32 GB se limita a 128K y con la variante de 4 bits.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconversión.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero `NOTICE` del repositorio por las obligaciones de atribución derivadas de la conversión y cuantización.
- La cuantización de 8 bits reduce el tamaño pero no elimina la posibilidad de degradación en tareas muy sensibles; las métricas publicadas son de fidelidad de texto, no de razonamiento o código.
- El modelo tiene pocas descargas (43) y ningún "like" en el momento de la consulta, lo que sugiere poca validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico de concordancia top-1: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit/resolve/main/accuracy-top1-dark.png
