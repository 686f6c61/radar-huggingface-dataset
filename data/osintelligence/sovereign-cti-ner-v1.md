# OSINTelligence/sovereign-cti-ner-v1

## Resumen

Sovereign CTI-NER v1 es un adaptador LoRA de rango 16 para reconocimiento de entidades nombradas (NER) en el dominio de inteligencia de amenazas (cyber threat intelligence, CTI). Lo desarrolla el operador OSINTelligence sobre el modelo base Qwen/Qwen3.5-0.8B-Base, un transformer decoder de 0,8 mil millones de parámetros. El adaptador resuelve la extracción de entidades estructuradas en 11 clases alineadas con un subconjunto de STIX 2.1 (`attack_pattern`, `campaign`, `identity`, `indicator`, `infrastructure`, `intrusion_set`, `location`, `malware`, `threat_actor`, `tool`, `vulnerability`), emitiendo JSON conforme al esquema mediante una gramática GBNF impuesta en el servidor.

El enfoque es relevante porque sustituye el pipeline clásico de token-classification con encoder (que requiere una capa de ensamblado de spans posterior) por un decoder que genera directamente JSON válido bajo restricción gramatical. Según la model card, el adaptador supera a un orquestador de 9B del propio operador en F1 relajado de entidad (0,7198 frente a 0,2576) con un modelo 11 veces menor y un consumo de VRAM de 1,5 GB frente a 8,9 GB.

El adaptador tiene 6.389.760 parámetros entrenables (unos 12,8 MB en GGUF) y se distribuye como adaptador PEFT, no como modelo fusionado: requiere el modelo base para funcionar. La licencia es Apache 2.0 y el corpus de entrenamiento se declara íntegramente soberano, sin modelo profesor externo en ninguna fase.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder Qwen3.5-0.8B-Base |
| Parámetros totales | 6.389.760 (adaptador); modelo base de 0,82 B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | GGUF (adaptador de 12,8 MB); cuantización del modelo base no especificada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 25,6 MB) y GGUF (cti_ner-v1.gguf, 12,8 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre los módulos de atención y MLP del modelo base: q, k, v, o, gate, up y down. La innovación principal no está en la arquitectura, sino en el modo de decodificación: el modelo emite JSON estructurado bajo una gramática GBNF (`schema.gbnf`, 917 bytes) impuesta por el servidor, lo que garantiza validez de esquema sin capa de post-procesado. Se trata, por tanto, de NER de clase decoder en lugar de token-classification de encoder.

El entrenamiento usó el corpus v6 con 8.088 filas (7.086 de entrenamiento y 1.002 de test), en tres niveles: 762 filas del corpus del operador (descripciones de técnicas MITRE ATT&CK y pasajes sintéticos recasteados a 11 clases), 7.288 filas de corpus públicos con licencia permisiva (CyNER, MIT, y AttackER, CC BY 4.0) y 38 etiquetas plateadas soberanas generadas por el propio modelo de 9B del operador con confianza ≥ 0,80. Se descartaron tres fuentes por falta de licencia (DNRTI, APTNER y el artefacto de armonización CyberNER). La pérdida se enmascaró solo sobre la salida JSON estructurada. Se realizaron 3 épocas y 1.329 pasos con batch efectivo de 16, LR 2e-4, schedule coseno, warmup del 3 %, optimizador paged AdamW de 8 bits, longitud de secuencia 4.096 y semilla 20260413, durante 13.061,61 s (unas 3,6 h) en una única RTX 5070 de 12 GB (Blackwell sm_120). La pérdida final fue 0,6368799946916291.

## Capacidades

- Extracción de entidades nombradas en 11 clases del subconjunto STIX 2.1, devolviendo `{text, category, start, end}`.
- Generación de JSON conforme a esquema bajo gramática GBNF, con tasa de validez de esquema de 0,9990.
- Reconocimiento de indicadores, malware, patrones de ataque, herramientas, vulnerabilidades, actores de amenaza, campañas, infraestructuras, identidades, intrusion sets y localizaciones.
- Integración con llama.cpp mediante el adaptador GGUF y decodificación restringida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (la model card no especifica idiomas).

## Casos de uso

- Enriquecimiento de informes CTI: el modelo procesa pasajes de informes de amenazas y devuelve entidades etiquetadas listas para mapear a objetos STIX 2.1, con spans y categorías que se pueden normalizar aguas abajo.
- Construcción de grafos de amenazas: las entidades extraídas (malware, intrusion_set, threat_actor) alimentan un grafo de conocimiento que relaciona campañas con infraestructuras e indicadores, aprovechando la alta F1 en `intrusion_set` (0,914) y `malware` (0,795).
- Alimentación de plataformas TIP: el JSON conforme al esquema se ingesta directamente en herramientas de Threat Intelligence Platform sin capa de parseo intermedio, gracias a la tasa de validez de 0,9990.
- Monitorización de fuentes OSINT: el adaptador, con 1,5 GB de VRAM, se puede desplegar en paralelo sobre múltiples feeds para extraer indicadores y actores de forma continua en hardware modesto.
- Etiquetado asistido de corpus: sirve como preetiquetador para revisión humana en pipelines de curación de datos CTI, reduciendo el coste de anotación manual de entidades.
- Despliegue en entornos con restricciones de soberanía: al no depender de un modelo profesor externo y caber en una GPU de consumo, encaja en despliegues on-premise donde no se permite enviar datos a APIs de terceros.
- Extracción de vulnerabilidades y patrones de ataque: útil para poblar bases de datos de CVEs y técnicas MITRE ATT&CK a partir de descripciones textuales, aunque con F1 más moderada en `vulnerability` (0,596) y `attack_pattern` (0,742).

## Benchmarks y rendimiento

Resultados sobre el split de test v6 (n = 1.002), comparados con el orquestador de 9B del operador con idéntico sustrato, gramática y prompts:

| Métrica | Baseline (9B + json_schema) | Adaptador (0,8B + GBNF) | Δ |
|---|---|---|---|
| F1 relajado de entidad | 0,2576 | 0,7198 | +0,462 (2,79×) |
| F1 estricto de entidad | 0,0516 | 0,1520 | +0,100 (2,95×) |
| Tasa de validez de esquema | 0,9970 | 0,9990 | +0,0020 |
| Latencia p50 | 4.539 ms | 4.068 ms | −471 ms (10 % más rápido) |
| Latencia p95 | 9.509 ms | 11.349 ms | +1.840 ms (20 % más lento en cola) |
| Parámetros | 9,0 B | 0,82 B + adaptador de 12,8 MB | 11× menor |
| VRAM | 8,9 GB | 1,5 GB + 0,02 GB | 8,5 GB liberados |

F1 relajado por clase:

| Categoría | P | R | F1 |
|---|---|---|---|
| intrusion_set | 0,949 | 0,882 | 0,914 |
| malware | 0,754 | 0,841 | 0,795 |
| attack_pattern | 0,682 | 0,813 | 0,742 |
| tool | 0,629 | 0,807 | 0,707 |
| indicator | 0,728 | 0,682 | 0,704 |
| identity | 0,706 | 0,700 | 0,703 |
| vulnerability | 0,583 | 0,609 | 0,596 |
| threat_actor | 0,444 | 0,653 | 0,529 |
| location | 0,348 | 0,444 | 0,390 |
| infrastructure | 0,156 | 0,238 | 0,189 |
| campaign | 0,118 | 0,400 | 0,182 |

## Requisitos de hardware

- VRAM estimada: 1,5 GB para el modelo base más 0,02 GB para el adaptador, según la model card (total aproximado de 1,52 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una RTX 5070 de 12 GB (Blackwell sm_120).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 5070).
- Opciones de despliegue: llama.cpp con decodificación restringida GBNF y el archivo GGUF; PEFT con transformers para cargar el adaptador safetensors sobre el modelo base.
- Latencia: p50 de 4.068 ms y p95 de 11.349 ms en el entorno de evaluación del operador; no se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 relajado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign CTI-NER v1 | 0,82 B + adaptador | 4.096 | 0,7198 | Apache 2.0 | Hugging Face |
| Orquestador 9B del operador (baseline) | 9,0 B | no disponible | 0,2576 | no disponible | no disponible |
| CyNER (referencia de corpus) | no disponible | no disponible | no disponible | MIT | no disponible |
| AttackER (referencia de corpus) | no disponible | no disponible | no disponible | CC BY 4.0 | no disponible |

No se dispone de datos de benchmarks de modelos NER CTI alternativos en la información proporcionada; CyNER y AttackER se citan únicamente como fuentes de corpus, no como comparativas de rendimiento.

## Limitaciones y advertencias

- El F1 estricto es bajo (0,1520): los límites de span son imprecisos y suelen desviarse por espacios en blanco o puntuación final; los consumidores deben renormalizar spans.
- Las clases `campaign` (F1 0,182) e `infrastructure` (F1 0,189) son claramente débiles por escasez de datos; el baseline de 9B es aún peor en ambas (0,000 y 0,011), lo que sugiere un techo marcado por los datos.
- La cola de latencia p95 empeora un 20 % respecto al baseline de 9B (11.349 ms frente a 9.509 ms).
- Es un adaptador, no un modelo fusionado: requiere descargar y cargar Qwen/Qwen3.5-0.8B-Base.
- El corpus de etiquetas plateadas es muy reducido (38 filas) y proviene del propio modelo del operador, lo que puede sesgar el adaptador hacia su registro.
- Riesgo de alucinación de entidades no documentado explícitamente; la gramática garantiza validez de esquema, no corrección semántica.
- Idiomas soportados no disponibles; el rendimiento fuera del inglés no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero las fuentes de corpus CC BY 4.0 (AttackER) exigen que la atribución viaje con los derivados redistribuidos.
- Los archivos JSON de configuración sustituyen rutas locales absolutas por el ID canónico del Hub; los pesos son idénticos byte a byte a los artefactos sellados según los SHA-256 declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSINTelligence/sovereign-cti-ner-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Paper CyNER (Alam et al. 2022): https://arxiv.org/abs/2204.05754
- Paper AttackER (Deka et al. 2024): https://arxiv.org/abs/2408.05999
