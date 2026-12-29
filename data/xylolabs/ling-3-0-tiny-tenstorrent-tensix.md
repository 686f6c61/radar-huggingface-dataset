# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una cuantización del modelo base inclusionAI/Ling-3.0-tiny realizada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El modelo emplea una arquitectura híbrida de tipo Bailing (combinación de atención lineal KDA y atención multi-cabeza latente MLA) con mezcla de expertos, y ha sido comprimido a formato block-floating-point bfloat4_b mediante GPTQ, reduciendo el repositorio a 4,794 GB empaquetados frente a los 15,8 GB del repo completo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento y generación de texto de la familia Ling 3.0 sobre hardware no-GPU de Tenstorrent, con un chip Blackhole p300c alcanzando 285,93 tok/s en prefill de 512 tokens y 18,04 tok/s en decodificación. La licencia MIT del modelo original se mantiene, lo que facilita su uso comercial e integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing hybrid (KDA + MLA, MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block-floating-point, GPTQ) para KDA, MLA, MLP denso, expertos y LM head; bf16/float32 para el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT (modelo base); Apache-2.0 en el codigo de modelado original |
| Formato de pesos | safetensors empaquetados para TT-NN (carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny emplea una arquitectura híbrida denominada Bailing, que combina atención lineal KDA (kernelized linear attention) con atención multi-cabeza latente MLA y capas de mezcla de expertos. La cuantización realizada por Xylolabs aplica GPTQ con formato block-floating-point bfloat4_b a las proyecciones KDA y MLA, al MLP denso, a los expertos y al LM head, manteniendo el resto de tensores en bf16 o float32. El proceso de empaquetado para TT-NN requiere un tratamiento especial de las proyecciones `q_b_proj` y `kv_a_proj_with_mqa` en las capas 3, 7, 11, 15, 19 y 23, donde se conservan las primeras 128 filas (o 512 en `kv_a_proj_with_mqa`) y se reordenan las últimas 64 filas con permutación par/impar para alinear los pares rotatorios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización reporta una divergencia KL media de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana), dentro del límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autoregresiva con arquitectura híbrida de atención lineal y latente.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del modelo base.
- Soporte de tool calling y function calling según las capacidades del modelo base.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano, aunque no se detalla la lista completa de idiomas.
- Ejecución optimizada sobre NPU Tenstorrent Tensix mediante el runtime `tensix-runner` y el stack `ttnn` 0.83.0.
- Empaquetado y verificación mediante scripts `pack_tensix.py` y `verify_grid.py` incluidos en la carpeta `bfp4/`.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de generación de texto sobre chips Wormhole o Blackhole sin depender de GPU NVIDIA, usando `tensix-runner` y `ttnn` para aprovechar la cuantización bfloat4_b.
- Servicio de chat en el borde con bajo consumo: un chip Blackhole p300c con límite de 180 W consume 38,3 W durante decodificación de 512 tokens, adecuado para entornos con restricciones energéticas.
- Evaluación de cuantizaciones: comparar la divergencia KL (0,0903) frente a BF16 para decidir si la pérdida de calidad es aceptable en tareas de generación abierta.
- Integración en pipelines de agentes: el modelo base soporta tool calling y razonamiento multi-paso, por lo que puede usarse como planificador en flujos automatizados ejecutados sobre NPU.
- Prototipado de arquitecturas híbridas: investigadores pueden estudiar el comportamiento de atención lineal KDA + MLA en un modelo cuantizado a 4 bits sobre hardware especializado.
- Generación de texto multilingüe en inglés y coreano: la evaluación KL cubre ambos idiomas, lo que respalda su uso en aplicaciones bilingües con calidad controlada.
- Despliegue en entornos sin CUDA: la guía de inicio rápido permite empaquetar los pesos para TT-NN y ejecutar el modelo con dependencias de Transformers 4.57.1 y flash-linear-attention 0.4.2.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, límite de 180 W), `tensix-runner` commit `9321318`, `ttnn` 0.83.0, un usuario, decodificación sin trazar, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 285,93 |
| tg128 d0 (tok/s) | 18,04 |
| tg128 d4096 (tok/s) | 18,25 |
| tg512 (tok/s) | 18,22 |
| Potencia (W) | 38,3 |
| Energia (J/tok) | 2,102 |
| KL media a BF16 | 0,0903 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para NPU Tenstorrent Tensix. El repositorio completo ocupa 15,8 GB y la carpeta `bfp4/` empaquetada 4,794 GB.
- GPU recomendadas: no disponibles para esta versión; el modelo base puede ejecutarse en GPU con Transformers 4.57.1 y flash-linear-attention 0.4.2, pero la cuantización bfloat4_b está orientada a TT-NN.
- Hardware objetivo: chips Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Despliegue: `tensix-runner` con `ttnn` 0.83.0; el empaquetado se realiza con `pack_tensix.py` y se verifica con `verify_grid.py`.
- Latencia y throughput: 285,93 tok/s en prefill de 512 tokens y entre 18,04 y 18,25 tok/s en decodificación según longitud de contexto (d0 a d4096), con 38,3 W de consumo y 2,102 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | bfloat4_b GPTQ | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | bf16 | MIT | GPU (CUDA/FLA) |
| Referencia Q4_K_M (mencionada en la card) | no disponible | no disponible | Q4_K_M | no disponible | CPU/GPU |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de otros modelos cuantizados para Tensix.

## Limitaciones y advertencias

- La cuantización bfloat4_b introduce una divergencia KL media de 0,0903 frente a BF16, lo que puede degradar tareas sensibles a precisión numérica.
- El empaquetado para TT-NN requiere reordenaciones específicas de filas en `q_b_proj` y `kv_a_proj_with_mqa` en capas concretas; una implementación incorrecta rompe la coherencia de los pares rotatorios.
- La evaluación KL solo cubre inglés y coreano; no hay datos de calidad en otros idiomas.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada.
- El modelo está orientado a NPU Tenstorrent; ejecutarlo en GPU exige el código original con `trust_remote_code=True` y dependencias CUDA/FLA.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La licencia MIT del modelo base convive con la licencia Apache-2.0 del archivo de modelado original y la licencia de los scripts de Xylolabs (`LICENSE-CODE`); conviene revisar `NOTICE` para trazar cambios y revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repo de HF): https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
