# robrrrrt/Muse-Glimmer-1.5-30B-oQ3.5e

## Resumen

Muse-Glimmer-1.5-30B-oQ3.5e es una cuantización mixta del modelo base meta-models/Muse-Glimmer-1.5-30B (bfloat16), publicada por el usuario robrrrrt el 28 de diciembre de 2026. El checkpoint genera un peso efectivo medio de 4,001 bits por parámetro sobre los 27.855 mil millones de parámetros lógicos del modelo, con un tamaño de repo de 27,9 GB y un tamaño cargado en memoria de 13,05 GB según las mediciones del autor.

La cuantización se ha realizado con oQ, el cuantizador de precisión mixta de oMLX v0.8.9 (build 4515) parcheado con el PR jundot/omlx#7208, sobre un Apple M5 Max de 48 GB con MLX 0.32.5. El checkpoint es solo de texto: no incluye torre de visión ni de audio, ni cabeza MTP (el modelo fuente tampoco la trae). El modelo está pensado para ejecutarse en silicio de Apple mediante MLX y oMLX, con soporte de decodificación especulativa mediante el modelo borrador separado Muse-Glimmer-1.5-30B-assistant.

Su relevancia práctica es que permite ejecutar un modelo de 30B en Macs de 24 GB en adelante (41K de contexto en 24 GB con el guard de memoria equilibrado, hasta 1.024K en 48 GB o más), manteniendo tool calling funcional tras la corrección de la calibración de la revisión del 28 de diciembre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); STT derivado de artefacto MLX |
| Parametros totales | 27,855B lógicos (recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.024K (límite del modelo); 41K–186K en 24 GB, 620K–838K en 36 GB, 1.024K desde 48 GB con oMLX |
| Tipos de cuantizacion | Mixta afín con grupo 64: 3-bit (73,645% de pesos), 4-bit (7,532%), 5-bit (13,990%), 6-bit (4,828%) y BF16 (0,005%); media efectiva 4,001 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, librería mlx); formato lógico oQ de oMLX |
| Tamano de ficheros | 13,929 GB / 12,973 GiB (repo: 27,9 GB) |
| Tamano cargado en memoria | 13,05 GB (16,3 GB con el drafter) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo fuente meta-models/Muse-Glimmer-1.5-30B en bfloat16, revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa. La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, uso de expertos compartidos); la tabla de almacenamiento menciona "attention, shared experts and other layers" con 12,080 GB, lo que indica la presencia de expertos compartidos, pero no se especifica el diseño de mezcla de expertos ni los parámetros activos. La card tampoco documenta datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Lo destacable técnicamente es el proceso de cuantización: oMLX asignó un plan de bits por tensor (mayor precisión a embeddings y capas sensibles) y aplicó matrices de importancia con 128 muestras de 512 tokens, seguidas de refinamiento oQe sobre 240 muestras de 512 tokens, todo transmitido capa a capa desde el modelo completo sin copia intermedia. La primera subida del repositorio (revisión 041975c8) quedó sin calibrar porque oMLX 0.8.9 no emparejaba nombres de tensores en builds solo de texto y se omitieron los 416 tensores; la revisión del 28 de diciembre aplica la matriz de importancia a 416 tensores y refina 416, con una reducción del error de Hessian del 7,4%. En la prueba de tool calling de 40 conversaciones y 10 turnos, la build sin calibrar produjo 11 llamadas malformadas de 439 y la calibrada 0 de 458. Además, soporta decodificación especulativa con el drafter Muse-Glimmer-1.5-30B-assistant (cuantizado a 4 bits al cargar), con tasas de aceptación del 72% al 77%.

## Capacidades

- Generación de texto conversacional y de código: la prueba del autor devolvió una función correcta a partir de un prompt de programación corto.
- Razonamiento separado de la respuesta: el checkpoint devuelve el razonamiento en etiquetas think diferenciadas de la salida final.
- Tool calling y function calling: verificado en un ciclo completo llamada, resultado de herramienta y respuesta final.
- Decodificación especulativa: soportada con el modelo borrador externo Muse-Glimmer-1.5-30B-assistant (no incluido en el repo).
- Contexto largo: hasta 1.024K tokens según el límite del modelo, con coste de KV cache de aproximadamente 1,6 GiB por 128K tokens en fp16.
- Solo texto: no hay visión, audio ni cabeza MTP en este checkpoint.
- Idiomas: no disponibles.
- Modo agente multi-paso: no documentado explícitamente; la prueba de tool calling de 10 turnos sugiere capacidades de agente básicas.

## Casos de uso

