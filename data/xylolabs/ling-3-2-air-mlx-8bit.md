# Xylolabs/Ling-3.2-air-MLX-8bit

## Resumen

Ling-3.2-air-MLX-8bit es la versión cuantizada a 8 bits del modelo Ling-3.2-air de inclusionAI (grupo Ant), publicada por Xylolabs para la librería MLX de Apple. El paquete contiene únicamente los pesos de texto del modelo base, en formato MLX safetensors, con el código de modelo integrado en el repositorio para aplicar los clamps SwiGLU definidos en config.json. El repositorio ocupa 134,287 GB y está disponible bajo licencia MIT.

El modelo base Ling-3.2-air es un MoE híbrido de 124 000 millones de parámetros totales con 5,5 mil millones activos por token, formado por 35 capas KDA (atención lineal) y 7 capas Gated MLA en proporción 5:1, con 512 expertos enrutados, un experto compartido y 8 expertos activados. Hereda la arquitectura nativa multimodal de Ling-3.0-flash-VL, aunque esta versión MLX solo distribuye los pesos de texto.

Es relevante ahora porque permite ejecutar en silicio Apple un modelo de escala 124B cuantizado a 8 bits con pérdida de fidelidad muy contenida: la evaluación de Xylolabs sobre WikiText-2, chat y texto retenido frente a BF16 reporta una KL media de 0,013633 y una coincidencia top-1 media en torno al 96%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal: 35 capas KDA + 7 capas Gated MLA (proporción 5:1), 2 capas densas |
| Parámetros totales | 124B (modelo base) |
| Parámetros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el mismo autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 134,287 GB |
| Expertos enrutados | 512, con 1 compartido y 8 activados por token |
| Cabezas de atención | 32 |
| Hidden size | 2560 |
| Tamaño intermedio de experto | 768 |
| Tamaño intermedio denso | 6144 |
| Tamaño de vocabulario | 157184 |
| Librería | mlx (mlx-lm >= 0.32.2) |

## Arquitectura y entrenamiento

Ling-3.2-air combina capas de atención lineal KDA con capas Gated MLA: de las 42 capas con Transformer, 35 son KDA y 7 son Gated MLA, lo que reduce el coste de atención en secuencias largas manteniendo periódicamente atención completa con compuerta. El bloque MoE usa 512 expertos enrutados de tamaño intermedio 768, más un experto compartido, con 8 expertos activados por token. El modelo base declara una arquitectura multimodal nativa compartida con Ling-3.0-flash-VL; esta publicación de Xylolabs conserva solo la parte de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La versión distribuida por Xylolabs aplica cuantización de 8 bits sobre los pesos del base y añade un sidecar MTP (model-mtp.safetensors, 3,29 GB) para decodificación especulativa con oMLX. El código de modelo incluido en el repositorio aplica los clamps SwiGLU al cargar config.json y requiere --trust-remote-code.

## Capacidades

- Generación de texto conversacional y de base para tareas de razonamiento.
- Automatización de flujos de trabajo y razonamiento sobre documentos profesionales, según las evaluaciones del modelo base.
- Análisis cuantitativo de datos y tareas legales: el base reporta 87,7% de criterios aprobados en Harvey LAB-AA v1.1.
- Ejecución de tareas en terminal y entornos de línea de comandos: 27% de tasa de aprobación en Terminal-Bench 4.0.
- Decodificación especulativa mediante el sidecar MTP incluido, orientada a oMLX.
- Soporte de cuantización de pesos a 8 bits compatible con mlx-lm.
- Capacidades multimodales: el modelo base las declara, pero esta versión solo incluye pesos de texto, por lo que no están disponibles en este paquete.
- Soporte de tool calling, agentes y modo de pensamiento: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Análisis de documentos legales en estaciones Mac: el modelo base obtiene un 87,7% de criterios aprobados en Harvey LAB-AA v1.1, por lo que puede revisar cláusulas y redactar resúmenes sobre documentos largos ejecutándose localmente con 8 bits.
- Automatización de flujos de trabajo administrativos: AutomationBench-AA pasa de 15,7% en el predecesor a 61% en Ling-3.2-air, lo que lo hace adecuado para orquestar pasos de proceso con herramientas internas.
- Análisis cuantitativo y financiero: GDP.pdf all-pass sube de 8,4% a 16%, útil para extracción estructurada y verificación de cifras en informes, siempre con comprobación humana.
- Asistencia en tareas de terminal: con 27% de acierto en Terminal-Bench 4.0 frente al 0% anterior, puede usarse como copiloto para comandar utilidades de línea de comandos en entornos de desarrollo, con aprobación manual de comandos.
- Resume y razonamiento sobre expedientes de briefing: AA-Briefcase v1.1 sube de Elo 987 a 1340, útil para pasar de un conjunto de fuentes a un informe estructurado.
- Inferencia local en Mac de sobremesa con memoria unificada alta: la cuantización MLX 8-bit mantiene una KL media de 0,013633 frente a BF16 y permite ejecutar el modelo sin GPU dedicada.
- Generación de código y tareas generales de asistente conversacional: integrable vía mlx-lm con el comando mlx_lm.generate y el flag --trust-remote-code.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente a BF16, medida por Xylolabs en NVIDIA H200 con backend MLX CUDA (mlx 0.32.5, mlx-lm 0.32.3.dev27+g7b35ab571):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 |
| MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 |
| MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 |
| MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 |

