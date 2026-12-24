# Xylolabs/Qwen3-Reranker-4B-DEEPX

## Resumen

Qwen3-Reranker-4B-DEEPX es una version cuantizada y compilada del modelo Qwen/Qwen3-Reranker-4B, preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El modelo base es un reranker de texto de 4.000 millones de parametros desarrollado por el equipo Qwen (familia Qwen3), disenado para reordenar documentos candidatos devueltos por un sistema de recuperacion segun su relevancia respecto a una consulta. Los grafos DXNN v9 en precision mixta 6/8 bits permiten ejecutar la inferencia sin GPU en una tarjeta M.2 de bajo consumo.

La relevancia del modelo radica en que traslada un reranker de 4B a hardware de borde con NPU, con un pico de memoria de 3,38 GiB en DRAM de la NPU y un tiempo por par de 1,56 s en un Ryzen 5 9600X. En las pruebas del autor, el modelo emite la misma decision binaria que la version FP32 de PyTorch en 16 de 16 pares y ordena correctamente 8 de 8 pares de consulta-documento, con una diferencia media de P(yes) de 0,0011 frente a FP32. Esto lo hace adecuado para entornos donde no se dispone de GPU pero si de un acelerador NPU de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base Qwen3-Reranker-4B, compilado a grafos DXNN v9 (formato propietario DEEPX) en precision mixta 6/8 bits |
| Parametros totales | 4B (segun la model card del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32k tokens en el modelo base; la inferencia en NPU usa `--ctx 512` en el ejemplo de la model card |
| Tipos de cuantizacion | precision mixta 6/8 bits (DXNN v9); no se detallan esquemas por capa |
| Idiomas soportados | 100+ idiomas en el modelo base (incluye lenguajes de programacion); la model card del fork DEEPX no lista idiomas explicitamente |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-Reranker-4B) |
| Formato de pesos | grafos DXNN v9 empaquetados con `dxrt` (no safetensors ni GGUF); repo de 10,8 GB |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Qwen3-Reranker-4B, un modelo de reranking de texto construido sobre los modelos densos de la familia Qwen3. El reranker no genera texto libre: recibe un par consulta-documento formateado con la plantilla de chat del reranker Qwen3 y emite dos logits en la ultima posicion, que corresponden a los tokens `9693` (`yes`) y `2152` (`no`). La puntuacion final es `softmax([logit[2152], logit[9693]])[1]`, es decir, la probabilidad del token `yes`.

La contribucion especifica de Xylolabs es la compilacion a grafos DXNN v9 para la NPU DX-M1: 127 grafos puntuan token a token y 108 grafos de prompt leen 16 tokens por llamada compartiendo los mismos pesos. En total ocupan 3,38 GiB de DRAM de la NPU, y el paquete completo (grafos, tokenizer y pesos) suma 7,6 GB. El autor no publica detalles sobre el proceso de cuantizacion por capa ni sobre el dataset de calibracion.

## Capacidades

- Reranking de texto: asigna una probabilidad de relevancia a cada par consulta-documento para reordenar resultados de un sistema de recuperacion.
- Ranking binario: emite una decision `yes`/`no` sobre la relevancia del documento, lo que permite fijar un umbral (0,5 en las pruebas publicadas) para filtrado.
- Capacidad multilingue heredada del modelo base: mas de 100 idiomas y codigo.
- Soporte de instrucciones definidas por el usuario en el modelo base para adaptar el comportamiento a tareas o dominios concretos.
- Ejecucion en NPU DX-M1 sin GPU, con runtime abierto dx-open-runtime.
- Inferencia determinista con grafo fijo de 512 tokens de contexto en el ejemplo publicado.
- No incluye generacion de texto libre, tool calling ni capacidades de vision en esta variante.

## Casos de uso

- Reordenacion en pipelines de busqueda locales: integrar el modelo como segunda etapa de un buscador (recuperacion de primer nivel mas reranking con el modelo) en entornos sin GPU, usando la NPU DX-M1 para reducir latencia y consumo.
- Atencion al cliente en lenguaje natural: reordenar respuestas candidatas de una base de conocimiento para priorizar la mas relevante antes de mostrarsela al usuario, con la ventaja de ejecutarse en hardware de bajo coste.
- Recuperacion de documentos en dispositivos de borde: desplegar el reranker en un dispositivo on-premise (por ejemplo, un servidor industrial o un kiosco) que procesa consultas sobre documentacion tecnica sin enviar datos a la nube.
- Filtrado de resultados en sistemas de RAG: puntuar y filtrar pasajes recuperados antes de pasarselos a un LLM generador, reduciendo alucinaciones al excluir contextos poco relevantes.
- Clasificacion y bitext mining: reutilizar la puntuacion de relevancia para tareas de clasificacion de pares o mineria de textos paralelos, tal como reporta la documentacion original de Qwen3 Embedding.
- Evaluacion offline de sistemas de recuperacion: ejecutar comparativas de calidad con un modelo de 4B en hardware NPU para ahorrar horas de GPU.
- Procesamiento en areas con restricciones de GPU: escenarios donde el coste o la disponibilidad de GPU son limitantes y la NPU DX-M1 es la opcion viable.

