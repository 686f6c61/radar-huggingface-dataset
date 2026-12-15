# zen21/books-in-matrix

## Resumen

`zen21/books-in-matrix` es un repositorio experimental de Hugging Face publicado por el usuario `zen21` que contiene una coleccion de redes neuronales diminutas entrenadas desde cero, cada una sobre un unico libro de dominio publico. El objetivo no es generar texto, sino almacenar y reconstruir el libro original byte a byte a partir de los pesos de la red, funcionando como un mecanismo de compresion neuronal con verificacion criptografica (SHA-256).

Tecnicamente, cada libro se trocea en bloques de 252 bytes y cada bloque se asocia a una clave de 4 tokens (un marcador y el indice del bloque codificado en tres bytes). Cada modelo es un transformer byte-level de estilo Qwen3 (RoPE, RMSNorm, QK-norm, SwiGLU) con embeddings propios, entrenado exclusivamente sobre su libro y reentrenado para que los pesos sobrevivan al redondeo a enteros de 8 bits con una escala por fila. Existen dos modos: libros "exact" (la red sola reconstruye el libro desde las claves) y libros "compact" (la red predice cada byte y un pequeno flujo aritmetico codificado, `stream.bin`, selecciona el correcto).

Es relevante como demostracion de investigacion sobre memorizacion en redes neuronales, compresion extrema y reproducibilidad bit a bit entre plataformas. El repositorio no contiene texto de los libros, solo pesos y, en su caso, flujos aritmeticos, y el autor declara que solo se incluyen obras de dominio publico o publicadas con permiso. El tamano del repo aparece como 0.0 GB en los metadatos, sin datos publicados de parametros totales ni de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-level de estilo Qwen3 (RoPE, RMSNorm, QK-norm, SwiGLU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (bloques de 252 bytes con clave de 4 tokens) |
| Tipos de cuantizacion | Pesos en enteros de 8 bits con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors; decodificadores en Python y Node.js; demos HTML |

## Arquitectura y entrenamiento

Cada modelo es un transformer byte-level pequeno con arquitectura inspirada en Qwen3: RoPE para codificacion posicional, RMSNorm, QK-norm en la atencion y activacion SwiGLU en el bloque feed-forward. Cada libro dispone de sus propios embeddings y se entrena desde cero unicamente con el contenido de ese libro. El proceso incluye un reentrenamiento especifico para que los pesos cuantizados a 8 bits (un entero por peso y una escala por fila) mantengan la fidelidad de reconstruccion.

El mecanismo de recuperacion divide el libro en bloques de 252 bytes; el bloque i se identifica con una clave de 4 tokens compuesta por un marcador y el indice i en tres bytes, de modo que las claves no se almacenan. En los libros "exact" la red reconstruye el libro completo byte a byte a partir de esas claves. En los libros "compact" la red predice cada byte y un flujo aritmetico (`stream.bin`) desambigua la eleccion, logrando un tamano varias veces menor que el texto original. El decodificador JavaScript implementa exp, log, sin, cos y raiz cuadrada a partir de aritmetica IEEE 754 en orden fijo para garantizar probabilidades identicas bit a bit en cualquier maquina o navegador. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset (cada modelo se entrena solo con su libro).

## Capacidades

- Memorizacion exacta de libros: reconstruccion byte a byte del texto original a partir de las claves de bloque, verificada contra el SHA-256 del libro.
- Compresion neuronal: modo "compact" con flujo aritmetico que reduce el tamano respecto al texto original.
- Decodificacion por bloques: extraccion de un unico bloque (`--chunk`) a partir de su clave en libros exactos.
- Verificacion de integridad: comprobacion automatica de SHA-256 en cada reconstruccion.
- Reproducibilidad multiplataforma: decodificadores en Python (3.10+) y Node.js (18+), con probabilidades identicas bit a bit.
- Ejecucion en navegador: demos HTML por libro (`books/<book>/demo.html`).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni capacidades multilingues; el modelo esta especializado en una unica tarea de recuperacion.

## Casos de uso

- Archivado reproducible de obras de dominio publico: almacenar el libro como pesos de red mas un flujo aritmetico y reconstruirlo con verificacion SHA-256, garantizando integridad sin conservar el texto en claro en el repositorio.
- Investigacion sobre memorizacion en redes neuronales: estudiar cuanta informacion puede memorizar un transformer pequeno y como el reentrenamiento para cuantizacion a 8 bits afecta a la fidelidad de recuperacion.
- Benchmark de compresion neuronal: comparar el tamano de los pesos y del flujo aritmetico frente a compresores clasicos (gzip, zstd, xz) sobre el mismo corpus.
- Pruebas de reproducibilidad numerica: usar los decodificadores Python y JavaScript para validar que implementaciones de exp, log, sin, cos y raiz cuadrada en IEEE 754 producen resultados identicos entre plataformas.
- Educacion y divulgacion: demostraciones en navegador (`demo.html`) que muestran como una red diminuta puede reconstruir un libro, adecuadas para talleres de machine learning.
- Distribucion de contenido con licencia permisiva: al liberarse bajo CC0-1.0, los pesos y decodificadores pueden reutilizarse sin restricciones en proyectos derivados o en entornos de investigacion.
- Pruebas de cuantizacion extrema: evaluar el impacto de pesos de 8 bits con escala por fila en la exactitud de reconstruccion de un modelo entrenado especificamente para sobrevivir a ese redondeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de modelos diminutos con pesos en enteros de 8 bits, la huella es muy reducida, pero no se publican cifras concretas.
- GPU recomendadas: no disponible; la decodificacion descrita se ejecuta en CPU (Python o Node.js) y en navegador, sin requerir GPU.
- Cabe en GPU consumer: no disponible como dato explicito; por el diseno (modelos diminutos y decodificadores en CPU/navegador) no se requiere GPU dedicada.
- Opciones de despliegue: scripts `decode.py` (Python 3.10+, con `huggingface_hub`, `torch`, `safetensors` y `numpy`), `decode.js` (Node.js 18+, usa todos los nucleos de CPU) y demos HTML en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (compresion neuronal o memorizacion byte-level en redes diminutas) en la informacion disponible.

## Limitaciones y advertencias

- Cada modelo esta entrenado para un unico libro y una unica tarea de recuperacion; no generaliza a otros textos ni tareas.
- No es un modelo de lenguaje utilizable para generacion, razonamiento, codigo ni conversacion.
- Los libros "compact" requieren Node.js 18+ para decodificar, ya que el flujo aritmetico necesita aritmetica bit-identica entre plataformas.
- El repositorio no contiene el texto de los libros; la reconstruccion depende de disponer de los pesos y, en su caso, de `stream.bin`.
- Solo se incluyen obras de dominio publico o publicadas con permiso segun el autor; no se detalla la lista de libros en la informacion disponible (se referencia `catalog.json`).
- No se publican datos de parametros, contexto, idiomas ni benchmarks, lo que limita la evaluacion cuantitativa.
- Licencia CC0-1.0: sin restricciones conocidas para uso comercial, aunque la responsabilidad sobre los derechos de las obras subyacentes recae en quien las utilice.
- Riesgo de alucinacion no aplicable en el sentido habitual: la salida se verifica contra el SHA-256 del libro original, por lo que cualquier desviacion se detecta.

## Enlaces

- Hugging Face: https://huggingface.co/zen21/books-in-matrix
