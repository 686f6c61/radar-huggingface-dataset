# ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4

## Resumen

Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4 es una cuantización mixta de DeepSeek-V4.1-Flash-1214 (modelo MoE de DeepSeek) publicada por ProprietaryLegal (PLI Labs, fundada por Nick Mermiges, Esq.) el 25 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. El objetivo no es un checkpoint general, sino un empaquetado específico para ejecutar el modelo base completo —incluidos sus 15.360 expertos enrutados— en ocho Tesla V100-SXM2 de 32 GB distribuidas en dos placas NVLink de cuatro tarjetas, mediante paralelismo de pipeline 2 y de tensor 4 (PP2xTP4).

La relevancia de esta ficha radica en que demuestra una vía para reutilizar aceleradores Volta (SM70) carentes de soporte nativo de muchos formatos actuales: casi la mitad de los expertos conservan los valores originales en MXFP4 de DeepSeek (4,25 bits por peso), mientras que el resto se codifican en EXL3 con una media de 2,4 bits por peso. Las tablas de búsqueda del modelo (Engram, 110,6 GB) se leen desde disco NVMe durante la inferencia.

El modelo es únicamente de texto (la torre de visión no está incluida), está orientado al contexto largo —hasta 524.288 tokens por conversación, con hasta cuatro conversaciones simultáneas— y utiliza decodificación especulativa. Según el autor, elige el mismo siguiente token que el modelo completo en el 95,2 % de las posiciones, frente al 98,5 % de autoconsistencia del modelo completo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de DeepSeek, probablemente transformer; no se detalla más en la información disponible |
| Parametros totales | No disponible explícitamente. Se citan 15.360 expertos enrutados |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 524.288 tokens por conversación; hasta 4 conversaciones simultáneas |
| Tipos de cuantizacion | Mixta: MXFP4 original (4,25 bits/peso) y EXL3 (~2,4 bits/peso de media en los expertos convertidos); el resultado se describe como "su propia forma de 4 bits y EXL3" |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (etiquetas del repo); empaquetado específico PP2xTP4; tamaño del repo: 211,4 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Datos de calibración/entrenamiento de la cuantización | pile-of-law/pile-of-law; brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts |
| Hardware objetivo | 8x Tesla V100-SXM2 32 GB (SM70, Volta), dos placas NVLink de 4 |
| Tarea | text-generation |
| Ventana de contexto (soporte raw) | La model card no detalla el contexto nativo del modelo base |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de DeepSeek-V4.1-Flash-1214, pero el etiquetado (moe, deepseek_v41, long-context) y la descripción del build indican una arquitectura MoE con 15.360 expertos enrutados y una tabla de búsqueda tipo Engram de 110,6 GB (leída desde NVMe en tiempo de ejecución). El modelo base incluye una torre de visión que esta cuantización no conserva.

El proceso de cuantización combina dos técnicas: los expertos enrutados se mantienen en dos regímenes, de modo que 7.449 expertos (según el fragmento de la model card) son los originales sin redondear —en MXFP4 a 4,25 bits/peso— y el resto se codifica en EXL3 con una media de 2,4 bits/peso, mayoritariamente calibrados sobre texto público, con abundancia de texto jurídico. La decodificación especulativa está habilitada en el motor de referencia. No se documentan en la información disponible ni el número de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO; la fuente de rollouts on-policy (brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts) sugiere el uso de datos propios para calibrar la cuantización.

## Capacidades

- Generación de texto y redacción de código con decodificación especulativa (greedy en modo escritura de código).
- Razonamiento y matemáticas: no se documenta explícitamente, pero se infiere de la familia DeepSeek-V4.1; no disponible en detalle.
- Contexto largo: hasta 524.288 tokens por conversación y hasta 4 conversaciones simultáneas.
- Tool calling / function calling: no se menciona explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no se documenta; el repositorio de referencia menciona un motor de servidor propio.
- Modo thinking con etiquetas think: no se documenta en la información disponible.
- Multilingüe: no, inglés únicamente (language: en).
- Especialización de dominio: calibratura con fuerte presencia de texto jurídico (pile-of-law), aunque la licencia no restringe usos.
- Visión: no soportada (la torre de visión no está incluida).

## Casos de uso

- Análisis de contratos y documentación jurídica de gran extensión: el modelo acepta hasta 524.288 tokens por conversación, lo que permite cargar expedientes completos o colecciones de contratos y consultar sobre ellos sin trocear; la calibración sobre pile-of-law reduce la deriva en ese dominio.
- Asistencia en redacción técnica con contexto de repositorio: con 128.000 tokens de contexto, el modelo mantiene 319 tokens/s de generación y ~11,2 s para procesar un prompt nuevo de esa longitud; útil para asistentes sobre documentación de proyecto.
- Inferencia en infraestructura V100 existente: organizaciones con granjas de Tesla V100-SXM2 32 GB pueden reutilizar hardware amortizado para servir un modelo de escala MoE grande junto con 8 GPUs en PP2xTP4, siempre que la red NVLink y el sistema operativo (Ubuntu 24.04) cumplan los requisitos.
- Servicio multiusuario de contexto largo: hasta cuatro conversaciones simultáneas de 524.288 tokens con 598 tokens/s agregados en tres chats de 128.000 tokens escritos a la vez; adecuado para entornos de análisis documental concurrente.
- Descarga masiva de tablas de búsqueda desde disco NVMe: el diseño con Engram leído desde disco permite atender consultas sobre corpus enormes sin cargar toda la memoria en VRAM; útil en sistemas de búsqueda y respuesta documental.
- Evaluación comparativa de cuantizaciones para hardware Volta: utilizable como referencia técnica para equipos que estudian MXFP4 frente a EXL3 y su impacto en coherencia (95,2 % de coincidencia de siguiente token frente a 98,5 % del modelo completo).
- Escenarios con requisito de reproducción exacta de código y baja latencia inicial: primera ficha de 0,33 s para continuaciones de 900 tokens en ventanas de 128.000 tokens; útil en copilotos de código de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de throughput y latencia medidas el 26 y 29 de diciembre de 2026 sobre sus tarjetas V100 (230 W en las cuatro primeras, 185 W en las otras cuatro, sin límite de reloj de núcleo, memoria a 1.053 MHz):

