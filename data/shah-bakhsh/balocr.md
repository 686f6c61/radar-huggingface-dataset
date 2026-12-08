# shah-bakhsh/BalOCR

## Resumen

BalOCR v3 es un adaptador LoRA de 626.688 parámetros construido sobre el modelo base PaddlePaddle/PaddleOCR-VL-1.6, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres. Lo desarrolla el usuario shah-bakhsh y su objetivo es extender las capacidades de OCR del modelo base al balochi escrito en alfabeto latino, un idioma de bajos recursos con escasa representación en los corpus de entrenamiento habituales. El proyecto es explícitamente experimental y se publica bajo licencia Apache 2.0.

La relevancia del modelo reside en su enfoque: en lugar de entrenar un OCR desde cero, reutiliza un modelo base ya preentrenado y le aplica un ajuste fino ligero mediante LoRA sobre un conjunto de 24.608 pares imagen/texto. De estos, 10.205 son pares reales en escritura árabe y 14.403 son pares sintéticos generados a partir de un CSV de texto latino, renderizados con dos familias tipográficas. El adaptador añade 13.565 imágenes sintéticas latinas nuevas respecto a la versión v2, sobre la que continúa el entrenamiento.

El modelo se distribuye como adaptador PEFT en formato safetensors y requiere el SDK BalOCR para su uso, con una revisión fija del modelo base. No es un modelo autónomo: necesita descargar PaddleOCR-VL-1.6 y cargar el adaptador encima. Su ámbito de aplicación es la transcripción de texto impreso balochi en latín, sin traducción ni transliteración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre PaddleOCR-VL-1.6 (modelo visión-lenguaje) |
| Parámetros totales | 626.688 (adaptador LoRA) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base fija un límite de generación de 4.096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bal (balochi), en alfabeto latino y árabe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

BalOCR v3 no es un transformer entrenado desde cero, sino un adaptador LoRA de bajo rango acoplado al modelo base PaddleOCR-VL-1.6, que combina un codificador visual con un decodificador de lenguaje para tareas de image-text-to-text. El adaptador añade 626.688 parámetros entrenables sobre el modelo congelado, lo que permite ajustar el comportamiento de transcripción sin reentrenar el modelo completo y mantiene un coste de almacenamiento y despliegue muy reducido.

El entrenamiento continuó el adaptador v2 durante una pasada sobre 24.608 pares imagen/texto, con 6.152 actualizaciones del optimizador. El conjunto combina 10.205 pares reales en escritura árabe y 14.403 pares sintéticos en latín, de los cuales 13.565 son imágenes nuevas renderizadas a partir de un CSV de 55.229 registros; se cuarentenaron siete bloques con símbolos no soportados. Se preservaron 40 registros de validación y 40 de test originales. El entrenamiento se ejecutó en cuatro hilos de CPU durante aproximadamente 135,8 horas, y el proceso completo con evaluación alcanzó 139,7 horas. El manifiesto congelado, el checksum de origen, el linaje del modelo y los hiperparámetros se documentan en training_summary.json. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares imagen-texto.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de texto impreso balochi en alfabeto latino, con transcripción directa de la imagen.
- OCR de texto balochi en escritura árabe, aunque con fiabilidad limitada y regresiones documentadas en la tasa de error a nivel de palabra.
- Procesamiento de imágenes en formato RGB mediante el pipeline image-text-to-text del modelo base.
- Salida de texto transcrito en formato estructurado (campo `text` del resultado de predicción).
- No realiza traducción ni transliteración: solo transcribe el script visible.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de audio ni de agente.
- El modelo base incorpora un límite de generación de 4.096 tokens, relevante en páginas largas.

## Casos de uso

- Digitalización de libros y documentos impresos en balochi latino: el adaptador transcribe recortes claros de texto impreso, adecuado para proyectos de preservación lingüística que necesiten convertir páginas escaneadas en texto editable.
- Construcción de corpus para investigación lingüística: al transcribir texto balochi latino, permite generar datasets textuales a partir de material impreso para estudios de la lengua, siempre con revisión humana dado el carácter experimental.
- Prototipos de OCR para lenguas de bajos recursos: sirve como base para experimentar con ajuste fino LoRA sobre modelos visión-lenguaje en idiomas con pocos datos, replicando el procedimiento documentado en continue_latin_cpu.py y prepare_latin_csv.py.
- Evaluación comparativa de adaptadores: las métricas CER/WER por conjunto (validación latina, test latino, latín anterior y árabe real) permiten comparar el comportamiento de las versiones v2 y v3 en un mismo conjunto de 128 recortes reservados.
- Despliegue en CPU para pruebas: el Space de demostración sirve una versión fijada en CPU, lo que facilita validar el modelo en entornos sin GPU antes de integrarlo en un pipeline mayor.
- Extracción de texto en flujos de preprocesado documental: integrado mediante el SDK BalOCR, el adaptador puede insertarse en un pipeline que reciba imágenes de páginas y produzca transcripciones para posteriores etapas de indexación o búsqueda.
- Investigación sobre sesgos y errores en OCR multiescritura: la documentación de la regresión en árabe (WER de 76,48% a 107,74%) ofrece un caso de estudio sobre cómo el ajuste en un script puede degradar el rendimiento en otro.

