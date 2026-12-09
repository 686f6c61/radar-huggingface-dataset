# ThalisAI/solstice-prism-t5gemma2b

## Resumen

Solstice Prism es un codificador de texto compacto desarrollado por ThalisAI como parte de la familia Solstice, orientada a la generación de sprites de pixel art. Su función es convertir un prompt descriptivo en la condición latente de forma `[64, 2304]` que consume el modelo de imagen Solstice 80M, sustituyendo al codificador del modelo T5Gemma-2b original con el que se entrenó dicho generador. Se trata, por tanto, de un modelo de destilación y no de un modelo generativo: su salida es un tensor de características, no texto.

El modelo parte de `google/t5gemma-s-s-prefixlm` (la variante small del T5Gemma de Google) y se afina para aproximar el comportamiento del codificador de `google/t5gemma-2b-2b-ul2`, que tiene 2,6 mil millones de parámetros. Prism lo reduce a unos 57,3 millones de parámetros (57.605.632 según los pesos en safetensors), aproximadamente el 2 % del tamaño del profesor, manteniendo el mismo tokenizador, las mismas entradas y la misma forma de salida, de modo que es intercambiable sin cambios en el pipeline de Solstice.

Su relevancia práctica radica en el despliegue: al pesar unos 117 MB en ONNX fp16, puede ejecutarse en el navegador vía WebGPU y transformers.js, en CPU o en una GPU pequeña junto al modelo de imagen, sin descargas con control de acceso. La licencia es la de los términos de uso de Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5Gemma (variante small), adaptado como codificador de características con cabecera de pooling |
| Parametros totales | 57.605.632 (57,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud fija de entrada y salida) |
| Tipos de cuantizacion | fp16 (ONNX); fp32 en safetensors; no se documentan otras |
| Idiomas soportados | no disponible (entrenado sobre prompts en inglés, no se declara cobertura multilingüe) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |
| Dimension de salida | tokens `[64, 2304]` y pooled `[2304]` |
| Modelo base | google/t5gemma-s-s-prefixlm |
| Modelo profesor | encoder de google/t5gemma-2b-2b-ul2 |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es T5Gemma, un transformer encoder-decoder que combina el encoder de Gemma con un decoder T5, en su variante small. En este modelo concreto se emplea únicamente la parte del encoder, con una cabecera que produce dos salidas: una secuencia de tokens de forma `[64, 2304]` y un vector agregado (pooled) de `[2304]`. La mitad de los parámetros corresponde a la tabla de vocabulario del tokenizador Gemma, lo que explica que 57 M de parámetros ocupen tan poco en la práctica.

El entrenamiento es un proceso de destilación desde el codificador de T5Gemma-2b (2,6 B) hacia el modelo small, usando prompts de sprites y ajustando la salida para que coincida con la del profesor en coseno, tanto a nivel de token como a nivel agregado. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables a un codificador). La innovación principal es la reducción de tamaño con preservación de la interfaz: mismo tokenizador, mismas entradas y mismo tensor de salida, lo que permite sustituir el profesor por el estudiante sin tocar el generador de imágenes. Se distribuye además una versión ONNX fp16 compatible con ONNX Runtime Web y WebGPU para inferencia en navegador.

## Capacidades

- Codificación de texto a condición latente: transforma un prompt de sprite en el tensor `[64, 2304]` que consume Solstice 80M.
- Salida pooled: genera además un vector agregado `[2304]` por prompt.
- Prompt vacío: devuelve ceros, lo que permite condicionamiento nulo (unconditional guidance).
- Compatibilidad directa con el tokenizador Gemma: mismos ids que el tokenizador de Python (6.873 de 6.873 prompts de prueba coincidentes con transformers.js 3.x).
- Ejecución en navegador: ONNX fp16 con WebGPU y transformers.js, sin instalación.
- Ejecución en CPU y GPU pequeña: pensado para correr junto al modelo de imagen.
- No genera texto: es un extractor de características, no un modelo de lenguaje.
- No soporta tool calling, agentes ni razonamiento multi-paso: fuera de su ámbito.
- Capacidades multilingües: no documentadas; el entrenamiento se basa en prompts en inglés.

## Casos de uso