| Escenario | Resultado |
|---|---|
| Escritura de código, un chat, tras 1.024 tokens | 327 tokens/s |
| Escritura de código, chat de 128.000 tokens | 319 tokens/s |
| Lectura de un prompt nuevo de 128.000 tokens | 11,2 s (11.457 tokens/s) |
| Primer token de continuación de 900 tokens en chat de 128.000 | 0,33 s |
| Primer token de continuación de 4.200 tokens en chat de 128.000 | 0,73 s |
| Tres chats de 128.000 tokens escribiendo a la vez | 598 tokens/s agregados |
| Chats simultáneos | 4, de hasta 524.288 tokens cada uno |
| Coincidencia de siguiente token con el modelo completo | 95,2 % (autoconsistencia del modelo completo: 98,5 %) |

## Requisitos de hardware

- 8 x Tesla V100-SXM2 de 32 GB en dos placas NVLink de cuatro tarjetas (PP2xTP4). El tamaño del repo es 211,4 GB y los scripts descargan además 140 GB adicionales de expertos oficiales desde la página del build de doce tarjetas.
- Sistema operativo: Ubuntu 24.04.
- Almacenamiento: disco NVMe rápido, porque el servidor lee `engram.bin` (110,6 GB de tablas de búsqueda) mientras responde.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en configuraciones de 1-4 tarjetas: el empaquetado está cortado para dos etapas de pipeline de cuatro tarjetas.
- Opciones de despliegue: solo el motor propio del repositorio GitHub del autor (con scripts `install.sh`, `model.sh`). ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio y un vLLM ordinario no pueden cargar estos ficheros.
- Latencia/throughput estimados: los valores de la tabla de benchmarks anteriores (327 tokens/s en escritura, 319 tokens/s a 128k, 11,2 s para prompt nuevo de 128k, 0,33 s primer token en continuación corta).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4 | Cuantización mixta MXFP4+EXL3 del MoE DeepSeek-V4.1-Flash-1214 | Hasta 524.288 tokens (4 chats) | MIT | Hugging Face (6.475 descargas; repo 211,4 GB) | Solo texto; solo motor propio; solo 8x V100-SXM2 32 GB PP2xTP4 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base MoE con visión | No detallado en la información disponible | No disponible | Hugging Face | Checkpoint completo; incluye torre de visión; mayores requisitos de memoria |
| Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | Cuantización EXL3 pura a 2,8 bits/peso | No disponible | No disponible | Hugging Face | Alternativa generalista propuesta por el autor para otras máquinas |
| ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12 | Build para 12 tarjetas V100 | No disponible | MIT (según el patrón del repo) | Hugging Face | Fuente de los 140 GB de expertos oficiales que faltan en este build de 8 tarjetas |

## Limitaciones y advertencias

- Checkpoint no generalista: el empaquetado (dos etapas de pipeline de cuatro tarjetas, layout específico) impide cargarlo en ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio o vLLM estándar; requiere el motor y los scripts propios del repositorio GitHub.
- Modelo solo texto: la torre de visión del modelo base no se incluye.
- El reparto de memoria mezcla MXFP4 y EXL3 con expertos que no están en esta página y se descargan de otro build (V-12), por lo que la instalación requiere ~140 GB extra y verificación sha por archivo.
- Precisión reducida respecto al modelo completo: 95,2 % de coincidencia de siguiente token frente al 98,5 % de autoconsistencia del modelo completo; es una pérdida cuantificable que puede afectar a tareas sensibles a tokens exactos.
- Dependencia de disco NVMe para las tablas Engram (110,6 GB): un almacenamiento lento penaliza la latencia, especialmente en contextos largos.
- Idioma: inglés únicamente; no se garantiza calidad multilingüe.
- Sesgos y alucinaciones: no documentados en la información disponible; son esperables los del modelo base y los inducidos por la cuantización.
- Restricciones de licencia: MIT en el repo, pero el modelo base DeepSeek-V4.1-Flash-1214 tiene su propia licencia (no disponible en la información); verificar compatibilidad antes de uso comercial.
- Requisitos de red y sistema: dos placas NVLink de cuatro tarjetas y Ubuntu 24.04; incompatibilidad con entornos donde no se cumpla esa topología.
- Riesgo de obsolescencia del enlace: la página cambió de nombre de "Volta 8X AmPLIfy" a "Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4" el 28 de diciembre de 2026; los enlaces antiguos redirigen actualmente, pero pueden romperse.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub del motor y scripts: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Build de doce tarjetas (fuente de los 140 GB de expertos oficiales): https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12
- Cuantización alternativa de Avifenesh: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Dataset pile-of-law: https://huggingface.co/datasets/pile-of-law/pile-of-law
- Dataset de rollouts on-policy: https://huggingface.co/datasets/brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts
- Sitio del autor: https://proprietarylegal.ai
- Página de labs del autor: https://proprietarylegal.ai/labs.html
