# Praha-Labs/Loom-MOE-2B-GRPO-P2R2

## Resumen

Loom-MOE-2B-GRPO-P2R2 es un checkpoint intermedio de un experimento de investigación desarrollado por Praha-Labs. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) obtenido mediante "upcycling" del modelo Qwen3.5-2B, es decir, partiendo de un transformer denso de 2B parámetros y transformándolo en una arquitectura de mezcla de expertos. El checkpoint corresponde a la fase 5b del entrenamiento con GRPO (Group Relative Policy Optimization), concretamente a la ronda 2 de la fase 2, y se describe explícitamente como el "mejor modelo previo" antes del checkpoint final (s5_final).

El modelo cuenta con 2.732.483.008 parámetros totales según los pesos en safetensors, y se distribuye en formato compatible con el plugin de vLLM para arquitecturas Loom. El repositorio ocupa 10,9 GB, lo que sugiere que los pesos se almacenan en precisión completa o en un formato de exportación que no aplica cuantización agresiva.

La relevancia de esta ficha es limitada en términos de uso en producción: se trata de un artefacto de investigación privado, con licencia "other" no detallada, sin model card técnica completa, sin benchmarks publicados y sin idiomas declarados. Su interés principal es documental, para investigadores que sigan el linaje de experimentos Loom-MOE de Praha-Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) por upcycling de Qwen3.5-2B; tag `qwen3_5_text` |
| Parametros totales | 2.732.483.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 10,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (exportado con `serve/export_hf.py`, formato plugin vLLM Loom) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de aproximadamente 2B parámetros, y se transforma en una arquitectura MoE mediante una técnica de upcycling: se replican determinadas capas o módulos feed-forward en múltiples expertos y se introduce un mecanismo de routing que selecciona los expertos por token. La model card menciona explícitamente un parámetro `route_scale` guardado junto al `state_dict`, lo que confirma la presencia de un router con escala ajustable. El identificador "arm A dl2" sugiere una variante concreta dentro de un barrido experimental (brazo A, profundidad de capas 2 o similar), aunque no se detalla su significado.

El entrenamiento se realizó en fases, y este checkpoint corresponde a la fase 5b con GRPO, ronda 2 de la fase 2. GRPO es un algoritmo de optimización por refuerzo sin crítico que estima la ventaja relativa dentro de grupos de respuestas, popularizado por DeepSeek. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas previas de SFT o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El checkpoint se exportó desde `ckpt/grpo_p2_r2.pt` mediante un script propio (`serve/export_hf.py`) al formato esperado por el plugin de vLLM de Loom.

## Capacidades

- Generación de texto autoregresiva: capacidad base heredada de Qwen3.5-2B, aunque no se documentan evaluaciones específicas tras el upcycling y el entrenamiento con GRPO.
- Razonamiento y respuesta a instrucciones: el entrenamiento con GRPO sugiere optimización orientada a preferencias o recompensas, pero no se detalla la tarea objetivo.
- Código y matemáticas: no disponible; no hay evidencia publicada de rendimiento en estas áreas.
- Tool calling / function calling: no disponible; no se menciona soporte explícito.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking o etiquetas think: no disponible; la model card no las menciona.
- Visión o audio: no disponible; el tag `qwen3_5_text` indica que es un modelo solo de texto.

## Casos de uso

- Investigación sobre upcycling de MoE: el modelo sirve como punto de comparación para estudiar cómo evoluciona un transformer denso de 2B al convertirse en MoE y entrenarse con GRPO; útil en laboratorios que replican pipelines similares.
- Estudio de dinámica de entrenamiento por fases: al ser un checkpoint intermedio ("previous best before s5_final"), permite analizar la curva de mejora entre rondas de GRPO y validar si la fase 2 aporta ganancias frente a la fase 1.
- Reproducción de experimentos Loom: investigadores que sigan la línea Loom-MOE pueden cargar este checkpoint con el plugin de vLLM y comparar su comportamiento frente a otros brazos del mismo barrido.
- Evaluación de robustez de routers MoE: al disponer de `route_scale` y de un export específico, se puede instrumentar el routing por token para estudiar colapso de expertos o desbalance de carga.
- Base para fine-tuning posterior: aunque no hay garantías de calidad, el checkpoint puede servir como inicialización para experimentos de ajuste con RL en dominios concretos, siempre que la licencia lo permita.
- Docencia y divulgación: útil como ejemplo real de artefacto intermedio de un pipeline de RL aplicado a MoE, con estructura de repositorio y scripts de exportación visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,73B parámetros totales, en fp16 se requieren aproximadamente 5,5 GB solo para pesos; en fp8 unos 2,7 GB; en int4 unos 1,4 GB. El repo de 10,9 GB sugiere que los pesos publicados no están cuantizados y podrían incluir estados adicionales.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100 40 GB son suficientes; para despliegues con lotes grandes, A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB si se cuantiza a int4 o int8; en fp16 requiere 8-12 GB, por lo que una RTX 3060 de 12 GB o superior es viable.
- Opciones de despliegue: el export está pensado para el plugin de vLLM de Loom; llama.cpp y Ollama no están confirmados para la arquitectura MoE upcycled. TGI no está documentado para este formato.
- Latencia y throughput estimados: no disponibles; dependen del número de expertos activos y del patrón de routing, que no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loom-MOE-2B-GRPO-P2R2 | 2,73B (MoE) | no disponible | other | HF (0 descargas) | Checkpoint intermedio de investigación |
| Qwen3.5-2B (modelo base) | ~2B (denso) | no disponible | según Qwen | Amplia | Base del upcycling; arquitectura densa |
| Modelos MoE pequeños tipo Qwen-MoE o DeepSeek-MoE | variable | variable | variable | Amplia | No directamente comparables sin datos de benchmarks |

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. Cualquier comparación de calidad sería especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento equiparable al modelo base Qwen3.5-2B.
- Checkpoint intermedio: la propia model card lo describe como "previous best before s5_final", lo que implica que existe una versión posterior presumiblemente mejor; usar este checkpoint en producción no está justificado.
- Licencia "other" sin texto: no se detallan términos de uso comercial, redistribución ni atribución; es imprescindible contactar con Praha-Labs antes de cualquier uso más allá de investigación.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe ni calidad en castellano.
- Riesgo de alucinación: inherente a modelos de lenguaje de este tamaño y sin datos de alineación publicados; el entrenamiento con GRPO no garantiza reducción de alucinaciones sin evaluación.
- Posible inestabilidad del router MoE: los upcyclings de MoE pueden sufrir colapso de expertos o desbalance de carga; no se documenta ninguna mitigación.
- Formato de despliegue restringido: el export está acoplado al plugin de vLLM de Loom; la compatibilidad con otras herramientas no está verificada.
- Repositorio con 0 descargas y 0 likes: no hay comunidad que haya validado el artefacto, lo que aumenta el riesgo de errores no detectados.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-GRPO-P2R2
- Repositorio de código o paper: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
