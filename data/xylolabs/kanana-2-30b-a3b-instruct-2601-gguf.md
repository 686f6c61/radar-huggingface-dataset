# Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF

## Resumen
kanana-2-30b-a3b-instruct-2601-GGUF es la conversión a formato GGUF con cuantización por imatrix del modelo kanana-2-30b-a3b-instruct-2601, desarrollado por Kakao (kakaocorp) y publicado en Hugging Face por Xylolabs. Kanana-2 es la evolución de código abierto de la familia Kanana, orientada específicamente a inteligencia artificial agéntica: tool calling, seguimiento de instrucciones complejas y razonamiento lógico. El modelo emplea una arquitectura híbrida de atención (MLA, Multi-head Latent Attention) con mezcla de expertos (MoE) y 30.670.815.104 parámetros totales, con una nomenclatura "a3b" que indica aproximadamente 3.000 millones de parámetros activos por token.

El paquete de pesos GGUF ocupa 159,7 GB en total y reúne varias cuantizaciones (Q2_K a Q8_0), lo que permite ejecutar el modelo en hardware de consumo y en servidores con llama.cpp. El contexto nativo es de 32.768 tokens y el modelo da soporte a seis idiomas: coreano, inglés, japonés, chino, tailandés y vietnamita, con un tokenizer nuevo que mejora más del 30 % la eficiencia de tokenización en coreano.

Su relevancia actual radica en que combina un diseño MoE de bajo coste computacional (≈3B parámetros activos sobre 30B totales) con cuantizaciones sistemáticamente evaluadas frente al modelo BF16 original, lo que permite elegir la variante óptima según la memoria disponible sin sacrificar la coherencia del razonamiento agéntico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (Multi-head Latent Attention) y MoE (Mixture of Experts) |
| Parametros totales | 30.670.815.104 (~30B) |
| Parametros activos | ~3B (nomenclatura "a3b") |
| Longitud de contexto | 32.768 tokens (nativa) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | Coreano, inglés, japonés, chino, tailandés, vietnamita |
| Licencia | Kanana License (other), coincide con kakaocorp/kanana-2-30b-a3b-instruct-2601 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Kanana-2 utiliza una arquitectura Transformer con Multi-head Latent Attention (MLA) y Mixture of Experts (MoE). MLA comprime las representaciones clave-valor en un espacio latente, reduciendo el coste de memoria de la caché KV y permitiendo contextos largos con menor huella; el MoE activa únicamente ~3B parámetros por token frente a los 30,67B totales, lo que reduce el coste de inferencia y mejora el throughput. El modelo mantiene 32.768 tokens de contexto nativo y emplea un tokenizer entrenado específicamente para los seis idiomas soportados, con una mejora superior al 30 % en eficiencia de tokenización para coreano.

Kakao ha publicado blogs técnicos de pre-entrenamiento y post-entrenamiento (enlaces en la sección de enlaces), y la model card indica explícitamente que no se usaron datos de usuarios de Kakao para el pre-entrenamiento. La versión instruct añade un modo de razonamiento deliberado (etiquetas think) que mejora el rendimiento en tareas downstream dificiles. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Esta versión GGUF de Xylolabs cuantiza a partir del checkpoint BF16 identificado como `4a781fe502`, mediante imatrix, con métricas de divergencia KL frente a BF16 medidas en llama.cpp (b13270, `-ngl 99`).

## Capacidades
- Generación de texto multilingüe en coreano, inglés, japonés, chino, tailandés y vietnamita.
- Razonamiento lógico y resolución de problemas complejos, con modo de razonamiento deliberado (etiquetas think) que mejora el rendimiento en tareas difíciles.
- Tool calling y function calling, pensados para integración con agentes y entornos externos.
- Seguimiento de instrucciones complejas y conversaciones multi-turno con contexto largo (hasta 32.768 tokens).
- Razonamiento agéntico de múltiples pasos (multi-step reasoning) orientado a automatización de tareas.
- Conversación (pipeline_tag: text-generation, tag conversational) y uso generalista de generación de texto.
- No se ha especificado en la información disponible soporte de visión, audio u otras modalidades.

