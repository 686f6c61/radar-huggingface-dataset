# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo multimodal de tipo imagen-texto a texto, orientado a agentes y uso de herramientas, desarrollado por Kirill Smolnikov (CapyAgent) con prioridad para el idioma ruso. Forma parte de la familia Ameli, que incluye variantes de 2B, 4B, E4B Omni, 9B, 27B, 35B-A3B MoE y Decision-0.6B, todas bajo licencia Apache-2.0. El modelo está pensado para despliegue en el borde (edge), con un tamaño de pesos completo de 4.326.350.848 parámetros.

La versión distribuida en este repositorio es la cuantización GGUF `v1.0.1-soup`, un merge de pesos de las versiones v0.8 y v1.0 que, según el autor, supera a ambos progenitores en la mayoría de métricas. El modelo incorpora soporte de visión mediante un proyector multimodal (mmproj) y conserva MTP nativo (multi-token prediction). Su relevancia actual radica en combinar capacidades agénticas (selección de herramientas, recuperación de errores, seguridad sin herramienta), visión y matemáticas en ruso e inglés dentro de un presupuesto de 2,69-4,61 GB, apto para portátiles y hardware de consumo.

El repositorio acumula 3.263 descargas y un tamaño total de 37,5 GB, e incluye tres cuantizaciones principales (Q4_K_M, Q8_0 e IQ4_XS) más los proyectores de visión en Q8_0 y BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto a texto con MTP nativo) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,88 GB), Q8_0 (4,61 GB), IQ4_XS (2,69 GB) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores mmproj en Q8_0 (367 MB) y BF16 (676 MB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (tipo de transformer, número de capas, dimensión de atención) ni sobre el volumen o composición de los datos de entrenamiento. La model card indica que el modelo es multimodal (pipeline `image-text-to-text`), con visión gestionada mediante un proyector `mmproj` separado, y que conserva MTP nativo (multi-token prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia.

La versión `v1.0.1-soup` se obtiene mediante un merge exacto de pesos de la forma `v0.8 + 0.75 * (v1.0 - v0.8)`, con `lora_alpha` ajustado de 32,0 a 24,0 y MTP nativo preservado. Según el autor, este merge supera a ambos modelos progenitores en la mayoría de las métricas y sitúa al 4B en un 79/80 (98,8 %) en la prueba Agent80, a la altura del modelo 35B-A3B. No se menciona el uso de RLHF, DPO ni datos de composición del dataset.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento matemático (GSM8K, MATH-500, MGSM en ruso).
- Generación de código (HumanEval+, MBPP+).
- Capacidades de visión: entrada de imágenes mediante proyector multimodal (5/5 en la prueba de visión del autor).
- Soporte de tool calling / function calling (evaluado con BFCL v3 Non-Live).
- Comportamiento agéntico: selección de herramientas, seguridad sin herramienta, recuperación de errores y ejecución en sandbox (Agent80).
- MTP nativo (multi-token prediction) para aceleración de decodificación.
- Seguimiento de instrucciones (IFEval, IFBench).
- Pensamiento multi-paso orientado a agentes.

## Casos de uso

- Asistente de agentes en el borde: el modelo puede ejecutarse en portátiles y dispositivos con 2,69-4,61 GB de cuantización, gestionando selección de herramientas y recuperación de errores en flujos agénticos con MTP nativo para reducir latencia.
- Atención al cliente en ruso: conversaciones multi-turno en ruso e inglés con soporte de tool calling para consultar sistemas internos, con la ventaja de un modelo pequeño desplegable en infraestructura modesta.
- Automatización de tareas con imágenes: clasificación y descripción de imágenes mediante el proyector mmproj (367 MB en Q8_0), útil en pipelines de inspección visual o extracción de información de capturas.
- Generación de código en producción: HumanEval+ 72,0 % y MBPP+ 67,5 % permiten integrarlo en asistentes de código o pipelines de CI/CD para sugerencias y corrección automática.
- Resolución de problemas matemáticos en ruso: MGSM-ru 75,6 % lo hace adecuado para tutores o validadores de ejercicios en ruso.
- Enrutamiento de llamadas a funciones: BFCL v3 Non-Live con 78,3 % Macro y 80,08 % Micro lo sitúa como candidato para capas de function calling en aplicaciones con presupuesto de memoria reducido.
- Ejecución segura de acciones en sandbox: la prueba Agent80 (19/20 en sandbox_exec) sugiere uso en agentes que ejecutan comandos o scripts con controles de seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor para `Ameli-4B-v1.0.1-Q4_K_M` (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt Strict (%) | 73,01 |
| IFEval | Inst Strict (%) | 79,38 |
| IFBench | Prompt Strict (%) | 22,33 |
| IFBench | Inst Strict (%) | 22,97 |
| MATH-500 | Accuracy (%) | 54,8 |
| GSM8K | Accuracy (%) | 86,5 |
| MGSM (ru) | Russian Math Accuracy (%) | 75,6 |
| HumanEval+ | pass@1 base (%) | 78,7 |
| HumanEval+ | pass@1 plus (%) | 72,0 |
| MBPP+ | pass@1 base (%) | 78,6 |
| MBPP+ | pass@1 plus (%) | 67,5 |
| BFCL v3 Non-Live | Macro accuracy (%) | 78,3 |
| BFCL v3 Non-Live | Micro accuracy (%) | 80,08 |

El autor reporta además una media de 68,48 % en 8 benchmarks públicos para Q4_K_M (+2,57 p.p. frente a v0.8 y +1,34 p.p. frente a v1.0), y resultados internos Agent80 de 79/80 (98,8 %) en Q4_K_M, 78/80 (97,5 %) en Q8_0 y 76/80 (95,0 %) en IQ4_XS, con Identity 20/20 y Vision 5/5 en las tres cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB (IQ4_XS), 2,9 GB (Q4_K_M) y 4,6 GB (Q8_0), más el proyector de visión (367 MB en Q8_0 o 676 MB en BF16) si se usa multimodalidad.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; IQ4_XS y Q4_K_M son las opciones para portátiles con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y otros runners compatibles con GGUF; la model card menciona `llama-cpp` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; el autor destaca la aceleración por MTP nativo sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ameli-4B (este) | 4,33B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Ameli-35B-A3B MoE | no disponible | no disponible | Apache-2.0 | misma coleccion |
| Ameli-9B / 27B | no disponible | no disponible | Apache-2.0 | misma coleccion |
| Ameli-2B | no disponible | no disponible | Apache-2.0 | misma coleccion |

No se dispone de datos de rendimiento de modelos externos comparables en la información proporcionada; el autor compara principalmente con versiones anteriores de la propia familia Ameli (v0.7, v0.8, v1.0). No se han publicado resultados frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse con cautela.
- Cobertura lingüística limitada a ruso e inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es pequeño (4B) y puede fallar en tareas de razonamiento complejo.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El uso de visión requiere cargar el proyector mmproj adicional, lo que incrementa el consumo de memoria.
- Aunque la licencia Apache-2.0 permite uso comercial, no hay garantías ni soporte oficial del autor.
- El merge `v1.0.1-soup` es una técnica experimental; puede presentar comportamientos distintos a los modelos base en dominios no evaluados.
- No se documentan sesgos conocidos ni medidas de seguridad adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Hub de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Colección Ameli (modelos multimodales agénticos en ruso): https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- GitHub: https://github.com/smolnikov-k/ameli
