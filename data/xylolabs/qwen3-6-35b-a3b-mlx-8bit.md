# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Qwen3.6-35B-A3B-MLX-8bit es una conversión al framework MLX, en cuantización de 8 bits, del modelo Qwen/Qwen3.6-35B-A3B desarrollado por el equipo Qwen de Alibaba. La conversión y cuantización la firma Xylolabs, que publica la variante bajo licencia Apache 2.0. El modelo es de tipo mezcla de expertos (MoE) según la arquitectura declarada en los tags (qwen3_5_moe), con un total de 35 mil millones de parámetros y aproximadamente 3 mil millones activos por token, lo que sitúa la inferencia en un régimen de coste computacional propio de un modelo mucho más pequeño.

Esta variante está pensada exclusivamente para texto: la torre de visión y la capa MTP (multi-token prediction) del modelo original se han eliminado durante la conversión. El resultado es un conjunto de pesos en formato safetensors compatible con mlx-lm 0.32.2, orientado a equipos Apple Silicon con memoria unificada. El repositorio ocupa 36,8 GB, coherente con el tamaño del fichero de 8 bits reportado por el autor (36,83 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo (Mac Studio con 36-64 GB de memoria unificada) manteniendo una fidelidad alta respecto al original en BF16: el autor reporta una divergencia KL media de 0,004650 en WikiText-2 y un 97,48 % de acuerdo top-1. Es, por tanto, una opción práctica para despliegues locales en macOS sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen3.5 (tag `qwen3_5_moe`) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según el nombre del modelo base; no verificado) |
| Longitud de contexto | Hasta 256K tokens según la tabla de hardware del autor (203K en configuraciones de 32 GB) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica también 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-lm 0.32.2 |
| Tamano del repo | 36,8 GB |
| Modalidad | Solo texto (sin torre de visión ni capa MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste de cómputo por paso de decodificación frente a un modelo denso del mismo tamaño. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación técnica relevante en esta ficha es la propia conversión: Xylolabs ha trasladado los pesos de PyTorch a MLX, ha aplicado cuantización de 8 bits y ha eliminado la torre de visión y la capa MTP para dejar un modelo estrictamente de texto. El autor documenta la fidelidad de la cuantización mediante divergencia KL media frente a BF16 (0,004650 en WikiText-2, 0,005061 en chat, 0,006632 en texto reservado) y acuerdo top-1 (97,48 %, 98,30 % y 97,31 % respectivamente). El modelo conserva el modo de razonamiento (thinking) por defecto del original, desactivable mediante el parámetro `enable_thinking: false` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto conversacional y de formato largo, con ventana de contexto de hasta 256K tokens en configuraciones de memoria suficiente.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse para respuestas directas.
- Razonamiento multi-paso y tareas de tipo agente, heredado del modelo base (no verificado de forma independiente en esta variante).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión: la torre de visión se ha eliminado en esta conversión.
- Sin soporte de audio.
- Tool calling / function calling: no disponible en la información proporcionada para esta variante; depende de la plantilla de chat del modelo base.
- Sin decodificación especulativa MTP: la capa correspondiente se ha eliminado.

## Casos de uso

- Asistente conversacional local en macOS: con mlx-lm y un Mac Studio de 64 GB o más, el modelo gestiona diálogos multi-turno con contexto largo (hasta 256K tokens) sin salir del equipo, útil para entornos con requisitos de privacidad.
- Análisis de documentos extensos: la ventana de 256K permite procesar contratos, informes o bases de código completas en una sola pasada, resumiendo o extrayendo información sin trocear el texto.
- Generación de código en local: el modelo base Qwen3.6 está orientado a tareas de programación; esta variante de 8 bits mantiene una fidelidad alta (97,31 % top-1 en texto reservado) y puede integrarse en editores o scripts de automatización en Apple Silicon.
- Razonamiento asistido con modo thinking: para problemas matemáticos o de planificación donde conviene que el modelo explicite pasos intermedios, se deja `enable_thinking` activado; para respuestas rápidas se desactiva.
- Prototipado de agentes y pipelines multi-paso: al conservar el comportamiento del modelo base, sirve para experimentar con flujos de agente en local antes de desplegar en infraestructura mayor.
- Evaluación de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con métricas KL y top-1, lo que permite comparar el compromiso precisión/memoria en un mismo hardware antes de fijar una configuración de producción.
- Sustitución de API en entornos offline: para equipos que necesitan un modelo de 35B sin conexión ni GPU NVIDIA, esta conversión MLX es una de las pocas opciones viables en memoria unificada.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante. Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto reservado KL | top-1 | Chequeo 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 36,83 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 (BF16: 7/7) |
| MLX 6-bit | 28,80 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| MLX 4-bit | 20,72 GB | 0,018223 | 94,53 % | 0,019602 | 96,07 % | 0,033360 | 94,16 % | 6/7 |
| MLX 3-bit | 16,53 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero de 8 bits ocupa 36,83 GB; se necesita un equipo con al menos 48-64 GB de memoria unificada para cargarlo con margen para el contexto.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max con GPU de 40 núcleos o M5 Ultra). No aplica a GPU NVIDIA o AMD en esta variante MLX.
- Cabe en hardware de consumo Apple: sí, en Mac Studio de 64 GB o superior. En 36 GB conviene usar la variante de 4 bits (20,72 GB), que permite contexto de 203K.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MLX-8bit (esta) | 35B totales / ~3B activos | hasta 256K | 8 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen3.6-35B-A3B-MLX-4bit (mismo autor) | 35B / ~3B | 203K-256K | 4 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen/Qwen3.6-35B-A3B (original) | 35B / ~3B | no disponible | BF16 | Apache 2.0 | Hugging Face, transformers |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con las otras cuantizaciones del mismo autor: la de 4 bits reduce el tamaño a 20,72 GB (un 44 % menos) a costa de subir la KL de 0,004650 a 0,018223 en WikiText-2. La de 6 bits (28,80 GB) queda en un punto intermedio con KL de 0,005390.

## Limitaciones y advertencias

- Solo texto: no procesa imágenes ni audio; la torre de visión se ha eliminado en la conversión.
- Sin capa MTP: no dispone de decodificación multi-token especulativa, por lo que el throughput puede ser inferior al del modelo original en ese aspecto.
- Exclusivo de MLX: no puede cargarse en vLLM, llama.cpp, Ollama ni TGI; limita el despliegue a Apple Silicon con mlx-lm.
- Idiomas soportados no documentados: no hay información sobre cobertura lingüística en esta variante.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica publicada para esta cuantización.
- Sesgos: no documentados en la información disponible; se heredan del modelo base.
- Fidelidad imperfecta: el chequeo de 7 preguntas da 6/7 frente a 7/7 en BF16, lo que indica degradación menor pero medible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE por la conversión y la licencia del modelo base.
- Recuento de parámetros no verificado: los 35B totales y ~3B activos provienen del nombre del modelo base; no se han confirmado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
