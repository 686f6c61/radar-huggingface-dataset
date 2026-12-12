# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3.6-35B-A3B de Qwen Team, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, disenado para tareas de codigo agéntico, razonamiento y generacion multimodal (pipeline image-text-to-text).

La contribucion de esta ficha no es el modelo en sí, sino el formato de cuantizacion: los pesos de atencion, las capas DeltaNet y los expertos enrutados y compartidos se almacenan en bfloat4_b (BFP4, block floating point de 4 bits), mientras que el resto de pesos permanece en bf16. Los pesos se empaquetan como tiles nativos de Tensix (TT-NN), lo que permite cargarlos directamente en hardware Tenstorrent sin conversion en tiempo de ejecucion.

El modelo resulta relevante porque demuestra la viabilidad de servir un MoE de 35B en NPUs de Tenstorrent con una degradacion de calidad medida (KL medio de 0,05013 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano), con un repositorio empaquetado de 23,6 GB y licencia Apache 2.0. Requiere el runner `tensix-runner` (version e4361257 o posterior) y no es directamente utilizable en GPUs convencionales sin desempaquetar a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas DeltaNet (modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (TT-NN, `tensix_pack.json`, `quant4.json`); desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, combinando capas de atencion con capas DeltaNet (una variante de atencion lineal con estado recurrente). El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada imagen y salida texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es el proceso de cuantizacion post-entrenamiento desarrollado por Xylolabs (`tensix-bfp-gptq`), que aplica GPTQ con formato block floating point de 4 bits (bfloat4_b) a los pesos de atencion, DeltaNet y expertos, manteniendo el resto en bf16. Los pesos resultantes se almacenan como tiles Tensix empaquetados, lo que elimina la necesidad de conversion en el dispositivo. La calidad se valida con una divergencia KL media de 0,05013 frente a BF16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, con un limite establecido de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen3.6-35B-A3B.
- Codigo agéntico: el modelo base se presenta explicitamente como orientado a "agentic coding".
- Procesamiento multimodal image-text-to-text (entrada de imagenes, salida de texto).
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano, aunque la lista completa de idiomas no esta disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Modo thinking (etiquetas think): no confirmado en la informacion proporcionada.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Desempaquetado a bf16 para su uso en Transformers con GPUs convencionales.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del MoE de 35B en NPUs Wormhole o Blackhole usando `tensix-runner`, aprovechando el empaquetado nativo de tiles para evitar conversion en tiempo de ejecucion.
- Investigacion en cuantizacion de bajo bit: estudio del impacto de BFP4 con GPTQ sobre un MoE grande, usando la metrica KL frente a BF16 como referencia reproducible.
- Servicio de codigo agéntico en entornos con NPUs: pipelines de generacion y revision de codigo donde el hardware disponible es Tenstorrent en lugar de GPU.
- Procesamiento de documentos con imagenes: tareas image-text-to-text como extraccion de informacion de capturas, diagramas o formularios, siempre que el modelo base conserve esas capacidades tras la cuantizacion.
- Evaluacion comparativa de backends: banco de pruebas para comparar latencia y calidad entre la ejecucion en Tensix y la ejecucion en GPU tras desempaquetar a bf16.
- Prototipado de asistentes multilingues en ingles y coreano: escenarios donde la validacion KL sobre ambos idiomas aporta garantias de fidelidad respecto al modelo original.
- Desempaquetado y ajuste fino: uso de `tensix_bfp.packed` para recuperar un checkpoint bf16 compatible con Transformers y aplicar tecnicas adicionales de alineamiento o evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,05013 |
| Conjunto de evaluacion KL | 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado | 23,586 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` del repositorio para la comparacion completa con alternativas.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- No es ejecutable directamente en GPU: requiere desempaquetado a bf16 con `tensix_bfp.packed` para su uso en Transformers.
- Espacio en disco: 23,6 GB para la carpeta `bfp4-packed/`.
- VRAM estimada tras desempaquetar a bf16: no disponible en la informacion proporcionada.
- GPUs recomendadas para la version desempaquetada: no disponible; un modelo de 35B en bf16 requiere del orden de 70 GB de memoria, lo que excede GPUs de consumo.
- Opciones de despliegue: `tensix-runner` (e4361257 o posterior) para Tensix; Transformers tras desempaquetado para GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face, GPU |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento frente a otras alternativas no esta disponible en la informacion proporcionada; la model card remite a `BENCHMARKS.md`.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos solo se cargan con `tensix-runner` en NPUs Tenstorrent; no son utilizables directamente en GPU ni en CPU.
- Perdida de calidad por cuantizacion: KL medio de 0,05013 frente a BF16, con el limite de 1,5 veces Q4_K_M; puede afectar a tareas sensibles a la precision numerica.
- Evaluacion limitada: la validacion KL cubre solo ingles y coreano sobre texto plano; no hay datos de rendimiento en codigo, matematicas ni tareas multimodales.
- Idiomas: la lista oficial de idiomas soportados no esta disponible.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas para esta version cuantizada.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener terminos adicionales no reflejados en esta ficha.
- Cambios recientes en el repositorio: la carpeta desempaquetada `bfp4/` se elimino el 2026-12-12; solo queda `bfp4-packed/`, lo que puede romper scripts existentes.
- Requiere una version minima del runner (`e4361257`); versiones anteriores no cargaran los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Comparativa de benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
