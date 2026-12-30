# Xylolabs/Qwen3-Reranker-4B-DEEPX

## Resumen

Qwen3-Reranker-4B-DEEPX es una conversión del modelo de reranking Qwen3-Reranker-4B (4.000 millones de parámetros, contexto de 32.000 tokens) a grafos DXNN v9 de precisión mixta 6/8 bits, empaquetados para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo base de Qwen.

El modelo resuelve la tarea de reranking de texto: dado un par consulta-documento (con una instrucción opcional), devuelve una puntuación de relevancia que permite reordenar los resultados de una primera fase de recuperación. Su relevancia radica en que lleva un reranker de 4B a hardware de borde con NPU de bajo consumo, con 3,38 GiB de memoria NPU ocupada y 7,6 GB de descarga total.

El paquete incluye 127 grafos que puntúan token a token y 108 grafos de prompt que leen 16 tokens por llamada compartiendo los mismos pesos, lo que permite prefill acelerado con la misma huella de memoria. Es un artefacto de despliegue, no un modelo entrenado desde cero: no hay datos de entrenamiento propios ni ajuste adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado a grafos DXNN v9 de precisión mixta 6/8 bits |
| Parámetros totales | 4B |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32k tokens |
| Tipos de cuantización | mixta 6/8 bits (grafos DXNN v9) |
| Idiomas soportados | 100+ idiomas (según el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (grafos propietarios para NPU), pack con tokenizer.json y ficheros f32 auxiliares |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3-Reranker-4B, es un transformer denso de 4B parámetros construido sobre los modelos fundacionales densos de la serie Qwen3, con una ventana de 32.000 tokens y capacidades multilingües de más de 100 idiomas, incluidos lenguajes de programación. Se emplea como reranker con instrucciones definidas por el usuario, lo que permite adaptar el criterio de relevancia a dominios, idiomas o escenarios concretos.

La conversión de Xylolabs no reentrena el modelo: genera 127 grafos token a token y 108 grafos de prompt (16 tokens por llamada) con los mismos pesos, más ficheros auxiliares `balanced.f32` y `norms.f32`. El changelog del 24 de diciembre de 2026 sustituye esos dos ficheros y reduce el tiempo hasta el primer token de 11,4 s a 1,8 s. La salida de logits se interpreta mediante `softmax([L[2152], L[9693]])[1]` para obtener P(yes) sobre los tokens "no"/"yes", usando la plantilla de chat de Qwen3 con etiquetas think vacías. Para la propia conversión no se publican datos de entrenamiento, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Puntuación de relevancia consulta-documento para reranking de texto, con umbral 0,5 sobre P(yes).
- Instrucciones personalizables por par (campo `<Instruct>`) para ajustar el criterio de recuperación.
- Multilingüe: más de 100 idiomas, con soporte de recuperación entre idiomas y de código.
- Comprensión de texto largo: contexto de 32k tokens, útil para pasajes extensos.
- Ejecución en NPU de borde DEEPX DX-M1 mediante dx-open-runtime y el CLI `dx_open_llm`.
- Prefill acelerado de 16 tokens por llamada mediante los 108 grafos de prompt.
- No incluye generación libre, tool calling ni modo de razonamiento activo: es un clasificador de pares con salida yes/no.
- No dispone de capacidades de visión ni de audio.

## Casos de uso

- Reordenación de resultados de búsqueda en un dispositivo de borde: tras una recuperación inicial con un índice BM25 o un embedding pequeño, el modelo puntúa los 20-50 candidatos superiores con ventana de 32k tokens y devuelve el orden final, ejecutándose íntegramente en la NPU DX-M1 sin enviar documentos a la nube.
- Búsqueda semántica sobre documentación técnica en un equipo sin GPU: los grafos DXNN reducen la memoria a 3,38 GiB en NPU, lo que permite desplegar el reranker en un mini-PC con acelerador M.2.
- Atención al cliente con base de conocimiento local: dado el par consulta-artículo, se reordena el catálogo de respuestas antes de mostrarlas al usuario, con la instrucción adaptada al dominio y el idioma del cliente.
- Filtrado de correo o incidencias por relevancia: se puntúa cada par (asunto/descripción, artículo de la base de conocimiento) para enrutar tickets al equipo correcto con umbral 0,5.
- RAG en entornos con requisitos de soberanía de datos: el reranking se ejecuta en local sobre DX-M1, con Apache 2.0 y sin dependencia de servicios externos.
- Evaluación de calidad de un corpus: se puntúan pares pregunta-respuesta para detectar respuestas de baja relevancia antes de publicar un conjunto de datos.
- Recuperación de código: el modelo base soporta recuperación sobre lenguajes de programación, por lo que se puede reordenar documentación y fragmentos de código en asistentes de desarrollo desplegados en local.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en DX-M1 M.2 con runtime v0.5.0:

| Métrica | Valor |
|---|---:|
| Misma decisión que FP32 (umbral 0,5) / pares en el orden correcto | 16/16 / 8/8 |
| Diferencia media de P(yes) respecto a FP32 | 0,0011 |
| Tiempo por par (106 tokens de media) | 1,56 s |
| Primer token con prompt de 128 tokens | 1,76 s |
| Decodificación posterior | 103,5 ms/token |
| Descarga total (grafos y pack) | 7,6 GB |
| Memoria NPU | 3,38 GiB |

No se publican resultados de benchmarks estándar (MTEB, MMLU, HumanEval) en la información disponible para esta conversión. El modelo base Qwen3-Reranker-4B pertenece a la serie Qwen3 Embedding, cuyo modelo de 8B ocupó el puesto 1 del leaderboard MTEB multilingüe con 70,58 a fecha de 5 de junio de 2025; no hay cifras específicas del 4B en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1: requisito obligatorio; el modelo se distribuye exclusivamente como grafos DXNN v9.
- Memoria NPU ocupada: 3,38 GiB.
- Almacenamiento: 7,6 GB para los grafos y el pack.
- CPU anfitriona: Ubuntu 26.04 x86-64 con soporte AVX2/FMA.
- GPU: no se usa GPU; no hay variante CUDA ni safetensors/GGUF de esta conversión.
- Opciones de despliegue: dx-open-runtime v0.7.4 con el ejecutable `dx_open_llm` y el driver dxm1-open; también funciona el flujo de descarga mediante `huggingface-hub` y el tokenizador de `tokenizers<1`.
- Latencia: 1,56 s por par de 106 tokens; primer token en 1,76 s con 128 tokens; 103,5 ms/token en decodificación.
- Ejemplo de invocación del autor: `--prefill --prefill-dir m/prefill_s16 --ctx 512 --trace --continuation-only --fast --fast-math --threads 6`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y destino | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3-Reranker-4B-DEEPX | 4B | 32k | DXNN v9 para DX-M1 | Apache 2.0 | 16/16 coincidencia con FP32; 1,56 s/par en DX-M1 |
| Qwen/Qwen3-Reranker-4B | 4B | 32k | safetensors, GPU/CPU | Apache 2.0 | No disponible en la información |
| Qwen3 Embedding 8B (reranker) | 8B | 32k | safetensors, GPU/CPU | Apache 2.0 | Top 1 MTEB multilingüe (70,58 en la variante embedding, junio 2025) |
| Qwen3-Reranker-0.6B | 0,6B | 32k | safetensors, GPU/CPU | Apache 2.0 | No disponible en la información |

## Limitaciones y advertencias

- El modelo solo emite una decisión binaria (yes/no) con su probabilidad; no genera explicaciones ni razonamiento como salida utilizable.
- Al ser una cuantización mixta 6/8 bits, existe una deriva frente a FP32 (0,0011 de diferencia media en P(yes) en la muestra publicada de 16 pares), que puede crecer en entradas fuera de distribución.
- La validación publicada se limita a 16 pares; la fiabilidad en producción no está demostrada a mayor escala.
- Depende de un runtime y un formato propietarios (dx-open-runtime, DXNN v9) y de una NPU específica; no es portable a GPU convencional sin reconvertir al modelo base.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la relevancia.
- El proyecto es comunitario e independiente; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd. y no hay respaldo ni soporte oficial.
- El changelog indica que versiones anteriores a 2026-12-24 tienen ficheros `balanced.f32` y `norms.f32` obsoletos; es necesario volver a descargar si se dispone de una copia antigua.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse lo indicado en NOTICE y conservarse los avisos de atribución.
- Los idiomas realmente cubiertos y su rendimiento relativo por idioma no están cuantificados en la información disponible.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-Reranker-4B-DEEPX](https://huggingface.co/Xylolabs/Qwen3-Reranker-4B-DEEPX)
- [Modelo base: Qwen/Qwen3-Reranker-4B](https://huggingface.co/Qwen/Qwen3-Reranker-4B/tree/22e683669bc0f0bd69640a1354a6d0aebcfeede5)
- [Run guide en Model Zoo](https://modelzoo.xylolabs.com/m/qwen3-reranker-4b-deepx/)
- [XylolabsInc/dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [XylolabsInc/tensix-bfp-gptq](https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg)
- [ArXiv 2506.05176](https://arxiv.org/abs/2506.05176)
