# pamark/Qwythos-9B-Claude-Mythos-5-1M

## Resumen
Qwythos-9B-Claude-Mythos-5-1M es un ajuste fino completo de Qwen3.5-9B desarrollado por Empero (publicado en Hugging Face por el usuario pamark). El modelo parte de una base Qwen3.5-9B descrita por el autor como "profundamente descensurada" y se post-entrena sobre más de 500 millones de tokens de trazas de razonamiento generadas con la herramienta interna rethink. El resultado es un modelo de razonamiento de 9B parámetros con una ventana de contexto declarada de 1.048.576 tokens gracias al escalado YaRN activado por defecto.

El modelo está orientado a dominios técnicos donde los modelos alineados de forma agresiva suelen rechazar o responder con evasivas: ciberseguridad, red teaming, farmacología, biomedicina y medicina clínica. Incorpora soporte nativo de function calling según la especificación de Qwen3.5 y demuestra autocorrección mediante herramientas externas (ejecutor de Python, búsqueda web) en la evaluación publicada por el autor.

Es relevante ahora porque combina tres características poco frecuentes en la clase 9B: contexto de un millón de tokens, tool calling nativo sin envoltorios adicionales y un ajuste explícitamente descensurado. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B), fine-tune completo |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (YaRN activado por defecto; nativo 262.144) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 9.409.813.744 parametros construido sobre Qwen3.5-9B mediante un fine-tune de parametros completos (full fine-tune), no un adaptador. El autor declara un post-entrenamiento sobre mas de 500 millones de tokens de trazas de alta calidad de "Claude Mythos" y "Claude Fable", con cadenas de pensamiento generadas internamente por la herramienta rethink de Empero AI. No se detalla la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; la model card solo menciona SFT como tag.

La innovacion tecnica destacable es la extension de contexto: el modelo incorpora escalado YaRN configurado por defecto para alcanzar 1.048.576 tokens, una extension de 4x sobre la ventana nativa de 262.144 tokens de la arquitectura base. El soporte de function calling sigue la especificacion nativa de Qwen3.5, emitiendo bloques de llamada a herramientas validos sin necesidad de envoltorios adicionales.

## Capacidades
- Generacion de texto y razonamiento con cadenas de pensamiento (etiquetas think segun la convencion de Qwen3.5).
- Razonamiento matematico: mejoras declaradas de +30 puntos en gsm8k estricto y +19 en flexible frente a la base.
- Conocimiento general amplio: +34,3 puntos de MMLU medio frente a la base bajo el mismo arnes.
- Function calling nativo segun la especificacion de Qwen3.5, con emision de bloques de llamada a herramientas y parametros requeridos respetados.
- Autocorreccion con herramientas: selecciona Python para calculo y busqueda web para recuerdo factual, integrando multiples fuentes con citas.
- Razonamiento agentico multi-paso y trayectorias largas gracias a la ventana de 1M tokens.
- Capacidades especializadas en ciberseguridad (modos de hashcat, identificacion de CVE), farmacologia clinica y bioquimica.
- Capacidad multimodal declarada en los tags (image-text-to-text), aunque la model card no detalla el pipeline de vision.
- Modelo explicitamente descensurado: responde sin evasivas en dominios tecnicos sensibles.
- Multilingue limitado: solo ingles declarado.

## Casos de uso
- Razonamiento sobre repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir una base de codigo entera o multiples documentos y razonar sobre dependencias cruzadas sin fragmentacion.
- Agentes con herramientas en produccion: el function calling nativo permite integrarlo en pipelines donde el modelo decide cuando invocar un ejecutor de Python o una API de busqueda, verifica resultados y corrige sus propias respuestas.
- Analisis de seguridad y red teaming: el ajuste descensurado y el conocimiento de herramientas como hashcat o CVE lo hacen adecuado para auditorias internas, formacion en seguridad ofensiva y analisis de vulnerabilidades en entornos controlados.
- Investigacion biomedica y farmacologia: responde con sustento sobre interacciones farmacologicas, sitios de corte en peptidos y toxicologia, con capacidad de citar fuentes cuando se le da busqueda web.
- Documentacion tecnica de gran volumen: resumir y extraer conclusiones de manuales, normativas o historiales de incidencias que superan ampliamente la ventana de modelos convencionales.
- Asistencia en matemematicas y computacion cientifica: el modelo escribe y ejecuta codigo para calcular resultados numericos verificados en lugar de aproximar de memoria.
- Atencion al cliente tecnica multi-turno: conversaciones largas con historial extenso y consulta a bases de conocimiento mediante herramientas, manteniendo coherencia gracias al contexto extendido.