- Asistente de programación local en Mac: integrar el modelo mediante MLX u oMLX Server con sampling por defecto (temperatura 1.0, top-p 0.95, top-k 64) para autocompletado y generación de funciones; el tamaño de 13 GB cabe en un M5 Max de 48 GB con decodificación de 36 tokens/s, o de 88 a 119 tokens/s con el drafter en solicitudes de código de 1.200 tokens.
- Agentes de tool calling en producción local: el checkpoint calibrado eliminó las llamadas malformadas en una prueba de 458 llamadas sobre 40 conversaciones de 10 turnos, lo que lo hace apto para automatizaciones de agentes que llaman a APIs o funciones externas en entornos sin GPU NVIDIA.
- Procesamiento de documentos largos en Mac: con 1.024K tokens de contexto disponibles desde 48 GB de RAM (620K en 36 GB con límite de 75%), permite analizar repositorios completos, contratos extensos o logs largos en una sola pasada; el KV cache de 1,6 GiB por 128K tokens es el factor limitante de memoria.
- Chat multilingüe o de atención al cliente: no hay datos de idiomas, por lo que debe validarse el idioma de destino antes de utilizarlo en producción; el perfil conversacional (pipeline text-generation, tag conversational) es adecuado para conversaciones multi-turno.
- Inferencia en portátiles Apple de gama media: en Macs de 24 GB cabe con 41K de contexto bajo el guard equilibrado (186K con el 75%), útil para asistentes personales locales sin conexión.
- Prototipado de flujos de razonamiento con etiquetas think: entornos de investigación que necesiten separar cadena de razonamiento de la respuesta final pueden aprovechar la estructura de salida del modelo.
- Evaluación comparativa de cuantizaciones: el repositorio documenta bit plan, error de Hessian y rendimiento con y sin drafter, lo que sirve como referencia para estudios sobre cuantización mixta en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos de rendimiento son mediciones del autor en un Apple M5 Max (48 GB, macOS 27.2.1), que son pruebas de carga y generación, no benchmarks de calidad:

| Medición | Valor |
|---|---|
| Decodificación, batch 1, sin drafter | ~36 tokens/s |
| Decodificación con drafter (greedy, prompt de código de 1.200 tokens) | 37 tokens/s sin drafter; 90–103 con drafter |
| Decodificación con drafter (sampled) | 36 tokens/s sin drafter; 88–119 con drafter |
| Aceptación de tokens del drafter | 72%–77% |
| Tamaño cargado | 13,05 GB (16,3 GB con drafter) |
| Reducción del error de Hessian por calibración | 7,4% |
| Llamadas malformadas en prueba de tool calling | 0 de 458 (vs. 11 de 439 sin calibración) |

## Requisitos de hardware

- Memoria de inferencia: ficheros de 13,9 GB; cargado en memoria 13,05 GB; KV cache de ~1,6 GiB por 128K tokens en fp16.
- Macs con 24 GB: hasta 41K tokens de contexto con el guard equilibrado o 186K al 75% del límite de GPU.
- Macs con 36 GB: hasta 620K tokens (equilibrado) o 838K (75%).
- Macs con 48 GB o más: 1.024K tokens completos.
- GPU NVIDIA/A100/H100/RTX 4090: no disponible; el checkpoint es de solo MLX y el autor solo documenta Apple silicon.
- Aceleración: decodificación especulativa con el drafter Muse-Glimmer-1.5-30B-assistant, que requiere oMLX main 2aa6f365 más el PR jundot/omlx#7172 (abierto, fuera de release).
- Software: oMLX 0.8.9 (build 4515) parcheado con jundot/omlx#7208; MLX 0.32.5; macOS 27.2.1.
- Latencia/throughput: ~36 tokens/s sin drafter y 88–119 tokens/s con drafter en M5 Max para prompts de 1.200 tokens.
- Nota: el límite de GPU de macOS es el 2/3 o 75% de la RAM en Macs de 24–36 GB; elevar `iogpu.wired_limit_mb` amplía el margen.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la búsqueda proporcionada. La única referencia directa es el modelo fuente:

| Modelo | Parámetros | Contexto | Precisión | Licencia |
|---|---|---|---|---|
| Este checkpoint (oQ3.5e) | 27,855B lógicos | 1.024K | 4,001 bits/peso efectivos | Apache 2.0 |
| Muse-Glimmer-1.5-30B (fuente) | No disponible (peso bfloat16) | No disponible | bfloat16 | Apache 2.0 |
| Alternativas de 30B comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de 27,855B parámetros procede de la distribución de pesos del autor y no ha sido verificado de forma independiente; no debe usarse para inferir VRAM fuera de las mediciones aportadas.
- La calibración depende de un parche abierto (jundot/omlx#7208) no incluido en ninguna release; instalaciones sin el parche replicarán los fallos de nombres de tensor del primer build.
- El drafter no funciona en las versiones publicadas de oMLX (0.8.9 y 0.8.10.dev1) sin el PR jundot/omlx#7172; la decodificación especulativa solo funciona ejecutando desde el código fuente.
- Solo texto: no hay visión, audio ni cabeza MTP; el modelo fuente tampoco incluye MTP.
- Uso restringido en la práctica a silicio Apple: no hay pesos GGUF ni compatibilidad documentada con vLLM, llama.cpp o TGI.
- Idiomas no documentados: no se puede asumir calidad multilingüe.
- Los sesgos y el riesgo de alucinación no están evaluados en la información disponible; el autor solo realizó pruebas de carga y una prueba de tool calling.
- El tamaño del repo (27,9 GB) duplica el tamaño cargado (13,05 GB); conviene revisar qué artefactos adicionales incluye antes de descargar.
- El límite de contexto efectivo depende del guard de memoria de oMLX y de la configuración de `iogpu.wired_limit_mb`; en 24 GB las cifras publicadas (2/3 y 75% de RAM) son aproximadamente contradictorias entre sí según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ3.5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Parche de calibración: https://github.com/jundot/omlx/pull/7208
- Parche de soporte del drafter: https://github.com/jundot/omlx/pull/7172
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
