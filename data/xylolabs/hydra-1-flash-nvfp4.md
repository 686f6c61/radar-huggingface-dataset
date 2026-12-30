# Xylolabs/hydra-1-flash-NVFP4

## Resumen

Hydra 1 Flash NVFP4 es la cuantización en formato NVFP4 (ModelOpt, `group_size=16`) de Perplexity Hydra 1 Flash, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por Perplexity AI a partir de GLM-5.3-Flash. El modelo original tiene 321.000 millones de parámetros totales con 8 de 288 expertos activos por token, lo que reduce de forma notable el coste computacional tanto en entrenamiento como en inferencia.

Esta build, firmada por Xylolabs, comprime la versión upstream en FP8 de 328,37 GB hasta 204,43 GB repartidos en 48 shards de safetensors. Los bloques MLP densos (capas 0 a 2) y todos los expertos MoE enrutados de las capas 3 a 44 se cuantizan a pesos E2M1 de 4 bits con escalas de bloque FP8 E4M3; el torre de visión, los embeddings, el `lm_head`, la atención, los expertos compartidos, los routers y los pesos MTP de la capa 45 permanecen en BF16.

Su relevancia es alta porque el modelo base está orientado a investigación web multi-agente: varios agentes comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y coordinan su trabajo de forma asíncrona a través de un tablero compartido. La cuantización NVFP4 reduce el huella de memoria en un 38% frente al FP8 original, lo que facilita su despliegue en GPUs de nueva generación con soporte NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token), con torre de visión; ascendencia GLM-5.3-Flash |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token (cifra exacta no disponible) |
| Longitud de contexto | 32K (tamaño de cache empleado en la guía de hardware); máximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1 con escalas FP8 E4M3), ModelOpt `group_size=16`; capas residuales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | safetensors (48 shards); alternativas GGUF, MLX-8bit, MLX-6bit, MLX-4bit y MLX-3bit |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321.000 millones de parámetros derivado de GLM-5.3-Flash, con 288 expertos por capa y 8 activos por token. Los bloques MLP densos de las capas 0 a 2 y los expertos enrutados de las capas 3 a 44 se cuantizan en esta build a pesos E2M1 de 4 bits con escalas de bloque FP8 E4M3 y escalas de entrada calibradas. El resto de componentes críticos (torre de visión, embeddings de token, `lm_head`, atención, expertos compartidos, routers, layer norms y pesos MTP de la capa 45) permanecen en BF16, lo que preserva las partes sensibles a la cuantización.

El post-entrenamiento upstream es exclusivamente de refuerzo puro (RL) sobre el modelo base: se usó LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de camino crítico y coste de herramientas. No hay supervisión sobre los mensajes entre agentes. El entrenamiento se realizó sobre unos 212.000 millones de tokens repartidos en 12.000 sandboxes, con 1.000 GPUs NVIDIA GB300 durante aproximadamente 5 días.

Conviene señalar que los scores de precisión publicados originalmente en esta build han sido retirados: vLLM fusiona algunas capas que se guardaron con escalas separadas, por lo que este archivo rinde menos de lo esperado en vLLM mientras no llegue una versión corregida.

## Capacidades

- Generación de texto y razonamiento multi-turno con soporte de entrypoints conversacionales.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, con torre de visión en BF16).
- Razonamiento de investigación web: los agentes ejecutan búsquedas web y código en un sandbox JavaScript.
- Orquestación multi-agente asíncrona sobre un tablero de mensajes compartido con pesos de política compartidos.
- Modos de esfuerzo de razonamiento `low`, `high` y `max` (efecto de escalado documentado en WANDR).
- Uso como CLI y harness para agentes (proyecto github.com/perplexityai/hydra).
- Tareas de dominio legal y financiero en evaluaciones externas (Vals AI).
- No se documenta soporte explícito de tool calling fuera del harness de agentes; su disponibilidad no está verificada en la información proporcionada.

## Casos de uso

- Investigación web automatizada: múltiples instancias del modelo comparten pesos y cooperan en un tablero de mensajes, repartiendo búsquedas y ejecución de código en el sandbox JavaScript. La escala K=1 a K=4 documentada en WANDR (65,5% a 80,6% de recompensa media) hace esta configuración directamente aplicable a pipelines de due diligence o monitorización de fuentes.
- Generación de informes legales o financieros: los benchmarks de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) muestran mejoras sustanciales sobre el modelo base, por lo que es adecuado para pipelines que combinen recuperación web con síntesis estructurada.
- Ejecución de agentes de código en sandbox: el harness permite que los agentes ejecuten y validen fragmentos de JavaScript para tareas de scraping, análisis de datos o automatización de navegación.
- Despliegue en GPUs Blackwell: la cuantización NVFP4 con escalas de bloque FP8 reduce la huella de memoria a 204,4 GB de pesos más 0,8 GB de cache para 32K de contexto, lo que permite servir el modelo en nodos de nueva generación con un número contenido de GPUs.
- Análisis multimodal de documentos: la torre de visión en BF16 permite procesar imágenes y texto en la misma conversación, útil para extracción de información de capturas, formularios o tablas escaneadas.
- Aplicaciones de razonamiento con esfuerzo controlable: los modos `low`, `high` y `max` permiten ajustar la latencia y el coste de cada consulta en función del presupuesto, algo útil en entornos de producción con colas heterogéneas.
- Alternativa como formato GGUF para equipos modestos: la versión GGUF (IQ3_XXS y superiores) permite inferencia en llama.cpp con contextos de 8K o más, útil para prototipado local y desarrollo sin GPUs de alto rango.

