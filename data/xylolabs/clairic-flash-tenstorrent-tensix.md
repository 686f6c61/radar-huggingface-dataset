# Xylolabs/clairic-flash-Tenstorrent-Tensix

## Resumen

clairic-flash-Tenstorrent-Tensix es una versión cuantizada del modelo Cloudflare/clairic-flash, publicada por Xylolabs para su ejecución sobre hardware Tenstorrent. El repositorio no contiene un modelo nuevo, sino pesos en formato block-floating-point (BFP) calibrados para que las matrices lineales encajen de forma bit-exacta en la rejilla de `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que el compilador de TT-NN pueda empaquetarlas sin pérdida adicional de cuantización. El modelo base es un transformer de generación de texto desarrollado por Cloudflare, aunque la información disponible no detalla su tamaño, arquitectura interna ni longitud de contexto.

La relevancia de esta publicación es de infraestructura: permite desplegar el modelo base en aceleradores Tensix de Tenstorrent mediante el stack tt-metal/ttnn, algo que hasta ahora requería conversiones manuales. Se ofrecen dos variantes, `bfp4/` (9,006 GB empaquetados) y `bfp8/` (11,422 GB), con calidades distintas respecto al modelo en BF16: la variante BFP4 mantiene un Top-1 del 91,99 % con una divergencia KL media de 0,032305, mientras que la BFP8 alcanza un Top-1 del 98,64 % con KL de 0,001155. Ambas se distribuyen bajo licencia Apache 2.0.

La ficha se centra en lo que sí está documentado: formatos de cuantización, procedimiento de calibración, métricas de fidelidad y flujo de ejecución. Los datos sobre el modelo base (parámetros, contexto, idiomas, benchmarks) no se han publicado en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Cloudflare/clairic-flash); no disponible el detalle interno |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point BFP4 y BFP8 (`ttnn.bfloat4_b`, `ttnn.bfloat8_b`); normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales cuantizadas en la rejilla BFP de TT-NN); bfloat4_b, bfloat8_b |

## Arquitectura y entrenamiento

El repositorio es una conversión de pesos, no un entrenamiento nuevo. El modelo base Cloudflare/clairic-flash (referencia de commit `36ad68b9`) se ha sometido a un proceso de cuantización post-entrenamiento con calibración basada en Hessian OBS (Optimal Brain Surgeon) y descenso por coordenadas, según indica el autor en la nota de actualización del 3 de diciembre de 2026. El objetivo es que las matrices cuantizadas caigan exactamente sobre la rejilla de punto flotante por bloques de TT-NN, evitando una segunda cuantización en tiempo de carga.

La distribución de precisión es asimétrica entre variantes. En `bfp4/`, las capas MLP y de expertos usan `bfloat4_b`, mientras que la atención usa `bfloat8_b` y las normas y embeddings permanecen en BF16. En `bfp8/`, todas las capas lineales del decodificador usan `bfloat8_b`, con normas y embeddings también en BF16. El tamaño empaquetado resultante es de 9,006 GB para BFP4 y 11,422 GB para BFP8. No se documentan en la información disponible los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, heredado del modelo base.
- Cuantización orientada a inferencia en hardware Tenstorrent Tensix mediante TT-NN.
- Dos perfiles de precisión seleccionables: BFP4 (menor huella, mayor degradación) y BFP8 (mayor fidelidad).
- Compatibilidad de carga con `transformers` y con el stack TT-NN.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` con `tensix-runner` para servir el modelo en tarjetas Tensix sin conversión adicional, aprovechando que los pesos ya están en la rejilla de TT-NN.
- Evaluación de fidelidad de cuantización: usar las métricas KL y Top-1 publicadas para comparar el impacto de BFP4 frente a BFP8 en una tarea concreta antes de elegir variante en producción.
- Inferencia de bajo consumo en borde: la variante `bfp4/` reduce el peso empaquetado a 9,006 GB, lo que facilita su ajuste en entornos con memoria limitada del acelerador.
- Integración en pipelines de `transformers`: cargar los safetensors con la librería estándar para prototipado y validación en CPU/GPU antes de pasar al hardware Tenstorrent.
- Servicio de generación de texto en lote: al heredar el pipeline de generación del modelo base, puede usarse para tareas de completado y resumen siempre que se valide la calidad tras la cuantización.
- Investigación en cuantización block-floating-point: servir como referencia reproducible del método Hessian OBS más descenso por coordenadas aplicado a un transformer de Cloudflare.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad respecto al modelo en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 9,006 | 0,032305 | 91,99 % |
| `bfp8/` | Capas lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 11,422 | 0,001155 | 98,64 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: al menos 9,006 GB para la variante `bfp4/` y 11,422 GB para `bfp8/`, según los tamaños empaquetados declarados.
- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix y stack tt-metal/ttnn; no se documentan requisitos para GPU convencionales.
- GPU de consumo: no disponible; el repositorio está orientado a Tensix, no a CUDA.
- Despliegue: TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) con `tensix-bfp-gptq` y `tensix-runner`; también carga con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clairic-flash-Tenstorrent-Tensix (BFP4/BFP8) | no disponible | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Cloudflare/clairic-flash (BF16) | no disponible | no disponible | BF16 | no disponible en la informacion | Hugging Face |
| Otras conversiones Tensix de Xylolabs | no disponible | no disponible | BFP4/BFP8 | no disponible | GitHub (tensix-bfp-gptq) |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría; la comparación se limita al formato y la licencia.

## Limitaciones y advertencias

- La variante `bfp4/` degrada la fidelidad de forma apreciable: Top-1 del 91,99 % y KL media de 0,032305 frente a BF16, lo que puede ser insuficiente para tareas sensibles a la precisión.
- El repositorio no incluye evaluación en tareas downstream; las métricas KL y Top-1 no garantizan un comportamiento correcto en razonamiento, código o matemáticas.
- Dependencia fuerte del hardware Tenstorrent y del stack tt-metal/ttnn; no es un artefacto portable a CUDA sin reconversión.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Cloudflare/clairic-flash antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
