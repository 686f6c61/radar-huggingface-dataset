# qwegnai/SenseNova-Loop-9B-hq4g32

## Resumen

SenseNova-Loop-9B-hq4g32 es un paquete de pesos cuantizados del modelo multimodal SenseNova-Loop-9B de SenseNova, publicado por el usuario qwegnai. No se trata de un modelo nuevo, sino de una conversión del modelo base a un formato propietario denominado QWP1, diseñado exclusivamente para el motor de inferencia Qwegn (v0.27.0 o superior), un runtime en Swift 6.2 y Metal 4 orientado a Apple Silicon. El paquete ocupa 7,38 GiB en disco y combina cuantización Hadamard por bloques HQ4_G32 con planos de estado en F32 para los mecanismos mHC y Gated-DeltaNet.

El modelo base emplea una arquitectura de transformer con bucles (looped transformer) de 32 capas físicas que iteran dos veces sobre las capas 4 a 28, lo que da lugar a 56 capas efectivas. Incorpora atención dispersa latente (Latent Sparse Attention), un módulo de visión ViT de 27 capas y un vocabulario de 248.320 tokens. El contexto nativo es de 524.288 tokens, ampliable a 1.048.576 mediante YaRN.

Su relevancia radica en que demuestra que es posible ejecutar un modelo multimodal de 9.412 millones de parámetros con contexto de hasta un millón de tokens en un Mac con memoria unificada de 128 GB, con velocidades de decodificación superiores a 150 tok/s en modo especulativo y una fidelidad del 98,89% respecto al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (`sensenova_loop` / `qwen3_5_text`): 32 capas físicas con bucle sobre capas 4-28 (2 iteraciones, 56 capas efectivas); 42 capas GDN + 14 capas GQA (16Q/4KV, head_dim 256, partial_rotary_factor 0.25); mHC de 2 flujos con Sinkhorn-20; ViT de 27 capas con 2.304 pos embeds |
| Parametros totales | 9.412.963.952 (9,41 B) en 857 tensores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens nativo (YaRN factor 2.0 desde 262.144, rope_theta 10.000.000); cualificado hasta 1.048.576 tokens |
| Tipos de cuantizacion | HQ4_G32 (Hadamard block quantization, 84,31% de parámetros), BF16 y F32 preservados (15,69%); 6,73 bits por parámetro en disco; KV cache en q4 o f16; sidecar SHVQ4 para LSA |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn, `model.qwp`) + sidecar `model.qlsa`; no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B utiliza una arquitectura de transformer con bucles en la que 32 capas físicas ejecutan dos iteraciones sobre el bloque de capas 4 a 28, generando 56 capas efectivas. De estas, 42 son capas Gated-DeltaNet (GDN) y 14 son capas de atención GQA con 16 cabezas de consulta y 4 de clave-valor, dimensión de cabeza 256 y un factor de rotación parcial de 0,25. El mecanismo mHC (multi-hyper-connection) de 2 flujos con Sinkhorn-20 opera sobre planos en F32 preservados sin cuantizar. La Latent Sparse Attention (LSA) se implementa mediante un sidecar SHVQ4 con proyección SVD para las 14 pasadas de atención con bucle. El componente de visión es un ViT de 27 capas con 2.304 pos embeds.

La cuantización HQ4_G32 aplica cuantización Hadamard por bloques a 249 tensores (proyecciones de atención, GDN, MLP gate/up/down y lm_head), que representan el 84,31% de los parámetros. Los 608 tensores restantes (embeddings de tokens, torre de visión, normas 1D y planos F32 de mHC y GDN) se mantienen en BF16 o F32. El resultado son 6,73 bits por parámetro en disco. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante la torre ViT de 27 capas.
- Razonamiento con modo thinking (etiquetas think), evaluado con 10/12 en Core-12.
- Generación de código: 92% en HumanEval (23/25) y 36/50 en Code-50.
- Capacidades agénticas: 6/8 en pruebas de agentic.
- Contexto largo con recuperación de agujas: 3/3 en 16K y 64K, y operación cualificada hasta 1M de tokens.
- Decodificación especulativa sin pesos adicionales mediante `.ngram` con profundidad 5 (5,49 tokens por paso).
- Soporte de caché de prefijos con reutilización (18 ms en caliente, 46,1× de aceleración).
- Concurrencia HTTP con 4 flujos simultáneos (152,96 tok/s agregados, 3,02× respecto a serial).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 524K tokens nativos (1M con YaRN), lo que permite mantener historiales extensos de interacción sin truncamiento. Su soporte bilingüe inglés-chino lo hace adecuado para mercados asiáticos.
- Análisis de documentos largos con imágenes: la combinación de torre ViT y contexto de 524K tokens permite procesar informes extensos con figuras, tablas o capturas intercaladas, manteniendo coherencia global gracias a la recuperación verificada de 3/3 agujas a 64K.
- Generación de código en producción: con un 92% en HumanEval y capacidades agénticas (6/8), el modelo puede integrarse en pipelines de asistencia a la programación, revisión de código y edición automática, ejecutándose localmente en Apple Silicon sin depender de la nube.
- Asistente de razonamiento en local para desarrolladores: el modo thinking (10/12 en Core-12) y la decodificación especulativa de 165,7 tok/s permiten usar el modelo como asistente interactivo en un Mac con 128 GB de memoria unificada.
- Procesamiento por lotes de conversaciones concurrentes: con 4 flujos HTTP simultáneos a 152,96 tok/s agregados, es viable servir varias sesiones de chat en un único equipo Apple Silicon para equipos pequeños.
- Recuperación de información en corpus extensos: la ventana de 1M tokens cualificada y la caché de prefijos de 18 ms permiten indexar y consultar grandes volúmenes documentales con baja latencia en consultas repetidas sobre el mismo prefijo.
- Prototipado de agentes multimodales: las capacidades agénticas y el soporte de imagen-texto permiten construir agentes que interpretan capturas de pantalla o diagramas y ejecutan pasos multi-etapa, todo en local.