## Casos de uso
- Agentes de automatización de tareas: el modelo actúa como núcleo de un agente que decide llamadas a herramientas (APIs, búsqueda, ejecución de código) encadenando varios pasos; la combinación de tool calling nativo y 32.768 tokens de contexto permite mantener el estado de tareas largas.
- Atención al cliente multilingüe: con seis idiomas soportados y un tokenizer optimizado, Kanana-2 puede gestionar conversaciones multi-turno en coreano, japonés, chino, tailandés o vietnamita con coherencia a lo largo de contextos extensos.
- Asistentes de programación en local: la cuantización Q4_K_M (18,6 GB) cabe en una GPU de 24 GB y permite ejecutar el modelo con llama.cpp en estaciones de trabajo, sirviendo de apoyo de code review y generación de fragmentos con contexto de repositorio.
- Sistemas RAG en producción con presupuesto de memoria ajustado: al ser MoE con ~3B parámetros activos, el coste por token es bajo; combinado con cuantización Q5_K_M (21,8 GB) se obtiene un equilibrio entre fidelidad (Top-1 93,18 %) y huella de memoria.
- Procesamiento de documentos extensos en japonés, coreano o tailandés: el contexto nativo de 32K tokens permite resumir informes, extraer información estructurada o responder preguntas sobre documentos completos sin troceado agresivo.
- Despliegue en entornos aislados (on-premise): al tratarse de pesos GGUF ejecutables con llama.cpp, el modelo puede desplegarse sin conexión a internet en servidores con 16 a 48 GB de memoria según la cuantización elegida.
- Prototipado y evaluación de pipelines agénticos: las cuantizaciones de 11,3 a 34,3 GB y las métricas de divergencia KL publicadas permiten a los equipos validar pipelines con la variante más adecuada a su presupuesto sin partir del BF16 completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona métricas de fidelidad de cuantización frente a BF16, medidas con llama.cpp (b13270, `-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,31 GB | 0,00464 | 0,00679 | 0,00510 | 0,00551 | 97,40 % |
| Q6_K | 25,23 GB | 0,01302 | 0,01438 | 0,01436 | 0,01392 | 95,55 % |
| Q5_K_M | 21,80 GB | 0,03070 | 0,03198 | 0,03836 | 0,03368 | 93,18 % |
| Q4_K_M | 18,60 GB | 0,08632 | 0,07605 | 0,10768 | 0,09002 | 88,91 % |
| IQ4_NL | 17,37 GB | 0,10415 | 0,09182 | 0,13703 | 0,11100 | 87,83 % |
| IQ4_XS | 16,42 GB | 0,10668 | 0,09037 | 0,13697 | 0,11134 | 87,59 % |
| Q3_K_M | 14,73 GB | 0,26854 | 0,21832 | 0,32059 | 0,26915 | 80,09 % |
| Q2_K | 11,29 GB | 0,98830 | 0,79626 | 1,03381 | 0,93946 | 62,28 % |

Las variantes por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K) están pensadas para entornos con memoria limitada. Los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio contienen la tabla completa frente a otras cuantizaciones rivales.

## Requisitos de hardware
- Tabla de memoria recomendada por el autor (cada archivo es el de menor mean KL que cabe junto con caché KV y 1 GB de buffers):
  - 16 GB: Q2_K (11,3 GB), contexto 32K.
  - 24 GB: Q4_K_M (18,6 GB), contexto 32K.
  - 32 GB: Q6_K (25,2 GB), contexto 32K.
  - 48 GB o más: Q8_0 (34,3 GB), contexto 32K.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RTX 3090, A5000) para Q4_K_M; tarjetas de 32 GB (A6000, RTX 5090) para Q6_K; A100 40/80 GB, H100 o múltiples consumer GPU para Q8_0 y despliegue concurrente.
- Cabe en GPU de consumo: RTX 3090/4090 (24 GB) con Q4_K_M o inferior; RTX 4080 (16 GB) con IQ4_XS (16,42 GB) es justo y requerirá reducir contexto; 16 GB con Q2_K es la opción mínima.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...:Q4_K_M` o `llama-server`), integración con `endpoints_compatible` según los tags del Hub, y el Model Zoo de Xylolabs (guía en https://modelzoo.xylolabs.com/m/kanana-2-30b-a3b-instruct-2601-gguf/). No se ha confirmado soporte de vLLM, TGI ni Ollama en la información disponible, aunque las cuantizaciones GGUF suelen ser compatibles con Ollama cuando se convierten o publican en ese formato.
- Latencia y throughput estimados: no disponibles. Las métricas publicadas son de fidelidad (KL y Top-1), no de velocidad.

## Comparativa con modelos similares
No hay datos de rendimiento clásicos (MMLU, HumanEval, etc.) para comparar directamente. La comparativa se limita a las cuantizaciones del propio modelo y al checkpoint base, por lo que no se dispone de comparaciones fiables con otros modelos de la misma categoría (por ejemplo, MoE de ~30B con ~3B activos) en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---:|---|
| kanana-2-30b-a3b-instruct-2601 (GGUF) | 30,67B (≈3B activos) | 32K | Kanana License | Métricas KL por cuantización disponibles | Hugging Face, llama.cpp, Model Zoo Xylolabs |
| kanana-2-30b-a3b-instruct-2601 (BF16) | 30,67B (≈3B activos) | 32K | Kanana License | No publicado | Hugging Face (kakaocorp) |
| Alternativas de misma categoría (MoE ~30B / ~3B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible; la licencia se remite a las directrices de IA responsable de Kakao, que conviene revisar antes de producción.
- Riesgo de alucinación: como todo modelo generativo de 30B, puede producir contenido incorrecto; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: el contexto nativo es de 32.768 tokens; en idiomas distintos de los seis soportados el rendimiento no está garantizado.
- Restricciones de licencia: la Kanana License obliga a cumplir la legislación aplicable y las directrices de IA responsable de Kakao, y estas obligaciones se trasladan a cualquiera a quien se redistribuyan los archivos; conviene revisar el archivo `LICENSE` del repositorio antes de uso comercial.
- Caveat de cuantización: las variantes Q2_K, Q3_K_M e IQ4_XS tienen una caída apreciable de fidelidad (Q2_K baja a 62,28 % de Top-1); no se recomiendan para tareas agénticas críticas, donde conviene partir de Q4_K_M o superior.
- El número de descargas (2172) y likes (2) indica adopción todavía baja en el momento del análisis; conviene validar el rendimiento en el pipeline propio antes de desplegar.
- La información disponible no detalla datos de entrenamiento, número de tokens ni método de alineación (RLHF/DPO), lo que limita la evaluación de riesgos de sesgo y de alucinación.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-30b-a3b-instruct-2601-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Colección Kanana-2 en HF: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de pre-entrenamiento: https://tech.kakao.com/posts/807
- Blog de post-entrenamiento: https://tech.kakao.com/posts/808
- Blog teaser: https://tech.kakao.com/posts/804
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Métricas de cuantización: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF/blob/main/accuracy-by-size.csv
