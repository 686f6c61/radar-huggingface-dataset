# SLM-Records/fromziro__ZeroS-Micro-v1.0

## Resumen

ZeroS-Micro-v1.0 es un modelo de lenguaje de 2,87 millones de parámetros desarrollado por FromZero (autor: Paul Courneya) y publicado bajo el identificador `SLM-Records/fromziro__ZeroS-Micro-v1.0`. Nace como un experimento de eficiencia paramétrica en la escala sub-10M: originalmente concebido como un modelo centrado en matemáticas (ZeroS-Micro-Math), su buen comportamiento en pruebas de lenguaje general durante el preentrenamiento llevó al autor a adoptarlo como su modelo micro de propósito general.

Su rasgo diferencial es una arquitectura propia (tags `custom-architecture` y `custom-tokenizer`) que intercala bloques feed-forward sin parámetros basados en transformada de Hadamard con bloques SwiGLU, lo que permite apilar 18 capas dentro de un presupuesto de ~3M de parámetros. Se entrenó sobre 2.950 millones de tokens de un mix de alta densidad matemática, lógica formal, código y literatura académica.

Es relevante ahora por dos motivos: demuestra que es posible obtener un modelo funcional de lenguaje en el rango de los 3 millones de parámetros —órdenes de magnitud por debajo de los SLM habituales— y lo hace con licencia Apache 2.0 y tokenizador propio de vocabulario muy reducido (2.564 tokens), lo que lo convierte en una pieza interesante para investigación sobre arquitecturas eficientes y para despliegues en entornos extremadamente restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con FFN intercaladas: 9 capas SwiGLU y 9 capas Hadamard sin parametros; atencion GQA con XSA Attention y RoPE |
| Parametros totales | 2.869.813 (2,87M) segun la model card; los metadatos del Hub reportan 3.239.029 (3,24M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens en entrenamiento (el autor indica que puede generar mas alla en inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: hidden size 144, vocabulario de 2.564 tokens, tamaño intermedio SwiGLU 384, 3 cabezas de atencion, 1 cabeza KV (GQA), 48 dimensiones por cabeza, RoPE theta 7500,0 y embeddings de palabras compartidos (tied).

## Arquitectura y entrenamiento

La arquitectura es un transformer propio de 18 capas que alterna bloques feed-forward SwiGLU con bloques Hadamard sin parámetros. Este diseño de FFN intercaladas permite aumentar la profundidad efectiva de la red (18 capas) manteniendo acotado el recuento total de parámetros, en lugar de colocar un bloque denso en cada capa. La atencion utiliza Grouped Query Attention con 3 cabezas de consulta y 1 de clave/valor, XSA Attention, RoPE con theta de 7500,0 y embeddings ligados con el vocabulario de 2.564 tokens.

El entrenamiento consumió 2.950 millones de tokens con un mix fuertemente orientado a matemáticas, lógica formal, código y material académico. La tabla de datasets de la model card indica las proporciones: FineMath (19,4%), The Stack v3 (18,4%), FinePhrase (16,5%), Common-Pile DOAB filtrado (13,6%), Algebraic Stack (8,7%), OpenWebMath (7,8%), Common-Pile ArXiv filtrado (7,8%) y UltraData-Math (7,8%). No se detalla el número exacto de tokens ni la composición final del dataset tras el filtrado. Tampoco se ha publicado un fundamento para el ajuste de instrucciones o alineación: no figura ningún uso de RLHF, DPO ni SFT.

## Capacidades

- Generacion de texto en ingles, con foco heredado en contenido matematico, logico y academico.
- Razonamiento aritmetico basico y resolucion de problemas matematicos de baja complejidad (medido por ArithMark-3).
- Generacion y comprension de codigo en un sentido limitado, condicionado por el peso de The Stack v3 en el entrenamiento.
- Tokenizacion con vocabulario propio de 2.564 tokens (custom tokenizer).
- Capacidad multilingue: solo ingles. No hay declarada capacidad en castellano ni en otros idiomas.
- No se han declarado capacidades de tool calling, function calling, uso de agentes, pensamiento multi-paso explicito, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Investigacion de arquitecturas eficientes: servir como baseline reproducibie en el rango sub-10M para comparar el efecto de bloques Hadamard sin parametros frente a FFN densas, dado que todo el codigo de arquitectura y tokenizador es propio y la licencia es Apache 2.0.
- Experimentos de tokenizacion: el vocab de 2.564 tokens y el tokenizador propio permiten estudiar la relacion entre tamaño de vocabulario, coste de embeddings ligados y calidad resultante en datasets tecnicos.
- Prototipado de pipelines de fine-tuning a presupuesto casi nulo: con ~3M de parametros, el coste de un ciclo completo de ajuste fino en una sola GPU de gama media es minimo, util para validar recetas de entrenamiento antes de escalar.
- Generacion restringida en dispositivos extremos: un modelo de 3M de parametros con pesos en safetensors cabe con holgura en cualquier dispositivo, por lo que puede emplearse en tareas de autocompletado de plantillas o clasificacion de texto sobre hardware sin capacidad para modelos convencionales.
- Evaluacion de tecnicas de inferencia (decodificacion especulativa, cacheo de KV con GQA, extension de contexto mas alla de 1.536 tokens) sobre un modelo pequeno y barato de ejecutar.
- Base para ablaciones academicas: el mix de datos esta documentado dataset por dataset en proporciones explicitas, lo que facilita replicar o modificar el reparto y estudiar el impacto de la mezcla en un arranque de escala muy reducida.

## Benchmarks y rendimiento

| Tarea | ZeroS-Micro-v1.0 |
|---|---|
| HellaSwag | 28,46% |
| ARC-Easy | 31,27% |
| ARC-Challenge | 22,01% |
| PIQA | 53,86% |
| ArithMark-3 | 35,60% |
| Media | 34,24% |

Los resultados de la model card no incluyen comparativa con otros modelos. No se han publicado datos de benchmarks de comparacion adicionales, ni resultados por separado de HumanEval, GSM8K o MMLU en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con 2,87-3,24M de parametros, los pesos en FP32 ocupan aproximadamente 12-13 MB; en FP16/BF16 unos 6-7 MB. El coste dominante en VRAM no son los pesos sino la cache KV para 1.536 tokens, del orden de unidades de MB con 1 cabeza KV y 48 dimensiones por cabeza.
- GPU recomendadas: funciona en cualquier GPU con capacidad para cargar el modelo, incluidas GPU integradas y CPU. No requiere A100, H100 ni similares; tampoco se ha documentado soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- GPU de consumo: cabe sin problema en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y previsiblemente en moviles o SBCs via CPU si el codigo de arquitectura personalizado se porta a esos runtimes.
- Opciones de despliegue: la model card no especifica framework de inferencia; la arquitectura es `custom_code`, por lo que el despliegue requiere el codigo Python del respositorio del modelo o `trust_remote_code`. No consta conversion a GGUF ni soporte en herramientas de servido estandar.
- Latencia y throughput: no disponibles. El repositorio del Hub reporta un tamaño de 0,0 GB en el momento de la consulta y 0 descargas, por lo que no hay mediciones publicadas.

## Comparativa con modelos similares

No hay en la informacion disponible modelos comparables de la misma escala con los que contrastar resultados de forma directa. La model card no incluye tabla comparativa frente a otros SLM; y el rango sub-10M con arquitectura personalizada es atipico frente a los SLM habituales (p. ej. modelos en el rango de 100M-500M), que estan fuera del mismo presupuesto de parametros.

| Modelo | Parametros | Contexto | Licencia | Datos de benchmark |
|---|---|---|---|---|
| ZeroS-Micro-v1.0 | 2,87M (card) / 3,24M (Hub) | 1.536 | Apache 2.0 | Media 34,24% en el conjunto publicado |
| Alternativas de la misma escala | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala muy reducida: con ~3M de parametros y un vocabulario de 2.564 tokens, la capacidad para generar texto coherente a partir de prompts abiertos es muy limitada; los scores (HellaSwag 28,46%, ARC-Challenge 22,01%) estan cerca de la aleatoriedad en varias tareas, lo que debe tenerse presente si se buscan aplicaciones de produccion.
- Riesgo elevado de alucinacion: la knowledge factual aprendida es minima y no existe un post-entrenamiento documentado (RLHF/DPO/SFT) que module el comportamiento.
- Solo ingles: no hay declarada capacidad multilingue; el uso en castellano no esta soportado.
- Contexto corto: la longitud de entrenamiento es de 1.536 tokens. Aunque el autor indica que puede generar mas alla, no hay evaluacion de degradacion fuera de esa ventana.
- Dataset de entrenamiento no cerrado: la model card no especifica el numero final de tokens tras filtrar ni detalles de limpieza; existe riesgo de sesgos heredados de los corpus de codigo y academicos empleados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, pero el modelo incluye `custom_code`, de modo que quien lo despliegue debe revisar el codigo de arquitectura y tokenizador distribuido con el repositorio.
- Disponibilidad incierta: el repo del Hub figura con 0 descargas, 0 likes y actualizacion el mismo dia de creacion (31 de diciembre de 2026), sin modelo de pipeline asignado y sin pesos en el repositorio al consultar (tamaño 0,0 GB). Conviene verificar la integridad del modelo antes de adoptarlo.
- Discrepancia de parametros: la model card indica 2.869.813 parametros y los metadatos del Hub 3.239.029; la diferencia no esta explicada.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/fromziro__ZeroS-Micro-v1.0
- Repositorio de referencia citado en la model card: https://huggingface.co/fromziro/ZeroS-Micro-v1.0
- Datasets citados: HuggingFaceTB/finemath, HuggingFaceCode/stack-v3-train, HuggingFaceFW/finephrase, common-pile/doab_filtered, typeof/algebraic-stack, open-web-math/open-web-math, common-pile/arxiv_papers_filtered, openbmb/UltraData-Math.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
