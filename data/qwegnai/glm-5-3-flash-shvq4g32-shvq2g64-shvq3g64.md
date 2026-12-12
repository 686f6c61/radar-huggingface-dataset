# qwegnai/GLM-5.3-Flash-shvq4g32-shvq2g64-shvq3g64

## Resumen
GLM-5.3-Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) híbrido desarrollado por Zhipu AI (zai-org), con 321.320 millones de parámetros totales y aproximadamente 18.000 millones activos por token. Emplea una arquitectura de 45 capas que combina 3 capas densas y 42 capas MoE con 288 expertos cada una (8 enrutados más 1 compartido activos), junto con atención MLA sin codificación posicional (NoPE) y atención linear KDA. Su ventana de contexto nativa alcanza los 202.752 tokens, ampliable hasta 1.048.576 tokens en configuraciones con memoria unificada suficiente.

La ficha que nos ocupa no documenta el modelo original, sino un *weight pack* cuantizado publicado por el usuario qwegnai para el motor de inferencia Qwegn, un runtime en Swift y Metal 4 orientado a Apple Silicon. Este pack aplica Spherical Hadamard Vector Quantization (SHVQ, arXiv:2611.09501) para comprimir los 321.320 millones de parámetros a 100,63 GiB, es decir, 2,69 bits por parámetro, lo que supone una reducción del 25,1 % frente a una cuantización HQ4+HQ3 de referencia (134,37 GiB).

