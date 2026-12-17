# Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF

## Resumen

Boulesis-v2.1-26B-A4B Hybrid GGUF es una distribución cuantizada en formato GGUF del modelo base SubMaroon/Boulesis-v2.1-26B-A4B, un modelo de lenguaje de arquitectura Gemma 4 con mezcla de expertos (MoE) de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. La publica el usuario Sunny6938 y su rasgo diferencial es el uso de una cuantización híbrida por bloques ("split-quant") que combina precisión Q6_K/Q8_0 en las capas críticas con IQ4_XS en los expertos enrutados de las capas de atención local (SWA).

El objetivo declarado es permitir ejecutar un MoE de 26B con ventana de contexto de hasta 262.000 tokens en portátiles con 8 GB de VRAM y 32 GB de DDR5, manteniendo velocidades de decodificación de entre 53,7 y 65,8 tokens por segundo. Para ello se preservan en 6/8 bits la atención, las capas globales con memoria V=K compartida, los FFN densos compartidos, la cabeza de salida (lm_head) y el vocabulario multilingüe de 262.000 entradas.

La relevancia práctica es que propone una alternativa intermedia entre los GGUF puros de 6 bits (21,65 GiB, demasiado grandes para muchos equipos) y los de 4 bits (13,33 GiB, con mayor pérdida de perplejidad), cerrando alrededor del 57-61 % de la brecha de KLD respecto al 6 bits con un tamaño de 14,00-15,28 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), con capas SWA (sliding window attention) y capas globales con memoria V=K compartida |
| Parametros totales | 26B (26.000 millones, segun el nombre del modelo) |
| Parametros activos | A4B (aproximadamente 4.000 millones activos por token) |
| Longitud de contexto | 262.000 tokens en el modelo base; en las pruebas se ejecuta con 32.768 tokens (y se menciona soporte de 64K en la variante Hybrid-6p4) |
| Tipos de cuantizacion | Hibrida: Q6_K + Q8_0 para tensores no enrutados y capas globales; IQ4_XS para expertos enrutados; tambien existe la variante i1-Q6_K completa e i1-IQ4_XS completa |
| Idiomas soportados | No disponible (la model card menciona vocabulario multilingue de 262K y una prueba de recuperacion en tailandes) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de ficheros | 15,28 GiB (Hybrid-Global5) y 14,00 GiB (Hybrid-6p4) |
| Numero de tensores | 659 en total (609 + 50 en Global5; 599 + 60 en 6p4) |
| Modelo base | SubMaroon/Boulesis-v2.1-26B-A4B |
| Cuantizacion de origen | mradermacher/Boulesis-v2.1-26B-A4B-i1-GGUF (sin recuantizacion, splicing byte-exacto) |
| Herramienta de creacion | Sunny6938/boulesis-gemma4-moe-hybrid |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Gemma 4, con 26B de parametros totales y 4B activos. La arquitectura alterna capas de atención de ventana deslizante (SWA, con ventana de 1.024 tokens) y capas globales (bloques 5, 11, 17, 23 y 29) que emplean memoria V=K compartida para conservar información de largo alcance más allá de la ventana local. Los expertos enrutados se distribuyen en las 30 capas, y cada capa cuenta además con un FFN denso compartido.

