# RJaat/gpt-oss-20b-web-extract-lora

## Resumen

gpt-oss-20b-web-extract-lora es un adaptador LoRA sobre el modelo gpt-oss-20b de OpenAI (en su version BF16 publicada por Unsloth), desarrollado por el usuario RJaat para la competicion White Circle Halo Competition, en la pista `ft-gpt-oss`. Su proposito es especializar al modelo base en una tarea concreta de extraccion estructurada de datos a partir de paginas web, devolviendo objetos JSON que cumplen un esquema predefinido. No es un modelo autonomo: requiere cargar el base gpt-oss-20b y aplicar el adaptador encima.

El adaptador se entreno con Halo 1.3.0 mediante GRPO offline, un metodo de aprendizaje por refuerzo que optimiza directamente una recompensa compuesta por validez de esquema, F1 de campos y penalizacion por fabricacion. El resultado es una mejora medible sobre el base en todos los conjuntos de evaluacion reportados, con incrementos de entre 2 y 6,5 puntos de F1 en paginas reales y dominios no vistos.

Es relevante ahora porque demuestra un patron practico de post-entrenamiento con RL sobre una familia MoE de 20B parametros, manteniendo el adaptador limitado a las proyecciones de atencion para que sea servible en vLLM. La licencia Apache 2.0 y el formato PEFT lo hacen directamente desplegable en pipelines de extraccion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE gpt-oss-20b |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base es de 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor recomienda reservar 2048 tokens de generacion) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite BF16 y cuantizaciones estandar |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un transformer con mezcla de expertos (MoE) de 20B parametros. El LoRA usa rango 64 y alpha 128, y se limita exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Esta decision es deliberada: la lista por defecto de Halo tambien adaptaria las proyecciones de los expertos MLP (`mlp.experts.{gate,up,down}_proj`), pero vLLM no puede cargar pesos LoRA de expertos, de modo que restringirse a atencion garantiza que el adaptador sea servible en el stack de inferencia mas comun.

El entrenamiento consistio en GRPO offline durante 3 epocas sobre 160 prompts con 8 completaciones muestreadas por prompt. La funcion de recompensa combina tres terminos: 0,4 por validez de esquema, 0,5 por F1 de campos y -0,1 por fabricacion (contenido inventado). En hardware Hopper se uso `flash_attention_3`; el autor senala que FA4 es exclusivo de Blackwell y que RL no puede usar SDPA porque descarta los attention sinks que esta familia de modelos necesita.

## Capacidades

- Extraccion estructurada de datos desde HTML o texto de paginas web, devolviendo JSON conforme a un esquema.
- Generacion de razonamiento previo al JSON (el modelo emite etiquetas think antes de la salida estructurada).
- Cumplimiento de esquema validado (schema-valid) con penalizacion explicita durante el entrenamiento contra la fabricacion de campos.
- Mejora de la habilidad general medida en un test de 40 items (0,675 a 0,700), lo que sugiere que el ajuste no degrada capacidades generales.
- Capacidad multilingue limitada al ingles segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de fichas de producto: dado el HTML de una pagina de e-commerce, el modelo devuelve un JSON con nombre, precio, disponibilidad y atributos, aprovechando la recompensa de F1 de campos para maximizar la cobertura.
- Enriquecimiento de directorios de empresas: procesar paginas corporativas y extraer razon social, direccion, telefono y sector en un esquema fijo, con la penalizacion por fabricacion reduciendo datos inventados.
- Monitorizacion de precios y disponibilidad: ejecutar el adaptador sobre paginas de competidores a intervalos regulares, con la garantia de que la salida es validable contra esquema antes de persistirla.
- Construccion de datasets a partir de la web: convertir paginas no estructuradas en registros tabulares normalizados para entrenamiento o analitica, usando el presupuesto de 2048 tokens para paginas largas.
- Extraccion de metadatos de articulos y publicaciones: obtener titulo, autor, fecha y resumen de paginas de noticias o blogs para alimentar un CMS o un motor de busqueda interno.
- Pipelines de scraping con validacion estricta: integrar el adaptador en un servicio que rechace automaticamente cualquier salida que no pase la validacion de esquema, usando la tasa schema-valid del 0,876 reportada en dominios no vistos.
- Procesamiento de dominios desconocidos: al entrenarse y evaluarse sobre dominios no vistos (real v2 hard, 75 paginas), es adecuado para despliegues donde las fuentes cambian con frecuencia.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre paginas reales, 3 semillas y presupuesto de 2048 tokens:

| Conjunto de evaluacion | Base F1 | Adaptador |
|---|---|---|
| real v1 (26 paginas) | 0,592 | 0,657 |
| real v2 hard (75 paginas, dominios no vistos) | 0,652 | 0,704 |
| items frescos (semilla 4242, 120 items) | 0,880 | 0,908 |
| schema-valid, real v2 | 0,836 | 0,876 |
| test de habilidad general (40 items) | 0,675 | 0,700 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el base gpt-oss-20b completo en memoria.
- VRAM estimada para el base en BF16: no disponible en la informacion proporcionada; para un modelo de 20B en BF16 el orden de magnitud habitual ronda los 40 GB, aunque este dato no lo confirma el autor.
- GPU recomendadas: el autor entreno en hardware Hopper (H100) con `flash_attention_3`; para inferencia se puede usar cualquier GPU con memoria suficiente para el base.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende de la cuantizacion del base.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial en la model card) y vLLM (el autor diseno el adaptador para que sea cargable en vLLM).
- Latencia y throughput: no disponibles. El autor recomienda reservar 2048 tokens de generacion porque el modelo razona antes de emitir el JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-web-extract-lora | LoRA sobre 20B MoE | No disponible | Extraccion estructurada con GRPO | Apache 2.0 | Hugging Face (PEFT) |
| gpt-oss-20b (base) | 20B MoE | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Entrada previa del mismo equipo sobre Qwen3-4B (pista ft-hf) | 4B | No disponible | Misma tarea de extraccion | No disponible | No disponible |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para establecer una comparacion cuantitativa mas alla de la tabla de benchmarks frente al base.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion mitigado pero no eliminado: la recompensa penaliza la fabricacion con un peso de 0,1, y la tasa schema-valid en dominios no vistos es 0,876, no 1,0.
- El modelo emite razonamiento antes del JSON; hay que reservar tokens suficientes (2048) y extraer el primer objeto JSON balanceado, lo que complica el parseo en produccion.
- El adaptador solo modifica las proyecciones de atencion, no los expertos MoE; la capacidad de especializacion es por tanto limitada en comparacion con un ajuste completo.
- No es un modelo autonomo: hay que cargar gpt-oss-20b y aplicar el adaptador, con el coste de memoria asociado.
- Sin descargas ni likes en el momento de la consulta y con fecha de creacion muy reciente; no hay validacion independiente de los resultados reportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base gpt-oss-20b de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RJaat/gpt-oss-20b-web-extract-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: https://huggingface.co/datasets/RJaat/web-extract-v1
- Codigo de reproduccion: carpeta `extraction/` del fork de competicion (enlace no disponible)
- Paper, blog o demo: no disponible
