# redcastleproducts/crosslabel

## Resumen

RedCastle Crosslabel (Phase 1) es un modelo de clasificación de tokens para detección de alucinaciones a nivel de personaje en respuestas generadas por LLM dentro de pipelines RAG. Lo desarrolla Red Castle y se publica bajo licencia Apache 2.0, con dos checkpoints (`general/` y `summary/`) construidos sobre el encoder `jhu-clsp/ettin-encoder-400m` de JHU CLSP. Su función es señalar los fragmentos de una respuesta que no están respaldados por las fuentes proporcionadas, devolviendo offsets en puntos de código Unicode, UTF-16 y UTF-8.

La relevancia actual del modelo reside en que ofrece una alternativa ligera y ejecutable en CPU a los verificadores basados en LLM: con ~400M de parámetros y un máximo de 4.096 tokens por ejemplo, se integra como paso de post-procesado en sistemas RAG sin añadir latencia de un segundo modelo generativo. En el conjunto de test oficial de RAGTruth (2.700 respuestas) reporta un F1 de ejemplo alucinado de 78,76 y un F1 de span a nivel de carácter de 59,24, valores muy próximos a LettuceDetect-large (79,22 y 58,93 respectivamente).

El modelo es una fina capa de ajuste sobre un encoder existente, no un modelo generativo: no produce texto ni razona, únicamente etiqueta tokens. Está orientado a inglés y a tareas de QA, data-to-text y resumen, con un umbral de decisión por defecto de 0,30.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `jhu-clsp/ettin-encoder-400m`) con cabeza de token classification |
| Parametros totales | ~400M (según el modelo base; no se detalla el recuento exacto del checkpoint ajustado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens máximo por ejemplo |
| Tipos de cuantizacion | No disponible (pesos en fp16/safetensors; el autor indica ejecución en CPU por defecto) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (código y checkpoints); backbone MIT |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `tokenizer.json`, `tokenizer_config.json`) |
| Tamano del repo | 3,2 GB (dos checkpoints de ~1,48 GB cada uno) |
| Pipeline | token-classification |
| Tarea | Detección de alucinaciones / grounding textual en RAG |
| Umbral por defecto | 0,30 |

## Arquitectura y entrenamiento

Crosslabel se construye mediante fine-tuning del encoder `jhu-clsp/ettin-encoder-400m` (MIT) para una tarea de etiquetado de tokens a nivel de carácter: dado un par (fuentes, respuesta), el modelo predice qué tokens de la respuesta no están soportados por las fuentes. La salida se convierte en spans con offsets en tres unidades (puntos de código Unicode, UTF-16 y UTF-8), todos ellos semiabiertos, lo que facilita la integración con Python (`str`) y JavaScript (`String.slice`).

El método sigue el protocolo de LettuceDetect (Kovács & Recski, 2025, MIT), y la evaluación se realiza sobre el conjunto de test oficial de RAGTruth (Niu et al., ACL 2024) con el mismo protocolo de F1 a nivel de ejemplo y de span de carácter. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un modelo de clasificación, no se aplican técnicas de alineación generativa. Existen dos checkpoints especializados: `general/` para QA, data-to-text y tareas desconocidas, y `summary/` para resúmenes.

## Capacidades

- Detección de alucinaciones a nivel de token y de span de carácter en respuestas de LLM condicionadas a fuentes.
- Soporte de tres tareas: QA, data-to-text y resumen (checkpoint `summary/`).
- Salida con offsets en puntos de código Unicode, UTF-16 y UTF-8, con campo `offset_unit` en el JSON de detección.
- Ejecución en CPU por defecto, con longitud máxima de 4.096 tokens y umbral configurable (0,30 por defecto).
- Integración mediante CLI (`crosslabel detect`), paquete Python instalable (`pip install -e ".[detect]"`) y descarga vía `hf download`.
- Companion tool `crosslabel-graph-check` para ejecutar Crosslabel junto a una lectura de Microsoft Graph y un resumen de LLM, escribiendo un registro lateral sin modificar el resumen.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni capacidades multimodales.

## Casos de uso

