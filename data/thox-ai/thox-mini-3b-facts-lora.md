# Thox-ai/thox-mini-3b-facts-lora

## Resumen

Thox-mini-3b-facts-lora es un adaptador LoRA de tipo PEFT entrenado por THOX (Thox-ai) mediante SFT sobre datos de "company facts" propios de la empresa, pensado para la línea Mini de sus modelos. No es un modelo independiente: requiere cargarse sobre el modelo base meta-llama/Llama-3.2-3B-Instruct, de 3.000 millones de parámetros y arquitectura transformer densa, y sirve para ajustar el comportamiento de ese base hacia la recuperacion de hechos internos de la compañia.

El adaptador tiene rango 16 y alpha 32, se distribuye en safetensors y ocupa 1,3 GB en el repositorio. Segun la model card, el artefacto de release es Thox-ai/ThoxMini-3B, por lo que este adaptador se describe como interno y no como producto final.

Su relevancia ahora es limitada pero informativa: la propia model card publica dos evaluaciones de factualidad (THOX factuality gates) con veredicto FAIL —puntuacion media de 0,828 sobre umbral 3,0 en el conjunto de producto (12 prompts) y 0,385 sobre 3,0 en el conjunto de compañia (13 prompts)—, pese a no registrar respuestas fabricadas. Es decir, el adaptador reduce alucinaciones en el dominio objetivo pero no alcanza el umbral de calidad definido por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B Instruct) con adaptador LoRA (r=16, alpha=32) sobre PEFT |
| Parametros totales | 3B en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables (rango 16) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y requiere el base en el formato de transformers/PEFT |
| Idiomas soportados | Ingles (en); el resto de idiomas depende del modelo base, sin garantia |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base en safetensors de transformers |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA de rango 16 y alpha 32 sobre meta-llama/Llama-3.2-3B-Instruct, un transformer denso de 3.000 millones de parametros de Llama 3.2. El entrenamiento fue SFT supervisado sobre datos de hechos corporativos de THOX (THOX-Facts) para la línea Mini, segun indica la model card; no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases posteriores de RLHF o DPO.

El dato tecnico diferencial es la publicacion de evaluaciones de factualidad en archivos JSON versionados en el propio repositorio: thox_factuality_gate.json (suite de producto, 12 prompts, media 0,828, umbral 3,0, 0 respuestas fabricadas, veredicto FAIL) y thox_gate_company.json (suite de compania, 13 prompts, media 0,385, umbral 3,0, 0 respuestas fabricadas, veredicto FAIL). No consta ningun resultado THOX GATE49 publicado para este adaptador.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 3B Instruct.
- Ajuste especifico para recuperacion de hechos de empresa de THOX dentro del ambito acotado de las suites de evaluacion.
- Instrucciones y dialogos multi-turno propios del base Instruct.
- Capacidades de tool calling, agentes y razonamiento multi-paso: dependen integramente del modelo base y no se han verificado para este adaptador.
- Capacidades multilingues: solo ingles declarado; no se garantiza el resto de idiomas del base.
- Sin vision ni audio: no disponible.

## Casos de uso

- Atencion interna y FAQ corporativa de THOX: el adaptador se usaria como capa de conocimiento sobre el base para responder preguntas sobre productos y hechos de la empresa, aunque el propio veredicto FAIL de las gates indica que no deberia desplegarse en produccion sin reentrenamiento adicional.
- Evaluacion de factualidad en pipelines de investigacion: sirve como caso de estudio de un SFT con gates de alucinacion publicadas, útil para diseñar umbrales y suites de evaluacion propios.
- Punto de partida para fine-tuning incremental: al ser un LoRA ligero (r16/alpha32), permite derivar rapidamente adaptadores especializados sobre Llama 3.2 3B sin reentrenar el base.
- Clasificacion y extraccion de hechos en documentos internos: el adaptador puede combinarse con RAG para que el base priorice terminologia y entidades propietarias de THOX cuando el contexto las aporta.
- Base para un asistente de ayuda en desarrollo y prototipado: al caber en GPU de consumo, es adecuado para demo interna y pruebas rapidas de prompts en ingles.
- Generacion de codigo o tareas generales: no recomendado como uso principal, ya que el adaptador es un "facts adapter" y el comportamiento fuera de su ambito sigue al modelo base.

## Benchmarks y rendimiento

| Evaluacion | Suite | Prompts | Media | Umbral | Respuestas fabricadas | Veredicto |
|---|---|---:|---:|---:|---:|---|
| thox_factuality_gate.json | producto | 12 | 0,828 | 3,0 | 0 | FAIL |
| thox_gate_company.json | compania | 13 | 0,385 | 3,0 | 0 | FAIL |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Tampoco existe resultado THOX GATE49 para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia del conjunto base + adaptador: aproximadamente 7-8 GB en fp16 y 3-4 GB con cuantizacion de 4 bits (estimacion a partir del base de 3B; no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio con prioridad en throughput; RTX 4090 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en fp16 y desde 4 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); llama.cpp, Ollama, vLLM o TGI son posibles fusionando el LoRA con el base, aunque no estan documentados por el autor para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Natureza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-mini-3b-facts-lora | 3B (base) + LoRA r16 | no disponible | Adaptador LoRA de hechos | Llama 3.2 Community | Publico en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible en la info | Modelo base Instruct | Llama 3.2 Community | Publico (con aceptacion de licencia) |
| Thox-ai/ThoxMini-3B | no disponible | no disponible | Release build propietario de THOX | Llama 3.2 Community | Publico en Hugging Face |

No hay datos comparativos de benchmarks con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: es un adaptador de hechos, no un modelo general; fuera del alcance THOX-facts, el comportamiento coincide con el base.
- Ambas gates de factualidad obtienen veredicto FAIL con umbral 3,0 (medias 0,828 y 0,385): no debe considerarse apto para produccion sin reentrenamiento.
- Sesgos: no documentados, pero presentes por herencia del base Llama 3.2 3B Instruct.
- Alucinacion: aunque las suites registran 0 respuestas fabricadas, el bajo margen sobre el umbral sugiere riesgo en prompts fuera de la distribucion evaluada.
- Idioma: declarado solo ingles; el resto de idiomas no esta validado.
- Licencia: Llama 3.2 Community License, que impone condiciones de uso comercial, atribucion ("Built with Llama") y restricciones para modelos con mas de 700 millones de usuarios mensuales activos.
- Estado del repositorio: la nota de visibilidad de la model card indica que el repositorio es publico desde el 23 de diciembre de 2026, aunque el texto original lo describia como interno; el uso previsto del autor era interno.
- El adaptador depende de descargar y aceptar la licencia de meta-llama/Llama-3.2-3B-Instruct, lo que introduce una dependencia adicional para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-mini-3b-facts-lora
- Release build mencionado: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Archivos de evaluacion citados en la model card: thox_factuality_gate.json y thox_gate_company.json (en el propio repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
