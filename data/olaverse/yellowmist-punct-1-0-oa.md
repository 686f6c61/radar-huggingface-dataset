# olaverse/YellowMIST-Punct-1.0-OA

## Resumen

YellowMIST-Punct-1.0-OA es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Se trata de un encoder a nivel de carácter de 15 millones de parámetros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-OA`, que recibe texto sin puntuar ni capitalizar (típico de salidas de reconocimiento de voz o mensajes rápidos) y devuelve el texto con los signos y mayúsculas correspondientes a cada idioma.

El modelo está especializado en un grupo de escrituras y regiones concretas: griego, hebreo, georgiano, armenio y thaana, cubriendo 14 idiomas en total. Su diseño prioriza el despliegue en dispositivo (on-device): es diminuto (unos 0,2 GB de repositorio), funciona en CPU mediante ONNX Runtime y se integra en la librería `yellowmist` (Python, JavaScript y CLI), que selecciona automáticamente el modelo regional adecuado para cada idioma.

La relevancia actual del modelo reside en su enfoque: en lugar de un gran modelo multilingüe, ofrece un especialista por script que supera en su dominio a alternativas mucho mayores. En griego, por ejemplo, alcanza un F1 de puntuación del 68,0% frente al 61,2% de un XLM-RoBERTa unas 18 veces más grande. La licencia Apache 2.0 y su formato ONNX cuantizado lo hacen apto para producción y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de carácter (transformer) con dos cabezas de clasificación de tokens: marca de puntuación por carácter y capitalización por carácter |
| Parametros totales | 15.017.175 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 255 caracteres por pasada (el texto más largo se trocea en fragmentos por espacios) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos en safetensors para el modelo base |
| Idiomas soportados | 14 idiomas: aii (asirio), div (divehi), ell (griego), grc (griego antiguo), hbo (hebreo bíblico), heb (hebreo), hye (armenio), hyw (armenio occidental), kat (georgiano), nqo (n'ko), pnt (griego póntico), rmn (romaní), syc (siríaco), syr (siríaco), tzm (tamazight), xmf (mingreliano), ydd (yidis) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder a nivel de carácter de 15 millones de parámetros, construido sobre `YellowMIST-Encoder-15M-OA`. Sobre la representación del encoder se añaden dos cabezas pequeñas: una que predice, para cada carácter, la marca de puntuación que le sigue (ninguna, punto, coma, interrogación o exclamación) y otra que predice si el carácter debe ir en mayúscula. Al operar sobre caracteres en lugar de tokens, el modelo no depende de un tokenizador y tolera grafías inusuales o marcas diacríticas ausentes.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST, con aproximadamente 20 millones de caracteres por idioma. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con pocos datos. La entrada se presenta sin puntuación y en minúsculas, y el modelo debe reconstruir ambos aspectos. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, corchetes y guiones se dejan intactos.

## Capacidades

- Restauración de puntuación: inserta el punto, la coma, la interrogación y la exclamación tras cada carácter, usando los signos propios de cada escritura (por ejemplo, el danda en hindi, ። y ፣ en amhárico, ، y ؟ en escritura árabe).
- Truecasing: restaura las mayúsculas cuando la escritura las distingue; en escrituras sin mayúsculas (hebreo, árabe, thaana) esta capacidad no aplica.
- Procesamiento a nivel de carácter: no requiere tokenizador, por lo que grafías irregulares, diacríticos ausentes o texto ruidoso no rompen el pipeline.
- Multilingüe por especialización: un modelo por grupo de script o región; este cubre griego, hebreo, georgiano, armenio y thaana.
- Ejecución en dispositivo: inferencia en CPU con ONNX Runtime, sin GPU.
- Integración en librería: API en Python, JavaScript y CLI mediante `yellowmist`, con descarga automática del modelo regional.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de clasificación de tokens, no generativo.

## Casos de uso

- Postprocesado de transcripciones de voz (ASR): las salidas de reconocimiento de voz suelen carecer de puntuación y mayúsculas; el modelo las restaura en CPU y en tiempo real, lo que mejora la legibilidad de subtítulos y actas.
- Normalización de mensajes de chat: mensajes rápidos escritos sin puntuar pueden pasarse por el modelo antes de almacenarse o mostrarse en un historial, con los signos propios del idioma del usuario.
- Preparación de corpus para NLP: textos extraídos de web o de fuentes históricas sin puntuar se normalizan antes de alimentar pipelines de análisis, traducción o búsqueda.
- Digitalización de documentos en griego, hebreo, georgiano, armenio o thaana: OCR que pierde puntuación y mayúsculas puede recuperarlas con este modelo antes de archivarse.
- Aplicaciones móviles y de borde: al ser un modelo de 15M de parámetros en ONNX int8, cabe en dispositivos con recursos limitados y puede ejecutarse sin conexión, útil para teclados predictivos o asistentes locales.
- Enriquecimiento de subtítulos y transcripciones en lenguas de bajos recursos: cubre idiomas como el griego póntico, el mingreliano o el yidis, donde las alternativas multilingües grandes rinden peor o no existen.
- Fine-tuning sobre dominio propio: el notebook de ajuste permite continuar el preentrenamiento o afinar la tarea sobre texto propio y exportar a ONNX, por ejemplo para un dominio jurídico o médico en griego.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. El F1 de puntuación solo cuenta como acierto la marca correcta en la posición correcta.

| Metrica | Resultado |
|---|---|
| F1 medio de puntuación | 53,2% |
| F1 medio de mayúsculas | 79,4% |

Comparación con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor) en los idiomas comunes:

| Idioma | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| ell_Grek | 68,0% | 61,2% | 84,7% | 81,8% |

Resultados por idioma en el conjunto de prueba:

| Idioma | F1 puntuación | F1 mayúsculas | Marcas en test |
|---|---|---|---|
| kat_Geor | 66,2% | – | 2339 |
| hyw_Armn | 57,1% | 74,4% | 1553 |
| ydd_Hebr | 55,0% | – | 1304 |
| grc_Grek | 62,7% | 89,5% | 1167 |
| hye_Armn | 57,5% | 68,7% | 1119 |
| ell_Grek | 60,0% | 73,6% | 1045 |
| heb_Hebr | 63,1% | – | 1043 |
| div_Thaa | 78,9% | – | 813 |
| xmf_Geor | 29,6% | – | 576 |
| hbo_Hebr | 13,6% | – | 535 |
| aii_Syrc | 57,5% | – | 80 |
| syr_Syrc | 64,8% | – | 55 |
| tzm_Tfng | 50,0% | – | 6 |
| pnt_Grek | 28,6% | 90,9% | 6 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa del orden de decenas de MB y se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU podría ejecutarse, pero no aporta ventaja práctica.
- Cabe en cualquier dispositivo de consumo: móviles, Raspberry Pi, portátiles de gama baja y entornos serverless.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` (Python, JavaScript, CLI), y exportación a ONNX desde el notebook de fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño y el formato int8 se espera una latencia de milisegundos por fragmento de 255 caracteres en CPU, aunque no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuación (ell_Grek) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-OA | 15M | 255 caracteres | 68,0% | Apache 2.0 | Hugging Face, ONNX int8 |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x mayor) | 512 tokens | 61,2% | No disponible en la información | Hugging Face |
| Alternativas multilingües grandes de restauración de puntuación | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible se limita al modelo XLM-RoBERTa citado; para el resto de alternativas no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de 255 caracteres: el texto más largo debe trocearse por espacios, lo que puede degradar la coherencia en los bordes de cada fragmento.
- Rendimiento desigual por idioma: el F1 de puntuación cae al 13,6% en hebreo bíblico (hbo_Hebr) y al 29,6% en mingreliano (xmf_Geor); los idiomas con muy pocas marcas en test (tzm_Tfng, pnt_Grek) ofrecen resultados poco fiables.
- Idiomas con pocos datos: aii_Syrc, syr_Syrc, tzm_Tfng y pnt_Grek tienen menos de 100 marcas en el conjunto de prueba, por lo que sus métricas no son representativas.
- Puntuación limitada a cuatro marcas: solo distingue punto, coma, interrogación y exclamación; `;` y `:` se tratan como comas y las comillas, corchetes y guiones no se restauran.
- Riesgo de alucinación de puntuación: al predecir una marca por carácter, puede insertar signos donde el texto original no los tenía, especialmente en fragmentos ambiguos o muy cortos.
- Sesgos: no se documentan análisis de sesgo; el modelo se entrena sobre corpus web, lo que puede reflejar los sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento subyacente, no detalladas en la información disponible.
- Repositorio movido: este ID queda como compatibilidad para versiones antiguas de la librería; las nuevas versiones cargan desde `olaverse/YellowMIST-Punct-1.0` (carpeta `OA/`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-OA
- Repositorio actual: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio de la librería y notebooks: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
