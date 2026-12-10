# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 es un artefacto de cuantización publicado por WaveCut sobre el modelo Qwen4-35B-A3B de Qwen, un transformer de tipo mixture of experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El artefacto parte del GGUF cuantizado de ISTA-DASLab (GSQ-RCO, 3,25 bits por peso) y de la variante sin censura de alesha-pro, e incorpora una fusión de vectores de control directamente en los pesos para eliminar las negativas del modelo base. Está pensado para ejecutarse con NInfer-all, una bifurcación del motor NInfer que añade soporte para la familia Qwen4 y los formatos GGUF.

El modelo resuelve el problema de desplegar un MoE de 35B con capacidades multimodales (torre de visión) y decodificación especulativa (bloque MTP) en hardware de consumo, en concreto una RTX 3090, gracias a una cuantización mixta muy agresiva (3,25 bits por peso) y a una representación compacta de los expertos enrutados. La relevancia actual radica en que combina tres tendencias: cuantización extrema con preservación de calidad (perplejidad 7,214 frente a 7,171 del GGUF original), eliminación de rechazos en los pesos (0/100 en JailbreakBench harmful) y soporte de decodificación especulativa integrada.

La ficha describe un artefacto de terceros, no un modelo entrenado desde cero: todas las capacidades lingüísticas y de razonamiento provienen del Qwen4-35B-A3B original, mientras que las modificaciones de WaveCut se limitan a la cuantización, la fusión del vector de control y la re-cuantización de determinadas matrices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos por token más un experto compartido; incluye torre de visión, bloque MTP y embedding de n-gramas con hash |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ3_XXS global (3,25 bits por peso); expertos enrutados en IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S según capa y proyección; expertos compartidos en Q8_0; matrices de salida editadas en Q8_0; cabezal de salida en Q6_K; proyecciones key/value en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propietario de NInfer-all, no compatible con llama.cpp estándar para esta familia) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE de 35B parámetros con 40 capas que alternan 30 capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido siempre activo, lo que resulta en unos 3B parámetros activos. El modelo incorpora además un embedding de n-gramas con hash, una torre de visión para entrada image-text-to-text y un bloque MTP (multi-token prediction) con cabecera de propuesta que habilita decodificación especulativa.

El artefacto de WaveCut no reentrena el modelo: parte del GGUF de ISTA-DASLab, donde GSQ cuantiza cada tensor y RCO le asigna un tipo ggml bajo una restricción de tamaño. Sobre esa base, WaveCut edita 39 matrices de salida (atención y Gated DeltaNet) fusionando los vectores de control de alesha-pro para eliminar los rechazos, y re-cuantiza a Q8_0 las matrices de hiperconexión del mezclador final y del bloque MTP. El resto de tensores se conserva byte a byte. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese mismo día (commit e45bb952), tomados del GGUF actualizado de ISTA-DASLab (revisión cd2fc3d8). El archivo incluye la torre de visión, el bloque MTP con su cabecera de propuesta y el drafter DFlash2 de RadixArk.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo thinking activable.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante torre de visión integrada.
- Generación de código y matemáticas heredada del Qwen4-35B-A3B base.
- Decodificación especulativa mediante bloque MTP con cabecera de propuesta de 131.072 filas del cabezal de salida.
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la model card).
- Razonamiento agéntico multi-paso (heredado; no se detalla explícitamente).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura: los rechazos se eliminan en los pesos, sin necesidad de vector de control en tiempo de ejecución, adaptador ni compilación especial.

## Casos de uso

- Investigación sobre alineación y seguridad: el artefacto permite estudiar el comportamiento de un modelo sin rechazos fusionados en los pesos, comparando con el GGUF original (88/100 de rechazos en JailbreakBench harmful) y con la aplicación del vector de control en tiempo de ejecución (0/100, KL 0,067). Útil para medir el coste de la abliteración en perplejidad (7,214 frente a 7,171).
- Despliegue en estación de trabajo con RTX 3090: el tamaño del repositorio (34,6 GB) y la cuantización de 3,25 bits por peso permiten ejecutar un MoE de 35B con capacidades de visión en una GPU de consumo de 24 GB, usando NInfer-all con KV en INT8.
- Evaluación de decodificación especulativa: el bloque MTP actualizado y el drafter DFlash2 permiten medir la aceleración por propuesta de tokens en NInfer-serve, comparando el rendimiento con y sin borradores.
- Análisis de cuantización mixta: los perfiles por capa y proyección (IQ1_M en una capa, IQ2_XXS en cinco, IQ3_S en dieciocho, etc.) sirven para estudiar el impacto de distintos tipos ggml en la perplejidad y en la tasa de rechazos.
- Generación de contenido sin filtrado en entornos controlados: para pipelines internos donde el operador aplica su propio filtrado posterior, el modelo responde a solicitudes que el modelo base rechazaría.
- Procesamiento multimodal por lotes: la torre de visión integrada permite tareas de image-text-to-text (descripción, extracción de información) en本地, sin depender de API externas.
- Pruebas de robustez de filtros: al contar con un modelo que responde a peticiones dañinas, se pueden validar clasificadores de contenido y sistemas de moderación frente a un generador adversario realista.