- Generación de sprites en el navegador: Prism codifica el prompt del usuario y lo pasa a Solstice 80M dentro de una aplicación web con WebGPU, sin backend ni descarga con control de acceso, gracias a sus 117 MB en fp16.
- Sustitución directa del codificador T5Gemma-2b: en pipelines existentes de Solstice basta con cambiar el checkpoint, ya que mantiene tokenizador, entradas y forma de salida `[64, 2304]`.
- Inferencia en CPU: para entornos sin GPU, el modelo corre en CPU con ONNX Runtime a un coste muy inferior al del profesor de 2,6 B.
- Despliegue en GPU de consumo: puede convivir con el modelo de imagen en una GPU pequeña, liberando VRAM que el codificador de 2,6 B ocuparía.
- Prototipado rápido de herramientas de pixel art: al ser ligero y sin gating, permite iterar sobre prompts y condicionamientos en local sin infraestructura.
- Condicionamiento nulo y guidance: la salida a ceros para prompt vacío facilita implementar classifier-free guidance en el generador.
- Evaluación de pipelines de destilación: sirve como caso de estudio de sustitución de un codificador grande por uno pequeño manteniendo la interfaz.

## Benchmarks y rendimiento

Los datos publicados miden la fidelidad de Prism frente al codificador de T5Gemma-2b (bf16) sobre prompts no vistos durante el entrenamiento. El coseno por token compara la salida de ambos codificadores token a token (1,0 es idéntico); el coseno pooled compara el vector agregado.

| Conjunto de prompts | Prompts | Coseno por token | Coseno pooled |
|---|---:|---:|---:|
| Prompts de forma libre | 115 | 0,953 | 0,988 |
| Captions de showcase | 36 | 0,958 | 0,996 |
| Prompts cortos de showcase | 36 | 0,979 | 0,994 |
| Prompts de galería | 144 | 0,966 | 0,996 |
| Objetos cotidianos | 36 | 0,962 | 0,996 |
| Captions con erratas (held-out) | 96 | 0,944 | 0,989 |
| Captions en mayúsculas (held-out) | 50 | 0,930 | 0,990 |
| Captions acortados o reordenados (held-out) | 74 | 0,967 | 0,993 |
| Palabras de diccionario (held-out) | 260 | 0,922 | 0,969 |

Además se reporta una métrica de solapamiento de siluetas de sprites generados con el mismo ruido por ambos codificadores (Solstice 80M, estudiante de 20 pasos, dos semillas y cuatro para showcase), donde 1,0 indica la misma forma; el autor indica que los sprites suelen coincidir en sujeto y composición pero a menudo difieren en detalles y paleta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: mínima; el modelo en fp16 ONNX ocupa unos 117 MB, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para navegador (por ejemplo, integradas modernas o dedicadas); en servidor, cualquier GPU con suficiente VRAM para el modelo de imagen que acompaña.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual e incluso en CPU.
- Despliegue: transformers (Python), ONNX Runtime (Python), ONNX Runtime Web con WebGPU y transformers.js en navegador; también es compatible con llama.cpp/Ollama en la medida en que se exporte, aunque no se documenta.
- Latencia y throughput: no disponibles de forma numérica; el autor destaca que es lo bastante ligero para correr en navegador y junto al modelo de imagen en una GPU pequeña.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Función | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Solstice Prism (este modelo) | 57,3 M | 64 tokens | Codificador de condición para Solstice 80M | Gemma | Hugging Face, ONNX, navegador |
| T5Gemma-2b (profesor) | 2,6 B | mayor, no especificado | Codificador de condición original | Gemma | Hugging Face (gated) |
| google/t5gemma-s-s-prefixlm | variante small | no disponible | Modelo base T5Gemma small | Gemma | Hugging Face |

La comparación relevante es con el profesor: Prism ofrece una aproximación con coseno pooled de 0,97-0,996 en la mayoría de conjuntos a cambio de una reducción de tamaño de aproximadamente 45 veces, a costa de diferencias en detalles y paleta de los sprites. Frente al modelo base, Prism añade la cabecera de codificación y el ajuste por destilación. No se dispone de comparación con otros codificadores de texto para difusión en la información proporcionada.

## Limitaciones y advertencias

- Es una aproximación: los sprites generados suelen coincidir en sujeto y composición con los del profesor, pero a menudo difieren en detalles y paleta; el autor recomienda usar T5Gemma cuando el entorno lo permita.
- No es un modelo generativo de texto: no debe emplearse para generación, razonamiento ni código.
- Contexto muy corto: 64 tokens fijos, con truncación de prompts más largos.
- Idiomas: no se declara soporte multilingüe; el entrenamiento se basa en prompts en inglés y el rendimiento en otros idiomas no está medido.
- Sensibilidad a variaciones: el coseno por token baja a 0,922 en palabras de diccionario y a 0,930 en captions en mayúsculas, lo que indica mayor desviación en entradas atípicas.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use, con las obligaciones y restricciones que impone Google.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el condicionamiento puede producir sprites que no correspondan fielmente al prompt en detalles finos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- Requiere `trust_remote_code=True` en transformers para cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m
- Demo en navegador (Space): https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Modelo profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia Gemma: https://ai.google.dev/gemma/terms
