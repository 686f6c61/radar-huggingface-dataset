# softandsweet/sentence-transformers-all-minilm-l6-v2-rngd-fxbx

## Resumen

Este repositorio contiene un paquete de ejecución optimizado para el modelo `sentence-transformers/all-MiniLM-L6-v2`, un encoder de frases de tipo transformer con 6 capas y 384 dimensiones de embedding. El paquete, identificado con la extensión `.fxbx`, ha sido preparado por el usuario `softandsweet` para ejecutarse sobre aceleradores NPU de Furiosa (arquitectura RNGD), mediante el SDK `fxbx` en su versión 0.9.4 o superior. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que compila el grafo de cómputo del modelo original para hardware específico.

El modelo subyacente, `all-MiniLM-L6-v2`, es un sentence encoder ampliamente utilizado para generar embeddings de frases y párrafos, con 22,7 millones de parámetros y una ventana de contexto de 256 tokens. Este paquete concreto fija la entrada a un lote de tamaño 1 y un máximo de 16 tokens, en precisión BF16, y devuelve los estados ocultos por token con forma `[1, 16, 384]`; la media enmascarada y la normalización L2 se aplican en el host, no en la NPU.

La relevancia de este artefacto es acotada: demuestra la integración de un sentence encoder popular en el stack de Furiosa mediante el formato `.fxbx`, con verificación de integridad SHA-256 de los pesos originales y compilación de 14 bloques de ejecución fusionados. Está pensado para desarrolladores que trabajen con NPUs de Furiosa y necesiten un encoder de frases de baja latencia para tareas de recuperación o similitud semántica en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, 6 capas, 384 dimensiones ocultas) |
| Parámetros totales | 22,7 millones (modelo base all-MiniLM-L6-v2) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 tokens fijos en este paquete (modelo base: 256 tokens) |
| Tipos de cuantización | BF16 en NPU; pesos originales en safetensors sin cuantizar en el repo |
| Idiomas soportados | no disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fxbx` (paquete de ejecución); pesos originales en safetensors descargados desde el checkpoint base |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder de 6 capas con 384 dimensiones ocultas y 12 cabezas de atención, destilado a partir de modelos mayores y entrenado con objetivos de similitud contrastiva para producir embeddings de frases. Este paquete no reentrena el modelo: toma el checkpoint `sentence-transformers/all-MiniLM-L6-v2` en la revisión `1110a243` y compila su grafo de ejecución para la NPU RNGD de Furiosa.

La innovación técnica del paquete reside en el proceso de compilación: el plan de ejecución mapea cada peso a su tensor original en el checkpoint, incluyendo rangos de filas para tensores empaquetados como q/k/v. El archivo `all-MiniLM-L6-v2.fxbx.merged.zip` contiene 14 bloques de ejecución fusionados, seleccionados midiendo en la propia NPU el alcance de cada fusión y verificando que ningún bloque sobrescriba sus entradas. En tiempo de carga, `fxbx` descarga el checkpoint original desde la caché de Hugging Face, verifica su SHA-256 y convierte los tensores al dtype del plan de ejecución sin escribir una copia intermedia en disco. Solo se incluye un buffer derivado (token type IDs) en `checkpoint/derived-tensors.safetensors`.

## Capacidades

- Generación de embeddings de frases: produce representaciones densas de 384 dimensiones para similitud semántica y recuperación.
- Codificación por token: devuelve estados ocultos con forma `[1, 16, 384]` para entradas de hasta 16 tokens.
- Ejecución en NPU: el cómputo de los estados ocultos se realiza en el acelerador; la media enmascarada y la normalización L2 se aplican en el host.
- Verificación de integridad: comprobación SHA-256 del checkpoint original en cada carga.
- Ejecución fusionada: uso de 14 bloques precompilados cuando el hash del plan, las versiones de Furiosa Torch/TCC y las formas de datos coinciden; en caso contrario, ejecución paso a paso.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de frases, no un modelo generativo.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base está orientado a inglés.

## Casos de uso

- Búsqueda semántica de baja latencia: el paquete procesa entradas de hasta 16 tokens en aproximadamente 1,0 ms por petición en NPU, lo que lo hace adecuado para indexar o consultar fragmentos cortos (títulos, etiquetas, consultas breves) en sistemas de recuperación.
- Deduplicación de registros cortos: comparar embeddings de campos como nombres de producto o titulares para detectar duplicados en pipelines de datos, aprovechando la ventana fija de 16 tokens.
- Clasificación de textos breves: usar los embeddings como entrada a un clasificador ligero (regresión logística, SVM) para tareas como filtrado de spam o etiquetado de tickets, con inferencia en NPU para reducir carga de CPU.
- Enrutamiento de consultas: en un sistema de atención al cliente, codificar la consulta del usuario y compararla contra un conjunto de intenciones predefinidas para dirigirla al flujo adecuado.
- Filtrado previo en pipelines RAG: descartar fragmentos irrelevantes mediante similitud coseno antes de pasarlos a un modelo generativo mayor, reduciendo el coste computacional del reranking.
- Despliegue en hardware Furiosa: escenario para equipos que ya operan NPUs RNGD y necesitan un encoder de frases integrado en su stack sin depender de GPU, con verificación de pesos y ejecución fusionada.
- Pruebas de integración del SDK `fxbx`: el paquete incluye `run.py`, que compara la salida con un valor de referencia en CPU (error L2 relativo ≤ 2e-2), útil como test de humo en entornos de CI con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. El autor reporta una única métrica de validación:

| Métrica | Valor |
|---|---|
| Error L2 relativo frente a referencia CPU | 0,0106 (umbral 2e-2) |
| Ejecuciones en NPU por petición (fusionado) | 20 (frente a 300 sin fusionar) |
| Tiempo de ejecución por petición (entrada en dispositivo) | 1,0 ms |
| Fecha y entorno de validación | 2026-11-19, servidor RNGD, fxbx 0.9.4 |

## Requisitos de hardware

- NPU Furiosa RNGD: hardware objetivo del paquete; el cómputo de estados ocultos se ejecuta en el acelerador.
- SDK requerido: `fxbx` 0.9.4 o superior (`pip install --upgrade "fxbx[weights]"`), Furiosa Torch/TCC 2026.4.0 y PyTorch 2.10.0+cpu, ejecutado desde el Python del SDK.
- Dependencia adicional: Transformers 5.20.2 para ejecutar `run.py`.
- VRAM en GPU: no aplica; el paquete está compilado para NPU. El modelo base en FP32 ocupa aproximadamente 90 MB, por lo que cabría en cualquier GPU consumer, pero este artefacto concreto no está pensado para CUDA.
- Despliegue: exclusivamente mediante `fxbx run` o el script `run.py` incluido; no se proporcionan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 1,0 ms por petición con entrada ya residente en dispositivo, según la validación del autor.
- Almacenamiento: el repositorio ocupa 0,1 GB; los pesos originales se descargan aparte desde la caché de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este paquete (MiniLM-L6-v2 + fxbx) | 22,7 M | 16 tokens fijos | `.fxbx` | Apache 2.0 | NPU Furiosa RNGD |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | safetensors, PyTorch | Apache 2.0 | CPU/GPU |
| sentence-transformers/all-MiniLM-L12-v2 | 33,4 M | 256 tokens | safetensors, PyTorch | Apache 2.0 | CPU/GPU |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | 22,7 M | 128 tokens | safetensors, PyTorch | Apache 2.0 | CPU/GPU |

La diferencia principal frente a los modelos base es el formato y el hardware: este paquete solo ejecuta en NPU Furiosa y con una ventana fija de 16 tokens, mientras que los checkpoints originales son portables entre CPU y GPU y admiten contextos mayores. No se dispone de datos de rendimiento comparativo (MTEB u otras métricas de calidad de embeddings) en la información proporcionada.

## Limitaciones y advertencias

- Ventana de entrada muy restringida: el paquete fija lote 1 y máximo 16 tokens; textos más largos deben truncarse, lo que degrada la calidad del embedding para frases largas.
- Dependencia de hardware propietario: solo funciona en NPU Furiosa RNGD con el SDK `fxbx` y versiones específicas de Furiosa Torch/TCC y PyTorch; no es portable a GPU o CPU convencionales.
- Sin datos de calidad semántica: no se han publicado evaluaciones MTEB ni comparaciones con el modelo base en tareas downstream, por lo que se desconoce si la compilación afecta a la calidad del embedding más allá del error L2 reportado.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero los embeddings pueden producir similitudes engañosas en dominios fuera de la distribución de entrenamiento del modelo base.
- Sesgos: no documentados en la información disponible; el modelo base hereda los sesgos de sus datos de entrenamiento, mayoritariamente en inglés.
- Idiomas: no se especifican; el modelo base está optimizado para inglés, por lo que su uso en castellano puede dar resultados inferiores.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del SDK `fxbx` y del runtime de Furiosa, que se distribuyen por separado.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en noviembre de 2026; no hay evidencia de uso en producción ni mantenimiento continuado.
- Ejecución fusionada condicional: si el hash del plan, las versiones del SDK o las formas de datos no coinciden, el sistema vuelve a ejecución paso a paso, con un coste de 300 ejecuciones en NPU por petición en lugar de 20.

## Enlaces

- Repositorio del paquete: https://huggingface.co/softandsweet/sentence-transformers-all-minilm-l6-v2-rngd-fxbx
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Revisión concreta del checkpoint base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
