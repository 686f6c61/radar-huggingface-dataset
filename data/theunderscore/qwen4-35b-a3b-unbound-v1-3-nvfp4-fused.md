# TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused es una re-cuantización en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del finetune nokeepai/Qwen4-35B-A3B-Unbound en su revisión v1.3. Lo publica el usuario TheUnderscore y su propósito es específico: producir un empaquetado de pesos que funcione en GPUs antiguas (SM70, es decir, V100) a través del runtime ReVolta, algo que el empaquetado NVFP4 original del autor del finetune no permite por cómo cuantiza las proyecciones gate/up de los expertos MoE.

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 56.800 millones de parámetros totales según los safetensors y aproximadamente 3.000 millones de parámetros activos por token (el sufijo A3B), contexto declarado de hasta 131.072 tokens y capacidades multimodales de imagen a texto. La cuantización reduce el repositorio de 113,7 GB en BF16 a 46,9 GB combinando NVFP4 para los expertos MoE y FP8 para la tabla Ngram, manteniendo atención, embeddings, normas y lm_head en BF16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización mixta concreta (fusión de gate/up con escala global compartida) que condiciona el despliegue; por otro, ilustra un caso de empaquetado orientado a hardware legacy donde la elección de runtime no es opcional. No es un modelo nuevo ni un finetune original: es un artefacto de infraestructura sobre un modelo existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tipo `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B (sufijo A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (`max_model_len`) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 por tensor en tabla Ngram; BF16 en atención, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `hf_quant_config.json` (`quant_algo: MIXED_PRECISION`, producer modelopt 0.48.0) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención estándar y un bloque MTP (multi-token prediction) que habilita decodificación especulativa. Incluye además una tabla Ngram denominada PLE/Engram y mecanismos de hyper-connections. Esta ficha no dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el finetune original; esa información corresponde al modelo base nokeepai/Qwen4-35B-A3B-Unbound y no se ha proporcionado.

La innovación técnica de este empaquetado es la cuantización mixta con `nvidia-modelopt` 0.48.0, basada en amax y libre de datos, ejecutada en streaming por CPU experto a experto. El punto crítico es la fusión de gate_proj y up_proj de cada experto en un único tensor con una escala global compartida (`amax / (6 * 448)`): el camino skinny MoE de ReVolta para SM70 exige ese factor común, y cuantizar ambas proyecciones por separado fuerza el fallback a TurboMind, que consume unos 1,45 GiB adicionales por GPU e impide encajar el modelo en 2x16 GB. El empaquetado NVFP4 original del autor del finetune usa escalas independientes y provoca el error de presupuesto de KV en contexto largo (déficit medido de 0,34 GiB); esta versión recupera un margen de 1,18 GiB.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que acepta entradas visuales además de textuales.
- Decodificación especulativa mediante MTP con 3 tokens especulativos, configurable en el runtime.
- Contexto largo de hasta 131.072 tokens con caché KV en host (host KV store de 28 GiB en la configuración de referencia).
- Capacidades de tool calling y function calling: no confirmadas en la información disponible para este empaquetado; deben verificarse contra la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Despliegue en infraestructura V100 heredada: el caso de uso principal del empaquetado es ejecutar un MoE de ~56,8 B en 2x V100-16GB con ReVolta, TP=2 y offload de PLE y KV a host, aprovechando hardware que de otro modo quedaría fuera del alcance de modelos de esta escala.
- Procesamiento de documentos largos con componente visual: con 131.072 tokens de contexto y entrada image-text-to-text, sirve para analizar informes, contratos o expedientes con tablas e imágenes incrustadas en una sola pasada.
- Asistentes conversacionales de atención al cliente: el modo MoE con ~3 B activos mantiene coste por token bajo frente a un modelo denso equivalente, lo que favorece conversaciones multi-turno sostenidas.
- Extracción de información estructurada sobre corpus extensos: la ventana de contexto larga permite ingerir múltiples documentos y generar salidas normalizadas sin troceado agresivo.
- Experimentación e investigación en cuantización: el repositorio incluye el script `quantize-nvfp4-qwen4.py`, útil para reproducir la técnica de fusión gate/up y estudiar su efecto en el presupuesto de memoria.
- Entornos de desarrollo con GPUs de gama antigua: permite validar pipelines de inferencia vLLM-compatible (con ReVolta) antes de migrar a hardware SM89 o superior, donde sí funcionan los empaquetados estándar.
- Prototipado de aplicaciones multimodales con presupuesto de VRAM ajustado: 46,9 GB de pesos en disco y reparto en 2 GPUs de 16 GB hacen viable un banco de pruebas de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el empaquetado está diseñado para encajar en 2x V100-16GB con tensor parallelism 2, `gpu-memory-utilization` 0.93 y `max-num-seqs` 4.
- GPU recomendadas: NVIDIA V100 (SM70) de 16 GB en par; el runtime ReVolta exige SM70 y el empaquetado está calibrado para ese perfil. GPUs más modernas no son el objetivo de este artefacto.
- GPU de consumo: no cabe en una única GPU de consumo; el despliegue de referencia requiere dos V100. No se documenta compatibilidad con RTX 4090 u otras consumer.
- Offload: `--cpu-offload-gb 1` y `--cpu-offload-params embed_tokens`, con caché KV en host (`host_store_gib` 28) y política de evicción LRU.
- Runtime: exclusivamente ReVolta 0.3.0rc1 (probado); vLLM estándar y 1Cat-vLLM no pueden cargar `modelopt_mixed` en SM70 porque exigen capacidad de cómputo mínima 89.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia |
|---|---|---|---|---|---|
| Este empaquetado (v1.3 NVFP4 fused) | ~56,8 B totales, ~3 B activos | 131.072 | NVFP4 + FP8 mixta | ReVolta (SM70) | Apache-2.0 |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | ~56,8 B totales, ~3 B activos | 131.072 (no operativo en SM70 por el error de KV) | NVFP4 con escalas gate/up independientes | vLLM en SM89+ | Apache-2.0 |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | ~56,8 B totales, ~3 B activos | 131.072 | BF16 (113,7 GB) | vLLM estándar | Apache-2.0 |

Los tres artefactos comparten pesos de origen; las diferencias están en el formato de cuantización, el tamaño en disco y el runtime compatible. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Dependencia dura de ReVolta: no funciona en vLLM estándar ni en 1Cat-vLLM sobre SM70; migrar a otro runtime requiere re-cuantizar o usar el empaquetado original en hardware SM89+.
- Acoplamiento a la revisión v1.3: el finetune mantiene varias revisiones vivas y cualquier revisión posterior exige volver a cuantizar; `main` puede apuntar a pesos distintos.
- La fusión gate/up con escala compartida es un requisito del camino skinny MoE de ReVolta, no una optimización general; reutilizar estos pesos en otro stack puede degradar la calidad de los expertos.
- Configuración de despliegue frágil: `max-num-seqs` 4, presupuesto KV en host y offload de embeddings condicionan el rendimiento; desviarse de los parámetros documentados puede provocar errores de memoria o de contexto.
- Riesgo de alucinación y sesgos: no documentados para este empaquetado; deben evaluarse sobre el modelo base, ya que la cuantización a 4 bits puede ampliar la degradación en tareas de razonamiento fino.
- Idiomas soportados: no disponibles; no se debe asumir cobertura multilingüe sin verificación.
- Tool calling y comportamiento agéntico: no confirmados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad tras la cuantización mixta.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v1.3-NVFP4-fused
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Empaquetado NVFP4 original del autor del finetune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
- nvidia-modelopt: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles
