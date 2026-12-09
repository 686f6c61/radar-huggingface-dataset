# sirfyyn/Katy-27B-GGUF

## Resumen

Katy-27B-GGUF es una cuantización en formato GGUF del modelo multimodal ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario sirfyyn. El autor la distribuye como proyecto personal, orientada a ejecución local con llama.cpp sobre una única GPU de 32 GB (RTX PRO 4500 Blackwell), e incluye tres niveles de cuantización con importance matrix (IQ4_XS, IQ3_S e IQ2_S), así como una cabeza de draft DFlash2 para decodificación especulativa y el codificador visual (mmproj) para entrada de imágenes.

El modelo base es un derivado de la familia Qwen3.8 con 27B de parámetros nominales, según la nomenclatura del autor; el repositorio declara un total de 1.924.404.480 parámetros en safetensors, dato que no concuerda con la denominación "27B" y que conviene verificar antes de cualquier despliegue. La ficha del repositorio no detalla la arquitectura interna del modelo base, por lo que los datos de arquitectura, contexto nativo y entrenamiento se marcan como no disponibles cuando no aparecen explícitamente.

Su relevancia práctica reside en el empaquetado: cuantizaciones con imatrix calibrada sobre un corpus mixto (código, multilingüe, alemán, razonamiento, agéntico, datos estructurados), una cabeza especulativa que multiplica por más de dos la velocidad de decodificación en la configuración medida por el autor, y soporte de visión mediante mmproj, todo con licencia swift-open-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de Qwen3.8; arquitectura interna no documentada en la model card) |
| Parametros totales | 1.924.404.480 según safetensors del repo; denominado "27B" por el autor (discrepancia sin aclarar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el perfil de producción del autor (configurado en llama-server con `-c 262144`) |
| Tipos de cuantizacion | IQ4_XS, IQ3_S, IQ2_S (todas con importance matrix); cabeza DFlash2 en Q8_0; mmproj en BF16 |
| Idiomas soportados | No disponible (la calibración incluye piezas multilingües y alemán, pero no se declara lista de idiomas) |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Swift-1.5-Qwen3.8-27b: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo que sí documenta el autor es el proceso de cuantización: tres variantes con importance matrix calibrada sobre 250 documentos y aproximadamente 264.000 tokens, con una mezcla por tokens de código (60k), multilingüe (42k), chat en alemán (40k), razonamiento (37k), agéntico (32k), barrido de vocabulario (22k), gráficos (17k) y datos estructurados (16k). Parte del corpus de calibración proviene del pool público AtomicChat/calib-corpora; solo se distribuye la matriz resultante, no los textos.

La innovación técnica destacable es el empaquetado de decodificación especulativa: se incluye una cabeza de draft DFlash2 (z-lab/Qwen3.8-27B-DFlash2, Apache-2.0, convertida a GGUF y cuantizada a Q8_0 por el autor, con los 81 tensores del GGUF BF16 bit a bit idénticos al safetensors original) y se combina con búsqueda n-grama (`ngram-mod`) en el fork FLE de llama.cpp. El autor reporta que sin especulación el modelo decodifica a 46,6 tok/s y con DFlash2 + ngram-mod alcanza 116,6 tok/s, subiendo a 127,3 tok/s con la configuración "ng8" (n-min 8, n-max 32, n-match 16). En las 20 de 40 tareas sin repetición en la salida la ganancia baja a 79,5 tok/s (1,7x). La reproducibilidad se verificó con el binario público FLE v1.1.0 en un diseño ABAB, con diferencias de +0,3 % y -0,1 % frente a una deriva del 0,3 % y salidas idénticas token a token.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo configurable hasta 262.144 tokens.
- Entrada de imágenes (pipeline image-text-to-text): el codificador visual mmproj en BF16 permite pasar imágenes con el flag `-mm` de llama.cpp, compatible con las tres cuantizaciones.
- Razonamiento y tareas agénticas: la calibración de la imatrix incluye explícitamente bloques de razonamiento y agentic, lo que sugiere preservar esas capacidades en la cuantización.
- Generación de código: el corpus de calibración dedica 60k tokens a código, el bloque más grande.
- Capacidades multilingües, con presencia destacada de alemán en la calibración (40k tokens de chat).
- Decodificación especulativa con cabeza DFlash2 y búsqueda n-grama para acelerar la inferencia en llama.cpp (fork FLE o upstream con `draft-dflash` y `ngram-mod`).
- Soporte de tool calling / function calling: no documentado explícitamente en la model card.
- Modo thinking con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: desplegado con llama-server y 262.144 tokens de ventana, puede mantener conversaciones multi-turno con documentación extensa adjunta sin truncar, siempre que la VRAM lo permita.
- Análisis de imágenes en local: con el mmproj BF16 y el flag `-mm`, sirve para describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas sin enviar datos a la nube.
- Generación de código en estación de trabajo: el bloque de código de la imatrix (60k tokens) preserva calidad en Python y otros lenguajes; adecuado para autocompletado y revisión en un flujo local con llama.cpp.
- Procesamiento de documentos en alemán: la calibración incluye 40k tokens de chat en alemán, lo que lo hace razonable para resumen y extracción sobre textos germanoparlantes, aunque la lista oficial de idiomas no está declarada.
- Inferencia de alto rendimiento en una sola GPU de 32 GB: con la cabeza DFlash2 y ng8 se alcanzan 127,3 tok/s en la RTX PRO 4500 Blackwell medida, útil para servir a varios usuarios concurrentes en un servidor pequeño.
- Despliegue en hardware con memoria ajustada: la variante IQ2_S (9,14 GiB) permite ejecutar el modelo en GPUs de 12-16 GB o en configuraciones con offload parcial a CPU, a costa de mayor degradación de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio incluye la imatrix y tres niveles, lo que facilita medir la divergencia KL frente a BF16 en textos públicos y elegir el punto de equilibrio calidad/memoria.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad de decodificación, pero no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Configuración (RTX PRO 4500 Blackwell 32 GB, 40 tareas, temp 0, contexto 262144, KV q8_0) | Decode tok/s |
|---|---|
| Sin especulación | 46,6 |
| DFlash2 + ngram-mod | 116,6 |
| DFlash2 + ngram-mod, ng8 (n-min 8, n-max 32, n-match 16) | 127,3 (+9,1 %) |
| DFlash2 + ngram-mod, subconjunto de 20 tareas sin repetición | 79,5 (1,7x) |
| Reproducción con binario público FLE v1.1.0 (ABAB) | 127,1 / 127,5 / 127,5 / 127,45 |

El autor advierte de no dividir cifras entre bloques de medición. La calidad se evalúa mediante divergencia KL frente a BF16 con la herramienta de perplejidad de llama.cpp sobre tres textos públicos (referencia del lenguaje Python, cuatro artículos de Wikipedia en alemán y documentación de Kubernetes en alemán), pero los valores numéricos no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: IQ4_XS 14,26 GiB; IQ3_S 11,74 GiB; IQ2_S 9,14 GiB. Añadir 1,92 GiB si se usa la cabeza DFlash2 y 931 MB para el mmproj de visión.
- La caché KV con contexto 262.144 y cuantización q8_0 consume memoria adicional considerable; el autor no publica la cifra exacta y declara explícitamente que no promete qué tarjeta sostiene qué archivo con cuánto contexto.
- GPU de referencia del autor: RTX PRO 4500 Blackwell de 32 GB, con la que ejecuta IQ4_XS a contexto completo.
- Cabe en GPUs de consumo de 16 GB con IQ3_S o IQ2_S y contexto reducido; IQ4_XS requiere aproximadamente 16-24 GB según contexto y caché.
- Opciones de despliegue: llama.cpp (llama-server), fork FLE v1.1.0 con binarios Linux y Windows, y presumiblemente cualquier frontend compatible con GGUF (Ollama, LM Studio) aunque no se documenta explícitamente.
- Throughput medido: 127,3 tok/s en decodificación con especulación y 46,6 tok/s sin ella, sobre la configuración indicada.
- Comando de referencia del autor: `llama-server -m katy-27b-IQ4_XS-imat.gguf -md dflash2-katy-q8_0.gguf --spec-type draft-dflash,ngram-mod --spec-draft-n-max 5 --spec-draft-p-min 0 --spec-draft-ngl all -ngl 99 -c 262144 -fa on -ctk q8_0 -ctv q8_0 --spec-ngram-mod-n-min 8 --spec-ngram-mod-n-max 32 --spec-ngram-mod-n-match 16`, añadiendo `-mm mmproj-katy-BF16.gguf` para imágenes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Katy-27B-GGUF (este) | 1.924.404.480 según safetensors; "27B" nominal | 262.144 configurado | GGUF (IQ4_XS, IQ3_S, IQ2_S) | swift-open-license-1.0 | Incluye imatrix, cabeza DFlash2 y mmproj de visión |
| ukisai/Swift-1.5-Qwen3.8-27b | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva Katy |
| sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated | Mismo base | No disponible | GGUF IQ4_XS | No disponible | Variante del mismo autor con dirección de rechazo eliminada (abliterated) y cabeza DSpine; 152,6 tok/s en una tarjeta de 32 GB |
| z-lab/Qwen3.8-27B-DFlash2 | Cabeza de draft | No aplica | Safetensors / GGUF | Apache-2.0 | Cabeza especulativa usada por Katy, no un modelo completo |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: el repositorio declara 1.924.404.480 parámetros en safetensors frente a la denominación "27B" del autor; verificar antes de dimensionar hardware.
- La model card no documenta arquitectura, datos de entrenamiento, idiomas soportados ni resultados de benchmarks de calidad; la evaluación queda en manos del usuario.
- El autor declara que no ha medido qué tarjeta sostiene qué archivo con cuánto contexto, por lo que los requisitos de VRAM con contexto largo son estimaciones.
- La licencia swift-open-license-1.0 está etiquetada como "other" en Hugging Face y no se detallan sus términos en la información disponible; revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- La decodificación especulativa depende del fork FLE o de que upstream llama.cpp cargue correctamente la cabeza DFlash2; el autor no ha probado este último caso.
- La cuantización IQ2_S mantiene la capa MTP en Q8_0 porque los tipos IQ2 no la cuantizan sin datos en la matriz; la degradación de calidad en ese nivel no se cuantifica en la información disponible.
- El proyecto es personal y se publica "tal cual", sin garantías de mantenimiento ni soporte.
- El modelo base es un derivado de Qwen3.8; conviene verificar la licencia y restricciones del modelo original antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cabeza de draft DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante Kate (abliterated): https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Variante Tess (Qwen 4 35B-A3B): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Fork FLE, release v1.1.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v1.1.0
- Plataforma FLE Link: https://flelink.run
- Catálogo de modelos del autor: https://flelink.run/models/
- Dataset de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Vídeo "how Kate was made": https://youtu.be/Bye6WPpkxA4
- Vídeo "Kate v2, the healed quant": https://youtu.be/C-rdeBlBsNo
- Vídeo "why she writes 160 tok/s": https://youtu.be/6BXT-xaonhU
