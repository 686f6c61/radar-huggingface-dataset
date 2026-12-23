# soiyu/Qwen3.5-4B-Novel-DeAI-v7.3

## Resumen

Qwen3.5-4B-Novel-DeAI-v7.3 es un ajuste fino completo de Qwen/Qwen3.5-4B desarrollado por el usuario soiyu, orientado a la reescritura de novelas web chinas para eliminar las marcas estilisticas tipicas de texto generado por modelos ("de-AI", des-IA). El objetivo es convertir borradores generados por IA en prosa que pase por escrita humana ante detectores automaticos, manteniendo intactos los elementos factuales del original (trama, personajes, cifras, nombres de obras).

El modelo es un transformer multimodal de clase Qwen3.5 con aproximadamente 4.000 millones de parametros, distribuido en formato BF16 con pesos completos (~9,32 GB) mas un adaptador PEFT LoRA independiente (247,76 MB) y un LoRA GGUF en F16 (129,9 MB) que se puede montar sobre un Qwen3.5-4B-Q4_K_M. Se entrena en tres fases: SFT, un ORPO contra el "copiado literal" y un ORPO de fidelidad con destilacion on-policy (etiquetada como v7.3). La licencia es Apache-2.0 y el unico idioma declarado es el chino.

Su relevancia radica en que ataca un problema concreto de la industria editorial china (la deteccion masiva de texto IA en plataformas de novela web) con un modelo pequeno que cabe en GPU de consumo. El autor reporta tasas de "humanidad" medias del 86,52% en capitulos completos de entre 2.128 y 3.815 caracteres, medidas con la API del detector Tencent Zhuque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con modulos de atencion (12 clases de Attention / Gated DeltaNet / SwiGLU segun la model card); modelo base Qwen/Qwen3.5-4B |
| Parametros totales | ~4B (derivado del nombre del modelo base; el dato exacto no esta disponible en la informacion proporcionada) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 4.096 tokens (valor configurado en los ejemplos de despliegue con vLLM y llama.cpp; el maximo nativo del base no esta disponible) |
| Tipos de cuantizacion | BF16 (pesos completos), LoRA F16 en GGUF; el autor sugiere conversion propia a Q4_K_M y Q8_0 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, ~9,32 GB), PEFT LoRA (247,76 MB), GGUF LoRA F16 (129,9 MB) |
| Tarea / pipeline | Generacion de texto conversacional; admite entrada imagen-texto heredada de Qwen3.5 |
| Fecha de publicacion | 20 de diciembre de 2026 |
| Descargas y likes | 186 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica LoRA sobre las proyecciones completas: la model card indica 12 clases de modulos (Attention, Gated DeltaNet y SwiGLU) con rango r=32 y alpha=64. El entrenamiento consta de tres fases: ajuste supervisado (SFT), un paso ORPO orientado a penalizar la copia literal del original y un segundo ORPO de fidelidad con destilacion on-policy que da lugar a la version v7.3. Los pesos se fusionaron en Float32 y se exportaron en BF16.

La combinacion de ORPO con la evaluacion on-policy apunta a dos objetivos simultaneos: reducir el "aire a IA" (frases hechas, paralelismos negativos, guiones explicativos, monologos internos, cierres filosoficos) y preservar la fidelidad al texto fuente. El resultado es un modelo que reescribe en lugar de copiar. Toda la coleccion de entrenamiento es de dominio chino y en estilo no razonante: las etiquetas think deben desactivarse siempre, porque el modelo no se entreno con cadenas de pensamiento.

## Capacidades

- Reescritura profunda de prosa china: reordenacion de frases, reajuste de ritmo, sustitucion de muletillas de IA y reconstruccion del registro de los dialogos.
- Conservacion de entidades y hechos: nombres, cifras, relaciones causales y titulos de obras entre corchetes angulares.
- Procesamiento por bloques: el flujo recomendado trocea capitulos largos en segmentos de 280-350 caracteres para evitar que el modelo recicle texto en las ultimas partes.
- Generacion de texto conversacional con plantilla de chat embebida (enable_thinking=False obligatorio).
- Soporte de tool calling: no documentado en la model card; el pipeline etiquetado es text-generation conversacional.
- Capacidades de agente / razonamiento multi-paso: no documentadas; el modo de razonamiento debe desactivarse.
- Capacidades multilingues: restringidas al chino; no hay indicios de soporte para otros idiomas.
- Entrada imagen-texto: el modelo base Qwen3.5 es multimodal y la etiqueta pipeline es image-text-to-text, pero la model card no documenta ni prueba uso de vision en este ajuste.

## Casos de uso

- Reescritura de capitulos de novela web: pieza para la que se entreno. Se le pasa cada bloque de 280-350 caracteres junto con el system prompt de "editor senior de novelas web" y se obtiene una version con estilo mas humano y hechos conservados.
- Limpieza de manuscritos antes de publicacion en plataformas chinas: reduce el porcentaje de marca "hard AI" que reportan detectores como Tencent Zhuque (de 50,34% en el borrador original a 2,16%).
- Produccion asistida de novelas serializadas: el modelo corre en GPU de consumo (6 GB con LoRA GGUF a 43-50 tok/s), lo que permite integrarlo en flujos de escritura diarios con coste marginal nulo.
- Personalizacion de estilo por genero: la misma tuberia se ha evaluado en diez subgeneros (policial, xianxia, romantica contemporanea, intriga de palacio, ciencia ficcion, renacimiento, fantasia, antiguo, sobrenatural, apocaliptico).
- Control de calidad editorial: pipeline automatizado en el que se detecta la "marca IA" con el propio detector MiniZhuque-4B-JEV del autor y se reescriben solo los bloques que superan un umbral.
- Edicion de dialogo: el system prompt fuerza que cada personaje tenga cadenas discursivas distintas; util para novelas con muchos personajes.
- Preprocesado para otros modelos: usar este modelo como paso de "humanizacion" de borradores generados por modelos mayores (por ejemplo, Qwen3.5-27B) antes de revisarlas manualmente.

