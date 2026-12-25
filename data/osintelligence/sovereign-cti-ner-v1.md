# OSINTelligence/sovereign-cti-ner-v1

## Resumen

Sovereign CTI-NER v1 es un adaptador LoRA de rango 16 para reconocimiento de entidades nombradas (NER) en inteligencia de amenazas (CTI). Lo desarrolla OSINTelligence sobre el modelo base Qwen/Qwen3.5-0.8B-Base de Alibaba, y su funcion es extraer entidades de texto no estructurado y devolverlas como JSON conforme a un subconjunto de 11 clases de STIX 2.1, con la gramática GBNF impuesta por el servidor de inferencia.

El problema que resuelve es la extracción fiable y económica de indicadores y entidades de ciberseguridad en pipelines de inteligencia: frente a un orquestador de 9B con json_schema, el adaptador de 0,82B obtiene un F1 relajado de 0,7198 frente a 0,2576 (2,79 veces mejor) con una tasa de esquema válido de 0,9990 y un 11 veces menos de parámetros, según los resultados sellados el 13 de abril de 2026 sobre el split de test v6 (n = 1.002).

Es relevante ahora por su enfoque de "soberanía de datos": el corpus de entrenamiento se generó sin modelo profesor externo (las etiquetas plateadas las produjo el propio operador con un 9B desplegado localmente), la auditoría de licencias de las fuentes es explícita y el adaptador cabe en 1,5 GB de VRAM más 0,02 GB de adaptador, lo que permite desplegarlo en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con adaptador LoRA (rango 16) sobre Qwen/Qwen3.5-0.8B-Base; inferencia con decoding restringido por gramática GBNF |
| Parametros totales | 0,82 B en el modelo base; adaptador de 12,8 MB (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors de 25.587.104 bytes y un GGUF de 12.793.216 bytes; el GGUF corresponde al adaptador, no a un modelo cuantizado completo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con obligación de atribución CC BY 4.0 para derivados que reutilicen AttackER) |
| Formato de pesos | adapter_model.safetensors (PEFT) y cti_ner-v1.gguf; fichero schema.gbnf de 917 bytes |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado a un decoder de Qwen3.5 de 0,8B de parámetros, con rango 16, alpha 32 y dropout 0,05 sobre los módulos q, k, v, o, gate, up y down. A diferencia del NER clásico con encoder y clasificación de tokens, here se usa un enfoque de NER de tipo decoder que emite directamente JSON conforme al esquema bajo una gramática GBNF, lo que elimina la capa de ensamblaje de spans posterior que necesitaría un pipeline de encoder.

El entrenamiento duró 3 épocas y 1.329 pasos con batch 2 × acumulación 8 (efectivo 16), learning rate 2e-4 con schedule coseno y warmup del 3 %, optimizador paged AdamW de 8 bits, secuencia de 4096 y semilla 20260413. Se ejecutó en 1× RTX 5070 de 12 GB (Blackwell sm_120) durante 13.061,61 segundos (unos 3,6 horas), con pérdida final de 0,6368799946916291. La pérdida se calcula solo sobre el JSON estructurado de salida; el texto de sistema y el pasaje son contexto. No se menciona RLHF ni DPO.

El corpus v6 tiene 8.088 filas (7.086 de entrenamiento y 1.002 de test) en tres niveles: 762 filas del corpus propio del operador (descripciones de técnicas MITRE ATT&CK y pasajes sintéticos recastados a las 11 clases), 7.288 filas de corpus públicos permisivos proyectados a las 11 clases (únicamente CyNER, MIT, Alam et al. 2022, y AttackER, CC BY 4.0, Deka et al. 2024; se excluyeron DNRTI, APTNER y el artefacto CyberNER por falta de licencia) y 38 filas de etiquetas plateadas generadas por el 9B del operador con GBNF y confianza ≥ 0,80. Las clases extraídas son attack_pattern, campaign, identity, indicator, infrastructure, intrusion_set, location, malware, threat_actor, tool y vulnerability.

