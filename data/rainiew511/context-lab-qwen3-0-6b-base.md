# rainiew511/context-lab-qwen3-0.6b-base

## Resumen

`rainiew511/context-lab-qwen3-0.6b-base` es una exportación a ONNX de Qwen3-0.6B-Base (commit `da87bfb`), realizada por el autor rainiew511 para alimentar Context Lab, una aplicación web que ejecuta el modelo en el navegador y visualiza cómo el contexto modifica sus predicciones y sus pesos de atención. No es un modelo nuevo ni reentrenado: los pesos son los originales de Qwen3-0.6B-Base, convertidos de bfloat16 a float16 y exportados a ONNX con un grafo modificado para exponer estados intermedios.

La relevancia de esta ficha es acotada: se trata de un artefacto de interpretabilidad y docencia, no de un modelo para producción. Su valor está en que permite inspeccionar atención por capa y por cabeza, estados ocultos en cada nivel y una lectura de tipo logit lens, además de ofrecer variantes cuantizadas a 8 y 4 bits para demostrar empíricamente el efecto del redondeo de pesos sobre las respuestas.

El repositorio ocupa 6,4 GB y contiene tres grafos ONNX (`model.onnx`, `model-8bit.onnx`, `model-4bit.onnx`), ficheros de verificación frente a PyTorch, el tokenizador original y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B-Base), exportado a ONNX con atención eager |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el grafo exportado (T de 2 a 1.024) |
| Tipos de cuantizacion | float16 (almacenamiento) con calculo en float32; variantes cuantizadas simetricas por grupos de 32 a 8 bits (256 niveles) y 4 bits (16 niveles) con el cuantizador de pesos de ONNX Runtime |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model-8bit.onnx`, `model-4bit.onnx`) |

Capas y cabezas deducidas del grafo: 28 capas (`attn.0` a `attn.27`, `feed_forward_switches` de longitud 28) y 16 cabezas por capa (`head_switches` de forma [28, 16]). Vocabulario de 151.936 tokens (`lens_logits` de forma [29, 151.936]).

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B-Base: un transformer decoder-only de 28 capas y 16 cabezas de atención, con pesos originales en bfloat16. La exportación no altera el entrenamiento ni añade datos: el modelo se carga con atención eager para que el grafo pueda devolver los pesos de atención de todas las capas y los estados ocultos, y se le añaden interruptores multiplicativos (`head_switches`, `attention_switches`, `feed_forward_switches`) que permiten anular cabezas o bloques completos (zero ablation). Un interruptor de cabeza multiplica la salida de esa cabeza antes de la proyección de salida de la capa; los de atención y feed-forward multiplican lo que esas partes suman al flujo residual, de modo que una capa con ambos a 0 propaga su entrada sin cambios.

El grafo también calcula un logit lens: `lens_logits` de forma [29, 151.936] aplica la normalización final y el unembedding al estado oculto en `lens_position` tras los embeddings (fila 0) y tras cada capa (fila r corresponde a después de la capa r-1). La última fila coincide con los logits propios del modelo en ese token. Internamente cada peso pasa por un Cast a float32 y todos los cálculos se ejecutan en float32, porque con aritmética float16 ONNX Runtime Web 1.31.1 sobre WebGPU producía probabilidades de siguiente token con desviaciones de hasta 0,045 respecto a PyTorch float32 (Apple M5 Pro, 2 de diciembre). Una pasada hacia delante sobre la secuencia completa, sin caché KV.

Validación declarada: sobre ONNX Runtime CPU, con todos los interruptores a 1, las diferencias máximas frente a PyTorch float32 fueron de 1,3e-5 en pesos de atención y 9,2e-6 en probabilidades de siguiente token, medidas sobre 64 y 256 tokens aleatorios y 16 prompts. Las variantes de 8 y 4 bits no se reentrenaron: se redondearon de forma simétrica por grupos de 32 números con una escala compartida; la tabla de embeddings conserva float16 y la capa de salida y el lens comparten una copia redondeada de la tabla de palabras. La versión de 4 bits usa el operador `MatMulNBits` de ONNX Runtime; la de 8 bits almacena enteros de 8 bits reconstruidos a float32 mediante Cast, Mul por la escala del grupo y Reshape antes de un MatMul convencional, más rápido en WebGPU.

## Capacidades

- Generación de texto autorregresiva en el rango de 2 a 1.024 tokens de entrada, con logits de salida.
- Inspección de atención: devuelve `attn.0` a `attn.27`, cada uno con forma [1, 16, T, T].
- Inspección de estados ocultos: devuelve `hidden.0` a `hidden.28` (embeddings y salida de cada capa).
- Logit lens por capa en una posición configurable mediante `lens_position`.
- Ablación por interruptores: anulación de cabezas individuales, de la atención por capa y del feed-forward por capa.
- Demostración del efecto de la cuantización mediante las variantes de 8 y 4 bits con las mismas entradas y salidas.
- Ejecución en navegador mediante ONNX Runtime Web (WebGPU/WebAssembly) y en CPU con ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Docencia de interpretabilidad en el navegador: Context Lab carga `model.onnx` y muestra cómo cambian las predicciones y la atención al modificar el contexto, sin necesidad de infraestructura GPU ni de instalar Python.
- Análisis de ablación de cabezas: con `head_switches` a 0 en cabezas concretas se observa qué cabezas son responsables de una predicción, útil para estudiar circuitos en un modelo de 0,6B accesible en portátil.
- Estudio del logit lens: comparar `lens_logits` fila a fila permite ver en qué capa emerge la respuesta correcta y documentar el fenómeno en clases o artículos, con la advertencia de que las capas intermedias no se entrenaron para dar respuestas.
- Demostración del impacto de la cuantización: el ejemplo de Fake news de Context Lab muestra que el original y el de 8 bits responden "Nvidia" al plan real y "Apple" a la noticia falsa, mientras el de 4 bits responde "Nvidia" (76,8 %) al plan real pero "a" (13,9 %, con "Apple" segundo al 11,4 %) a la noticia falsa; es un caso reproducible para explicar el redondeo de pesos.
- Integración en aplicaciones web educativas: el grafo devuelve todos los tensores intermedios en una sola pasada, lo que simplifica la visualización sin orquestar múltiples llamadas al modelo.
- Verificación de portabilidad ONNX: los ficheros `check.json`, `check-8bit.json` y `check-4bit.json` sirven como referencia de tolerancias numéricas para quien exporte modelos similares y necesite comparar frente a PyTorch.
- Evaluación de requisitos de memoria en navegador: el repositorio documenta el ajuste `optimization.disable_specified_optimizers` con `ConstantFolding;FuseFp16InitializerToFp32NodeTransformer`, necesario para no superar los 4 GiB de memoria WebAssembly, lo que lo convierte en una referencia práctica para despliegues ONNX Web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos de rendimiento son las tolerancias frente a PyTorch y el ejemplo cualitativo de Fake news descrito en la sección de casos de uso.

| Comprobacion | Resultado |
|---|---|
| Diferencia maxima en pesos de atencion frente a PyTorch float32 (ONNX Runtime CPU, todos los interruptores a 1) | 1,3e-5 |
| Diferencia maxima en probabilidades de siguiente token frente a PyTorch float32 | 9,2e-6 |
| Condiciones de la medida | 64 y 256 tokens aleatorios, 16 prompts |
| Desviacion con aritmetica float16 en ONNX Runtime Web 1.31.1 sobre WebGPU | Hasta 0,045 en probabilidades de siguiente token (Apple M5 Pro, 2 de diciembre) |

## Requisitos de hardware

- VRAM estimada: el grafo principal ocupa 1.192.524.798 bytes (unos 1,19 GB) en disco con pesos float16, pero al cargarse en float32 los pesos efectivos rondan los 2,4 GB; la variante de 8 bits ocupa 982.270.686 bytes y la de 4 bits 684.220.899 bytes.
- Memoria WebAssembly: el autor advierte de que, sin desactivar `ConstantFolding` y `FuseFp16InitializerToFp32NodeTransformer`, los optimizadores crean copias float32 de los pesos y se superan los 4 GiB de memoria de WebAssembly.
- GPU recomendadas: no se especifican. La ejecución documentada es en CPU con ONNX Runtime (validación) y en navegador con ONNX Runtime Web sobre WebGPU (Apple M5 Pro); la variante de 8 bits está diseñada para ser más rápida en WebGPU.
- GPU de consumo: por tamaño (0,6B parámetros en float32, aproximadamente 2,4 GB de pesos más activaciones), cabe en cualquier GPU de consumo con 4 GB o más de VRAM, aunque el autor no publica pruebas en tarjetas concretas.
- Opciones de despliegue: ONNX Runtime (CPU y Web), ONNX Runtime Web con WebGPU o WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato ONNX con salidas intermedias y sin caché KV no es directamente compatible con esos servidores.
- Latencia y throughput: no disponibles. El grafo no usa caché KV y procesa la secuencia completa en una pasada, con T limitado a 1.024.

## Comparativa con modelos similares

No se han publicado datos de benchmarks en la informacion disponible que permitan comparar rendimiento. La comparación se limita a características estructurales frente al modelo base original y a las variantes del propio repositorio.

| Modelo | Parametros | Contexto | Formato | Salidas extra | Licencia |
|---|---|---|---|---|---|
| rainiew511/context-lab-qwen3-0.6b-base (`model.onnx`) | 0,6B | 1.024 tokens | ONNX, pesos float16, calculo float32 | Atención por capa, estados ocultos, logit lens, interruptores de ablación | Apache 2.0 |
| Qwen/Qwen3-0.6B-Base (original) | 0,6B | No disponible en la informacion proporcionada | Safetensors bfloat16 (según la model card) | No | Apache 2.0 |
| `model-8bit.onnx` (mismo repo) | 0,6B | 1.024 tokens | ONNX, pesos de 8 bits por grupos de 32 | Las mismas que `model.onnx` | Apache 2.0 |
| `model-4bit.onnx` (mismo repo) | 0,6B | 1.024 tokens | ONNX, pesos de 4 bits por grupos de 32 (`MatMulNBits`) | Las mismas que `model.onnx` | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: los pesos son los de Qwen3-0.6B-Base y no se ha realizado ningún reentrenamiento, ni siquiera en las variantes cuantizadas.
- El grafo está pensado para inspección, no para producción: una pasada sin caché KV sobre la secuencia completa y un límite de 1.024 tokens lo hacen inadecuado como servidor de generación de texto.
- El logit lens es una lectura de estados intermedios; las capas intermedias no fueron entrenadas para producir respuestas, por lo que sus filas no deben interpretarse como predicciones fiables.
- La cuantización a 4 bits degrada de forma observable la salida: en el ejemplo documentado, el modelo de 4 bits pasa de responder "Apple" a responder "a" (13,9 %) ante la noticia falsa, con "Apple" en segundo lugar (11,4 %).
- La aritmética float16 en ONNX Runtime Web sobre WebGPU introduce desviaciones de hasta 0,045 en probabilidades de siguiente token; el autor lo mitiga calculando en float32, lo que duplica el uso de memoria frente a los pesos almacenados.
- En navegador es obligatorio configurar `optimization.disable_specified_optimizers` con `ConstantFolding;FuseFp16InitializerToFp32NodeTransformer`; de lo contrario se superan los 4 GiB de memoria WebAssembly.
- Idiomas soportados: no disponibles en la información proporcionada; no se documenta evaluación multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo base de 0,6B sin ajuste por instrucciones, no debe esperarse fiabilidad conversacional.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; el repositorio incluye el fichero LICENSE original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rainiew511/context-lab-qwen3-0.6b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Aplicación Context Lab: https://github.com/rainiew511/context-lab
- Script de exportación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/export.py
- Script de verificación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/check.py
- Commit del modelo base citado: `da87bfb`
- Commit de la primera versión sin interruptores: `aa2ddc2`