## Benchmarks y rendimiento

Las metricas publicadas por el autor corresponden a la DX-M1 M.2 (PCIe 3.0 x4, firmware 2.8.1), Ryzen 5 9600X, `dxm1-open 3.2.2` y `dx_open_llm` v0.5.0:

| Metrica | Valor |
|---|---|
| Misma decision que FP32 (umbral 0,5) / pares en orden correcto | 16/16 / 8/8 |
| Diferencia media de P(yes) frente a FP32 | 0,0011 |
| Tiempo por par (106 tokens de media) | 1,56 s |
| Primer token con prompt de 128 tokens | 1,76 s |
| Decode posterior | 103,5 ms/tok |
| Tamano de descarga, grafos y pack | 7,6 GB |
| Memoria en NPU | 3,38 GiB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que las puntuaciones de reranking se obtuvieron el 2026-12-23 sobre 16 pares EN/KO frente a PyTorch FP32; no se aportan metricas del modelo base Qwen3-Reranker-4B en el README.

## Requisitos de hardware

- Hardware de inferencia: NPU DEEPX DX-M1; la model card informa de una tarjeta M.2 con enlace PCIe 3.0 x4.
- Memoria en NPU: 3,38 GiB para los 127 grafos de token y los 108 grafos de prompt.
- Tamano en disco: 7,6 GB para la descarga, grafos y pack (repo de 10,8 GB).
- CPU: se ha validado con un Ryzen 5 9600X y `--threads 6`.
- GPU: no se necesita GPU para esta variante; no se documentan requisitos de VRAM.
- Software: Linux, driver dxm1-open, runtime dx-open-runtime v0.5.0 (compilado en Rust con `dx_open_llm`).
- No cabe en GPU de consumo: la variante DEEPX esta compilada para NPU DX-M1; para GPU habria que usar el modelo base Qwen/Qwen3-Reranker-4B y opciones de despliegue genericas (no documentadas en esta model card).
- Latencia publicada: 1,56 s por par de 106 tokens de media; 1,76 s para el primer token con prompt de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento disponible |
|---|---|---|---|---|---|
| Qwen3-Reranker-4B-DEEPX (este) | 4B | 32k en el base; 512 en el ejemplo NPU | Apache 2.0 | NPU DX-M1 con dxrt | 16/16 y 8/8 frente a FP32; 1,56 s por par en DX-M1 |
| Qwen/Qwen3-Reranker-4B | 4B | 32k | Apache 2.0 | GPU/CPU generica | Model card original con benchmarks no incluidos en esta informacion |
| Qwen3-Reranker-0.6B | 0,6B | no disponible en la informacion | Apache 2.0 | GPU/CPU | no disponible |
| Qwen3-Reranker-8B | 8B | no disponible en la informacion | Apache 2.0 | GPU/CPU | no disponible |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card DEEPX es un fork de la de Qwen3-Reranker-4B; los benchmarks de calidad de recuperacion del modelo base no se reproducen en esta ficha y solo se aportan pruebas sobre 16 pares EN/KO.
- El ejemplo de inferencia usa `--ctx 512`, muy por debajo del contexto de 32k del modelo base, por lo que documentos largos no pueden procesarse sin ajustar la configuracion del pack.
- La cuantizacion 6/8 bits introduce una desviacion media de 0,0011 en P(yes) respecto a FP32; puede haber pares marginales donde la decision cambie segun el umbral elegido.
- La variante requiere hardware DEEPX DX-M1 y software especifico; no es portable directamente a GPU ni a otros aceleradores.
- Se desconocen detalles del dataset de calibracion y de validacion fuera de los 16 pares del autor; el riesgo de alucinacion o de sesgo no esta cuantificado en la informacion disponible.
- El modelo base es multilingue (100+ idiomas), pero la validacion del fork se limita a pares EN/KO.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar el NOTICE del repositorio para cumplir las atribuciones.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por DEEPX Co., Ltd.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-4B-DEEPX
- Modelo base Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio de runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Blog Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Archivo de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-Reranker-4B-DEEPX/blob/main/BENCHMARKS.md
- Paper referenciado (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