El proceso de cuantización no reentrena ni recuantiza: parte de los GGUF i1 de mradermacher y realiza un "splicing" byte-exacto de bloques cuantizados, copiando literalmente los tensores de Q6_K/Q8_0 y de IQ4_XS según la política de asignación. Esta técnica evita la pérdida generacional de cuantización. La variante Global5 mantiene en Q6_K los expertos enrutados de las 5 capas globales (609 tensores en 6 bits y 50 en IQ4_XS); la variante 6p4 mantiene en IQ4_XS los expertos de las 30 capas (599 tensores en 6 bits y 60 en IQ4_XS). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional, orientado a roleplay y sesiones largas (tags: roleplay, sillytavern).
- Modo de razonamiento activable mediante las etiquetas think (opciones `--reasoning on --reasoning-budget 256` en llama-server).
- Capacidad multilingüe derivada del vocabulario de 262.000 entradas; la model card verifica recuperación en tailandés más allá de la ventana SWA.
- Recuperación de información de largo alcance gracias a las capas globales V=K (3/3 en la prueba needle de más de 1.024 tokens en tailandés).
- Decodificación especulativa mediante draft-mtp (modelo asistente gemma-4-26B-A4B-it-assistant.Q4_K_S.gguf) o ngram-map-k4v sin VRAM adicional.
- Compatibilidad con llama.cpp (build 13065+) y servidor OpenAI-compatible para SillyTavern.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo está etiquetado para SillyTavern y la cuantización híbrida preserva la precisión de las capas globales, lo que mantiene la coherencia de personajes y tramas en sesiones de más de 32.000 tokens con 8 GB de VRAM.
- Asistentes conversacionales de contexto largo en portátiles: con 32.768 tokens de ventana y 53-65 tok/s de decodificación, permite mantener conversaciones multi-turno extensas sin depender de la nube.
- Recuperación de información sobre documentos largos: las capas globales V=K conservan memoria de largo alcance (verificado 3/3 en needle test en tailandés), adecuado para resúmenes y preguntas sobre textos extensos.
- Despliegue en equipos de gama media: la variante Hybrid-6p4 deja 10-12 GB de RAM libre en hosts de 32 GB, lo que permite multitarea junto al servidor de inferencia.
- Experimentación con decodificación especulativa: incluye configuración para draft-mtp y ngram-map-k4v, útil para investigadores que comparan estrategias de aceleración en MoE.
- Evaluación de técnicas de cuantización híbrida: el repositorio documenta perplejidad y KLD frente a 6 bits y 4 bits, sirviendo como referencia reproducible para estudiar el compromiso precisión/tamaño en MoE.
- Servidor local compatible con OpenAI API: mediante llama-server con `--jinja` se integra en clientes tipo SillyTavern u otras aplicaciones que consuman la API `/v1`.

## Benchmarks y rendimiento

Calidad (llama-perplexity -c 2048 --chunks 4, por encima de SWA):

| Modo | Tamano (GiB) | PPL +/- | KLD medio vs 6bit | Brecha KLD cerrada vs 4bit | Same Top-p | Temp (C) | Potencia (W) |
|---|---|---|---|---|---|---|---|
| 6bit (i1-Q6_K) | 21,648 | 9,6691 +/- 0,48998 | 0,00000 | 100,0 % (ref) | 100,00 % | 50,5 | 6,7 |
| hybrid-g5 | 15,278 | 9,7171 +/- 0,49562 | 0,03907 | 61,3 % | 93,43 % | 52,5 | 8,3 |
| hybrid (6p4) | 14,004 | 9,7287 +/- 0,49261 | 0,04295 | 57,5 % | 93,38 % | 50,3 | 9,4 |
| 4bit (i1-IQ4_XS) | 13,327 | 9,9159 +/- 0,50486 | 0,10104 | 0,0 % (base) | 88,44 % | 51,2 | 10,0 |

Velocidad y recuperación (Ctx=32768 f16, ~2.400 tokens por encima de SWA, Temp=1.0, límite VRAM <= 7.300 MiB, RTX 5050 Laptop 8 GB + i5-14450HX + 32 GB DDR5-5600):