## Capacidades

- Extracción de entidades nombradas de ciberseguridad en 11 clases del subconjunto STIX 2.1, con salida `{text, category, start, end}`.
- Generación nativa de JSON conforme al esquema llmado por gramática GBNF, sin necesidad de postprocesado de spans.
- Clasificación de tokens y decodificación estructurada bajo restricción de gramática.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un extractor, no un orquestador; el uso previsto es como componente de un pipeline).
- Capacidades multilingües: no disponible.
- Capacidades especiales: integración con llama.cpp (tag gbnf, constrained-decoding) y despliegue PEFT; el modelo base es un modelo de lenguaje generativo, pero el adaptador está especializado en NER.

## Casos de uso

- Pipelines de CTI en producción: el adaptador convierte informes de amenazas, avisos de vulnerabilidad y blogs de seguridad en JSON conforme a STIX 2.1 con una tasa de esquema válido del 99,9 %, evitando el coste de un orquestador de 9B y la capa de ensamblaje de spans.
- Enriquecimiento de alertas SIEM/SOAR: dado un ticket o un aviso, extraer intrusion_set, malware, indicator y threat_actor para citar y correlacionar automáticamente; las clases con mayor F1 relajado son intrusion_set (0,914), malware (0,795) y attack_pattern (0,742).
- Mapeo a MITRE ATT&CK: extraer attack_pattern y tool de descripciones de incidentes para poblar matrices de técnicas con revisión humana; F1 relajado de 0,742 y 0,707 respectivamente.
- Alimentación de bases de datos de inteligencia internas: las entidades con offsets de carácter permiten resaltar en la UI el texto original, y el F1 relajado de 0,7198 es adecuado para consumidores que renormalizan los spans.
- Extracción en entornos aislados o soberanos: con un adaptador de 12,8 MB, un modelo base de 0,82B y 1,5 GB de VRAM, puede desplegarse en infraestructura local sin depender de APIs externas, alineado con el requisito de soberanía del proyecto.
- Prototipado rápido de extracción de entidades: con llama.cpp y GBNF, es posible levantar un endpoint de NER en una GPU de consumo (RTX 5070 de 12 GB se usó para el entrenamiento) y validar el esquema antes de escalar a un modelo mayor.
- Investigación en decodificación restringida: sirve como caso de estudio reproducible de cómo un adaptador LoRA pequeño con gramática GBNF supera a un modelo mucho mayor con json_schema en la misma tarea.

## Benchmarks y rendimiento

Evaluación sellada el 13 de abril de 2026 sobre el split de test v6 (n = 1.002), frente a un orquestador de 9B como línea base, con el mismo sustrato, gramática y prompts en ambas ramas:

| Metrica | Baseline (9B + json_schema) | Este adaptador (0.8B + GBNF) | Delta |
|---|---|---|---|
| F1 de entidad relajado | 0,2576 | 0,7198 | +0,462 (2,79×) |
| F1 de entidad estricto | 0,0516 | 0,1520 | +0,100 (2,95×) |
| Tasa de esquema valido | 0,9970 | 0,9990 | +0,0020 |
| Latencia p50 | 4.539 ms | 4.068 ms | −471 ms (10 % más rápido) |
| Latencia p95 | 9.509 ms | 11.349 ms | +1.840 ms (20 % más lento en cola) |
| Parametros | 9,0 B | 0,82 B + adaptador de 12,8 MB | 11× más pequeño |
| VRAM | 8,9 GB | 1,5 GB + 0,02 GB | 8,5 GB liberados |

F1 relajado por clase:

| Categoria | P | R | F1 |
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

