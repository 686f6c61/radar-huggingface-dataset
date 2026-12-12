# Platoverse/pplx-embed-v2-context-0.6b-onnx-int8

## Resumen

`Platoverse/pplx-embed-v2-context-0.6b-onnx-int8` es una exportación cuantizada a ONNX Runtime del modelo de embeddings contextuales `perplexity-ai/pplx-embed-v2-context-0.6b` de Perplexity AI, publicada por el usuario Platoverse como componente del proyecto Platonic Search. El modelo original resuelve el problema de generar representaciones vectoriales densas y contextualizadas de documentos y consultas para búsqueda semántica, y esta versión lo reempaqueta para su ejecución en navegador y en CPU mediante WebGPU y ONNX Runtime.

La arquitectura combina un backbone de texto híbrido con 12 capas que alterna bloques `GatedDeltaNet` (atención lineal con estado recurrente, capas pares) y `MultiHeadAttention` bidireccional (capas impares), más una torre de visión de 12 bloques ViT con convolución temporal-2 plegada algebraicamente a una única multiplicación de matrices. El resultado es un modelo multimodal de aproximadamente 0,6 mil millones de parámetros almacenados en INT8/FP16, con un payload multimodal de 899.352.587 bytes (857,69 MiB) y un fichero de pesos de texto compartido de 698.957.824 bytes.

Su relevancia actual radica en que permite ejecutar un encoder multimodal de embeddings íntegramente en el cliente (navegador con WebGPU) con paridad numérica verificada frente al oráculo PyTorch en FP64 (`cos >= 0.999968` en texto), lo que habilita búsqueda semántica privada sin servidor y despliegues de bajo coste. Está publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 bloques GatedDeltaNet (atención lineal, capas 0,2,4,6,8,10) + 6 bloques MultiHeadAttention bidireccional (capas 1,3,5,7,9,11); torre de visión ViT de 12 bloques con Conv3d temporal-2 plegada a MatMul |
| Parametros totales | Aproximadamente 0,6 mil millones (modelo base); payload multimodal de 899.352.587 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas de rendimiento llegan a S=1.280 tokens) |
| Tipos de cuantizacion | INT8 con escalas FP16 (vocabulario `e8` block-32; `MatMulNBits` `w8` simétrico block-32, `accuracy_level=1` en `linear_attn.*`); pesos FP16 almacenados / FP32 en cómputo en `mlp.*` y `self_attn.*` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `.onnx` + ficheros externos `.onnx_data`); requiere ONNX Runtime 1.32.0 + WebGPU 0.6.0 |

## Arquitectura y entrenamiento

El export reproduce el backbone del modelo original de Perplexity AI con una alternancia estricta de capas: seis capas de `com.microsoft:GatedDeltaNet` con `chunk_size=16` en las posiciones pares y seis capas de `com.microsoft:MultiHeadAttention` bidireccional en las impares. El pooling por span se realiza dentro del grafo mediante `pool_weights`, seguido de una proyección contextual en FP32 y una activación `Int8Tanh`. La variante multimodal incorpora una torre de visión ViT de 12 bloques con almacenamiento FP16 y cómputo FP32, un backbone conjunto texto-visión con estrategia `project-then-pool` y MRoPE 3D entrelazado con proporciones `[11, 11, 10]` y posiciones separadoras fraccionarias `x.5`.

La cuantización es selectiva: vocabulario en INT8 con bloques de 32 y escalas FP16, matrices de atención lineal en `MatMulNBits` de 8 bits, y capas MLP y de auto-atención mantenidas en FP16/FP32 para preservar precisión. La paridad frente al oráculo PyTorch en FP64 se verificó con coseno mínimo de 0,999968 en texto y 0,999956–0,999971 en la cadena visión-backbone, con cero NaN y entre el 99,95 % y el 100 % de valores dentro de ±1 código INT8. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto contextualizados para búsqueda semántica y recuperación densa.
- Embeddings multimodales: procesa texto e imagen a través de la torre ViT y el backbone conjunto.
- Pooling por span dentro del grafo, lo que permite obtener representaciones agregadas de fragmentos sin postprocesado externo.
- Ejecución en navegador mediante WebGPU y en CPU mediante ONNX Runtime, con paridad numérica verificada entre proveedores de ejecución.
- Variantes con máscara y sin máscara (`no_mask`) para distintos flujos de recuperación.
- Soporte de atención lineal con estado recurrente (`GatedDeltaNet` y `LinearAttention`) que reduce el coste computacional en secuencias largas.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Búsqueda semántica en el navegador: el modelo se ejecuta íntegramente en el cliente con WebGPU, de modo que los documentos y las consultas no abandonan el dispositivo; es adecuado por su tamaño de 857,69 MiB y su paridad numérica con el modelo original.
- Recuperación aumentada (RAG) en el borde: generar embeddings de fragmentos de documentación en una extensión o aplicación de escritorio sin depender de una API externa, aprovechando la variante `no_mask` para lotes de pasajes.
- Búsqueda multimodal de productos o capturas: indexar imágenes y texto con el mismo espacio vectorial mediante la torre ViT de 12 bloques y el backbone conjunto, útil en catálogos donde la consulta es textual y el resultado visual.
- Indexación por span de documentos largos: el pooling dentro del grafo con `pool_weights` permite obtener vectores por sección sin segmentar manualmente el texto antes de la inferencia.
- Asistentes de documentación técnica en local: desplegar el encoder en CPU (por ejemplo, un i7-9750H con 6 hilos) para responder consultas sobre manuales, con latencias de 53,9–62,9 ms a 16 tokens y 290,9–314,7 ms a 512 tokens.
- Deduplicación y agrupación semántica de contenidos: calcular similitudes coseno entre embeddings para eliminar duplicados en pipelines de ingesta, con la ventaja de que el modelo cabe en un único fichero de pesos compartido.
- Búsqueda privada en aplicaciones de notas: integrar el encoder en una app de escritorio o web para búsqueda por significado sobre notas personales, sin coste de servidor y con licencia MIT que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB, etc.) en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Escenario | Hardware | Secuencia | Latencia |
|---|---|---|---|
| pplx-embed-v2-context-0.6b-onnx-int8 (`no_mask`) | NVIDIA RTX 2060, D3D12 WebGPU | S=16 | 53,9–62,9 ms |
| pplx-embed-v2-context-0.6b-onnx-int8 (`no_mask`) | NVIDIA RTX 2060, D3D12 WebGPU | S=512 | 290,9–314,7 ms |
| pplx-embed-v2-context-0.6b-onnx-int8 (`no_mask`) | NVIDIA RTX 2060, D3D12 WebGPU | S=1.280 | 952,4–1.036,4 ms |
| Aceleración frente a `pplx-embed-context-v1-0.6b` | RTX 2060 WebGPU | global | 1,98x |
| Aceleración frente a `pplx-embed-context-v1-0.6b` | Intel i7-9750H (6 hilos) | global | 2,14x |

