# wepiqx/ZAYA1.5-8B-Diffusion-MERNIK-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-MERNIK-GGUF es una cuantización en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario wepiqx mediante su herramienta MERNIK v1.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Zyphra, con 8.000 millones de parámetros totales y arquitectura `ZayaForCausalLM` (tipo `zaya1`), pensado para generación de texto en inglés. Esta versión GGUF está pensada para ejecución en llama.cpp y GPUs de consumo.

La particularidad del modelo base es su naturaleza de difusión: incorpora capas de salida de difusión (`diffusion_output_layer`, `diffusion_markov_head`) que permiten decodificación multi-token acelerada. Sin embargo, la conversión a GGUF descarta esas capas y solo preserva el modo autorregresivo (AR), por lo que las capacidades de difusión del original no están disponibles en esta versión.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización concreta con métricas de divergencia KL publicadas (Q4_K_M, Q5_K_M, Q8_0 y una variante Gnom v5.3.1); por otro, advierte de que el repositorio no contiene salidas de ejemplo y de que el proceso de cuantización tiene limitaciones documentadas por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`ZayaForCausalLM`, tipo `zaya1`), modo AR únicamente en esta conversión |
| Parámetros totales | 8B (según nombre del modelo; no se detalla desglose exacto) |
| Parámetros activos | no disponible (el autor indica top-1, 40 expertos, 16 expertos por token según los valores `1163`, `40`, `16`, `top-1`, sin aclarar la interpretación exacta) |
| Longitud de contexto | no disponible (la evaluación KLD se hizo con `n_ctx=1024`, pero no se especifica el máximo del modelo) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0, Gnom v5.3.1 (mezcla Q4_K/Q5_K/Q6_K/Q8_0/F16/F32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fuente BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 8B parámetros totales. La model card de la cuantización menciona los valores `1163`, `40`, `16` y `top-1`, que apuntan a una configuración de 40 expertos con 16 expertos por token y enrutamiento top-1, aunque el autor no desarrolla la interpretación. La arquitectura incluye componentes específicos de difusión (`diffusion_output_layer`, `diffusion_markov_head`) que el conversor de GGUF filtra y elimina, de modo que la versión GGUF solo opera en modo autorregresivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor de la cuantización no documenta el proceso de entrenamiento del modelo base, y la información proporcionada no incluye la model card original de Zyphra. La innovación técnica destacable del modelo base es su capacidad de decodificación por difusión multi-token, que esta conversión no soporta.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Razonamiento y generación de código: capacidades propias de un modelo de 8B, aunque no se documentan benchmarks que las cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: [en]`.
- Capacidad especial de difusión: no disponible en esta versión GGUF (solo modo AR).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en local para prototipado: el archivo Q4_K_M ocupa unos 5,3 GiB, lo que permite ejecutarlo en GPUs de consumo con 8 GB de VRAM mediante llama.cpp u Ollama, adecuado para experimentar con un MoE de 8B sin infraestructura dedicada.
- Asistentes de texto en inglés para entornos con recursos limitados: al ser un modelo solo en inglés y con licencia Apache 2.0, encaja en herramientas internas de redacción, resumen o reescritura donde no se requiere multilingüismo.
- Evaluación de cuantizaciones: las métricas KLD publicadas (Q4_K_M, Q5_K_M, Q8_0, Gnom) permiten comparar el impacto de la cuantización en la distribución de salida, útil para investigadores que estudian técnicas de cuantización MoE.
- Despliegue en pipelines de CI/CD para pruebas de regresión de modelos: el formato GGUF y la compatibilidad con llama.cpp facilitan la integración en scripts de evaluación automatizada con `llama-cli` o `llama-server`.
- Generación de código asistida en editores locales: con Q5_K_M o Q8_0 y suficiente VRAM, puede integrarse en extensiones de IDE que consuman un endpoint compatible con llama.cpp, aunque sin garantías de calidad cuantificada.
- Investigación sobre decodificación AR frente a difusión: esta versión permite comparar el comportamiento AR del modelo con el original de Zyphra que sí soporta difusión, aislando el efecto de la decodificación.
- Fine-tuning ligero o adaptación con LoRA: el formato GGUF no es el ideal para entrenamiento, pero el modelo base BF16 en Hugging Face sí permite adaptaciones; esta versión sirve para validar el comportamiento tras la cuantización antes de invertir en entrenamiento.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL frente a una referencia Q8_0 sobre `wiki.test.raw` con `n_ctx=1024`, `-ngl99`, `-b/-ub 1024`. El autor advierte explícitamente de que la perplejidad (PPL) del modelo base explota en wiki y que no debe usarse como veredicto; las métricas relevantes son KLD, RMS Δp y same-top.

| Cuantización | KLD mean | KLD med | KLD max | KLD99.9 | KLD99 | KLD95 | KLD90 | RMS Δp % | Same top % | Mean Δp % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 1,2006 | 0,2450 | 121,300 | 44,447 | 22,429 | 5,473 | 1,567 | 16,432 | 45,864 | -1,347 |
| Q5_K_M | 0,4737 | 0,0866 | 318,529 | 30,924 | 9,861 | 1,267 | 0,494 | 12,185 | 63,103 | 0,105 |
| Gnom (size=6140) | 0,4334 | 0,0662 | 133,380 | 33,845 | 9,104 | 1,129 | 0,429 | 11,670 | 66,711 | -0,028 |

Según el autor, Gnom supera a Q5_K_M en KLD mean, med, max, KLD99, KLD95, KLD90, RMS Δp, same-top y Mean Δp; Q5_K_M solo gana en KLD99.9. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo):
  - Q4_K_M: ~5,3 GiB de pesos; con overhead de contexto, ~6-7 GB de VRAM.
  - Q5_K_M: ~6,2 GiB de pesos; ~7-8 GB de VRAM.
  - Gnom v5.3.1: ~6,2 GiB de pesos; ~7-8 GB de VRAM.
  - Q8_0: ~9,1 GiB de pesos; ~10-11 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100. Las variantes Q4_K_M y Q5_K_M caben en GPUs de consumo de 8 GB con contexto reducido; Q8_0 requiere 12 GB o más.
- Cabe en consumer GPU: sí, Q4_K_M y Q5_K_M en GPUs de 8-12 GB; Q8_0 en 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). No se menciona soporte para vLLM o TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte de que los archivos cuantizados pueden tardar en cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-MERNIK-GGUF (este) | 8B MoE | no disponible | Apache 2.0 | GGUF | Solo AR; sin benchmarks de capacidad publicados |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8B MoE | no disponible | Apache 2.0 | BF16 (safetensors) | Soporta difusión multi-token; referencia de esta cuantización |
| Alternativas MoE de ~8B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros MoE de 8B cuantizados) sin inventar datos.

## Limitaciones y advertencias

- Solo modo autorregresivo: las capas de difusión del modelo base (`diffusion_output_layer`, `diffusion_markov_head`) se filtran en la conversión, por lo que se pierde la aceleración multi-token del original.
- El autor indica que el repositorio no incluye salidas de ejemplo ("No outputs uploaded yet"), lo que impide verificar la calidad real de la cuantización.
- La PPL del modelo base explota en `wiki.test.raw` según el autor; las métricas KLD se midieron contra una referencia Q8_0, no BF16, lo que introduce un sesgo en la comparación.
- El modelo Gnom se generó con `netpred` zero-shot y no con datos específicos de ZAYA; el autor lo describe como "MoE weak" y reporta `284/360` con `76` de margen, lo que sugiere que la mezcla de cuantización no está optimizada para esta arquitectura.
- El autor reconoce que el archivo Gnom solicitado era ligeramente más pequeño que Q5_K_M pero el resultado final no lo fue (`Q5_K_M≈6163`, Gnom `size=6140` de payload, salida 6222,8 MiB frente a 6178,1 MiB).
- Idiomas: solo inglés; no apto para producción en castellano u otros idiomas sin evaluación adicional.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos de 8B.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene revisar también la licencia del modelo base (Apache 2.0 según la model card).
- Restricciones de producción: sin benchmarks de capacidad, sin salidas de ejemplo y con advertencia de carga lenta, no se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/ZAYA1.5-8B-Diffusion-MERNIK-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Herramienta MERNIK: https://github.com/wepiqx/MERNIK
