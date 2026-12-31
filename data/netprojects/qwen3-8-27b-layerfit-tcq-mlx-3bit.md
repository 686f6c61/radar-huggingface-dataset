# netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-3bit

## Resumen

Qwen3.8-27B-LayerFit-TCQ-MLX-3bit es una compilación cuantizada a 3 bits del modelo denso Qwen3.8-27B de Qwen (Alibaba Cloud), realizada por NetProjects para ejecutarse en Apple Silicon mediante MLX. Emplea TCQ (trellis-coded quantization), una técnica que codifica los pesos de cada capa del lenguaje conjuntamente a lo largo de una retícula en lugar de hacerlo peso a peso, afinando posteriormente las escalas contra las respuestas del modelo original para reducir la pérdida de fidelidad.

El resultado es una build de 11,7 GB de descarga (10,05 GiB de modelo de texto) con una media de 3,21 bits por peso en el modelo de lenguaje, que conserva entrada de imagen y tool calling. Es relevante porque permite ejecutar un modelo de 27.000 millones de parámetros con capacidades de visión en Macs de Apple Silicon con 24 GB o más de memoria unificada, un entorno donde las versiones BF16 o de 8 bits no caben.

El modelo base, Qwen3.8-27B, es un modelo denso visión-lenguaje orientado a código, razonamiento, uso de herramientas e imágenes. Esta ficha documenta únicamente la build cuantizada; la longitud de contexto, los idiomas y los benchmarks oficiales del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (modelo base Qwen3.8-27B), cuantizado con TCQ (trellis-coded quantization) y decodificador personalizado `qwen_trellis.py` |
| Parametros totales | 27B (según el nombre del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3 bits con LayerFit TCQ: 2,375 a 4 bits por peso en capas MLP, 3 a 4 bits en capas de atención, media de 3,21 bits; embeddings 4 bits, cabeza de salida 5 bits, torre de visión en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX con código personalizado, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen con capacidad de visión (pipeline `image-text-to-text`), pensado para código, razonamiento, uso de herramientas e imágenes. Sobre esos pesos, NetProjects aplica LayerFit TCQ desde la revisión `37561816` de Qwen: cada capa del lenguaje se codifica conjuntamente a lo largo de una retícula (trellis) y después se afinan las escalas contra las respuestas del modelo original. El decodificador desempaqueta los pesos en la GPU dentro de la propia multiplicación, lo que evita materializar tensores de precisión completa en memoria. Los detalles del proceso están en `layerfit-recipe.json` del repositorio.

La cuantización es asimétrica por capa: las capas MLP reciben entre 2,375 y 4 bits por peso y las de atención entre 3 y 4, con una media global de 3,21 bits en el modelo de texto. Los embeddings se mantienen en 4 bits, la cabeza de salida en 5 bits y la torre de visión permanece en bfloat16. El formato STQ y la herramienta de redondeo provienen del proyecto Sushi (MIT). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento ("thinking") heredado del modelo base (consulta la model card original para la configuración de muestreo).
- Generación de código: la model card lo valida con prompts de código en mlx-tcq y MLX-VLM.
- Entrada de imagen: la torre de visión se conserva en bfloat16 y acepta prompts de texto e imagen.
- Tool calling y function calling: verificados junto con prompts de texto e imagen en mlx-tcq, MLX-VLM y oMLX.
- Conversación multi-turno (pipeline `conversational`).
- Uso en agentes y razonamiento multi-paso: presumible por la combinación de tool calling y modo de pensamiento del modelo base, aunque no hay datos específicos de esta build.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de programación en local en un Mac: el modelo genera funciones y consume código con tool calling; la build cabe en 15,3 GB de memoria pico con un prompt de 4.096 tokens, lo que permite tener un asistente de código sin enviar fragmentos de código a servicios externos.
- Servidor compatible con OpenAI en estación de trabajo Apple Silicon: `mlx-tcq server` o `mlx_vlm server` exponen una API `/v1` que se puede conectar a clientes y frameworks existentes sin cambiar el código del lado del cliente.
- Análisis de capturas de pantalla y diagramas: con la torre de visión operativa en bfloat16 se pueden enviar imágenes junto a preguntas de texto para depurar interfaces, leer documentación visual o interpretar esquemas.
- Agentes con acceso a herramientas: la combinación de tool calling verificado y modo de pensamiento del modelo base permite construir flujos en los que el modelo decide qué función invocar, lee el resultado y continúa.
- Cuantización reproducible para investigadores: LayerFit publica recetas (`layerfit-recipe.json`), KL frente a BF16 y una comparativa de builds de 2,5, 3 y 4 bits que sirven como caso de estudio sobre cuantización extrema de modelos densos.
- Despliegue con requisitos de privacidad en macOS: el reparto entre TRES builds (2,5, 3 y 4 bits) permite elegir el compromiso entre memoria pico (13,7 GB frente a 15,3 GB) y fidelidad (KL 0,0713 frente a 0,0359) según el portátil disponible.
- Integración en aplicaciones macOS mediante oMLX: descarga del repositorio desde el panel de administración, activación de Trust Remote Code y consumo del chat o la API sin escribir código de inferencia.

## Benchmarks y rendimiento

Datos publicados por el autor para esta build y su familia:

| Build | Descarga | Modelo de texto | Bits medios | KL | Mismo siguiente token | GSM8K (200 preguntas) | Memoria pico, prompt de 4.096 tokens |
|---|---|---|---|---|---|---|---|
| LayerFit TCQ 4 bits | 14,8 GB | 12,88 GiB | 4,11 | 0,0126 | 94,3 % | 190/200 | 18,3 GB |
| LayerFit TCQ 3 bits (esta build) | 11,7 GB | 10,05 GiB | 3,21 | 0,0359 | 91,4 % | 193/200 | 15,3 GB |
| LayerFit TCQ 2,5 bits | 10,1 GB | 8,49 GiB | 2,71 | 0,0713 | 88,2 % | 192/200 | 13,7 GB |

- KL y "mismo siguiente token" provienen de la herramienta de QuantMark sobre sus 210 filas públicas, comparando contra la versión BF16 de Qwen; esta build obtiene KL 0,0359 (fidelidad 96,5 %) y todavía no figura en la tabla de QuantMark.
- GSM8K se ejecutó con decodificación greedy y sin modo de pensamiento.
- No se han publicado resultados de benchmarks de MMLU, HumanEval u otros en la información disponible.
- Rendimiento en MacBook Pro M5 Max (128 GB): 24 a 25 tokens por segundo de generación y 329 a 626 tokens por segundo de lectura de prompt; memoria pico de 12,4 GB con un prompt de 64 tokens y 15,3 GB con uno de 4.096.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 24 GB o más en Apple Silicon, según la model card.
- Memoria pico medida: 12,4 GB con prompt de 64 tokens y 15,3 GB con prompt de 4.096 tokens (MacBook Pro M5 Max, 128 GB).
- No está pensado para GPUs NVIDIA o AMD: el formato es MLX y depende de MLX-VLM y del decodificador personalizado `qwen_trellis.py`.
- Rendimiento medido: 24 a 25 tokens/s de generación y 329 a 626 tokens/s de lectura de prompt en M5 Max.
- Opciones de despliegue: `mlx-tcq` (CLI y servidor compatible con OpenAI, recomendado por el autor), MLX-VLM (`mlx_vlm>=0.8.6` con `--trust-remote-code`) y oMLX (con Trust Remote Code activado).
- Para LM Studio, el autor recomienda la build `Qwen3.8-27B-LayerFit-MLX-3bit`, no esta TCQ.
- No compatible con llama.cpp, Ollama, vLLM ni TGI, al menos no en la información proporcionada.

## Comparativa con modelos similares

| Build | Formato | Descarga | Bits medios | KL | GSM8K (200) | Memoria pico (4.096 tokens) | Aplicaciones |
|---|---|---|---|---|---|---|---|
| Esta build (TCQ 3 bits) | MLX 3 bits TCQ | 11,7 GB | 3,21 | 0,0359 | 193/200 | 15,3 GB | mlx-tcq, MLX-VLM, oMLX |
| LayerFit TCQ 4 bits | MLX 4 bits TCQ | 14,8 GB | 4,11 | 0,0126 | 190/200 | 18,3 GB | mlx-tcq, MLX-VLM, oMLX |
| LayerFit TCQ 2,5 bits | MLX 2,5 bits TCQ | 10,1 GB | 2,71 | 0,0713 | 192/200 | 13,7 GB | mlx-tcq, MLX-VLM, oMLX |
| LayerFit MLX 3 bits | MLX 3 bits | No disponible en la información | No disponible | No disponible | No disponible | No disponible | LM Studio y otras aplicaciones MLX |
| Qwen3.8-27B (base) | BF16 | No disponible | 16 | Referencia | No disponible | No disponible | MLX-VLM, otros frameworks compatibles |

Todas las builds derivan de Qwen/Qwen3.8-27B con licencia Apache 2.0. No hay datos de modelos de terceros con los que comparar directamente en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce pérdida medible: KL 0,0359 y 91,4 % de coincidencia en el siguiente token frente a BF16, por debajo del 94,3 % de la build de 4 bits.
- El modelo requiere `trust_remote_code=True` en MLX-VLM y oMLX, lo que ejecuta código Python no auditado incluido en el repositorio (`qwen_trellis.py`); conviene revisarlo antes de su uso en entornos compartidos.
- El formato es exclusivo de MLX: no se puede desplegar en GPUs NVIDIA, en llama.cpp, Ollama, vLLM ni TGI con los datos disponibles.
- La build está orientada a LM Studio de forma parcial: el autor recomienda la variante LayerFit no-TCQ para esa aplicación.
- El modelo base es denso, por lo que el coste de cómputo por token no se reduce con el número de parámetros activos; la ventaja es únicamente de memoria.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Longitud de contexto efectiva, idiomas soportados y modo de pensamiento en esta build cuantizada no están verificados en la información disponible.
- Los resultados de GSM8K se obtuvieron con decodificación greedy y sin modo de pensamiento; no representan el comportamiento con razonamiento activado.
- La licencia Apache 2.0 se hereda del modelo base; revisa `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICE.md` del repositorio para las obligaciones de atribución y los cambios respecto al original.
- El modelo tiene 0 descargas y 0 likes al registrar la ficha, y el resultado de KL no está todavía en la tabla pública de QuantMark: la verificación externa independiente es todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build TCQ de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-4bit
- Build TCQ de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit
- Build LayerFit de 3 bits para LM Studio: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build LayerFit de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Build LayerFit de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Colección de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- Repositorio de layerfit (receta y créditos): https://github.com/internet-projects/layerfit
- Explicación técnica de TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- oMLX: https://github.com/jundot/omlx
- QuantMark: https://kindlingai.github.io/quantmark/
- Sushi (formato STQ y herramienta de redondeo): https://github.com/beamivalice/sushi
- NetProjects: https://netprojects.com
