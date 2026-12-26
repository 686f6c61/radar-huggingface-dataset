# sefunnybot/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF es una cuantización comunitaria en formato GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, publicada por el usuario sefunnybot. El modelo base fusiona 16 especialistas open source construidos sobre Qwen/Qwen3.5-4B mediante la técnica CalibFlow del toolkit Uni-merge (arXiv:2612.38977), lo que da como resultado un modelo multimodal de tipo image-text-to-text con 4B parámetros y arquitectura qwen35.

La relevancia de esta publicación es práctica: traduce el checkpoint BF16 oficial a cuantizaciones de 4 bits (IQ4_NL y Q4_K_M) que caben en GPUs de consumo de 4 GB de VRAM, conservan el proyector multimodal (mmproj) en Q8_0 y mantienen embebidas las capas MTP (nextn_predict_layers=1) para que la decodificación especulativa funcione en llama.cpp sin fichero draft separado. Según el autor, en una RTX 2050 con contexto de 32k y caché KV q4_0 el modelo carga en torno a 3,5 GiB y decodifica a 45-65 t/s en respuestas cortas.

No es un release oficial de inclusionAI y no cuenta con descargas ni valoraciones en el momento de la ficha (0 descargas, 0 likes, creado el 25 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer multimodal con torre de visión y 1 capa MTP embebida); 393 tensores, 33 bloques (32 repetidos + 1 MTP) en los ficheros GGUF |
| Parametros totales | 4B (tamaño nominal del base Qwen3.5-4B; el número exacto de parámetros no está publicado en la información disponible) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en el ejemplo de llama-server; máximo nativo no disponible) |
| Tipos de cuantizacion | IQ4_NL (5,011 bpw) y Q4_K_M (5,187 bpw) para los pesos; mmproj en Q8_0 con patch/norm en F32; caché KV configurable (ejemplo con q4_0) |
| Idiomas soportados | inglés (en), chino (zh) y multilingüe general (tag multilingual del base) |
| Licencia | other (base con license: other; mezcla de términos upstream: ocria-1-license / Modified AI Pubs OpenRAIL-M, CC-BY-4.0 y Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp b13565, commit 223a76a1f) + mmproj GGUF separado para visión |

Tamaños de fichero publicados: IQ4_NL 2.720.909.760 bytes, Q4_K_M 2.815.896.000 bytes, mmproj Q8_0 366.898.528 bytes.

## Arquitectura y entrenamiento

El modelo es una cuantización de una fusión de modelos: el base inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 combina 16 especialistas open source derivados de Qwen/Qwen3.5-4B usando CalibFlow (Self-Calibrated Spectral Flow for Training-Free Model Merging, Hong et al., 2026), una técnica de model merging sin entrenamiento adicional. En consecuencia, no hay un corpus de entrenamiento propio para el modelo fusionado ni fases declaradas de RLHF o DPO; las capacidades provienen de los 16 especialistas fusionados.

La conversión a GGUF se hizo desde los safetensors BF16 oficiales con convert_hf_to_gguf.py de llama.cpp b13565, y la torre de visión se convirtió aparte con --mmproj --outtype q8_0 (298 tensores, pesos Q8_0 con patch/norm en F32). La cuantización usa llama-quantize estándar sin importance matrix: IQ4_NL queda con 171 tensores IQ4_NL, 37 Q5_K, 1 Q6_K (token_embd.weight) y 184 F32; Q4_K_M queda con 174 Q4_K, 35 Q6_K y 184 F32. Ambos ficheros conservan nextn_predict_layers=1 con los tensores MTP cuantizados en formato, lo que habilita decodificación especulativa en llama.cpp (--spec-type draft-mtp) sin draft model externo. El autor advierte que la entrada de imagen con el mmproj no fue ejercitada en sus pruebas.

## Capacidades

