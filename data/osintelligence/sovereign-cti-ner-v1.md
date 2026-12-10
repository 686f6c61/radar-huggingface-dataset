# OSINTelligence/sovereign-cti-ner-v1

## Resumen

Sovereign CTI-NER v1 es un adaptador LoRA de rango 16 para reconocimiento de entidades nombradas (NER) en el dominio de inteligencia de amenazas ciberneticas (CTI). Lo desarrolla OSINTelligence sobre el modelo base Qwen/Qwen3.5-0.8B-Base, y su funcion es extraer entidades de texto CTI y emitirlas como JSON conforme a un subconjunto de 11 clases de la taxonomia STIX 2.1, con la salida restringida por una gramatica GBNF.

El modelo resuelve un problema concreto: sustituir a un orquestador de 9B parametros en la tarea de extraccion de entidades, reduciendo el coste de inferencia de 8,9 GB de VRAM a aproximadamente 1,5 GB mas 0,02 GB del adaptador, y mejorando al mismo tiempo la calidad de la extraccion. Segun la model card, el adaptador obtiene un F1 relajado de 0,7198 frente al 0,2576 del modelo de 9B, con una tasa de validez de esquema del 0,9990.

Es relevante porque demuestra un enfoque de "decoder-class NER" con decodificacion restringida por gramatica: en lugar de un pipeline encoder de clasificacion de tokens con un ensamblado posterior de spans, el modelo genera directamente JSON valido. El adaptador ocupa 12,8 MB en formato GGUF y esta pensado para ejecutarse en llama.cpp con la gramatica `schema.gbnf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen3.5-0.8B-Base |
| Parametros totales | 6.389.760 (adaptador); modelo base 0,82 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq len 4096) |
| Tipos de cuantizacion | GGUF (artefacto `cti_ner-v1.gguf`); safetensors para el adaptador |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 25.587.104 bytes) y GGUF (`cti_ner-v1.gguf`, 12.793.216 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05, aplicado sobre los modulos q, k, v, o, gate, up y down del modelo base Qwen3.5-0.8B-Base. Se entreno durante 3 epocas (1.329 pasos) con batch 2 y acumulacion 8 (efectivo 16), learning rate 2e-4 con schedule coseno y warmup del 3 %, optimizador paged AdamW de 8 bits, longitud de secuencia 4096 y semilla 20260413. El entrenamiento duro 13.061,61 s (unas 3,6 horas) en una unica RTX 5070 de 12 GB (Blackwell sm_120) y termino con una perdida final de 0,6369. La perdida se enmascara unicamente sobre la salida JSON estructurada; el texto de sistema y el pasaje son contexto.

El corpus v6 consta de 8.088 filas (7.086 de entrenamiento y 1.002 de test) en tres niveles: 762 filas del corpus propio del operador (descripciones de tecnicas MITRE ATT&CK y pasajes sinteticos recasteados a 11 clases), 7.288 filas de corpus publicos con licencia permisiva proyectados a 11 clases, y 38 etiquetas plateadas generadas por el propio modelo de 9B del operador con gramatica GBNF y confianza igual o superior a 0,80. Las fuentes del nivel 2 auditadas y utilizadas son CyNER (MIT) y AttackER (CC BY 4.0); se excluyeron DNRTI, APTNER y el artefacto de armonizacion CyberNER por carecer de licencia. La innovacion tecnica principal es la decodificacion restringida por gramatica GBNF, que fuerza la conformidad con el esquema JSON en la propia decodificacion.

## Capacidades

- Extraccion de entidades nombradas en texto CTI, devolviendo `{text, category, start, end}`.
- Clasificacion en 11 categorias STIX 2.1: attack_pattern, campaign, identity, indicator, infrastructure, intrusion_set, location, malware, threat_actor, tool y vulnerability.
- Generacion nativa de JSON conforme al esquema bajo gramatica GBNF, sin capa posterior de ensamblado de spans.
- Tarea de token-classification segun el pipeline declarado en el Hub.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Enriquecimiento de informes de amenazas: el modelo procesa pasajes de CTI y extrae entidades tipadas que se pueden volcar directamente a un grafo STIX 2.1, gracias a su salida JSON conforme al esquema.
- Automatizacion de pipelines SOC: integrado en llama.cpp con la gramatica `schema.gbnf`, permite extraer indicadores y actores de alertas en tiempo casi real con un consumo de VRAM de aproximadamente 1,5 GB.
- Normalizacion de feeds OSINT: convierte texto libre de blogs y avisos en entidades estructuradas para correlacion con plataformas de threat intelligence, reduciendo el coste frente a un modelo de 9B.
- Etiquetado asistido de corpus: sirve como extractor de spans para generar datos de entrenamiento o validacion en proyectos de NER de ciberseguridad, dado su F1 relajado de 0,7198.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo de 12 GB junto con el modelo base, permite ejecutar extraccion de entidades en estaciones de trabajo sin infraestructura dedicada.
- Mapeo a MITRE ATT&CK: la clase attack_pattern permite vincular pasajes de inteligencia con tecnicas de ATT&CK para priorizacion de detecciones.
- Extraccion de vulnerabilidades y malware: las clases vulnerability y malware (F1 0,596 y 0,795 respectivamente) permiten alimentar bases de datos de CVE y familias de malware a partir de informes.

## Benchmarks y rendimiento

Resultados sobre el split de test v6 (n = 1.002), comparados con el orquestador de 9B con json_schema:

| Metrica | Baseline (9B + json_schema) | Este adaptador (0.8B + GBNF) | Delta |
|---|---|---|---|
| F1 relajado de entidades | 0,2576 | 0,7198 | +0,462 (2,79x) |
| F1 estricto de entidades | 0,0516 | 0,1520 | +0,100 (2,95x) |
| Tasa de validez de esquema | 0,9970 | 0,9990 | +0,0020 |
| Latencia p50 | 4.539 ms | 4.068 ms | -471 ms (10 % mas rapido) |
| Latencia p95 | 9.509 ms | 11.349 ms | +1.840 ms (20 % mas lento) |
| Parametros | 9,0 B | 0,82 B + 12,8 MB | 11x menor |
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

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para el modelo base mas 0,02 GB para el adaptador, segun la model card.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5070 de 12 GB; para inferencia basta una GPU de consumo con al menos 2 GB de VRAM libre.
- Cabe en GPU de consumo: si, incluida la RTX 5070 y previsiblemente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp con el artefacto GGUF y la gramatica `schema.gbnf`; el adaptador PEFT en safetensors requiere cargar el modelo base Qwen3.5-0.8B-Base.
- Latencia y throughput: p50 de 4.068 ms y p95 de 11.349 ms en el banco de pruebas descrito; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 relajado (v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign CTI-NER v1 (este) | 0,82 B + 12,8 MB adaptador | no disponible | 0,7198 | apache-2.0 | Hugging Face |
| Orquestador 9B del operador | 9,0 B | no disponible | 0,2576 | no disponible | no disponible |
| CyNER (fuente de datos, no comparable como modelo) | no disponible | no disponible | no disponible | MIT | no disponible |
| AttackER (fuente de datos, no comparable como modelo) | no disponible | no disponible | no disponible | CC BY 4.0 | no disponible |

No se dispone de datos de benchmarks de otros modelos NER de ciberseguridad en la informacion proporcionada para una comparativa adicional.

## Limitaciones y advertencias

- Es un adaptador, no un modelo fusionado: requiere cargar Qwen/Qwen3.5-0.8B-Base por separado.
- El F1 estricto es bajo (0,1520): los limites de span son imprecisos y pueden desviarse por espacios en blanco o puntuacion final; conviene renormalizar spans en el consumidor.
- Las clases campaign e infrastructure tienen F1 muy bajo (0,182 y 0,189) por escasez de datos de entrenamiento; el autor atribuye el problema a la escasez de datos y no al enfoque.
- La latencia p95 es un 20 % peor que la del baseline de 9B (11.349 ms frente a 9.509 ms), lo que puede afectar a sistemas con requisitos estrictos de cola.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la gramatica garantiza validez de esquema, no veracidad de las entidades extraidas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el corpus de entrenamiento parece orientado a contenido en ingles.
- Restricciones de licencia: el adaptador es apache-2.0, pero las fuentes del nivel 2 incluyen AttackER bajo CC BY 4.0, cuya atribucion debe acompanar a cualquier redistribucion de derivados.
- El corpus de etiquetas plateadas se genero con el propio modelo de 9B del operador, lo que puede introducir sesgo hacia su registro.

## Enlaces

- Hugging Face: https://huggingface.co/OSINTelligence/sovereign-cti-ner-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Capitulo asociado: https://osintelligence-llc.gitbook.io/osintelligence/part-iv-the-evidence-what-worked/14-sovereign-cti-ner
- CyNER (paper): https://arxiv.org/abs/2204.05754
- AttackER (paper): https://arxiv.org/abs/2408.05999