Resultados del modelo base Ling-3.2-air publicados por inclusionAI:

| Benchmark | Valor |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| GDP.pdf all-pass | 16% (predecesor: 8,4%) |
| AA-Briefcase v1.1 (Elo) | 1340 (predecesor: 987) |
| Terminal-Bench 4.0 (pass rate) | 27% (predecesor: 0%) |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass) | 8,3% antes de comprobación de alucinación material; 0,8% después |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 134,287 GB de pesos MLX 8-bit; el sidecar MTP añade 3,29 GB.
- La evaluación de cuantización se hizo en NVIDIA H200 con backend MLX CUDA, pero el uso previsto es Apple Silicon vía MLX.
- Para cargar los pesos de 8 bits y KV cache se necesita un Mac con memoria unificada sustancialmente superior a 134 GB; no se especifican requisitos exactos en la información disponible.
- Alternativas del mismo autor para equipos más modestos: 6-bit (104,717 GB y un Mac con ~110 GB), 4-bit (74,518 GB) y 3-bit (59,418 GB, recomendada para entornos limitados en memoria según el autor).
- Opciones de despliegue: mlx-lm >= 0.32.2 con --trust-remote-code; oMLX con soporte MTP (jundot/omlx); el modelo base Ling-3.2-air tiene imagen SGLang dev-Ling-3.0-flash-VL para GPUs Hopper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit | 124B totales, 5,5B activos | no disponible | KL media 0,013633 frente a BF16 | MIT | HF, 386 descargas, 0 likes |
| Ling-3.2-air-MLX-6bit | 124B totales, 5,5B activos | no disponible | KL media 0,016242 | MIT | HF |
| Ling-3.2-air-MLX-4bit | 124B totales, 5,5B activos | no disponible | KL media 0,041219 | MIT | HF |
| Ling-3.2-air-MLX-3bit | 124B totales, 5,5B activos | no disponible | KL media 0,102960 | MIT | HF |
| inclusionAI/Ling-3.2-air (BF16, base) | 124B totales, 5,5B activos | no disponible | índice AA v5.0.1 = 23 | MIT | HF |

Comparativa con otros modelos de escala similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación contiene solo pesos de texto; las capacidades multimodales del base Ling-3.2-air no están activas en este paquete.
- Longitud de contexto e idiomas soportados no declarados en la información disponible.
- Riesgo de alucinación material documentado en evaluaciones legales: el all-pass en Harvey LAB-AA cae de 8,3% a 0,8% tras la comprobación correspondiente; no usar como única fuente en entornos jurídicos o financieros.
- En tareas de terminal solo aprueba el 27% de Terminal-Bench 4.0; conviene aislar y supervisar los comandos.
- La cuantización 8-bit introduce pérdida medible (KL media 0,013633 sobre BF16); para casos sensibles puede requerirse el modelo base en BF16.
- Requiere --trust-remote-code porque el repositorio incluye código de modelo propio y aplica clamps SwiGLU al cargar.
- El tamaño de 134,287 GB y el sidecar MTP de 3,29 GB implican memoria unificada muy alta; la variante 3-bit está marcada por el autor como de menor fidelidad para uso limitado en memoria.
- Uso comercial permitido por licencia MIT, con las condiciones del NOTICE del repositorio.
- Poca tracción de la publicación (0 likes, 386 descargas), por lo que la validación de la comunidad es escasa.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Guía de ejecución Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX (soporte del sidecar MTP): https://github.com/jundot/omlx
- Repositorio de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- ModelScope del base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organización inclusionAI: https://huggingface.co/inclusionAI
- Modelo relacionado Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Evaluación detallada de cuantizaciones: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/blob/main/BENCHMARKS.md