- Generación de texto y razonamiento de propósito general, con respuesta conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj Q8_0; el autor no verificó la calidad de la ruta de visión en estas cuantizaciones.
- Soporte de tool calling / function calling: las pruebas locales del autor pasan 7/7 en sondas de tool calling en ambas cuantizaciones.
- Generación de fichas de estudio y resúmenes estructurados a partir de texto de referencia (en la prueba local, IQ4_NL generó 10 tarjetas con 10/10 correctas y cobertura 9/9; Q4_K_M, 7 tarjetas con 7/7 correctas y cobertura 7/9).
- Conocimiento general y preguntas de opción múltiple: 10/10 en la prueba de conocimiento general para ambos quants.
- Decodificación especulativa nativa mediante MTP embebido (draft acceptance del 45-100 % por petición según el autor).
- Capacidades multilingües: inglés, chino y cobertura multilingüe heredada del base.
- Capacidad de dominio específico no verificable: la prueba médica local (20 preguntas de física médica) dio 16/20 estricto (Q4_K_M) y 17/20 estricto (IQ4_NL), 19/20 en contenido en ambos casos, lo que sugiere cierta especialización de dominio sin ser un benchmark estandarizado.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 2,7-2,8 GB de pesos y ~3,5 GiB de VRAM totales a 32k de contexto en una RTX 2050, el modelo permite mantener chatbots multi-turno en portátiles con 4 GB de memoria gráfica usando llama-server.
- Generación de tarjetas de estudio y material didáctico: a partir de un texto o apunte breve, el modelo produce flashcards estructuradas; en la prueba local la cuantización IQ4_NL obtuvo 10/10 tarjetas correctas con cobertura completa, lo que lo hace apto para pipelines de repaso académico.
- Automatización con tool calling en agentes ligeros: al soportar function calling (7/7 en sondas locales) y decodificación especulativa MTP, puede integrarse en flujos de agente sencillos (consulta de APIs, extracción estructurada) en entornos sin acceso a la nube.
- Procesamiento de documentos con imágenes en local: el proyector mmproj permite pasar imágenes y preguntas en formato image-text-to-text, útil para transcripción asistida o descripción de capturas; conviene validar la calidad de visión antes de producción, dado que el autor no la ejercitó.
- Atención al cliente en inglés o chino en despliegues autoalojados: la ventana de 32k permite incluir histórico de conversación e instrucciones de producto; el multilingüismo del base cubre ambos idiomas principales.
- Prototipado e investigación sobre model merging: como derivado GGUF del checkpoint Uni-Merge, sirve para evaluar en local el efecto de la fusión de 16 especialistas con herramientas de llama.cpp antes de adoptar la versión BF16 completa.
- Inferencia en CPU o con offload parcial: el formato GGUF con -ngl permite ejecutar en máquinas sin GPU dedicada, con latencia superior a la del ejemplo GPU pero sin dependencias de framework pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tan solo existen cinco pruebas informales del autor (no son un benchmark estandarizado):

| Prueba local | Q4_K_M | IQ4_NL |
|---|---|---|
| Conocimiento general (10 preguntas) | 10/10 | 10/10 |
| Cuestionario de física médica, una palabra (20 preguntas) | 16/20 estricto, 19/20 contenido | 17/20 estricto, 19/20 contenido |
| Generación de tarjetas desde referencia breve | 7 tarjetas, 7/7 correctas, cobertura 7/9 | 10 tarjetas, 10/10 correctas, cobertura 9/9 |
| Sondas de tool calling (7) | 7/7 | 7/7 |
| Explicación de Bland-Altman (calificación manual) | 8,5/10 | 8,5/10 |

Rendimiento de decodificación declarado por el autor: 45-65 t/s en respuestas cortas sobre RTX 2050 (sm_86, 4 GB) con IQ4_NL, contexto 32k, caché KV q4_0, todas las capas en GPU y MTP activo, con aceptación de draft del 45-100 % por petición.

## Requisitos de hardware

