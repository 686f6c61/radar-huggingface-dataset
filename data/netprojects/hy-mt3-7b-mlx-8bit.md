# netprojects/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una conversión a formato MLX del modelo de traducción multilingüe tencent/Hy-MT3-7B, realizada por NetProjects (Internet Projects Ltd) para su ejecución en Apple Silicon. El modelo original pertenece a la familia Hy-MT3 de Tencent, publicada el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B), y está especializada en traducción entre aproximadamente 100 idiomas y dialectos.

La versión que nos ocupa es el modelo denso de 7B parámetros (7.504.568.320 según los pesos safetensors), convertido con mlx-lm y cuantizado a 8 bits con cuantización afín y grupo de 64. El resultado ocupa 8,0 GB en disco y conserva, según las pruebas del autor de la conversión, el 99,5% de coincidencia en el siguiente token respecto al modelo bf16 original. No es un modelo de propósito general: es un traductor especializado.

Su relevancia radica en la combinación de licencia Apache-2.0, cobertura de unos 100 idiomas (incluidos cinco idiomas minoritarios chinos y 64 idiomas añadidos respecto a Hy-MT2, como griego, rumano, húngaro y las lenguas nórdicas y bálticas) y un formato optimizado para Macs con memoria unificada, lo que permite traducción local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (hunyuan_v1_dense) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entradas de hasta ~8K tokens; salida de hasta 4.096 tokens nuevos (según Tencent) |
| Tipos de cuantizacion | 8 bits, afín, grupo de 64 (existen builds de 4 y 6 bits del mismo autor) |
| Idiomas soportados | ~100 idiomas y dialectos (no hay listado detallado en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B es un transformer denso de 32 capas, etiquetado en Hugging Face con la arquitectura `hunyuan_v1_dense`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card original se remite al informe técnico (arXiv 2611.27673) para esos datos, que no se han podido consultar aquí.

La innovación destacable de esta ficha concreta no está en el entrenamiento sino en la conversión: NetProjects ha verificado que cada archivo de la revisión fijada del modelo original (`f83bea8`) coincide con los hashes SHA-256 del Hub, y ha medido la fidelidad de la cuantización comparando el token más probable en cada posición generada frente al modelo bf16, con un 99,5% de coincidencia sobre 217 posiciones. Tencent reporta, frente a Hy-MT2 en datos reales, un 43% menos de errores de traducción, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, con especial atención a lenguas europeas de incorporación reciente (griego, rumano, húngaro, nórdicas y bálticas) y a cinco idiomas minoritarios chinos.
- Seguimiento de instrucciones de traducción: plantillas para listas de terminología, estilo requerido, preferencias personales y preservación de delimitadores.
- Traducción de datos estructurados (JSON, XML) manteniendo la estructura.
- Traducción bidireccional (por ejemplo, de griego o chino a inglés), según las pruebas del autor de la conversión.
- Uso mediante chat template y servidor compatible con la API de OpenAI a través de `mlx_lm.server`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Traducción local en Mac para desarrolladores: un equipo puede ejecutar el modelo con `mlx_lm.generate` o desde Python con `mlx_lm.load` sobre un MacBook con 16 GB o más, sin enviar texto a servicios externos.
- Localización de documentación técnica: el soporte de listas de terminología permite fijar la traducción de términos concretos y mantener coherencia en manuales y guías.
- Traducción de datos estructurados en pipelines: la capacidad de preservar JSON y XML lo hace adecuado para traducir ficheros de recursos de internacionalización sin romper el formato.
- Servicio interno de traducción con API compatible con OpenAI: `mlx_lm.server` expone el modelo en el puerto 8000, lo que permite integrarlo con clientes que ya hablan el protocolo de OpenAI.
- Atención al cliente multilingüe en pequeños volúmenes: la ventana de entrada de ~8K tokens admite conversaciones o correos de longitud moderada en idiomas europeos menos cubiertos por otros modelos.
- Investigación en traducción automática: al ser Apache-2.0 y estar disponible en varios niveles de cuantización (4, 6 y 8 bits), sirve para experimentar con el compromiso entre fidelidad y memoria en hardware Apple.
- Traducción de contenido editorial en idiomas nórdicos y bálticos: la incorporación de 64 idiomas nuevos respecto a Hy-MT2 cubre lenguas con poca representación en modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. Los únicos datos de evaluación proceden de las pruebas del autor de la conversión:

| Prueba | 4 bits | 6 bits | 8 bits | bf16 |
|---|---|---|---|---|
| Coincidencia de siguiente token con bf16 | 97,7% | 100,0% | 99,5% | referencia |
| Prueba de humo de traducción (10 prompts) | 10/10 | 10/10 | 10/10 | 10/10 |
| Tamano en disco | 4,2 GB | 6,1 GB | 8,0 GB | no disponible |
| Memoria de Mac sugerida | 16 GB+ | 16 GB+ | 16 GB+ | no disponible |

Las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2, comparando el token más probable en 217 posiciones generadas sobre prompts en griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino a inglés.

## Requisitos de hardware

- VRAM/memoria: el build de 8 bits ocupa 8,0 GB; el autor sugiere 16 GB de memoria unificada como mínimo para dejar espacio a macOS y a prompts largos. Documentos extensos requieren más memoria.
- Hardware objetivo: Apple Silicon (M1 en adelante); probado en un MacBook Pro M5 Max de 128 GB.
- No está pensado para GPU NVIDIA ni CUDA; para esas plataformas habría que usar el modelo original en transformers o una conversión GGUF, no disponible en la información proporcionada.
- Despliegue: `mlx-lm>=0.32.2`, con CLI (`mlx_lm.generate`), API Python (`mlx_lm.load`, `mlx_lm.generate`) y servidor compatible con OpenAI (`mlx_lm.server`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de generación recomendados por Tencent: temperatura 0,7, top_p 0,6, top_k 20, penalización de repetición 1,05, hasta 4.096 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-8bit (este) | 7,5B | ~8K entrada | MLX safetensors 8 bits | Apache-2.0 | Hugging Face, 144 descargas |
| Hy-MT3-7B-MLX-6bit | 7,5B | ~8K entrada | MLX safetensors 6 bits | Apache-2.0 | Hugging Face (recomendado por el autor) |
| Hy-MT3-7B-MLX-4bit | 7,5B | ~8K entrada | MLX safetensors 4 bits | Apache-2.0 | Hugging Face |
| Hy-MT3-1.8B-MLX-8bit | 1,8B | no disponible | MLX safetensors 8 bits | Apache-2.0 | Hugging Face |
| Hy-MT3-30B-A3B-MLX-8bit | 30B (MoE) | no disponible | MLX safetensors 8 bits | Apache-2.0 | Hugging Face |
| tencent/Hy-MT3-7B (original) | 7,5B | ~8K entrada | safetensors bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de traducción de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado para generación de texto general, razonamiento, código ni matemáticas, y su uso fuera de la traducción no está validado.
- Riesgo de alucinación y de omisiones o adiciones en el texto traducido; Tencent reporta mejoras frente a Hy-MT2, pero persisten errores.
- La cobertura de idiomas se anuncia como ~100, pero no hay listado detallado ni evaluación por idioma en la información disponible; los idiomas de bajos recursos pueden rendir peor.
- La cuantización a 8 bits introduce una divergencia del 0,5% en el siguiente token respecto a bf16; para usos sensibles a la fidelidad exacta conviene evaluar el modelo original.
- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA sin reconversión.
- La ventana de entrada es de ~8K tokens; documentos más largos requieren troceado.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo LICENSE.txt de Tencent y citar su trabajo; NetProjects no está afiliado a Tencent.
- El repositorio tiene pocas descargas (144) y cero likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-7B
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build de 1.8B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build de 1.8B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build de 30B-A3B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 30B-A3B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 30B-A3B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor de la conversión: https://huggingface.co/netprojects
- Sitio web de NetProjects: https://netprojects.com
- Informe técnico de Tencent: arXiv 2611.27673 (referenciado en la model card; no verificado)