## Benchmarks y rendimiento

Evaluacion del autor sobre 10 capitulos completos de 2.128-3.815 caracteres, con el detector Tencent Zhuque (API) y el pipeline Clean-Chunk. La tasa de "humanidad" es la metrica del detector propio; no equivale a MMLU, HumanEval ni GSM8K.

| Version | Humanidad media texto completo | Humanidad por bloque | Proporcion AI evidente | Capitulos sin AI evidente | Texto completo 100% humano | Retencion de entidades clave |
|---|---:|---:|---:|---:|---:|---:|
| Borrador original (RAW) | 0,00% | 0,00% (0/120) | 50,34% | 0/10 | 0/10 | n.d. |
| 4B-ORPO-v7.2 (Clean-Chunk) | 80,45% | 83,18% (89/107) | 4,31% | 6/10 | 3/10 | 49/50 (98%) |
| **4B-ORPO-v7.3 (este modelo)** | **86,52%** | **87,50% (91/104)** | **2,16%** | **8/10** | **4/10** | **50/50 (100%)** |

No se publican resultados en muestras estandar (MMLU, HumanEval, GSM8K, C-Eval). No hay datos de latencia ni de rendimiento en el benchmark citado.

## Requisitos de hardware

- VRAM para BF16 con pesos completos (~9,32 GB): aproximadamente 12 GB o mas si se deja margen para KV cache a 4.096 tokens.
- VRAM reducida con LoRA GGUF sobre Qwen3.5-4B-Q4_K_M: 6 GB, segun la propia model card, con 43-50 tok/s en ese setup.
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060 6 GB, RTX 4060 Ti, RTX 4090, A10, L4, A100) para el modo LoRA GGUF; 12 GB o mas (RTX 3080 Ti, 4080, A10G, L40, A100) para el modo BF16 con vLLM.
- Cabe en GPU de consumo: si, la version LoRA GGUF es el caso de uso principal.
- Opciones de despliegue: Transformers (Qwen3_5ForConditionalGeneration, por encima de AutoModelForCausalLM), vLLM (ejemplo dado con --max-model-len 4096 --dtype bfloat16), llama.cpp (llama-server con --lora y --reasoning off --reasoning-budget 0), SGLang segun la model card.
- Throughput conocido: 43-50 tok/s con llama.cpp y el LoRA GGUF en 6 GB; para vLLM no se publican numeros.
- Tamano del repositorio: 9,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| Qwen3.5-4B-Novel-DeAI-v7.3 | ~4B (Qwen3.5-4B) | 4.096 (configurado) | Apache-2.0 | Reescritura chino "de-AI" |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Apache-2.0 | Modelo generalista multimodal |
| 4B-ORPO-v7.2 (mismo autor, version previa) | ~4B | No disponible | No disponible | Mismas tecnicas, version anterior |
| Qwen3.5-27B (referencia del autor para produccion) | ~27B | No disponible | No disponible | Reescritura de mayor calidad, no cabe en 6 GB |

No se han identificado en la informacion disponible otros modelos publicos de la misma tarea (reescritura "de-AI" de novela web china). No hay datos de benchmarks comparativos con esos modelos.

## Limitaciones y advertencias

- El modelo solo habla chino; no producira resultados utiles fuera de ese idioma.
- Debe usarse con enable_thinking=False; si se activa el razonamiento, los resultados se degradan porque no se entreno con cadenas de pensamiento.
- La calidad cae en textos muy largos por bloque: la propia model card advierte de que un 4B con 3.000 caracteres de entrada tiende a reciclar el texto original en la segunda mitad; es obligatorio trocear en 280-350 caracteres.
- Riesgo de deriva semantica y de alucinacion al reescribir: aunque la retencion de entidades es del 100% en la muestra del autor (50/50), la fidelidad debe comprobarse en textos largos y con muchos datos numericos.
- Riesgo de "over-humanizacion": las frases hechas y el ritmo son el propio objetivo, pero un uso intensivo puede producir registro coloquial o irregular que no encaje con un genero formal.
- Los benchmarks publicados son internos, sobre 10 capitulos y con un detector comercial (Tencent Zhuque) cuyo funcionamiento no se describe; no hay evaluacion independiente.
- Detalle tecnico critico: al cargar el LoRA a mano sobre Qwen3.5-4B hay que usar Qwen3_5ForConditionalGeneration; con AutoModelForCausalLM el modelo degenera al base.
- Licencia Apache-2.0 del ajuste, pero el modelo base y los datos de entrenamiento no se describen con detalle: conviene revisar la licencia y los terminos de Qwen3.5-4B antes de uso comercial.
- No hay evidencia de soporte de tool calling, agentes ni vision en este ajuste aunque el base sea multimodal.
- Sesgos: no se documentan; al estar entrenado solo con prosa china de novela web heredara los sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soiyu/Qwen3.5-4B-Novel-DeAI-v7.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del autor (Clean-Chunk y CLIs de llama.cpp / vLLM / Transformers): https://github.com/soiyu/Qwen3.5-Novel-DeAI
- Detector gratuito de "AI-idad" en chino (MiniZhuque-4B-JEV): https://aishownow.cn/nair/checker.html
- Estudio web de reescritura Gaibi (modelo 27B de la misma coleccion): https://aishownow.cn/nair/
- Paper, blog y demo oficiales del ajuste: no disponible en la informacion proporcionada.
