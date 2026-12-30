# open-athena/snowball-67b-a2b-base-262k-qk175

## Resumen

Snowball 67B-A2B base 262K QK 1.75 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por open-athena y publicado como artefacto de investigacion dentro del ecosistema Marin. Se trata de un export en BF16 del step 157.000 de un experimento de extension de contexto largo, en el que la ventana se amplio de forma progresiva hasta 262.144 tokens entre los steps 156.000 y 157.000 con un factor `qk_mult=1.75`.

El modelo cuenta con 67.000 millones de parametros totales y aproximadamente 2.000 millones activos por token, repartidos en 26 capas con 256 expertos (cuatro seleccionados por token) y un vocabulario de 128.256 tokens. Su relevancia radica en que documenta un punto de control intermedio de un estudio comparativo sobre escalado de contexto en modelos MoE tipo Grug, con interes para investigadores que evalúen tecnicas de extension de ventana y estrategias de atencion.

Es un modelo base sin ajuste por instrucciones: la plantilla de chat no implica instruction tuning y debe usarse mediante completado de texto. La inferencia requiere el fork de Marin de vLLM, que registra la arquitectura `GrugMoeForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Grug (GrugMoeForCausalLM), transformer con 26 capas, 256 expertos y 4 expertos seleccionados por token |
| Parametros totales | 67.078.882.816 (~67B) |
| Parametros activos | ~2B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (export en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (BF16) |

Otros datos: 5 cabezas KV, vocabulario de 128.256 tokens, repositorio de 134,2 GB, libreria vllm.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Grug MoE, una variante MoE de inspiracion transformer con 26 capas, 256 expertos y enrutamiento top-4 por token, lo que da lugar a unos 2B parametros activos sobre 67B totales. La extension de contexto se realizo con un factor de escala QK de 1.75 (`qk_mult=1.75`), ajustando el muestreo de documentos largos sin cambios respecto a la fase previa. La cabeza de atencion emplea 5 cabezas KV, lo que condiciona las estrategias de paralelismo en despliegue. El tokenizador incorpora un vocabulario de 128.256 tokens.

El checkpoint corresponde al step 157.000 de un run comparativo de contexto largo en el repositorio Marin (issue #8977). El export se realizo a BF16 excluyendo el estado del optimizador y aplicando los sesgos pendientes del router QB antes de la conversion. El manifiesto de exportacion (`export-manifest.json`) registra tamanos, checksums SHA-256, revision del exportador y la revision verificada en el Hub. No se han ejecutado pruebas nuevas de generacion ni de paridad numerica sobre este export concreto; la validacion cubre nombres de tensor, dtype BF16, configuracion, tamanos y checksums.

## Capacidades

- Generacion de texto mediante completado (modelo base, no ajustado a instrucciones).
- Razonamiento y modelado de lenguaje en contexto largo hasta 262.144 tokens.
- Capacidad de procesar documentos extensos de forma unica (long-context document sampling).
- Arquitectura MoE con activacion dispersa (4 de 256 expertos) para eficiencia computacional por token.
- Soporte multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre extension de contexto: el checkpoint sirve como referencia intermedia para comparar el efecto de `qk_mult=1.75` frente a otras configuraciones (como QK 1.57) en tareas de contexto largo.
- Analisis de documentos extensos: con 262.144 tokens de ventana, puede procesar libros completos, expedientes o conjuntos de articulos en una sola pasada para tareas de completado y perplejidad.
- Evaluacion de arquitecturas MoE: util para medir calidad por parametro activo y comparar estrategias de enrutamiento con 256 expertos top-4.
- Reproduccion de experimentos Marin: permite validar el pipeline de servido (fork de vLLM, paralelismo de datos y expertos) descrito en el issue #8702.
- Generacion de texto base en ingles: completado de texto general y continuacion de documentos para estudios de modelado de lenguaje.
- Linea base para comparativas de serving: util como carga de trabajo para benchmarking de configuraciones tensor/data/expert parallelism con 8 H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Export en BF16 de ~67B parametros: el repositorio ocupa 134,2 GB, por lo que la carga en BF16 requiere del orden de 134 GB de VRAM/peso fuera del marco de cuantizacion.
- Configuracion de referencia: 8 GPU H100, tensor parallelism 1, data parallelism 8 y expert parallelism (obligado por tener 5 cabezas KV).
- No cabe en GPU de consumo (RTX 4090, etc.) en BF16; no se documentan opciones de cuantizacion.
- Opciones de despliegue: fork de Marin de vLLM (https://github.com/marin-community/vllm), que registra `GrugMoeForCausalLM` / `grug_moe`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos de rendimiento o caracteristicas verificables.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: la plantilla de chat no indica ajuste por instrucciones; debe usarse con completado de texto.
- Solo soporta ingles.
- Artefacto de investigacion: el autor advierte que no ha sido probado ni evaluado correctamente y que no es necesariamente seguro; uso en produccion bajo responsabilidad del usuario.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible.
- Dependencia de un fork especifico de vLLM (Marin), lo que limita la portabilidad a otros motores de inferencia.
- No se han ejecutado pruebas de generacion ni de paridad numerica sobre este export.
- Licencia OpenMDW 1.1: consultar los terminos exactos para uso comercial antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175
- Issue comparativo de contexto largo: https://github.com/marin-community/marin/issues/8977
- Registro de servido y evaluacion: https://github.com/marin-community/marin/issues/8702
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Manifiesto de exportacion: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175/blob/main/export-manifest.json