Nota: el modo estricto exige coincidencia exacta de offsets de carácter; la diferencia entre F1 relajado (0,720) y estricto (0,152) refleja límites de span aprendidos pero imprecisos (clase correcta, desviada por espacios en blanco o puntuación final). Las clases más débiles (campaign e infrastructure) son las de menor frecuencia en entrenamiento; la línea base de 9B obtiene 0,000 y 0,011 en esas mismas clases.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,5 GB para el modelo base de 0,82B en precisión de inferencia más 0,02 GB para el adaptador LoRA, según las cifras medidas en la evaluación (total ~1,52 GB).
- GPU recomendadas: RTX 5070 de 12 GB (usada para el entrenamiento), cualquier GPU consumer con más de 2 GB de VRAM; A100 y H100 sobradamente.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o superiores (RTX 3050, RTX 4060, RTX 4090, etc.), siempre que se use el formato adecuado.
- Opciones de despliegue: llama.cpp (tag gbnf y constrained-decoding, con el fichero cti_ner-v1.gguf más el base), PEFT con Transformers para el adaptador safetensors, y servidores compatibles con GBNF/json schema. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: p50 de 4.068 ms y p95 de 11.349 ms en la configuración de evaluación (con modelo base de 0,8B y GBNF); no se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento NER CTI |
|---|---|---|---|---|---|
| Sovereign CTI-NER v1 (este) | 0,82 B + LoRA 12,8 MB | 4096 | Apache 2.0 | Hugging Face (PEFT + GGUF) | F1 relajado 0,7198; estricto 0,1520 |
| Orquestador 9B (linea base del autor) | 9,0 B | no disponible | no disponible | no disponible | F1 relajado 0,2576; estricto 0,0516; esquema válido 0,9970 |
| CyNER | no disponible | no disponible | MIT | corpus público (referencia) | no disponible en esta ficha |
| AttackER | no disponible | no disponible | CC BY 4.0 | corpus público (referencia) | no disponible en esta ficha |

No hay datos de benchmarks de terceros ni de coincidencia de contexto/licencia para CyNER y AttackER en la información proporcionada; se citan como fuentes de datos con licencia permisiva usadas para el entrenamiento. Otras alternativas comparables en la misma categoría (NER CTI sobre modelo decoder) no están disponibles en la información.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen3.5-0.8B-Base, no funciona por sí solo.
- F1 estricto de 0,152: los límites de span no son exactos a nivel de carácter; los consumidores deben renormalizar los offsets o usar el modo relajado.
- Clases con bajísimo rendimiento: campaign (F1 0,182), infrastructure (0,189) y location (0,390); threat_actor (0,529) y vulnerability (0,596) también por debajo de 0,6. El autor atribuye el suelo a la escasez de datos.
- Cola de latencia p95 un 20 % peor que la línea base de 9B (11.349 ms frente a 9.509 ms), relevante en cargas con picos.
- Riesgo de alucinación no medido explícitamente; la salida está restringida por gramática (tasa de esquema válido 0,9990), pero la corrección del contenido extraído depende del F1 por clase.
- Idiomas y sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, pero los derivados que redistribuyan datos derivados de AttackER deben mantener la atribución CC BY 4.0; los datos de CyNER son MIT. Las fuentes DNRTI, APTNER y el artefacto CyberNER fueron excluidos por carecer de licencia y no deben reintroducirse.
- Corpus de entrenamiento modesto (8.088 filas, solo 38 de etiquetas plateadas): las capacidades probablemente generalizan peor fuera del registro del dominio del operador.
- El recuento de parámetros del modelo base no está verificado por la Hub: la documentación lo cifra en 0,82 B, pero debe confirmarse con el repo del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSINTelligence/sovereign-cti-ner-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Capítulo complementario en The Sovereign Stack: https://osintelligence-llc.gitbook.io/osintelligence/part-iv-the-evidence-what-worked/14-sovereign-cti-ner
- CyNER (Alam et al. 2022): https://arxiv.org/abs/2204.05754
- AttackER (Deka et al. 2024): https://arxiv.org/abs/2408.05149
