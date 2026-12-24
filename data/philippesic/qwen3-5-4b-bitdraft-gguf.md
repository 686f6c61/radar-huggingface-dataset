# philippesic/Qwen3.5-4B-BitDraft-GGUF

## Resumen

BitDraft W1_M es un modelo borrador (draft model) para decodificación especulativa sobre Qwen3.5-4B en cuantización Q4_K_M. Lo publica el desarrollador philippesic bajo licencia Apache-2.0 en formato GGUF, y deriva del drafter DFlash de z-lab (z-lab/Qwen3.5-4B-DFlash) mediante conversión y un reentrenamiento posterior de 825.000 actualizaciones sobre 100.000 prompts auditados en licencias. Su innovación principal son los pesos feed-forward de un solo bit (W1) con precisión mixta en el resto de la red.

El archivo pesa 279,4 MB frente a los 381 MB del drafter DFlash Q4_K_M publicado, con 1,03 bits por peso en las capas feed-forward y 2,7 bits por peso para el archivo completo (2,2 sin la cabeza de vocabulario). No es un modelo de lenguaje autónomo: solo genera borradores para Qwen3.5-4B y requiere el runtime modificado BitDraft de llama.cpp (rama `bitdraft-runtime-v11`), por lo que no carga en llama.cpp estándar, Ollama ni LM Studio.

