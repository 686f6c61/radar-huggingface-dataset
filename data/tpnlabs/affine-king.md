# tpnlabs/affine-king

## Resumen

Affine king r000237 es un modelo de lenguaje de 9.409.813.744 parámetros (9,4B) publicado por tpnlabs como espejo no oficial del modelo coronado ("king") de la subred 120 de Bittensor, operada por Affine. No es un modelo entrenado desde cero: parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo destilado de la familia Qwen 3.5, y representa el resultado del proceso de ajuste y selección competitiva que Affine ejecuta en su subred. El repositorio incluye los pesos BF16 originales verificados por hash SHA-256 contra los publicados por Affine, además de builds GGUF comprimidos medidos por TPN Workbench.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de 9,4B con arquitectura `Qwen3_5ForConditionalGeneration` que incluye proyector de visión (el repo distribuye `mmproj-affine-king-F16.gguf`), lo que lo sitúa en la categoría de modelos multimodales ligeros. Por otro, expone un caso poco habitual: un modelo cuya licencia no está declarada por el autor original, lo que introduce incertidumbre jurídica para uso comercial pese a que el modelo base sea MIT.

Los benchmarks publicados muestran un comportamiento desigual: el modelo coronado mejora sustancialmente a su base en conjuntos de competición matemática según Affine (78,0 frente a 48,1 de media en seis conjuntos), pero rinde peor en las pruebas de TPN Workbench con límites cortos de generación (MATH-500, GPQA Diamond e IFEval). Esa discrepancia es un dato central para evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer denso con módulo de visión) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF: Q8_0, Q5_0, Q4_0, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no declarada por Affine (`license: other`, `license_name: not-stated`); el modelo base es MIT |
| Formato de pesos | safetensors (BF16, 4 shards) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer denso de 9,4B parámetros con cabecera condicional de generación que, según los artefactos del repositorio (proyector `mmproj-affine-king-F16.gguf`), incorpora capacidad de visión. Los pesos se distribuyen en cuatro archivos safetensors en BF16 con un total de 18,8 GB, cuyos hashes SHA-256 coinciden con los que Affine publica en `read_links.json` para el head `3ffb5e3b56a39f390b3f150198735ff0110b7ce5cf051ac9de48b2f67cdf88a8`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF o DPO en la información proporcionada. Lo que sí se documenta es el origen: el modelo parte de MiMo-V2.6-Distill-Qwen-9B, un destilado de Qwen 3.5, y ha pasado por el proceso de la subred 120 de Bittensor, que corona periódicamente un "king" tras evaluaciones competitivas. La model card indica que el modelo está entrenado para razonar de forma extensa, lo que condiciona su comportamiento bajo límites de generación cortos.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`chat template`).
- Razonamiento matemático de competición: Affine reporta una media de 78,0 en seis conjuntos de matemáticas frente a 48,1 del modelo base.
- Razonamiento de nivel avanzado tipo GPQA (preguntas de posgrado en ciencia).
- Seguimiento de instrucciones verificable (IFEval).
- Capacidad multimodal: el repositorio incluye proyector de visión en F16 para llama.cpp.
- Capacidad de razonamiento extendido (el autor indica que el modelo está "entrenado para razonar de forma extensa", lo que sugiere modo de pensamiento largo, aunque la model card no detalla etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo es adecuado para resolver problemas de competición y demostraciones paso a paso, dado el salto reportado por Affine en conjuntos de matemáticas (78,0 frente a 48,1). Se usaría con límites de generación amplios para no truncar la cadena de razonamiento.
- Tutoría técnica de nivel universitario: su rendimiento en GPQA Diamond (19,7% en la medición de TPN con 0-shot) lo sitúa como apoyo para preguntas de ciencia avanzada, siempre con verificación humana.
- Despliegue en hardware de consumo: el build Q4_K_M (5,68 GB, 7,4 GB de memoria para ejecutar) permite correr el modelo en GPU de 8 GB o en CPU con llama.cpp, útil para prototipos locales y entornos sin GPU de datacenter.
- Experimentación con modelos multimodales ligeros: gracias al proyector de visión incluido, sirve para probar pipelines de imagen-texto en local sin depender de modelos de mayor tamaño.
- Evaluación comparativa de modelos en subredes descentralizadas: útil para investigadores que estudien el efecto del ajuste competitivo de Bittensor sobre un modelo base, comparando los pesos del king con MiMo-V2.6-Distill-Qwen-9B.
- Generación de texto con instrucciones en entornos de investigación: su IFEval de 38,9% en la medición de TPN lo hace aceptable para tareas de instrucción simples, aunque no para producción exigente en seguimiento estricto de formato.
- Base para fine-tuning posterior: al ser un modelo de 9,4B con pesos safetensors limpios y verificados, es un punto de partida razonable para ajuste específico de dominio.

## Benchmarks y rendimiento

Resultados publicados por TPN Workbench (chat template activo, temperatura 0; MATH-500 4-shot con 1.024 tokens nuevos, IFEval 0-shot con 1.280, GPQA Diamond 0-shot):

| Benchmark | Modelo base | King r000237 | Diferencia |
|---|---|---|---|
| MATH-500 | 64,8% | 61,6% | −3,2 |
| GPQA Diamond | 21,7% | 19,7% | −2,0 |
| IFEval | 52,4% | 38,9% | −13,5 |

Según Affine, en sus seis conjuntos de competición matemática el king promedia 78,0 frente a 48,1 del modelo base.

Métricas de las builds GGUF (llama.cpp b12387, 38.250 tokens, contexto 512, solo prompts de texto):

| Build | Tamaño | Reducción | KLD media | Mismo token top | Cambio de perplejidad | Memoria para ejecutar |
|---|---|---|---|---|---|---|
| Q8_0 | 10,45 GB | 44% | 0,0042 | 98,1% | +0,04% | 12,7 GB |
| Q5_0 | 6,93 GB | 63% | 0,0453 | 92,9% | +7,49% | 8,8 GB |
| Q4_0 | 6,07 GB | 68% | 0,112 | 87,8% | +10,08% | 7,9 GB |
| Q4_K_M | 5,68 GB | 70% | 0,0453 | 92,2% | −3,66% | 7,4 GB |
| IQ4_XS | 5,26 GB | 72% | 0,0495 | 91,7% | +1,89% | 7,0 GB |
| Q3_K_M | 4,68 GB | 75% | 0,151 | 85,8% | +10,21% | 6,3 GB |
| Q2_K | 3,92 GB | 79% | 0,327 | 78,1% | +5,40% | 5,5 GB |

Según TPN, esta arquitectura no es invariante a batch en su banco de pruebas, por lo que las puntuaciones pueden variar ligeramente entre ejecuciones.

## Requisitos de hardware

- VRAM para BF16: los pesos ocupan 18,8 GB, por lo que se necesita una GPU con al menos 24 GB (RTX 3090, RTX 4090, A10G, L40S) para inferencia holgada.
- VRAM para Q8_0: 12,7 GB de memoria para ejecutar; encaja en RTX 4080/4090, A10G y similares.
- VRAM para Q4_K_M (recomendada): 7,4 GB; cabe en GPUs de 8 GB como RTX 3060 Ti, RTX 4060 Ti o RTX 3070.
- VRAM para Q2_K: 5,5 GB; viable en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (builds GGUF verificadas con b12387), y por la arquitectura Qwen 3.5 debería ser compatible con vLLM y TGI, aunque no se documenta explícitamente. Para los pesos BF16, transformers es la vía directa.
- Latencia y throughput: no medidos por el autor para las builds GGUF; no disponible.
- Builds MLX: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affine king r000237 | 9,4B | no disponible | MATH-500 61,6%; IFEval 38,9% (TPN) | no declarada | Hugging Face (espejo) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9,4B | no disponible | MATH-500 64,8%; IFEval 52,4% (TPN) | MIT | Hugging Face |
| Qwen 3.5 9B (familia de referencia) | ~9B | no disponible | no disponible en esta información | no disponible | no disponible |

Los datos disponibles solo permiten comparar el king con su propio modelo base. La comparación con otros modelos de la familia Qwen 3.5 no está soportada por la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: Affine no publica licencia para los pesos coronados. El modelo base es MIT, pero el ajuste posterior queda en un limbo jurídico que desaconseja su uso comercial sin asesoramiento legal.
- Degradación frente al base en benchmarks estándar: pierde 3,2 puntos en MATH-500, 2,0 en GPQA Diamond y 13,5 en IFEval respecto al modelo de partida en las mediciones de TPN.
- Sensibilidad al límite de generación: el modelo está entrenado para razonar de forma extensa; con topes cortos (1.024-1.280 tokens) se truncan cadenas de razonamiento y los resultados empeoran notablemente.
- Falta de invariancia a batch: las puntuaciones pueden variar entre ejecuciones, lo que complica la reproducibilidad exacta.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en dominios factuales.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá del inglés.
- Longitud de contexto no documentada: limita la planificación de cargas con documentos largos.
- Espejo no oficial: el repositorio no está afiliado a Affine; la integridad depende de la verificación de hashes SHA-256 publicados.
- Builds GGUF sin benchmarks de tarea ni velocidad de generación medidos.
- Sin soporte MLX documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tpnlabs/affine-king
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Affine (subred 120 de Bittensor): https://affine.io
- Hashes de referencia de Affine: https://affine.io/public/read_links.json
- Informe de benchmarks del king: https://bench.trueperformancenetwork.com/r/FHmv6CiR-iXtmIaNv4FpOg
- Informe de benchmarks del modelo base: https://bench.trueperformancenetwork.com/r/Mmbd19CiAASu2XnvYE5jFw
- Informe completo de las builds GGUF: https://bench.trueperformancenetwork.com/r/hWU2sA2XloRsMsRBA3tSYw