## Benchmarks y rendimiento

Los resultados publicados comparan v2 y v3 sobre los mismos 128 recortes de diagnóstico reservados. CER y WER más bajos son mejores; el CER bruto cuenta puntos de código Unicode exactos, incluyendo acentos y espacios.

| Conjunto de diagnóstico | CER bruto v2 | CER bruto v3 | WER v2 | WER v3 |
|---|---:|---:|---:|---:|
| Validación latina nueva, 40 recortes sintéticos | 0,2356% | 0,0353% | 1,31% | 0,19% |
| Test latino nuevo, 40 recortes sintéticos | 0,2231% | 0,0335% | 1,22% | 0,12% |
| Latín anterior, 24 recortes sintéticos | 3,4578% | 2,6326% | 12,46% | 10,44% |
| Árabe, 24 recortes reales | 160,3852% | 109,8003% | 76,48% | 107,74% |

El CER de test latino nuevo de aproximadamente 0,0335% corresponde a 40 recortes sintéticos renderizados con las mismas dos familias tipográficas que el entrenamiento; no constituye una medida de precisión sobre escaneos reales ni una certificación de hablantes nativos. En árabe, el CER bajó de 72,10% a 70,53% con normalización NFC y de espacios, pero el WER empeoró. Cinco salidas árabes de v3 alcanzaron el límite de generación de 4.096 tokens, frente a ocho en v2; la repetición y el texto insertado pueden producir tasas de error superiores al 100%.

## Requisitos de hardware

- El adaptador LoRA ocupa un espacio mínimo (repositorio de 0,0 GB); el coste real lo determina el modelo base PaddleOCR-VL-1.6.
- El entrenamiento documentado se ejecutó en cuatro hilos de CPU durante unas 135,8 horas, lo que indica que el ajuste es viable sin GPU aunque lento.
- El Space de demostración sirve una versión fijada en CPU, por lo que la inferencia en CPU es funcional para pruebas.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: SDK BalOCR (load_model y predict) con la revisión fija del modelo base `132c45f52c0a26ed5a6b2f6bd8e3985794cc27dd`; el adaptador se descarga con snapshot_download indicando los patrones adapter_config.json y adapter_model.safetensors.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BalOCR v3 | 626.688 (adaptador LoRA) | no disponible | OCR balochi latino y árabe sobre PaddleOCR-VL-1.6 | apache-2.0 | Hugging Face, revisión v3-latin-complete |
| BalOCR v2 | no disponible | no disponible | Adaptador previo del mismo proyecto | apache-2.0 | Hugging Face, revisión v2-complete |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Modelo base visión-lenguaje para OCR | no disponible | PaddlePaddle |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparación se limita a las versiones del mismo proyecto y a su modelo base.

## Limitaciones y advertencias

- El modelo es explícitamente experimental y no ha sido validado para uso en producción.
- El CER de aproximadamente 0,0335% en test latino se obtuvo sobre 40 recortes sintéticos renderizados con las mismas dos familias tipográficas que el entrenamiento; no es una medida de precisión sobre escaneos reales.
- La independencia respecto a los libros originales no está verificada.
- No hay revisiones de hablantes nativos (cero) ni benchmark sobre escaneos reales en latín.
- No se han validado la escritura manuscrita, las páginas dañadas ni el uso en producción.
- El OCR en árabe sigue siendo poco fiable, especialmente en entradas largas; el WER empeoró de 76,48% a 107,74% en v3.
- Las predicciones pueden alcanzar el límite de 4.096 tokens y producir repeticiones o texto insertado, generando tasas de error superiores al 100%.
- El modelo solo transcribe; no traduce ni translitera, y requiere comprobar la salida contra la imagen.
- El CSV de origen y las imágenes derivadas permanecen privados por no disponerse de términos de redistribución; la reproducción del experimento requiere rutas y datos privados.
- La licencia del adaptador es apache-2.0, pero el uso comercial debe evaluarse junto con la licencia del modelo base PaddleOCR-VL-1.6, no disponible en la información proporcionada.
- Riesgo de alucinación y de sesgos: no documentado específicamente, aunque la naturaleza generativa del modelo base y los errores de repetición observados son indicios relevantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shah-bakhsh/BalOCR
- Revisión v2: https://huggingface.co/shah-bakhsh/BalOCR/tree/v2-complete
- Revisión piloto: https://huggingface.co/shah-bakhsh/BalOCR/tree/pilot-40-steps
- SDK BalOCR: https://github.com/shah-bakhsh/BalOCR
- Space de demostración: https://huggingface.co/spaces/shah-bakhsh/balcorpus-balochi-demo
- Dataset: https://huggingface.co/datasets/shah-bakhsh/BalDataset
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
