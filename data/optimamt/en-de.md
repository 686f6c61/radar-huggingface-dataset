# OptimaMT/en-de

## Resumen

OptimaMT/en-de es una reexportación optimizada del modelo de traducción automática Xenova/opus-mt-en-de, que a su vez deriva del OPUS-MT de la Universidad de Helsinki. El autor, OptimaMT, ha reconstruido únicamente el decoder merged cuantizado en formato ONNX para aplicar el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), consiguiendo entre 2,3 y 2,5 veces más velocidad y hasta un 48 % menos de memoria tras la carga, manteniendo exactamente los mismos tokens de salida que el original. El resto de archivos del repositorio son idénticos byte a byte al modelo base.

El modelo resuelve traducción unidireccional inglés-alemán en entornos de inferencia ligera, especialmente en el navegador mediante transformers.js o en scripts Python con onnxruntime. Su relevancia actual radica en que permite desplegar traducción neuronal de calidad OPUS-MT en dispositivos con recursos limitados (escritorio, portátil, incluso navegador) sin renunciar a la fidelidad del modelo original. Forma parte de una colección de 51 pares de idiomas con el mismo esquema de nombres `OptimaMT/<src>-<tgt>`.

La arquitectura es Marian (transformer encoder-decoder), con un vocabulario de 58.101 tokens y licencia CC BY 4.0. El tamaño del repositorio es de 0,1 GB y está pensado para uso plug-and-play en pipelines de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 en el ejemplo de uso); decoder merged cuantizado |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/decoder_model_merged_quantized.onnx` reconstruido; resto de archivos idénticos al original) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura empleada por la familia OPUS-MT de la Universidad de Helsinki para traducción automática neuronal. Los pesos proceden de Helsinki-NLP/opus-mt-en-de, exportados a ONNX por Xenova en la revisión `1ca130c44c4c`. OptimaMT no reentrena ni modifica los pesos: solo altera el grafo del decoder merged cuantizado, moviendo la proyección de salida fuera de sus dos ramas y activando el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos pertenecen al modelo original OPUS-MT y no se detallan en la información proporcionada. La innovación técnica destacable es exclusivamente de despliegue: la reconstrucción del decoder permite reducir la memoria tras la carga de 495 a 269 MiB en Linux (-46 %) y de 471 a 244 MiB en Windows (-48 %), con resultados idénticos en tokens y una aceleración de 2,3 a 2,5 veces. Con los valores por defecto de ONNX Runtime la reducción es menor (-21 % en Linux, -15 % en Windows). El vocabulario tiene 58.101 tokens.

## Capacidades

- Traducción automática unidireccional inglés-alemán.
- Generación de texto de salida en alemán a partir de entrada en inglés.
- Inferencia en navegador mediante transformers.js con `dtype: "q8"`.
- Inferencia en Python con onnxruntime, sentencepiece y numpy.
- Ejecución en CPU con 4 hilos (resultados medidos en ese entorno).
- Compatibilidad con el ecosistema ONNX Runtime y sus opciones de sesión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe limitada estrictamente al par en-de.

## Casos de uso

- Traducción de pantalla en escritorio: integrado en OpenCircle (traductor de pantalla para Windows y Linux desde la v0.1.4), el modelo traduce texto capturado de la pantalla en tiempo real; su bajo consumo de memoria (244-269 MiB tras la carga) lo hace adecuado para ejecutarse en segundo plano junto a otras aplicaciones.
- Traducción en el navegador sin servidor: mediante transformers.js y `dtype: "q8"`, permite ofrecer traducción en-de en una aplicación web sin enviar texto a un backend, reduciendo latencia y preservando privacidad.
- Localización de documentación técnica: para equipos que mantienen documentación en inglés y necesitan versiones en alemán, el modelo puede integrarse en un pipeline de CI que traduzca ficheros Markdown o HTML por lotes.
- Preprocesado en pipelines de NLP: traducción previa de textos ingleses al alemán antes de aplicar modelos downstream entrenados solo en alemán (clasificación, extracción de entidades, análisis de sentimiento).
- Traducción de subtítulos y transcripciones: al ejecutarse en CPU con 4 hilos y consumir poca memoria, encaja en herramientas de escritorio que procesan ficheros SRT o VTT sin GPU.
- Prototipado rápido y pruebas A/B de traducción: al ser un drop-in del modelo original con los mismos tokens, permite sustituir Xenova/opus-mt-en-de en un proyecto existente sin cambiar la calidad de salida y con menor huella de memoria.
- Aplicaciones de escritorio ligeras: distribución dentro de binarios de Electron o Tauri donde el tamaño del repositorio (0,1 GB) y el consumo de RAM son críticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases) | BLEU 34,7 ; chrF 62,51 (greedy) |
| Identidad de tokens respecto al original | sí (mismas traducciones) |
| Memoria tras carga, Linux (`disable_quant_qdq = 1`) | 495 → 269 MiB (-46 %) |
| Memoria tras carga, Windows (`disable_quant_qdq = 1`) | 471 → 244 MiB (-48 %) |
| Memoria tras carga, Linux (defaults ONNX Runtime) | 265 → 208 MiB (-21 %) |
| Memoria tras carga, Windows (defaults ONNX Runtime) | 187 → 158 MiB (-15 %) |
| Aceleracion | 2,3–2,5× frente al original |

Entorno de medida: ONNX Runtime 1.31.1, CPU, 4 hilos (Linux; Windows en máquina virtual). No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de traducción.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU.
- Memoria RAM tras la carga: 269 MiB en Linux y 244 MiB en Windows con `disable_quant_qdq = 1`; 208 MiB y 158 MiB respectivamente con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU; el modelo no requiere aceleración gráfica.
- Opciones de despliegue: transformers.js (navegador o Node.js), onnxruntime en Python (script `translate.py`), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no se proporcionan cifras absolutas; solo la aceleración relativa de 2,3–2,5× respecto al modelo original en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/en-de | no disponible | no disponible | en→de | CC BY 4.0 | ONNX | Decoder merged optimizado, 2,3–2,5× más rápido, mismos tokens |
| Xenova/opus-mt-en-de | no disponible | no disponible | en→de | CC BY 4.0 | ONNX | Modelo base; mayor memoria y menor velocidad |
| Helsinki-NLP/opus-mt-en-de | no disponible | no disponible | en→de | CC BY 4.0 | safetensors/PyTorch | Pesos originales OPUS-MT; requiere transformers, no optimizado para ONNX |
| Otros pares OptimaMT | no disponible | no disponible | 51 pares | CC BY 4.0 | ONNX | Mismo esquema de optimización para otras combinaciones de idioma |

## Limitaciones y advertencias

- Solo traduce inglés a alemán; no soporta otros pares ni traducción inversa.
- No se documentan sesgos específicos, pero al heredar los pesos de OPUS-MT puede reproducir sesgos presentes en los corpus de entrenamiento originales.
- Riesgo de alucinación en textos ambiguos, dominios muy especializados o frases con jerga; la calidad medida (BLEU 34,7 en FLORES-200) es la del modelo base, sin mejoras.
- Longitud de contexto no documentada; textos muy largos pueden requerir segmentación.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Universidad de Helsinki para los pesos, Xenova para la exportación ONNX y OptimaMT para la modificación del decoder).
- Solo se reconstruye `onnx/decoder_model_merged_quantized.onnx`; el resto de archivos debe obtenerse del repositorio original o del propio repo, y cualquier sustitución parcial puede romper la equivalencia de tokens.
- Los resultados de memoria y velocidad se midieron en CPU con 4 hilos y ONNX Runtime 1.31.1; el rendimiento en otros entornos puede variar.
- El modelo tiene 81 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/en-de
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe técnico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Colección de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- OpenCircle (traductor de pantalla): https://github.com/AmerAlreyahi/OpenCircle
- Modelo base Xenova/opus-mt-en-de: https://huggingface.co/Xenova/opus-mt-en-de
- Pesos originales OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
