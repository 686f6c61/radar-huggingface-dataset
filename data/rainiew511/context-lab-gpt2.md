# rainiew511/context-lab-gpt2

## Resumen

`rainiew511/context-lab-gpt2` es una exportación a ONNX de GPT-2 small (124,4 millones de parámetros), derivada del checkpoint `openai-community/gpt2` (commit `607a30d`), creada por el usuario rainiew511 para el proyecto Context Lab, una aplicación web que ejecuta el modelo en el navegador y visualiza cómo el contexto modifica las predicciones y los pesos de atención. No es un modelo entrenado desde cero: los pesos son los valores originales en float32, convertidos a ONNX sin reentrenamiento alguno.

Su valor diferencial está en el grafo exportado, que expone de forma nativa las matrices de atención de las 12 capas, los estados ocultos de cada capa y la salida de un *logit lens* en una posición configurable, además de incluir interruptores por cabeza, por capa de atención y por capa feed-forward para realizar ablaciones en tiempo de inferencia. Todo ello en una única pasada forward sobre la secuencia completa, sin caché KV y en float32.

Es relevante ahora porque permite hacer interpretabilidad mecánica reproducible (ablaciones por cabeza, *zero ablation*, lectura de estados intermedios) sin escribir código de enganche en PyTorch: basta con pasar tensores de conmutación en la entrada. El repositorio ocupa 1,5 GB y el fichero `model.onnx` pesa 497.906.822 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de GPT-2 small (12 capas, 12 cabezas de atención, dimensión de modelo 768), con atención eager |
| Parametros totales | 124,4 millones (GPT-2 small; no se indica recuento propio en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (T entre 2 y 1.024 según la firma de entrada) |
| Tipos de cuantizacion | no disponible; el grafo exportado opera en float32 (la etiqueta de cuantización aparece en los tags del repo, pero la card declara pesos float32 originales) |
| Idiomas soportados | no disponibles (heredados de GPT-2; la card no los declara) |
| Licencia | MIT (licencia MIT modificada de OpenAI, incluida en `LICENSE`) |
| Formato de pesos | ONNX (`model.onnx`, 497,9 MB); tokenizer en `tokenizer.json` y `tokenizer_config.json` |

Entradas y salidas declaradas en la model card:

| Tensor | Forma | Tipo | Descripción |
|---|---|---|---|
| `input_ids` | [1, T], T entre 2 y 1.024 | int | Tokens de entrada |
| `head_switches` | [12, 12] | float32 | Interruptor por cabeza (0 = zero ablation) |
| `attention_switches` | [12] | float32 | Interruptor por capa de atención |
| `feed_forward_switches` | [12] | float32 | Interruptor por capa feed-forward |
| `lens_position` | [1] | int64 | Token donde se lee el logit lens |
| `logits` | [1, T, 50.257] | float32 | Logits de salida |
| `attn.0` … `attn.11` | [1, 12, T, T] | float32 | Pesos de atención por capa |
| `hidden.0` … `hidden.12` | [1, T, 768] | float32 | Embeddings y salida de cada capa |
| `lens_logits` | [13, 50.257] | float32 | Logit lens en `lens_position` |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: transformer decoder-only con 12 bloques, 12 cabezas de atención, dimensión de modelo 768 y contexto máximo de 1.024 tokens. La exportación se hizo con atención eager para que el grafo pueda devolver los pesos de atención y los estados ocultos de todas las capas. Los interruptores se implementan como multiplicaciones añadidas al grafo: el de una cabeza multiplica su salida antes de la proyección de salida de la capa (0 equivale a zero ablation) y los de atención y feed-forward multiplican lo que esas partes suman al residual, de modo que una capa con ambos a 0 propaga su entrada sin cambios. El *logit lens* reutiliza la norma final y el *unembedding* sobre el estado oculto de `lens_position` en cada nivel (fila 0 tras los embeddings, fila r tras la capa r−1, fila 12 tras la capa 11).

No hubo entrenamiento ni ajuste fino: los pesos son los float32 originales de `openai-community/gpt2` convertidos a ONNX. La validación numérica se hizo en ONNX Runtime CPU con todos los interruptores a 1 sobre 64 y 256 tokens aleatorios y 16 prompts: las diferencias máximas frente a PyTorch float32 fueron de 2,0e-5 en pesos de atención y 6,9e-6 en probabilidades de siguiente token. Con partes desactivadas, comparando contra PyTorch calculando lo mismo por otra vía, las diferencias fueron 2,0e-5 y 4,3e-6; el top 10 de siguientes tokens coincidió siempre. El logit lens quedó a 4,5e-6 o menos de PyTorch, con el mismo top 10 salvo tokens con probabilidades que difieren en menos de 1e-5, y su última fila igual a los logits. Herramientas empleadas: `tools/export.py` y `tools/check.py` del repo Context Lab (commit `6feb608`), con PyTorch 2.15.0, transformers 5.24.1 y ONNX Runtime 1.32.0.

## Capacidades

- Generación de texto autorregresiva de siguiente token con GPT-2 small (vocabulario de 50.257 tokens).
- Extracción de pesos de atención de las 12 capas en una sola pasada, con formas [1, 12, T, T].
- Acceso a los estados ocultos intermedios (`hidden.0` a `hidden.12`), incluyendo embeddings y salida de cada capa.
- Logit lens en una posición arbitraria del contexto, con las 13 filas correspondientes a embeddings y a cada capa.
- Ablación por cabeza (144 interruptores), por capa de atención (12) y por capa feed-forward (12), sin modificar pesos.
- Inferencia sin caché KV: una pasada forward sobre la secuencia completa en float32.
- Ejecución en navegador mediante ONNX Runtime Web, orientada a la aplicación Context Lab.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas en la información disponible.
- Capacidades especiales: no se declaran modo de razonamiento, visión ni audio.

## Casos de uso

- Visualización didáctica de atención en el navegador: el grafo devuelve `attn.0` a `attn.11` directamente, lo que permite a Context Lab pintar qué tokens atienden a cuáles y actualizar el diagrama al cambiar el prompt sin instrumentación adicional.
- Estudios de zero ablation: fijar a 0 una entrada de `head_switches` [12, 12] y medir el cambio en los logits o en las probabilidades del siguiente token permite localizar cabezas críticas para una tarea concreta sin tocar los pesos.
- Análisis de capas por bloque: los interruptores `attention_switches` y `feed_forward_switches` permiten apagar atención o feed-forward en capas individuales (una capa con ambos a 0 actúa como identidad sobre el residual) para estudiar contribuciones por bloque.
- Lectura de predicciones intermedias con logit lens: eligiendo `lens_position` y examinando `lens_logits` [13, 50.257] se observa en qué capa emerge la respuesta correcta, útil para depurar prompts y comparar hipótesis de circuitos.
- Docencia y demos reproducibles: al ser un ONNX de 497,9 MB con tokenizer original y licencia MIT, se puede distribuir en entornos de aula y ejecutar en CPU con ONNX Runtime, con un autotest de carga incluido en `check.json`.
- Integración en pipelines de análisis de contexto: usar `hidden.0` a `hidden.12` como representaciones congeladas para sondas lineales o clasificadores ligeros que estudien sesgo o codificación de propiedades en GPT-2 small.
- Generación de texto básica en local: el modelo conserva los logits originales de GPT-2 small, por lo que puede usarse para completions de hasta 1.024 tokens en scripts de prueba con ONNX Runtime CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos reportados son de equivalencia numérica frente a PyTorch, no de calidad de tarea:

| Comprobacion | Diferencia maxima | Condiciones |
|---|---|---|
| Pesos de atencion vs. PyTorch float32 | 2,0e-5 | Todos los interruptores a 1, 64 y 256 tokens aleatorios, 16 prompts, ONNX Runtime CPU |
| Probabilidades de siguiente token vs. PyTorch | 6,9e-6 | Mismas condiciones |
| Partes desactivadas vs. PyTorch (zero ablation equivalente) | 2,0e-5 atencion / 4,3e-6 probabilidades | Interruptores a 0 comparados con corte de proyeccion en PyTorch |
| Logit lens vs. PyTorch | ≤ 4,5e-6 | Posicion inicial, intermedia y final de 64 y 256 tokens y un prompt de control; top 10 identico salvo diferencias < 1e-5 |
| Coincidencia de top 10 siguientes tokens | 100 % | Todas las comparaciones anteriores |

## Requisitos de hardware

- VRAM estimada: no publicada. El fichero `model.onnx` ocupa 497,9 MB en float32; los pesos de GPT-2 small son 124,4 millones de parámetros. La memoria adicional depende de T: las salidas `attn.0` a `attn.11` suman 12 × 12 × T × T × 4 bytes por lote, es decir, unos 602 MB en T = 1.024, más los estados ocultos `hidden.0` a `hidden.12` (13 × T × 768 × 4 bytes, unos 40,9 MB en T = 1.024).
- GPU recomendadas: no disponibles en la información del autor, que solo valida con ONNX Runtime CPU.
- GPU de consumo: no se indica compatibilidad; por tamaño de pesos el modelo cabe en cualquier GPU de consumo moderna, pero el coste dominante es el tensor de atención O(T²) que impone la salida de pesos de atención.
- Opciones de despliegue: ONNX Runtime (CPU y, presumiblemente, Web), que es lo usado en `check.json` y en Context Lab; vLLM, llama.cpp, Ollama y TGI no están mencionados ni es esperable que carguen este grafo con interruptores y salidas extra.
- Latencia y throughput: no disponibles. El modelo ejecuta siempre una pasada completa sin caché KV, de modo que el coste por paso crece con T.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rainiew511/context-lab-gpt2` (esta ficha) | 124,4 M | 1.024 | Solo equivalencia numérica con PyTorch (≤ 2,0e-5) | MIT | Hugging Face, ONNX, repo Context Lab |
| `openai-community/gpt2` | 124,4 M | 1.024 | Benchmarks de GPT-2 publicados por OpenAI; no citados en esta ficha | MIT modificada de OpenAI | Hugging Face, pesos PyTorch y TensorFlow |
| Otros modelos de la misma categoria con herramientas de interpretabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia práctica frente al GPT-2 original no está en la calidad de generación (los pesos son idénticos), sino en el grafo ONNX con salidas de atención, estados ocultos, logit lens e interruptores de ablación. Otras alternativas de interpretabilidad para GPT-2 (librerías de circuitos o TransformerLens) no se describen en la información disponible, por lo que no se comparan cifras.

## Limitaciones y advertencias

- Sesgos: hereda íntegramente los sesgos conocidos de GPT-2 small, ya que no hubo ajuste fino ni alineamiento posterior.
- Alucinaciones: al ser un modelo base de 124 millones de parámetros sin instrucción, produce completions que pueden ser factualmente incorrectas; no debe usarse como fuente de verdad.
- Logit lens: el autor advierte explícitamente de que las capas intermedias no fueron entrenadas para dar respuestas, por lo que las filas intermedias de `lens_logits` son lecturas de estados intermedios y no predicciones calibradas.
- Contexto e idioma: ventana máxima de 1.024 tokens (T entre 2 y 1.024); los idiomas no están declarados en la ficha, y GPT-2 está entrenado predominantemente en inglés.
- Sin caché KV: cada token nuevo obliga a reprocesar la secuencia completa; no es adecuado para generación interactiva con latencia estricta.
- Licencia: MIT según OpenAI, con la petición de usar GPT-2 de forma responsable e indicar claramente el contenido generado con él; el uso comercial está permitido por MIT, pero la atribución de contenido generado es una recomendación del autor original.
- Etiqueta de cuantización: el repo incluye el tag de cuantización respecto a `openai-community/gpt2`, pero la card afirma que los pesos son float32; quien necesite cuantización int8 o int4 debe convertirla por su cuenta.
- Memoria en T grande: la salida de `attn.0` a `attn.11` escala cuadráticamente con T; en ventanas de 1.024 tokens hay que reservar unos 600 MB extra solo para las matrices de atención.
- Estado del repositorio: 0 descargas y 0 likes en la información proporcionada, y validación limitada a ONNX Runtime CPU; el soporte en Web u otras GPU no está verificado en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rainiew511/context-lab-gpt2
- Modelo base: https://huggingface.co/openai-community/gpt2
- Repositorio Context Lab: https://github.com/rainiew511/context-lab
- Script de exportación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/export.py
- Script de comprobación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/check.py
