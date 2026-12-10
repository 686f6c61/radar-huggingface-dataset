# Zyphra/ZAYA1.5-8B-Diffusion

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Zyphra, con 8,8 mil millones de parametros totales y 1,3 mil millones activos por token. Su singularidad reside en el mecanismo de decodificacion auto-especulativa basada en difusion: un mismo conjunto de pesos redacta un bloque de tokens mediante difusion enmascarada de un paso y lo verifica de forma autorregresiva en la misma pasada hacia delante, sin necesidad de un modelo borrador separado ni de una segunda pasada. El checkpoint completo contiene 9,5 mil millones de parametros, ya que las cabezas de difusion (0,67 B) se contabilizan aparte.

El modelo parte de la arquitectura y del checkpoint preentrenado de ZAYA1-8B: 40 capas con atencion convolucional comprimida (CCA) seguidas de un MoE top-1 con 16 expertos por capa, tamano oculto de 2.048 y un vocabulario de 262.272 tokens. La ventana de contexto alcanza los 131.072 tokens. ZAYA1.5 modifica el entrenamiento posterior, no la base, y anade las cabezas de difusion que permiten la decodificacion especulativa sin perdida de distribucion.

La relevancia del modelo es doble: por un lado, mantiene la distribucion de salida del decodificado autorregresivo a cualquier temperatura, de modo que la aceleracion (hasta 2,1 veces) no altera la calidad del muestreo; por otro, esta orientado a tareas de agente y codigo, con un 61,1 % en SWE-bench Verified y una media del 49,5 % en 16 evaluaciones de codigo, agentes y razonamiento. Se distribuye bajo licencia Apache 2.0 y con soporte de vLLM desde el primer dia en NVIDIA Blackwell, H200, DGX Spark y AMD Instinct MI355X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion convolucional comprimida (CCA) y decodificacion auto-especulativa por difusion |
| Parametros totales | 8,8 B (9,5 B en el checkpoint, incluyendo 0,67 B de cabezas de difusion) |
| Parametros activos | 1,3 B por token (0,75 B excluyendo la tabla de embeddings) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 para expertos via vLLM; no se detallan otras en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: 40 capas, tamano oculto 2.048, 16 expertos por capa con uno activo por token, vocabulario de 262.272 tokens con embeddings ligados a la cabeza LM, cache KV de 40 KiB por token en BF16.

## Arquitectura y entrenamiento

La arquitectura combina atencion convolucional comprimida (CCA) con un mixture of experts top-1 de 16 expertos por capa, lo que reduce el coste computacional por token al activar solo 1,3 B de parametros (0,75 B sin embeddings). El mecanismo de decodificacion es la innovacion central: cada pasada hacia delante incluye 8 posiciones de verificacion causal y 16 posiciones de mascara, redacta 7 tokens candidatos y los verifica en la misma pasada. En el conjunto de prompts de evaluacion de Zyphra se aceptan 2,2 borradores por pasada, de modo que cada pasada confirma 3,2 tokens. La cabeza de Markov de rango 256 modela las dependencias entre los tokens redactados.

El modelo se entrena integramente con datos de codigo abierto filtrados y aumentados internamente, mas datos sinteticos generados por el propio equipo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. El checkpoint base es el de ZAYA1-8B; ZAYA1.5 cambia el entrenamiento posterior y anade las cabezas de difusion. Se anuncia un informe tecnico pendiente de publicacion.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento hibrido por defecto: el prompt abre un bloque de etiquetas think y el modelo decide cuanto razonar; puede forzarse con `enable_thinking: true` o desactivarse con `false`.
- Generacion de codigo y resolucion de tareas de ingenieria de software, con 61,1 % en SWE-bench Verified.
- Tool calling y function calling en formato OpenAI, con parser `zaya` para llamadas a herramientas y parser `zaya` para separar el razonamiento de la respuesta.
- Razonamiento multi-paso y uso en agentes, con preservacion del razonamiento previo en el prompt (`preserve_thinking`) para conversaciones multi-turno con herramientas.
- Capacidades matematicas y de razonamiento evaluadas en el conjunto de 16 benchmarks del modelo.
- Soporte multilingue limitado al ingles segun la model card.
- Decodificacion especulativa sin perdida de distribucion, con hasta 2,1 veces mas velocidad que el decodificado autorregresivo.

## Casos de uso