Su relevancia actual reside en que acelera la inferencia sin alterar la salida: el modelo objetivo valida cada token borradorado, de modo que la salida greedy es idéntica byte a byte al objetivo en solitario y el muestreo sigue la distribución del objetivo. Frente al drafter DFlash publicado es 1,058× más rápido en peticiones generales (1,271× en llamadas a herramientas nativas), y 1,201× frente a la cuantización IQ1_S estándar de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | W1_M: drafter de bloques estilo DFlash con pesos feed-forward de un bit (W1) y precisión mixta (M) en el resto |
| Parámetros totales | 391.118.336 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configurado con `-c 32768` en el objetivo en los ejemplos de uso) |
| Tipos de cuantización | W1 en feed-forward (1,03 bits/peso con escalas), Q4_K en atención y fusión de entrada, Q6_K parcial en proyecciones de valor, Q4_K en tabla de vocabulario restringida a 65.536 tokens; 2,7 bits/peso en todo el archivo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-BitDraft-W1_M.gguf`, 279,4 MB, SHA256 `5d1f4e76c35db1643ad6b85d1f0a257b9e50af11f2de81aa550c5a5b5cad84f4`) |

## Arquitectura y entrenamiento

El modelo es un drafter de bloques al estilo DFlash que propone varios tokens de golpe para que el objetivo Qwen3.5-4B los verifique en una sola pasada. Los pesos feed-forward se almacenan como un signo más una escala y un desplazamiento aprendidos por fila; las entradas de gate y up se redondean a 4 bits, y las de la proyección down a 8 bits. La atención y la capa de fusión de entrada usan Q4_K, algunas proyecciones de valor Q6_K, y la tabla de vocabulario Q4_K sobre una lista corta de 65.536 tokens a la que se añaden en tiempo de petición los tokens presentes en la solicitud.

Parte del drafter DFlash publicado (Apache-2.0), convertido y después entrenado durante 825.000 actualizaciones sobre 100.000 prompts con licencias auditadas, con cada respuesta escrita por el propio objetivo. Los conjuntos de datos declarados incluyen Nemotron-Post-Training-Dataset-v2, WildChat-4.8M, self-oss-instruct-sc2-exec-filter-50k, SWE-rebench-openhands-trajectories, qasper, oasst2, aya_dataset, ToolACE, glaive-function-calling-v2, hermes-function-calling-v1, pg19, orca-math-word-problems-200k, gsm8k y govreport-summarization. No se entrenó desde cero. Las innovaciones destacadas son el kernel W1_M con núcleos INT8 en tensor cores (2,1× más rápido en feed-forward), la lista corta de vocabulario y el servicio concurrente multirranura del runtime.

## Capacidades

- Redacción de borradores de tokens para decodificación especulativa sobre Qwen3.5-4B Q4_K_M, con verificación por el objetivo.
- Salida greedy idéntica byte a byte a la del modelo objetivo en solitario con `GGML_CUDA_DECODE_CONSISTENT=32`.
- Preservación de la distribución de muestreo del modelo objetivo.
- Aceleración específica de llamadas a herramientas nativas: 1,271× frente al drafter DFlash publicado.
- Rendimiento estable en siete escenarios del benchmark congelado de 1.922 prompts, con 1,011–1,072× respecto al control DFlash Q4_K con los mismos datos.
- 1,201× más rápido que la cuantización IQ1_S de llama.cpp con matriz de importancia real (1,14–1,45× en todos los escenarios).
- Servicio concurrente multirranura: hasta B = 2..6 mixto, o B = 8 en salidas largas con el despacho CUDA por lotes predeterminado.

## Casos de uso

- Servimiento de Qwen3.5-4B con requisito de salida exacta: con `GGML_CUDA_DECODE_CONSISTENT=32` y `-np 1`, la salida greedy es byte a byte igual a la del objetivo; adecuado cuando la reproducibilidad es un requisito de producto y la latencia debe reducirse a costa de un 3–7 % de velocidad.
- Atención al cliente multiusuario: el modo concurrente (`-np 4`) admite hasta B = 6 peticiones mixtas o B = 8 con salidas largas, lo que permite atender varias conversaciones simultáneas en una sola GPU con una ventana configurada de 32.768 tokens.
- Pipelines de agentes con llamadas a herramientas: el modelo está afinado con ToolACE, glaive-function-calling-v2 y hermes-function-calling-v1, y es 1,271× más rápido en llamadas a herramientas nativas, escenario donde la latencia acumulada de muchos pasos agente resulta crítica.
- Generación de código asistida dentro de un IDE o CI: el entrenamiento incluye self-oss-instruct-sc2-exec-filter-50k y trayectorias de SWE-rebench-openhands, y la verificación en bloque acelera las secuencias largas de código donde la tasa de aceptación es alta.
- Servicio con presupuesto reducido de memoria y ancho de banda: el drafter añade solo 279,4 MB de VRAM, y el feed-forward a 1,03 bits/peso reduce la lectura en los pasos de borrador, útil en GPUs con ancho de banda limitado como la RTX 5080 de las pruebas.
- Investigación y reproducción de decodificación especulativa: el archivo es idéntico byte a byte al medido, y el repositorio incluye el archivo de puerta de liberación `v10`, lo que facilita replicar las comparativas de aceptación y velocidad.
- Evaluación comparativa de cuantizaciones de un bit: con datos del benchmark público de 1.922 prompts, sirve como referencia para medir kernels W1 frente a IQ1_S en hardware con tensor cores INT8.
- Resúmenes y documentos largos: el entrenamiento incluye govreport-summarization y qasper, y el objetivo configura 32.768 tokens de contexto, escenario con secuencias largas donde el borrador ahorra más llamadas al objetivo.

## Benchmarks y rendimiento

Resultados medidos por el autor en un benchmark público congelado de 1.922 prompts, expresados como velocidad relativa (mayor es mejor):

| Comparación | Escenario | Velocidad relativa |
|---|---|---|
| Frente a control DFlash Q4_K (mismos datos) | Peticiones generales | 1,061× |
| Frente a control DFlash Q4_K (mismos datos) | Todos los escenarios (7) | 1,011–1,072× |
| Frente a IQ1_S de llama.cpp (matriz de importancia real) | Peticiones generales | 1,201× |
| Frente a IQ1_S de llama.cpp (matriz de importancia real) | Todos los escenarios | 1,14–1,45× |
| Frente al drafter DFlash publicado | Peticiones generales | 1,058× |
| Frente al drafter DFlash publicado | Llamadas a herramientas nativas | 1,271× |
| Kernel feed-forward W1_M con tensor cores INT8 | Interno | 2,1× |
| Objetivo Unsloth Q4_K_M actual (40 prompts generales) | Frente a DFlash | 1,029× (frente a 1,035× del objetivo medido) |

La aceptación del W1_M empata en aproximadamente un punto con el control de 4 bits en los siete escenarios. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no serían aplicables a un drafter.

## Requisitos de hardware

- VRAM adicional del drafter: 279,4 MB en disco y en memoria al cargar el archivo GGUF, más la del objetivo Qwen3.5-4B Q4_K_M.
- GPU compatible: NVIDIA con capacidad de cómputo 8.0 o superior (RTX 30, A100 o posterior) para la ruta INT8 en tensor cores; `bitdraft-runtime-v11` recurre a DP4A por debajo de `sm_80` (la `v10` anterior carecía de esta protección).
- Hardware de pruebas declarado: RTX 5080 con CUDA 13.1 y `sm_120a`.
- Compatibilidad con GPU de consumo: sí, en RTX 30 y posteriores, siempre que quepa el objetivo Q4_K_M junto con el drafter.
- Despliegue: exclusivamente mediante el runtime BitDraft de llama.cpp, rama `bitdraft-runtime-v11` (o `v10` para reproducción con lote uno), compilado para CUDA. No funciona en llama.cpp estándar, Ollama, LM Studio ni TGI.
- Latencias y throughput absolutos: no disponible. Los datos publicados son ratios relativos. La verificación consistente cuesta un 3–7 % de velocidad; el cruce de rendimiento del modo especulativo en concurrencia se sitúa en B ≈ 6,7 sin forzar la verificación multirranura en MMVQ de 4 columnas.
- Uso de memoria: en el ejemplo de lote uno se recomienda `-kvu` y `-c 32768`; el modo concurrente usa `-np 4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Qwen3.5-4B-BitDraft W1_M (este) | 391.118.336; 279,4 MB, 2,7 bits/peso | no disponible (objetivo a 32.768) | Apache-2.0 | GGUF con runtime BitDraft | 1,061× sobre DFlash Q4_K; 1,201× sobre IQ1_S |
| z-lab/Qwen3.5-4B-DFlash (Q4_K_M, publicado) | no disponible; 381 MB | no disponible | Apache-2.0 | GGUF con runtime BitDraft | 1,0× (referencia); 1,058× más lento que este en general |
| DFlash Q4_K con los mismos datos (control) | no disponible | no disponible | Apache-2.0 (origen) | no publicado por separado | 1,061× más lento que este en general |
| DFlash con IQ1_S e importancia real | no disponible | no disponible | MIT (llama.cpp) | llama.cpp estándar | 1,201× más lento en general |