| Modo | Tamano | Spec / Share / Threads | Prefill (t/s) | Decode (t/s) | VRAM pico | RAM libre minima | Recall tailandes >1.024 SWA (t0/t1) |
|---|---|---|---|---|---|---|---|
| 6bit | 21,65 GiB | ngram, 0,90, -t 8 | 286,69 | 40,27 | 7.269 MiB | 4,62 GB | 2/3 / 3/3 (46,69 t/s) |
| hybrid-g5 | 15,28 GiB | mtp, 0,95, -t 8 | 406,69 | 53,67 | 7.023 MiB | 9,40 GB | 3/3 / 3/3 (65,81 t/s) |
| hybrid (6p4) | 14,00 GiB | ngram, 0,95, -t 8 | 475,33 | 56,06 | 7.019 MiB | 10,74 GB | 3/3 / 3/3 (59,62 t/s) |
| 4bit | 13,33 GiB | ngram, 0,95, -t 8 | 501,50 | 62,22 | 6.979 MiB | 11,83 GB | 3/3 / 2/3 (73,19 t/s) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7.000 MiB en pico para las variantes híbridas con contexto de 32.768 tokens y KV cache en f16, según los datos medidos.
- GPU recomendadas: RTX 5050 Laptop 8 GB verificada en las pruebas; cualquier GPU con 8 GB o más debería ser suficiente para las variantes híbridas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más gracias al offload de expertos a CPU (`--cpu-moe`).
- RAM del sistema: 32 GB DDR5 recomendados; las variantes híbridas dejan entre 9,4 y 10,7 GB libres con contexto de 32K.
- Opciones de despliegue: llama.cpp (build 13065+), llama-server con API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 406-475 t/s y decodificación de 53,7-56,1 t/s en las variantes híbridas; 62,2 t/s en la de 4 bits; 40,3 t/s en la de 6 bits.
- Configuración recomendada: `-ngl 99 --cpu-moe --moe-cache-mib 2816 --moe-cache-cpu-share 0.95 -c 32768 -fa on -ctk f16 -ctv f16 -b 1024 -ub 512 -t 8 -tb 14`, con `--spec-type draft-mtp` o `--spec-type ngram-map-k4v` para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Boulesis-v2.1-26B-A4B Hybrid-Global5 (este) | 26B totales / 4B activos | 32K en pruebas (262K base) | 15,28 GiB | Gemma | PPL 9,717; 53,7 t/s decode; 3/3 recall |
| Boulesis-v2.1-26B-A4B Hybrid-6p4 (este) | 26B totales / 4B activos | 32K en pruebas (64K mencionado) | 14,00 GiB | Gemma | PPL 9,729; 56,1 t/s decode; 3/3 recall |
| Boulesis-v2.1-26B-A4B i1-Q6_K | 26B totales / 4B activos | 262K base | 21,65 GiB | Gemma | PPL 9,669 (referencia); 40,3 t/s decode; 2/3 recall |
| Boulesis-v2.1-26B-A4B i1-IQ4_XS | 26B totales / 4B activos | 262K base | 13,33 GiB | Gemma | PPL 9,916; 62,2 t/s decode; 2/3 recall |

No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un modelo de la familia Gemma, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el uso orientado a roleplay no garantiza precisión en tareas de conocimiento.
- Limitaciones de contexto: las pruebas se realizaron con 32.768 tokens; el modelo base soporta 262.000, pero no se ha verificado el rendimiento de las variantes híbridas a contextos superiores a 32K.
- Restricciones de licencia: licencia Gemma, que impone términos de uso específicos (uso comercial permitido sujeto a la política de uso prohibido de Google); es necesario revisar los términos antes de desplegar en producción.
- Caveats de producción: requiere llama.cpp build 13065 o superior; el modo de razonamiento consume tokens ocultos (aproximadamente 1.120 caracteres) y exige configurar `max_tokens >= 1024` en SillyTavern para evitar cortes en la respuesta visible.
- El modelo está orientado a roleplay y conversación; no se documenta soporte de tool calling ni de visión, lo que limita su uso en pipelines de agentes o tareas multimodales.
- La cuantización híbrida introduce una pérdida de KLD de 0,039-0,043 respecto al 6 bits, con un 93,4 % de coincidencia en top-p; en aplicaciones sensibles a la precisión exacta, la variante 6 bits completa sigue siendo la referencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, con lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/Boulesis-v2.1-26B-A4B-i1-GGUF
- Herramienta de cuantización híbrida: https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