Paridad numérica verificada: coseno mínimo de 0,999968 en texto frente al oráculo PyTorch FP64, 0,999956–0,999971 en la cadena visión-backbone, y 1,000000 entre WebGPU y CPU.

## Requisitos de hardware

- VRAM estimada: el payload multimodal ocupa 857,69 MiB (899.352.587 bytes), más los pesos de texto compartidos de 698.957.824 bytes; en la práctica, reservar entre 1 y 2 GB de memoria para grafos y activaciones.
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor verificó una NVIDIA RTX 2060 con backend D3D12. GPU de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 2 GB de VRAM y soporte WebGPU (RTX 2060 o superior, integradas recientes).
- Opciones de despliegue: ONNX Runtime 1.32.0 con WebGPU 0.6.0 (navegador o nativo), y ejecución en CPU con ONNX Runtime (verificado en Intel i7-9750H con 6 hilos). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,9–62,9 ms a S=16, 290,9–314,7 ms a S=512 y 952,4–1.036,4 ms a S=1.280 en RTX 2060; aceleración global de 1,98x en GPU y 2,14x en CPU frente a la versión anterior del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Platoverse/pplx-embed-v2-context-0.6b-onnx-int8 | ~0,6 B | No disponible (probado hasta 1.280 tokens) | Texto + imagen | MIT | ONNX INT8/FP16 |
| perplexity-ai/pplx-embed-v2-context-0.6b (base) | ~0,6 B | No disponible | Texto + imagen | MIT | PyTorch |
| pplx-embed-context-v1-0.6b (versión anterior) | ~0,6 B | No disponible | Texto | No disponible | No disponible |

La comparación de calidad frente a otros encoders de la misma categoría (por ejemplo, modelos de embeddings de 0,5–1 B parámetros) no está disponible en la información proporcionada. La única comparación cuantitativa documentada es de velocidad: 1,98x en GPU y 2,14x en CPU frente a `pplx-embed-context-v1-0.6b` en configuración `no_mask`.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación para este modelo; al ser un encoder de embeddings, el riesgo de alucinación se traslada al sistema de recuperación que lo use.
- La longitud máxima de contexto no está documentada; las mediciones solo cubren hasta 1.280 tokens, por lo que no hay garantía de comportamiento en secuencias más largas.
- Los idiomas soportados no están especificados en la model card; no se puede asumir cobertura multilingüe sin verificación.
- La cuantización INT8 introduce desviaciones de hasta ±1 código frente al oráculo FP64; aunque la paridad es alta (coseno >= 0,999956), aplicaciones que requieran precisión extrema deberían usar el modelo base en PyTorch.
- Dependencia estricta de ONNX Runtime 1.32.0 y WebGPU 0.6.0; otras versiones pueden romper la compatibilidad de los grafos.
- El modelo está pensado para Platonic Search y su pipeline de recuperación; no se documentan garantías de uso general fuera de ese contexto.
- La licencia MIT permite uso comercial, pero se debe mantener la atribución a `perplexity-ai/pplx-embed-v2-context-0.6b` (commit `91073e9a1fa6f797033647ee7acc6ff27aad77fb`).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Proyecto Platonic Search: https://github.com/Platoverse/Platonic-Search
- Informe de paridad (`v2_context_parity_report.json`) y fichero de pin (`v2_context_g4_pin.json`): referenciados en el repositorio del modelo.