Los tres comparables son droughters de la misma familia, no modelos autónomos; no se dispone de comparación con droughters de otras arquitecturas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin Qwen3.5-4B como objetivo no produce salida válida.
- Requiere un runtime modificado no oficial de llama.cpp; no hay soporte en llama.cpp de upstream, Ollama, LM Studio ni otros clientes GGUF.
- Solo NVIDIA sm_80 o superior para el rendimiento publicado; en tarjetas anteriores cae a DP4A y los ratios no se garantizan.
- El nombre interno del GGUF es «Qwen3.5 4B DFlash», heredado de la conversión, por lo que puede inducir a confusión al cargar el archivo.
- El objetivo con el que se midió (build de Unsloth, SHA256 `3874209241c9…`) ya no se publica; con el objetivo actual, los ratios medidos son 1,029× en 40 prompts, ligeramente inferiores a los 1,035× del objetivo medido.
- La salida byte a byte idéntica solo se garantiza con `GGML_CUDA_DECODE_CONSISTENT=32` y `-np 1`; en concurrencia se debe omitir, con lo que la verificación puede diferir numéricamente del modo de un token a la vez.
- El vocabulario se restringe a una lista corta de 65.536 tokens y los tokens de la petición se añaden al vuelo; no se documentan casos límite con vocabularios muy divergentes.
- Idiomas soportados no declarados: los datos incluyen aya_dataset, pero no hay lista oficial de idiomas.
- Riesgo de alucinación y sesgos: no se documentan sesgos propios, ya que el muestreo sigue la distribución del modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero el runtime deriva de llama.cpp (MIT) y las obligaciones de atribución de ambos deben respetarse.
- Calidad de la lista corta de vocabulario y de la aceptación en dominios distintos de los entrenados no está evaluada públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF
- Modelo base DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Objetivo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Objetivo Qwen3.5-4B Q4_K_M (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/main/Qwen3.5-4B-Q4_K_M.gguf
- Runtime BitDraft (rama v11, GitHub): https://github.com/philippesic/llama.cpp/tree/bitdraft-runtime-v11
- Commit base de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/792fcf4e7501972b595d3aeeb85153f9926f6aef
- Instrucciones de compilación del runtime: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/runtime/README.md
- Tarjeta de datos de entrenamiento: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/DATA_CARD.md