## Benchmarks y rendimiento

Datos medidos en un Apple M5 Max (18 núcleos CPU, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM) con `--kv-mode q4 --lsa-mode auto --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill CLI (512 / 4K / 16K / 64K / 10,4K servidor) | 1.906,3 / 2.044,9 / 1.943,5 / 1.763,2 / 1.650,3 tok/s |
| TTFT con caché de prefijos (frío / caliente / cacheado) | 108 ms / 830 ms → 18 ms (46,1×) |
| Decodificación mono-flujo (serve / CLI @512 / CLI code_edit .ngram d=5) | 58,4 / 72,25 / 98,07 tok/s |
| Decodificación especulativa (.ngram d=5) | 165,7 tok/s (5,49 tok/paso) |
| 4 flujos HTTP concurrentes (/v1/chat/completions) | 152,96 tok/s agregados (3,02× vs serial) |
| Fidelidad respecto a BF16 | 0,0236 nats KLD / 100,0% top-1 / 98,89% fidelidad |
| Conformidad API (llmprobe) | 211/211 (100%) |
| HumanEval | 23/25 (92%) |
| Code-50 | 36/50 |
| Core-12 thinking | 10/12 |
| Capability | 80,6% |
| Agentic | 6/8 |
| Recuperación 3-agujas @16K / @64K | 3/3 (75,74 tok/s, 8,16 GiB) / 3/3 (71,45 tok/s, 8,15 GiB) |
| Contexto 524K / 1M YaRN | 49,29 tok/s (14,27 GiB) / 49,35 tok/s (22,42 GiB) |

## Requisitos de hardware

- VRAM estimada: 4,66 GiB de pesos GPU en el tronco; 4,87 GiB de RSS en servidor sin visión (`--no-load-vision`) y 6,58 GiB con visión (`--load-vision`). El conjunto de trabajo planificado es de 5,13 GiB a 4K con KV q4 y 7,10 GiB a 64K con KV f16.
- GPU recomendadas: Apple Silicon con Metal 4. Las mediciones se realizaron en un Apple M5 Max con 128 GB de memoria unificada; el requisito mínimo de memoria no está especificado, pero el conjunto de trabajo a 4K es de 5,13 GiB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el paquete completo ocupa 7,38 GiB en disco y el conjunto de trabajo a 4K es de 5,13 GiB).
- Opciones de despliegue: exclusivamente Qwegn v0.27.0 o superior (CLI y servidor `qwg serve` con API compatible con `/v1/chat/completions`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX, ya que usa el contenedor propietario QWP1.
- Latencia y throughput: prefill de 2.044,9 tok/s a 4K, decodificación de 58,4 tok/s en servidor mono-flujo, 165,7 tok/s con decodificación especulativa, 152,96 tok/s agregados con 4 flujos concurrentes y TTFT de 18 ms con caché de prefijos en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-hq4g32 (este) | 9,41 B | 524K nativo / 1M YaRN | Apache 2.0 | QWP1 (solo Qwegn) | Hugging Face, 20 descargas |
| SenseNova-Loop-9B (base) | 9,41 B | 524K nativo / 1M YaRN | Apache 2.0 | No disponible en la información | Hugging Face (sensenova/SenseNova-Loop-9B) |
| Alternativas de ~9B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación directa más relevante es con el modelo base SenseNova-Loop-9B, del cual este paquete es una cuantización: la fidelidad medida respecto a BF16 es del 98,89% con 0,0236 nats de KLD y 100% de coincidencia top-1.

## Limitaciones y advertencias

- El paquete solo carga en Qwegn v0.27.0 o superior; no es compatible con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama. Esto limita su uso a entornos Apple Silicon con ese runtime concreto.
- Los idiomas soportados son únicamente inglés y chino; no hay soporte declarado para español ni otros idiomas.
- El modelo base es de 9,41 B de parámetros; aunque la cuantización reduce el tamaño a 6,73 bits por parámetro, la fidelidad respecto a BF16 es del 98,89%, no del 100%, por lo que puede haber degradación en tareas sensibles a la precisión numérica.
- El riesgo de alucinación es inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de tasas de alucinación en la información disponible.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre la composición de su dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario QWP1 y la dependencia de Qwegn pueden introducir restricciones prácticas de despliegue.
- El rendimiento medido corresponde a un Apple M5 Max con 128 GB; en equipos con menos memoria o GPU de generaciones anteriores las cifras pueden ser sustancialmente inferiores.
- El contexto de 1M tokens requiere 22,42 GiB de memoria y reduce el throughput a 49,35 tok/s, frente a los 2.044,9 tok/s de prefill a 4K.
- No se han publicado datos de entrenamiento (tokens, dataset, RLHF/DPO) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/SenseNova-Loop-9B-hq4g32
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Motor Qwegn: https://github.com/qwegnai/qwegn