## Benchmarks y rendimiento

Los resultados de precisión de esta build NVFP4 fueron retirados por el autor; no hay cifras publicadas para este archivo concreto. Se incluyen a continuación los datos documentos para el modelo base de Perplexity Hydra 1 Flash, que sirven como referencia, no como medición de esta cuantización.

| Benchmark | Resultado | Notas |
|---|---|---|
| WANDR (esfuerzo alto, K=1) | Mejora > 35 p.p. sobre GLM-5.3-Flash | Recompensa media; supera a Claude Sonnet 5.5 y empata a Opus 5.5 con menor coste por tarea |
| WANDR (esfuerzo alto, K=4) | Recompensa media 80,6% | Latencia modelada 69,3 min frente a 97 min en K=1; generaliza zero-shot a K=8 y K=16 |
| Legal Research Bench v2 (Vals AI) | 55,77% a $0,09 | Frontera de coste-precisión; GLM-5.3-Flash base: 47,60% a $0,23 |
| Finance Agent v2.1 (Vals AI) | 63,52% a $0,06 | GLM-5.3-Flash base: 60,59% a $0,07 |
| MMLU / HumanEval / GSM8K | No disponible | No se han publicado en la información proporcionada |

## Requisitos de hardware

- VRAM estimada para esta build: 204,4 GB de pesos en NVFP4 más aproximadamente 0,8 GB de caché para un contexto de 32K (sin contar el espacio de activaciones y la sobrecarga del kernel).
- GPU recomendadas: NVIDIA GB300 o Blackwell de generación equivalente, por el soporte nativo a NVFP4; en teoría cualquier GPU Hopper/Ada con kernels NVFP4 compatibles puede cargar los pesos, pero el rendimiento no está documentado.
- Cabida en consumer GPU: no cabe en ninguna GPU de consumo actual (RTX 4090, RTX 5090) sin descarga completa a memoria host o cuantización adicional a formatos GGUF o MLX inferiores.
- Opciones de despliegue:
  - Transformers (librería declarada) con vLLM; advertencia importante: esta build pierde precisión en vLLM por la fusión de escalas, según el propio autor.
  - GGUF en llama.cpp (requiere build b13681 o superior) para las versiones ligeras (IQ3_XXS y superiores).
  - MLX en Apple Silicon en formatos de 8, 6, 4 y 3 bits.
- Latencia y throughput: no disponibles para esta build; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-NVFP4 | 321B totales, 8 activos | 32K (guía de hardware) | MIT | safetensors NVFP4 | Scores retirados por el autor; pendiente de build corregida |
| perplexity-ai/hydra-1-flash | 321B totales, 8 activos | No disponible | MIT | FP8-GPTQ fusionado | WANDR, Legal Research Bench v2 y Finance Agent v2.1 detallados arriba |
| GLM-5.3-Flash | 321B totales, 8 activos | No disponible | No disponible | No disponible | Base de referencia: 47,60% en Legal Research y 60,59% en Finance Agent |
| Xylolabs/hydra-1-flash-GGUF | 321B totales, 8 activos | 8K o superior en llama.cpp | MIT | GGUF (IQ3_XXS y superiores) | Recomendado por el propio autor mientras se corrige NVFP4 para vLLM |

## Limitaciones y advertencias

- La build NVFP4 tiene una degradación de precisión documentada en vLLM: algunas capas se guardaron con escalas separadas y vLLM las fusiona por grupo, lo que reduce la precisión respecto a las mediciones originales. El autor recomienda usar el modelo original o la versión GGUF hasta que publique una versión corregida.
- Los scores de precisión originales de esta build han sido retirados; no hay números fiables que comparar.
- No se documentan idiomas soportados; el modelo hereda el comportamiento lingüístico de GLM-5.3-Flash, que no queda detallado en la información disponible.
- No hay verificación de parámetros activos ni de longitud máxima de contexto oficial; la cifra de 32K proviene de la guía de hardware para la caché.
- La licencia MIT permite uso comercial, pero exige atribución según el archivo NOTICE; conviene revisar los términos del modelo base (GLM-5.3-Flash) para confirmar que no hay restricciones adicionales heredadas.
- Riesgo de alucinación no cuantificado en la model card; en tareas de investigación web y financiera, la verificación de fuentes debería seguir siendo externa.
- Requiere una GPU Blackwell o equivalente para explotar NVFP4 de forma nativa; en otras plataformas el rendimiento y la precisión pueden degradarse.
- El despliegue en vLLM no es fiable hasta que aparezca la build corregida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Modelo base original: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Versión GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Versiones MLX: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit, https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit, https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit, https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI de Perplexity Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-nvfp4/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1