- Agente de ingenieria de software: el modelo puede resolver issues reales de repositorios (61,1 % en SWE-bench Verified) integrado en pipelines de CI/CD mediante tool calling, con contexto de 131.072 tokens suficiente para cargar archivos y trazas completas.
- Asistente de codigo en produccion: servir con vLLM y el parser `zaya` permite exponer una API compatible con OpenAI para autocompletado y generacion de funciones, con decodificacion especulativa que reduce la latencia por token.
- Automatizacion de atencion al cliente multi-turno: la ventana de 131.072 tokens y la preservacion del razonamiento permiten mantener conversaciones largas con historial de herramientas sin perder coherencia.
- Agentes de razonamiento con herramientas externas: el modo de pensamiento hibrido y el parser de razonamiento permiten construir bucles de planificacion y ejecucion con llamadas a APIs, bases de datos o buscadores.
- Procesamiento de documentos largos en ingles: analisis, resumen y extraccion de informacion sobre textos que superan los 100.000 tokens, aprovechando el contexto extendido y el bajo coste por token del MoE.
- Despliegue en hardware de gama alta para inferencia de alta concurrencia: con 1.200 tokens de decodificacion por segundo en una B200 para una peticion y mas de 25.000 con 128 peticiones concurrentes, es adecuado para servicios con mucho trafico.
- Evaluacion e investigacion de decodificacion especulativa: al ser Apache 2.0 y estar soportado en vLLM, sirve como base para estudiar tecnicas de difusion aplicadas a modelos de lenguaje.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 61,1 % |
| Media en 16 evaluaciones de codigo, agentes y razonamiento | 49,5 % |
| Borradores aceptados por pasada (prompt packet de Zyphra) | 2,2 |
| Tokens confirmados por pasada | 3,2 |
| Aceleracion de decodificacion | Hasta 2,1x |
| Throughput en una NVIDIA B200 (1 peticion) | ~1.200 tokens/s |
| Throughput en una NVIDIA B200 (128 peticiones concurrentes) | >25.000 tokens/s |

La comparacion indicada en la model card situa la media del 49,5 % a la altura de Nemotron 3.5 Lightning con menos de un tercio de su tamano. No se han publicado resultados detallados por benchmark individual en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en BF16 ocupa aproximadamente 19 GB; con expertos en FP8 el consumo de pesos se reduce, aunque no se detalla la cifra exacta en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell (GB200, GB300, B200, B300), H200, DGX Spark y AMD Instinct MI355X, todas soportadas por las imagenes oficiales de vLLM (`vllm/vllm-openai:zaya` y `vllm/vllm-openai-rocm:zaya`).
- GPU de consumo: no se confirma soporte en GPUs consumer en la informacion disponible; el modelo esta validado en hardware de centro de datos.
- Despliegue: vLLM con `--speculative-config '{"method": "single_forward"}'`, parsers `--tool-call-parser zaya` y `--reasoning-parser zaya`. En DGX Spark se recomienda `--gpu-memory-utilization 0.5` y `--max-num-seqs 24`; en MI355X, `--max-num-seqs 256` o menos.
- Latencia y throughput: alrededor de 1.200 tokens/s de decodificacion en una B200 para una peticion y mas de 25.000 con 128 concurrentes.
- Cache KV: 40 KiB por token en BF16, lo que condiciona la memoria necesaria para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion | 8,8 B totales / 1,3 B activos | 131.072 | 61,1 % SWE-bench Verified; 49,5 % media en 16 evals | Apache 2.0 | Hugging Face, vLLM |
| ZAYA1-8B | 8,8 B totales / 1,3 B activos | 131.072 | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Nemotron 3.5 Lightning | No disponible | No disponible | Media similar (49,5 %) segun la model card | No disponible | No disponible |

La model card solo establece comparacion directa con Nemotron 3.5 Lightning en la media de las 16 evaluaciones. No se dispone de datos suficientes para comparar contexto, licencia o disponibilidad de ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de codigo o agentes con herramientas externas.
- Sesgos: no se detallan sesgos conocidos ni el proceso de filtrado de datos mas alla de la mencion a datos de codigo abierto y sinteticos.
- Licencia: Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento o sobre el uso de las cabezas de difusion.
- Decodificacion especulativa: la aceleracion depende de la tasa de aceptacion de borradores (2,2 por pasada en el prompt packet de Zyphra); en dominios distintos la tasa puede ser menor y reducir la ventaja de throughput.
- Concurrencia: en AMD MI355X la decodificacion single-forward admite como maximo 256 peticiones concurrentes; en DGX Spark se recomienda mantener menos de 32 en vuelo.
- Contexto largo: la cache KV de 40 KiB por token en BF16 implica un consumo de memoria considerable al acercarse a los 131.072 tokens.
- Informacion incompleta: no hay informe tecnico publicado ni datos de entrenamiento detallados (tokens, composicion, RLHF/DPO), lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Blog de Zyphra sobre el modelo: https://zyphra.com/our-work/zaya1.5-8b-diffusion
- Prompt packet de evaluacion: https://huggingface.co/datasets/Zyphra/prompt-packet
- Modelo base ZAYA1-8B: https://huggingface.co/Zyphra/ZAYA1-8B
- Sitio de Zyphra: https://www.zyphra.com/
- Sobre Zyphra: https://www.zyphra.com/about
- Plataforma Zyphra: https://cloud.zyphra.com/
- Playground de Zyphra: https://playground.zyphra.com/sign-in
- Zyphra en AI Wiki: https://aiwiki.ai/wiki/zyphra