- Verificación de respuestas en pipelines RAG: tras generar una respuesta con un LLM, se pasa el par (documentos recuperados, respuesta) a Crosslabel para marcar los fragmentos no soportados y decidir si se reinyecta contexto o se rechaza la respuesta.
- Auditoría de resúmenes automáticos: el checkpoint `summary/` permite señalar frases de un resumen que no aparecen respaldadas por el documento original, útil en flujos de generación de actas o informes.
- Generación data-to-text con control de fidelidad: en sistemas que convierten tablas o registros en texto, Crosslabel identifica afirmaciones introducidas por el generador que no están en los datos de entrada.
- Integración en herramientas empresariales: el companion `crosslabel-graph-check` ejecuta Crosslabel junto a una lectura de Microsoft Graph y un resumen de LLM, registrando las detecciones para revisión posterior sin alterar el resumen.
- Filtrado previo en pipelines de evaluación de LLM: uso como señal automática para marcar respuestas sospechosas antes de una revisión humana, aprovechando su ejecución en CPU y su bajo coste frente a un verificador basado en LLM.
- Monitorización en producción de asistentes conversacionales: al ejecutarse en CPU con 4.096 tokens de contexto, puede desplegarse como microservicio junto al orquestador RAG para puntuar cada respuesta en tiempo real.
- Investigación en detección de alucinaciones: como baseline reproducible sobre RAGTruth con protocolo LettuceDetect, útil para comparar métodos de grounding textual.

## Benchmarks y rendimiento

Evaluación oficial sobre RAGTruth test (2.700 respuestas), NVIDIA A100 fp16, protocolo de F1 a nivel de ejemplo y de span de carácter de LettuceDetect:

| Modelo | F1 ejemplo alucinado | F1 span de carácter |
|---|---:|---:|
| RedCastle Crosslabel | 78,76 | 59,24 |
| LettuceDetect-large (publicado) | 79,22 | 58,93 |

No se han publicado en la información disponible resultados adicionales sobre otros conjuntos (por ejemplo, MMLU, HumanEval o GSM8K), que no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica ejecución en CPU por defecto con checkpoints de ~1,48 GB en fp16, lo que sugiere un requisito de memoria del orden de 2-3 GB para inferencia.
- GPU recomendadas: no se especifican; la evaluación se realizó en NVIDIA A100 en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con ≥4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: CLI `crosslabel detect`, paquete Python (`pip install -e ".[detect]"`), descarga con `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 ejemplo (RAGTruth) | F1 span (RAGTruth) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RedCastle Crosslabel | ~400M (backbone Ettin-400m) | 4.096 tokens | 78,76 | 59,24 | Apache 2.0 | Hugging Face + GitHub |
| LettuceDetect-large | No disponible en la información | No disponible | 79,22 | 58,93 | MIT (método) | Repositorio KRLabsOrg |
| LettuceDetect (otros tamaños) | No disponible en la información | No disponible | No disponible | No disponible | MIT (método) | Repositorio KRLabsOrg |

Crosslabel se posiciona como una implementación sobre backbone Ettin-400m con rendimiento prácticamente equivalente a LettuceDetect-large en el benchmark RAGTruth, con la ventaja de ejecutarse en CPU y publicarse bajo Apache 2.0.

## Limitaciones y advertencias

- No es un verificador de hechos: solo compara la respuesta con las fuentes suministradas; no consulta conocimiento externo.
- Comprueba grounding textual cercano, no aritmética ni inferencia multi-paso.
- No es token-perfect: los spans pueden incluir palabras vecinas sí soportadas o falsos positivos borderline cerca del umbral de 0,30.
- No debe usarse como único control en ámbitos médicos, legales, financieros u otros críticos para la seguridad.
- Soporte únicamente en inglés; no hay datos de rendimiento en otros idiomas.
- Es un modelo de clasificación: no genera texto, no razona y no soporta tool calling ni agentes.
- El autor no redistribuye los textos de RAGTruth, por lo que la reproducibilidad del benchmark depende de obtener el dataset por separado.
- Licencia Apache 2.0 para código y checkpoints; el backbone Ettin es MIT y el método LettuceDetect es MIT, por lo que conviene conservar las atribuciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/redcastleproducts/crosslabel
- Repositorio GitHub: https://github.com/redcastleproducts/crosslabel
- Sección de span offsets: https://github.com/redcastleproducts/crosslabel#span-offsets
- Model card general: https://github.com/redcastleproducts/crosslabel/blob/main/docs/general-model-card.md
- Model card summary: https://github.com/redcastleproducts/crosslabel/blob/main/docs/summary-model-card.md
- Companion tool: https://github.com/redcastleproducts/crosslabel-graph-check
- Backbone Ettin-400m: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Método LettuceDetect: https://github.com/KRLabsOrg/LettuceDetect
- Benchmark RAGTruth: https://github.com/ParticleMedia/RAGTruth
