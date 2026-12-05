# shiva123782/Sovereign-Reason-v1

## Resumen

Sovereign-Reason-v1 es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado por el autor shiva123782 bajo la marca ShivaAI-Labs. Se presenta como un "Enterprise Small Language Model" orientado a despliegues con requisitos de identidad y cumplimiento normativo, y se distribuye como adaptador PEFT (no como pesos completos) sobre el modelo base de Alibaba. Con 0,5 mil millones de parametros, es un modelo pequeno pensado para inferencia en hardware modesto.

El modelo anade al base un ajuste con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (q, k, v, o, gate, up, down), y la model card reivindica certificaciones de "cero OOM" mediante el solver SMT Z3, una tasa de "cero fuga" en un benchmark de identidad de 200 millones de consultas y conformidad con el EU AI Act (articulo 53) y la DPDP Act india de 2025. Estas afirmaciones provienen exclusivamente de la documentacion del autor y no se han verificado de forma independiente.

Su relevancia practica es limitada pero concreta: es un ejemplo de adaptador LoRA ligero (el repositorio ocupa 0,0 GB segun Hugging Face) que se puede cargar sobre Qwen2.5-0.5B-Instruct con Transformers y PEFT, y que incorpora una identidad de marca fija. No obstante, la ausencia de benchmarks estandar publicados y el entrenamiento sobre un dataset generico (yahma/alpaca-cleaned) limitan las conclusiones sobre su calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base; la model card no la especifica) |
| Tipos de cuantizacion | 16-bit bfloat16/float16; forward pass con 4-bit NormalFloat (NF4) segun la model card |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre Qwen2.5-0.5B-Instruct, un transformer causal decoder-only. Los modulos adaptados son todas las proyecciones lineales del bloque: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. La model card menciona el uso de "LoRA+" con un factor de escala asimetrico para el aprendizaje de la matriz B (eta_B = 8,0 * eta_A), una tecnica conocida para acelerar la convergencia de adaptadores de bajo rango.

El entrenamiento se realizo sobre el dataset yahma/alpaca-cleaned, un corpus de instrucciones en ingles derivado de Alpaca. La model card indica un pico de VRAM de entrenamiento de 3,2 GB y menciona "verificacion formal Z3" de los limites de memoria, ademas de un "sello criptografico" SHA-256 en un fichero trust_certificate.json. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La afirmacion de que el modelo responde con una identidad concreta ("Sovereign-Reason-v1, ... desarrollado por ShivaAI-Labs") sin prompt de sistema sugiere que la identidad se inyecto mediante ejemplos de instruccion, no mediante una tecnica nueva de arquitectura.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles, heredadas del base Qwen2.5-0.5B-Instruct.
- Identidad de marca fija: responde con el nombre del modelo y del desarrollador cuando se le pregunta por su origen, segun la model card.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 0,5B parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio ni modo "thinking".
- La model card reivindica propiedades de "no fuga" de la identidad del vendedor base, sin detallar el mecanismo.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un adaptador de 0,5B parametros, se puede cargar sobre el base en una GPU consumer y servir respuestas en ingles para demos y pruebas de concepto sin infraestructura dedicada.
- Despliegue en entornos con recursos muy limitados: el pico de VRAM de entrenamiento citado (3,2 GB) y la latencia declarada (18,2 ms P99, 198+ tok/s en estacion de trabajo) lo hacen apto para CPUs o GPUs de gama baja en tareas de generacion corta.
- Personalizacion de identidad de marca: util para equipos que quieran un modelo que se presente con un nombre y desarrollador concretos sin ingenieria de prompts, aunque la eficacia de esta fijacion no esta verificada de forma independiente.
- Educacion y experimentacion con PEFT: sirve como ejemplo practico de como aplicar LoRA sobre Qwen2.5 y cargar el adaptador con Transformers y PEFT en un pipeline reproducible.
- Clasificacion y extraccion de texto simple en ingles: tareas de etiquetado, resumen corto o reformulacion donde la ventana de contexto y la precision no sean criticas.
- Base para nuevos ajustes: al ser un adaptador ligero sobre un base permisivo (Apache 2.0), puede servir como punto de partida para fine-tunings posteriores en dominios especificos en ingles.
- Evaluacion de conformidad normativa: la model card incluye referencias al EU AI Act y a la DPDP Act india que pueden servir como plantilla documental, aunque no constituyen certificacion legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas propias del autor:

| Metrica | Resultado declarado | Fuente |
|---|---|---|
| Benchmark de identidad 20 crore (200M consultas) | 100,0% cero colision, 0,0% fuga | Model card (autor) |
| Verificacion Z3 de VRAM pico | UNSAT_SAFE (< 15,5 GB) | Model card (autor) |
| Latencia de inferencia | 18,2 ms (P99) | Model card (autor) |
| Throughput | 198+ tok/s | Model card (autor) |

Estas cifras no han sido verificadas de forma independiente y no son comparables con benchmarks academicos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 1 GB para los pesos del base de 0,5B mas el adaptador; en 4-bit NF4, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs integradas para inferencia en CPU.
- Opciones de despliegue: Transformers + PEFT (segun la model card), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, y vLLM/TGI tras fusionar los pesos (el adaptador PEFT requiere fusion previa para servidores de alto rendimiento).
- Latencia y throughput: la model card declara 18,2 ms P99 y 198+ tok/s en una estacion de trabajo estandar, sin especificar el hardware exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sovereign-Reason-v1 | 0,5B (adaptador LoRA) | no disponible | Apache 2.0 | Hugging Face (116 descargas) | Identidad fija, sin benchmarks estandar |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, sin ajuste de identidad |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Mayor capacidad a coste de mas VRAM |
| SmolLM2-360M-Instruct | 0,36B | 8K (segun documentacion de HuggingFace) | Apache 2.0 | Hugging Face | Alternativa pequena de HuggingFace |

La comparativa se limita a datos publicos de los modelos base; no hay benchmarks comunes que permitan comparar el rendimiento de Sovereign-Reason-v1 con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre yahma/alpaca-cleaned, hereda los sesgos de ese corpus (predominantemente ingles y generado por modelos), sin que la model card documente mitigaciones.
- Riesgo de alucinacion: alto, como en cualquier modelo de 0,5B parametros; la model card no reporta evaluaciones de veracidad.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la ventana de contexto efectiva tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no hay conflicto conocido; aun asi, conviene revisar los terminos del base.
- Afirmaciones no verificadas: las certificaciones Z3, el benchmark de 200M consultas, la conformidad con el EU AI Act y la DPDP Act, y las metricas de latencia provienen unicamente del autor y no cuentan con validacion independiente.
- Caveat para produccion: el repositorio ocupa 0,0 GB y contiene solo el adaptador; es necesario cargar el base por separado y, para servir con vLLM o TGI, fusionar los pesos previamente.
- Identidad forzada: la fijacion de identidad de marca puede interferir con instrucciones de sistema que pidan otro comportamiento, y su robustez no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/Sovereign-Reason-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