## Benchmarks y rendimiento
Resultados publicados por el autor con lm-evaluation-harness, backend HF, plantilla de chat aplicada, muestreo Qwen3.5 (temperature=0.6, top_p=0.95, top_k=20) y limite de 100 muestras por tarea.

| Tarea | Metrica | Base Qwen3.5-9B | Qwythos-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k | exact_match (flexible) | 0.670 | 0.860 | +0.190 |
| gsm8k | exact_match (strict) | 0.510 | 0.810 | +0.300 |
| mmlu | acc | 0.232 | 0.575 | +0.343 |
| arc_challenge | acc | 0.470 | 0.490 | +0.020 |
| arc_challenge | acc_norm | 0.400 | 0.410 | +0.010 |
| gpqa_diamond (CoT, 0-shot) | exact_match (flexible) | 0.630 | 0.580 | -0.050 |

El autor reporta tambien un maximo de 0.78 en government/politics, 0.77 en college biology y 0.74 en conceptual physics dentro del desglose por asignaturas de MMLU. En la prueba de uso de herramientas, 7 de 7 prompts se resolvieron correctamente con seleccion sensata de herramienta y respuestas con citas de fuentes. Nota: el limite de 100 muestras y la ausencia de comparacion con terceros modelos limitan la interpretabilidad absoluta de las cifras.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 10-12 GB, viable en GPUs consumer de gama alta.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 6-8 GB, viable en RTX 3060/4060 Ti de 12-16 GB, aunque el contexto de 1M tokens dispara el consumo de cache KV de forma significativa.
- GPUs recomendadas: A100 40/80 GB o H100 para contexto completo de 1M tokens; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en cuantizacion de 8 o 4 bits; el contexto completo de 1M tokens no es realista en consumer por el coste de cache KV.
- Despliegue: transformers (libreria declarada), vLLM y TGI como opciones habituales para Qwen3.5; llama.cpp/Ollama solo si existen conversiones GGUF, no confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M | 9,4B | 1.048.576 | Apache 2.0 | Fine-tune descensurado de Qwen3.5-9B, tool calling nativo |
| Qwen3.5-9B (base) | 9B | 262.144 nativo | Apache 2.0 | Modelo base; MMLU 0.232 y gsm8k estricto 0.510 bajo el mismo arnes |
| Alternativas 9B de razonamiento | no disponible | no disponible | no disponible | No se dispone de datos de terceros en la informacion proporcionada |

La comparacion directa con la base es la mas fiable porque ambas evaluaciones usan identico arnes y muestreo. Frente a otros modelos de 9B del ecosistema abierto no hay datos en la informacion disponible.

## Limitaciones y advertencias
- El modelo esta explicitamente descensurado: puede generar contenido sobre ciberseguridad ofensiva, farmacologia o toxicologia sin filtros, lo que exige controles de uso y supervision humana en produccion.
- Riesgo de alucinacion en recuerdo factual cerrado: el propio autor reconoce que las preguntas de hechos especializados fallan sin herramientas, y recomienda uso con RAG o busqueda.
- Caida de rendimiento en gpqa_diamond (-0,05 frente a la base): el ajuste no mejora todas las tareas de razonamiento cientifico.
- Solo ingles declarado: no hay soporte multilingue confirmado, lo que limita su uso en castellano u otros idiomas.
- El contexto de 1M tokens depende de YaRN y del manejo correcto de la plantilla; la calidad en ventanas extremas no esta validada con benchmarks publicos.
- Las cifras de benchmarks usan solo 100 muestras por tarea, lo que reduce la robustez estadistica de las diferencias.
- La model card esta truncada en la informacion disponible; faltan detalles sobre composicion del dataset, pipeline de vision y fases de alineacion.
- Uso comercial permitido por Apache 2.0, pero el usuario asume la responsabilidad legal y etica del contenido generado en dominios sensibles.

## Enlaces
- Hugging Face: https://huggingface.co/pamark/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Desarrollador: https://empero.org
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Resultados detallados (referenciados en la model card): evals/lm_eval_results.md
- Transcripciones de pruebas de herramientas (referenciadas): evals/tool_test_outputs.md