La relevancia de este artefacto radica en que permite mantener el 100 % de los 288 expertos por capa residentes en memoria unificada de un Mac de 128 GB, incluso con contexto de 1M tokens, sin recurrir a paginación por SSD ni swap del sistema. No es un checkpoint en safetensors, GGUF ni MLX: utiliza el contenedor propietario QWP1 y solo carga en Qwegn v0.14.0 o superior (recomendado v0.52.0+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido de 45 capas (3 densas + 42 MoE), MLA NoPE de 11 capas con KV latente de 512 dimensiones y Key-Pool(4), 34 capas de atención linear KDA, mHC Sinkhorn-20 de 4 flujos, NextN MTP (capa 45), torre de visión de 24 bloques |
| Parametros totales | 321,32 B |
| Parametros activos | ~18 B |
| Longitud de contexto | 202.752 tokens nativos; 1.048.576 tokens con residencia UMA completa |
| Tipos de cuantizacion | SHVQ4_G32 (4,50 bpw), SHVQ2_G64 (2,25 bpw), SHVQ3_G64 (3,25 bpw) y BF16 (16,00 bpw); media ponderada de 2,69 bits por parámetro |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario QWP1 (no safetensors, no GGUF, no MLX); solo cargable en el motor Qwegn |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE híbrido de 45 capas: 3 capas densas y 42 capas MoE con 288 expertos por capa, de los cuales se activan 8 enrutados más 1 compartido. La atención combina 11 capas MLA NoPE con KV latente de 512 dimensiones y un indexador disperso Key-Pool(4) con k = 2048, junto con 34 capas de atención linear KDA. Incorpora además un mecanismo mHC Sinkhorn-20 de 4 flujos, un módulo NextN de multi-token prediction en la capa 45 y una torre de visión de 24 bloques. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas al modelo original.

La innovación técnica de este artefacto es la cuantización SHVQ: cada grupo de pesos se rota mediante una transformada ortonormal de Walsh-Hadamard y se cuantiza vectorialmente en coordenadas esféricas de 4 dimensiones con codebooks profundos e-means de capacidad equilibrada. La asignación de precisión es asimétrica: los expertos enrutados gate_proj y up_proj (24.768 planos, 64,66 % de los parámetros) usan SHVQ2_G64 a 2,25 bpw; down_proj (12.384 planos, 32,33 %) usa SHVQ3_G64 a 3,25 bpw; capas densas, MLA NoPE, KDA, expertos compartidos, NextN MTP y lm_head (462 planos, 2,58 %) usan SHVQ4_G32 a 4,50 bpw; y embeddings, torre de visión, routers y normas (1.156 tensores, 0,43 %) se mantienen en BF16. El motor implementa staging de codebooks en SRAM de grupo de hilos (ShvqTgLut<2|3>) y decodificación KDA fusionada qkv+fgb con GEMV T=1.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso, con modo de predicción especulativa exacta NextN MTP-1 (1,98 tokens por paso).
- Codificación: 78/100 en el benchmark Code-100 del pack, con 44/50 (88 %) en HumanEval y 34/50 (68 %) en MBPP.
- Razonamiento matemático: 8/10 en Core-10 y 2/2 en AIME 2025.
- Capacidad de agente: 70/88 (79,5 %) en la suite agentic de llmprobe.
- Conformidad de API: 291/291 (100 %) en la suite de conformidad del motor.
- Recuperación en contexto largo: 3/3 agujas recuperadas hasta 259K tokens.
- Visión: incluye torre de visión de 24 bloques en BF16, aunque el pack está etiquetado como text-generation.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente conversacional de contexto largo en local: con 202.752 tokens nativos y hasta 1M en UMA, puede mantener conversaciones multi-turno con documentos extensos completos en memoria, sin truncar historial ni recurrir a recuperación externa.
- Generación de código en estación de trabajo Apple Silicon: los 78/100 en Code-100 y el soporte de decodificación especulativa a 55,6 tok/s permiten integrarlo en flujos de autocompletado y revisión de código en un Mac de 128 GB, sin GPU dedicada.
- Análisis de repositorios y documentación técnica: la ventana de 1M tokens y la recuperación 3/3 a 259K permiten cargar árboles de código o manuales completos y responder preguntas sobre ellos con una sola pasada.
- Razonamiento matemático y resolución de problemas: los resultados en AIME 2025 (2/2) y Core-10 (8/10) lo hacen adecuado para tutoría o verificación de cálculos en entornos sin conectividad.
- Agentes autónomos con tool calling: el 79,5 % en la suite agentic y la conformidad de API del 100 % permiten encadenar llamadas a herramientas en pipelines locales, con decodificación por lotes de hasta 78,0 tok/s en B=8.
- Servicio de inferencia local con caché de prefijo: el TTFT en caliente de 9 ms (1.348,6× de aceleración) lo hace viable para servir una API interna con prompts repetidos, como plantillas de sistema o bases de conocimiento fijas.
- Procesamiento por lotes de documentos largos: el prefill sostenido de 796 tok/s a 65,7K tokens y la estabilidad térmica de 21 minutos (+5,7 %) permiten trabajos batch de resumen o extracción sobre corpus extensos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prefill (4,6K / 18K / 65,7K) | 839,6 / 824,8 / 796 tok/s |
| TTFT en frío / con caché de prefijo en caliente | 291 ms / 9 ms (1.348,6×) |
| Decodificación CLI serial | 41,68 tok/s (43,47 tok/s a 1M corto, SHA-256 exacto) |
| Decodificación especulativa NextN | 55,6 tok/s predecible (1,98 tok/paso); 49,2 tok/s en serve forzado a 192; 50,10 tok/s en CLI a 18K |
| Decodificación por lotes | 64,1 tok/s (B=4) / 78,0 tok/s (B=8) |
| Contexto largo 3 agujas (15,9K / 63,3K / 259K) | 799,1 / 37,62 · 739,5 / 36,84 · 660,6 / 36,81 tok/s; 3/3 agujas a 259K |
| Residencia UMA a 1M tokens | 100 % residente (100,47 GiB planificados / 103,01 GiB de RAM, 0 fallos de SSD) |
| Conformidad de API / capacidad / agente | 291/291 (100 %) · 36/37 (97,3 %) · 70/88 (79,5 %) |
| Fidelidad del motor / Law 28 QA | 99,23 % (36 ítems) · 9/9 PASS |
| Code-100 / Core-10 | 78/100 (HumanEval 44/50, MBPP 34/50) · 8/10 (AIME 2025 2/2) |

Todas las cifras proceden del autor del pack y se midieron en un Apple M5 Max (Mac17,6) con 128 GB de memoria unificada, GPU Apple10 NAX de 40 núcleos y 585 GB/s de ancho de banda, con kv-mode q4, temperatura 0 y sin perfilado. No se han publicado resultados de benchmarks independientes del modelo base GLM-5.3-Flash en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada: el pack ocupa 100,63 GiB en disco (108.051.337.284 bytes) y requiere al menos 103,01 GiB de RAM para contexto de 1M con KV en q4 (3.696 B/token).
- Hardware objetivo: Apple Silicon con 128 GB de memoria unificada; el ejemplo medido es un M5 Max de 40 núcleos GPU. No es compatible con GPUs NVIDIA ni con CUDA.
- GPU de consumo: cabe en Mac con 128 GB de memoria unificada; no se documenta viabilidad en configuraciones de 64 GB o inferiores.
- Motor de despliegue: exclusivamente Qwegn v0.14.0 o superior (recomendado v0.52.0+), runtime en Swift y Metal 4. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill de 839,6 tok/s a 4,6K, TTFT en caliente de 9 ms, decodificación de 41,68 tok/s en serie y 55,6 tok/s con especulación exacta; estabilidad sostenida de 21 minutos con mejora del 5,7 % (49,2 a 52,0 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash SHVQ (este pack) | 321,32 B totales / ~18 B activos | 202.752 nativos; 1M en UMA | MIT | QWP1 / Qwegn | 2,69 bpw, 100,63 GiB, solo Apple Silicon |
| zai-org/GLM-5.3-Flash (original) | 321,32 B totales / ~18 B activos | 202.752 nativos | no disponible en esta ficha | no disponible | Modelo base sin cuantizar; el pack referencia el commit 46a050b |
| HQ4_G32 + HQ3_G64 (referencia del autor) | 321,32 B totales | no disponible | no disponible | no disponible | 134,37 GiB, 33,74 GiB más que este pack; no cabe con KV de 1M en 128 GB |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento entre el pack cuantizado y el original.

## Limitaciones y advertencias
- El pack solo carga en el motor Qwegn; no es utilizable con safetensors, GGUF, MLX, vLLM, llama.cpp ni otras herramientas estándar.
- Requiere Apple Silicon con 128 GB de memoria unificada para la residencia completa; en configuraciones menores no se documenta su funcionamiento.
- La cuantización a 2,69 bits por parámetro implica pérdida de precisión frente al modelo original; el autor reporta 99,23 % de fidelidad del motor, pero no se han publicado evaluaciones independientes.
- Los benchmarks (Code-100, Core-10, agentic) son mediciones del autor con el motor Qwegn y no del modelo base; no deben interpretarse como rendimiento del GLM-5.3-Flash original.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni cobertura de idiomas; la etiqueta de idiomas figura como no disponible.
- La licencia MIT del pack no aclara las condiciones del modelo base zai-org/GLM-5.3-Flash, cuya licencia no se detalla en la información disponible; conviene verificar los términos del modelo original antes de un uso comercial.
- El repositorio tiene 51 descargas y 0 likes, con creación en noviembre de 2026; es un artefacto reciente y con poca validación comunitaria.
- El uso de temperatura 0 y kv-mode q4 en las mediciones puede no reflejar el rendimiento en configuraciones de producción con muestreo y KV de mayor precisión.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/qwegnai/GLM-5.3-Flash-shvq4g32-shvq2g64-shvq3g64
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Paper SHVQ: https://arxiv.org/abs/2611.09501