- VRAM estimada: ~3,5 GiB con IQ4_NL, contexto 32k, caché KV q4_0, todas las capas en GPU y MTP activo (medición del autor en RTX 2050). Los pesos IQ4_NL ocupan 2,72 GB y Q4_K_M 2,82 GB en disco; el mmproj añade ~0,35 GiB para visión.
- GPU recomendadas: cualquier GPU llama.cpp-compatible con arquitectura qwen35 y MTP; el autor validó en RTX 2050 (sm_86). Para GPUs mayores (RTX 4090, A100, H100) sobra memoria y el cuello de botella sería el ancho de banda, no la capacidad.
- GPU de consumo: cabe en GPUs de 4 GB (RTX 2050 según el autor) con cuantización IQ4_NL y contexto reducido o q4_0 en caché KV; con -c menor o --fit on se ajusta automáticamente a tarjetas más pequeñas.
- Opciones de despliegue: llama.cpp (llama-server / llama-quantize b13565 o posteriores con soporte qwen35 y --spec-type draft-mtp); para tooling más antiguo, Q4_K_M es la opción más convencional. Ollama, vLLM y TGI no están mencionados en la información disponible.
- CPU u offload parcial: usar -ngl <N> para limitar capas en GPU; no hay cifras de throughput en CPU disponibles.
- Latencia/throughput: 45-65 t/s en RTX 2050 con IQ4_NL (respuestas cortas); no hay datos de latencia de prefill ni de throughput con visión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF (este) | 4B | 32k (config. recomendada) | GGUF (IQ4_NL, Q4_K_M, mmproj Q8_0) | other (con restricciones OpenRAIL-M por OCRia-1) | HF, comunidad |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (base) | 4B | no disponible | safetensors BF16 | other | HF, oficial |
| Qwen/Qwen3.5-4B | 4B | no disponible | safetensors | Apache-2.0 | HF, oficial |
| inclusionAI/Uni-Merge-Qwen3.5-9B o 2B DomainMix | 9B / 2B | no disponible | no disponible | aparentemente permisiva (sin restricciones de OCRia-1, según el base) | referenciados en la model card del base |

Los dos checkpoints alternativos de DomainMix (9B y 2B) son los que los autores del base señalan para releases permisivos sin las limitaciones de OCRia-1. No hay datos de benchmark comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Cuantizaciones de 4 bits: heredan las limitaciones del base y añaden pérdida de precisión; el autor recomienda probar en la propia carga de trabajo antes de usarlas en ámbitos médicos, legales o críticos para la seguridad.
- La entrada de imagen mediante el mmproj no fue ejercitada por el autor; la ruta de visión se entrega solo convertida y sin validar.
- Licencia other con términos upstream heterogéneos: OCRia-1 (Modified AI Pubs OpenRAIL-M) restringe el uso comercial no investigador para organizaciones con más de 2 M USD de ingresos o financiación en el año anterior y prohíbe usos competitivos; AfriqueQwen3.5-4B es CC-BY-4.0 (atribución obligatoria); ZoomGain-4B no tiene licencia explícita publicada upstream. Las derivadas cuantizadas deben mantener la atribución y cumplir todos los términos.
- Riesgo de alucinación estándar en modelos de 4B: la prueba médica local mostró 3-4 errores de 20 preguntas en formato estricto, lo que desaconseja el uso como fuente de verdad en dominios técnicos sin verificación humana.
- Idiomas: la model card declara en, zh y multilingüe; la calidad en otros idiomas (incluido el castellano) no está verificada ni documentada.
- Soporte de herramientas: requiere builds de llama.cpp que reconozcan la arquitectura qwen35 y la opción --spec-type draft-mtp; tooling antiguo puede fallar con IQ4_NL y con MTP.
- Comunidad: 0 descargas y 0 likes en el momento de la ficha; es una cuantización no oficial sin revisión de inclusionAI.
- No se debe citar la técnica sin atribuir: el autor pide citar el trabajo de Hong et al. (CalibFlow) si se usa el modelo o el toolkit.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sefunnybot/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- Toolkit: https://github.com/inclusionAI/Uni-merge
- Especialista OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Especialista AfriqueQwen3.5-4B: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Especialista ZoomGain-4B: https://huggingface.co/inclusionAI/ZoomGain-4B
