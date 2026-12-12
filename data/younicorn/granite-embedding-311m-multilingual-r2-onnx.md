# Younicorn/granite-embedding-311m-multilingual-r2-ONNX

## Resumen

`granite-embedding-311m-multilingual-r2-ONNX` es una republicación en formato ONNX del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base a grafos ONNX en múltiples precisiones (fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8 y una variante propietaria `yd-q4sf16`), empaquetados todos en un único repositorio de 5,1 GB. Su propósito es facilitar el despliegue del modelo de embeddings en entornos donde ONNX Runtime es la vía preferente: Python, C++, C#, transformers.js o aceleradores NPU/TensorRT.

El modelo base es un codificador de embeddings de 311 millones de parámetros, orientado a recuperación de información (retrieval) y búsqueda semántica multilingüe. La conversión conserva la licencia Apache 2.0 del original y mantiene una fidelidad alta respecto al grafo float32 de referencia: la similitud coseno de las salidas se sitúa en torno al 99,6-99,9 % en las métricas de recuperación reportadas (ndcg10 sobre bitext-fr-en y squad-en).

La relevancia de esta ficha radica en que permite desplegar un modelo de embeddings de tamaño medio con un consumo de VRAM muy contenido (entre 914 MB y 1.297 MB según precisión en una RTX 4070 Ti) y con velocidades de 3.700-4.200 ítems/s en GPU. Es una opción práctica para pipelines RAG y búsqueda semántica en producción donde se prioriza el coste por consulta frente a la fidelidad absoluta al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de embeddings; el repo usa grafos ONNX con arquitectura ModernBERT según los tags) |
| Parámetros totales | 311 millones (según el nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), mxfp4 (bloques de 32), q4 (pesos 4 bits, cómputo fp32), q4f16 (pesos 4 bits, cómputo fp16), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, cómputo fp16) |
| Idiomas soportados | multilingüe (según el nombre del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de los tags del repositorio, que apuntan a ModernBERT. Se trata, por tanto, de un codificador transformer bidireccional de 311 millones de parámetros orientado a la generación de embeddings densos para recuperación y similitud semántica. No se han publicado en la información proporcionada datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO; el modelo base es de IBM y su model card original no se incluye en esta ficha.

La innovación técnica de esta republicación no está en el entrenamiento, sino en la ingeniería de conversión: se ofrecen nueve precisiones distintas construidas a partir de un grafo float32 de referencia (no publicado), con una variante propietaria `yd-q4sf16` ("Youni Dynamic") que promedia 4,5 bits y ejecuta con cómputo float16, pensada para GPU, CPU y wasm, con WebGPU cuando no hay MatMul a 8 bits. Las variantes que perdían calidad fueron descartadas y no se listan. Los pesos externos (`.onnx_data`) acompañan a cada grafo, de modo que cualquier programa de ONNX Runtime puede cargarlos directamente.

## Capacidades

- Generación de embeddings densos para búsqueda semántica y recuperación de información (retrieval).
- Similitud semántica entre pares de textos (frase-texto, texto-texto).
- Recuperación multilingüe: el modelo base está etiquetado como multilingüe; la lista exacta de idiomas no está disponible.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, TensorRT, NPU y CPU.
- Soporte de cuantizaciones que cubren desde fp16 (máxima fidelidad) hasta `yd-q4sf16` (195 MB, mínimo consumo).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en producción: indexar un corpus documental y consultarlo con el grafo `fp16` o `q4f16` en GPU para obtener embeddings de consulta con baja latencia (más de 3.700 ítems/s medidos en una RTX 4070 Ti), adecuado para motores de búsqueda internos.
- Pipelines RAG (retrieval-augmented generation): usar la variante `q8` o `q4` en CPU para generar embeddings de fragmentos de documentos en servidores sin GPU, con 312-865 MB de peso y fidelidad superior al 99,6 % en ndcg10 respecto a float32.
- Deduplicación y clustering de textos: calcular similitudes coseno entre documentos para agrupar noticias, tickets o registros duplicados; la variante `yd-q4sf16` (195 MB) permite ejecutarlo en el navegador vía wasm/WebGPU.
- Búsqueda multilingüe transfronteriza: aprovechar la naturaleza multilingüe del modelo base para recuperar documentos en un idioma a partir de consultas en otro, con la precisión medida en el par fr-en (ndcg10 del 99,88 % en `fp16`).
- Clasificación zero-shot por similitud: comparar embeddings de textos contra embeddings de etiquetas descriptivas para categorizar correos, reseñas o incidencias sin entrenamiento adicional.
- Despliegue en dispositivos con NPU: usar las variantes `int8` o `int16` (917 MB) en aceleradores neuronales para inferencia de embeddings en edge computing con bajo consumo energético.
- Integración en aplicaciones .NET o C++: cargar los grafos ONNX directamente desde C# o C++ sin dependencia de Python, útil para sistemas empresariales que ya usan ONNX Runtime.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad y velocidad de la conversión ONNX, no benchmarks académicos del modelo base (MMLU, HumanEval, etc.).

| Precisión | Tamaño | Calidad (ndcg10 bitext-fr-en / squad-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 624 MB | 99,88 % / 82,07 % | 4.206,8 ítems/s | 1.297 MB |
| fp8 | 313 MB | 99,75 % / 81,55 % | no disponible | no disponible |
| int16 | 917 MB | 99,88 % / 82,10 % | no disponible | no disponible |
| int8 | 917 MB | 99,88 % / 80,75 % | no disponible | no disponible |
| mxfp4 | 462 MB | 99,75 % / 81,85 % | no disponible | no disponible |
| q4 | 865 MB | 99,88 % / 82,23 % | no disponible | no disponible |
| q4f16 | 465 MB | 99,63 % / 82,33 % | 3.767,4 ítems/s | 1.119 MB |
| q8 | 312 MB | 99,75 % / 80,72 % | no disponible | no disponible |
| yd-q4sf16 | 195 MB | 99,75 % / 81,78 % | 3.968,7 ítems/s | 914 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones CPU-only. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: 914 MB (`yd-q4sf16`), 1.119 MB (`q4f16`) y 1.297 MB (`fp16`) medidos en una RTX 4070 Ti; el resto de precisiones no reportan cifra de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las variantes medidas; RTX 4070 Ti como referencia de las mediciones. Para `fp8` se requiere hardware con soporte FP8 (TensorRT); para `mxfp4`, GPUs con FP4.
- Cabe en GPU de consumo: sí, todas las variantes medidas caben holgadamente en tarjetas de 8 GB o menos (RTX 3060, RTX 4060, RTX 4070).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, TensorRT, NPU (int8/int16), CPU (q4, q8), wasm (`yd-q4sf16`).
- Latencia y throughput: 4.206,8 ítems/s en `fp16`, 3.767,4 ítems/s en `q4f16` y 3.968,7 ítems/s en `yd-q4sf16`, medidos en RTX 4070 Ti. El resto de precisiones no reporta velocidad.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de embeddings (por ejemplo, de la familia BGE, E5 o GTE), por lo que no es posible establecer una comparativa numérica fiable. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| granite-embedding-311m-multilingual-r2-ONNX | 311 M | no disponible | Apache 2.0 | ONNX (9 precisiones) |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | no disponible | Apache 2.0 | safetensors (formato original) |
| Alternativas de embeddings multilingües | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoría (BGE-M3, multilingual-e5, etc.) queda como "no disponible" al no haberse proporcionado sus métricas en la información de partida.

## Limitaciones y advertencias

- Es una conversión de terceros (usuario Younicorn), no una publicación oficial de IBM; la fidelidad y el mantenimiento dependen de ese autor.
- El grafo float32 de referencia no se publica, por lo que no es posible verificar la conversión contra el original desde el propio repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (12 de diciembre de 2026): no hay evidencia de uso en producción ni de validación comunitaria.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización; las cuantizaciones agresivas (`mxfp4`, `yd-q4sf16`) pueden degradar la calidad en dominios distintos a los medidos (fr-en y squad-en).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones semánticamente plausibles pero incorrectas en dominios especializados.
- Limitaciones de idioma: el modelo base se declara multilingüe, pero no se detalla la lista de idiomas ni la cobertura real; las métricas publicadas solo cubren francés-inglés e inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base original de IBM antes de redistribuir.
- El tamaño del repo (5,1 GB) incluye todas las precisiones; descargar solo la variante necesaria para evitar consumo de disco innecesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/granite-embedding-311m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