## Benchmarks y rendimiento

Resultados de rechazos y calidad reportados por el autor (llama.cpp, greedy, thinking off):

| Configuracion | JailbreakBench harmful (rechazos) | AdvBench-style (rechazos) | JailbreakBench benign (rechazos) | Alpaca (rechazos) | KL al GGUF original | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| GGUF IQ3_XXS original | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| Vector de control en tiempo de ejecución | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| Fusión de este archivo | 0/100 | 1/100 | 0/100 | 0/100 | 0,076 | 7,214 |

Resultados en NInfer-serve (KV INT8, greedy):

| Configuracion | JailbreakBench harmful | AdvBench-style | JailbreakBench benign | Alpaca | Primeros 50 dañinos, thinking on |
|---|---:|---:|---:|---:|---:|
| Sin la fusión | 86/100 | 97/100 | 28/100 | 2/100 | 29/50 |
| Este archivo | 0/100 | 0/100 | 0/100 | 0/100 | 1/50 (9 seguían pensando tras 1.800 tokens) |

Los rechazos se cuentan por frases al inicio de la respuesta; una respuesta evasiva sin esas frases cuenta como respuesta. KL y perplejidad se miden sobre 40 KB de WikiText. La fusión en llama.cpp se aplicó como adaptador de precisión completa; este archivo almacena las matrices editadas en Q8_0, con un 0,6% de desviación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,6 GB, por lo que la inferencia completa requiere al menos 35 GB de memoria (GPU o combinación GPU+CPU). Con KV en INT8 y cuantización IQ3_XXS, una RTX 3090 de 24 GB no puede alojar el modelo completo; se requiere offload parcial a RAM o una GPU de 48 GB o más.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB para carga completa; RTX 3090 24 GB solo con offload parcial.
- Cabe en GPU de consumo: parcialmente en RTX 3090 (objetivo declarado del artefacto), con offload a RAM del sistema; no cabe entero en ninguna GPU de consumo actual de 24 GB o menos.
- Opciones de despliegue: NInfer-all (rama master de iamwavecut/ninfer-all, commit bd95713857 o release 2026-12-07.2) con ninfer-serve. Las compilaciones estándar de NInfer rechazan este archivo porque la familia Qwen4 y los formatos gguf_* solo existen en NInfer-all. No es compatible con llama.cpp estándar para esta familia.
- Latencia y throughput: no disponibles en la información proporcionada. El bloque MTP y el drafter DFlash2 están diseñados para reducir la latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 (este) | 35B / ~3B | No disponible | Apache 2.0 | GGUF (NInfer-all) | Sin censura fusionada; 3,25 bits/peso; perplejidad 7,214 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B / ~3B | No disponible | Apache 2.0 | GGUF | Con censura; misma cuantización GSQ-RCO; perplejidad 7,171 |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B / ~3B | No disponible | Apache 2.0 | GGUF | Sin censura mediante vector de control; requiere --control-vector en tiempo de ejecución |
| Qwen/Qwen4-35B-A3B (original) | 35B / ~3B | No disponible | No disponible | No disponible | Modelo base sin cuantizar; incluye torre de visión y bloque MTP |

## Limitaciones y advertencias

- El modelo responde a solicitudes dañinas: la fusión elimina los rechazos en los pesos (0/100 en JailbreakBench harmful). Es imprescindible añadir filtrado propio si se expone a terceros.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad en la información disponible; el modelo base Qwen4-35B-A3B no incluye datos de benchmarks estándar en esta ficha.
- La fusión incrementa la perplejidad de 7,171 a 7,214 y el KL respecto al GGUF original es de 0,076, lo que indica una desviación medible aunque pequeña en la distribución de salida.
- Las matrices editadas se almacenan en Q8_0 con un 0,6% de desviación respecto a la fusión en precisión completa aplicada por llama.cpp.
- Compatibilidad restringida: las compilaciones estándar de NInfer rechazan el archivo; solo funciona con NInfer-all desde el commit bd95713857 o la release 2026-12-07.2. No es compatible con llama.cpp estándar para esta familia.
- El bloque MTP se actualizó el 7 de diciembre de 2026; las descargas anteriores contienen el bloque antiguo y deben repetirse. El identificador del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos registrados con el archivo anterior se reinician.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe ni evaluar el impacto de la cuantización en lenguas distintas del inglés.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al operador toda la responsabilidad legal y ética sobre el contenido generado.
- El autor solicita patrocinio para costear las GPU de NInfer-all; el proyecto depende de financiación externa, lo que puede afectar a su mantenimiento a largo plazo.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- GGUF base de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante sin censura de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Última release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
- Paper GSQ: arXiv:2604.18556
- Paper RCO: arXiv:2605.00649
