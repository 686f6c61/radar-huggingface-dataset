# Sec365/sec365-snn-ocr

## Resumen

Sec365 SNN-OCR es un pipeline completo de reconocimiento óptico de caracteres (OCR) para texto impreso cuyo clasificador de caracteres es una red neuronal de pulsos (SNN) implementada desde cero en PyTorch puro. Lo desarrolla Sec365 Tecnología en Ciberseguridad Ltda. en colaboración con investigadores de la Universidade Federal do Pará, la Universidade Federal Rural da Amazônia y el Instituto Federal do Pará. El modelo reconoce los caracteres 0–9 y A–Z (36 clases) y resuelve la clasificación de glifos segmentados previamente mediante binarización de Otsu y segmentación por proyección vertical.

Su relevancia radica en que demuestra que una SNN con neuronas LIF (Leaky Integrate-and-Fire) y gradiente subrogado entrenada desde cero, sin librerías especializadas como snnTorch o Norse, puede alcanzar un 94,7 % de precisión en 3.600 caracteres sintéticos nuevos con solo 415.716 parámetros y 12 pasos temporales. Esto la convierte en una alternativa de bajo coste computacional para entornos con restricciones de energía o para investigación en computación neuromórfica.

La arquitectura es una CNN de pulsos con dos capas convolucionales (16 y 32 filtros 3×3) seguidas de capas densas (256 y 36 neuronas), con reset a cero tras el disparo, umbral 1,0 y β = 0,85. El repositorio incluye el pipeline completo, un checkpoint entrenado, una API FastAPI y scripts de entrenamiento y visualización de pulsos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de pulsos (SNN) con neuronas LIF, dos capas Conv 3×3 (16 y 32) + MaxPool + FC 256 + FC 36 |
| Parametros totales | 415.716 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 28×28 px, 12 pasos temporales) |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante PyTorch; no se especifican formatos cuantizados) |
| Idiomas soportados | Portugues e ingles (conjunto de caracteres 0–9 y A–Z mayusculas, sin acentos) |
| Licencia | CC-BY-NC-4.0 segun la ficha de Hugging Face; la model card declara Apache-2.0 (contradiccion sin resolver por el autor) |
| Formato de pesos | Checkpoint PyTorch (`snn_ocr.pt`) |

## Arquitectura y entrenamiento

La red procesa una imagen de 28×28 píxeles inyectada como corriente constante durante 12 pasos temporales. En cada paso, los neuronas LIF integran la entrada, disparan un pulso cuando el potencial supera el umbral (1,0) y se reinician a cero; la capa de salida no dispara y acumula potencial, clasificando según el máximo de la media temporal. El flujo es: imagen 28×28 → Conv 3×3 (16) + LIF → MaxPool → Conv 3×3 (32) + LIF → MaxPool → FC 256 + LIF → FC 36 (acumulación) → media temporal.

El disparo no es derivable, por lo que el entrenamiento emplea gradiente subrogado con derivada de arctan en la pasada hacia atrás y retropropagación a través del tiempo. Los datos pueden ser sintéticos (generados al vuelo con fuentes TrueType del sistema, con rotación de ±15°, desenfoque, ruido y desplazamiento aleatorios) o provenientes de EMNIST byclass. El repositorio no informa del número total de tokens ni de una fase específica de RLHF/DPO; el entrenamiento se realiza en 5 épocas con datos sintéticos o 10 con EMNIST.

## Capacidades

- Reconocimiento de texto impreso en una línea para los caracteres 0–9 y A–Z (36 clases).
- Pipeline de preprocesado incluido: binarización de Otsu (con inversión automática para fondo claro) y segmentación por proyección vertical.
- Normalización a 28×28 preservando el aspecto y detección de espacios por distancia entre letras.
- Visualización animada de pulsos por capa y del potencial de membrana de la salida.
- API HTTP mediante FastAPI con endpoint POST /ocr.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio.
- No corrige caracteres por contexto léxico: carece de modelo de lenguaje.

## Casos de uso

- Digitalización de etiquetas y códigos alfanuméricos en entornos industriales: el pipeline completo (binarización, segmentación y clasificación SNN) procesa imágenes de texto impreso en una línea con coste computacional reducido.
- Investigación en computación neuromórfica: el código de neuronas LIF y gradiente subrogado en PyTorch puro sirve como base reproducible para experimentos de SNNs en tareas de visión.
- Despliegue en dispositivos de borde con presupuesto energético ajustado: 415.716 parámetros y 12 pasos temporales permiten inferencia en CPU o microcontroladores sin aceleración dedicada.
- Validación de pipelines OCR ligeros en entornos educativos: el repositorio incluye scripts de entrenamiento con datos sintéticos y visualización de pulsos, adecuados para formación práctica.
- Prototipado rápido de reconocimiento de matrículas o números de serie en imágenes controladas (fondo uniforme, texto impreso en una línea), donde el dominio se ajuste mediante fine-tuning.
- Integración vía API HTTP en flujos de verificación documental de bajo volumen: el endpoint FastAPI permite incorporar el reconocimiento a servicios sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision global en 3.600 caracteres sinteticos nuevos (100 por clase, semilla fija) | 94,7 % |
| Clases mas dificiles | O 85 %, 0 87 %, B 89 %, S 90 %, 6 91 %, I 91 % |
| Ejemplo del repositorio (`demo/hello.png`) | 'HELLO2028' con confianza 0,86 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de OCR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 415.716 parámetros, el checkpoint en punto flotante ocupa del orden de 2 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no disponibles; la única referencia en la model card es la librería PyTorch y una ejecución mediante `python -m src.infer`.
- Cabe en GPU de consumo (y en CPU): el tamaño del modelo lo permite, aunque la model card no especifica modelos concretos.
- Opciones de despliegue documentadas: inferencia directa con PyTorch (`src/infer.py`) y API HTTP con FastAPI/uvicorn (`src/api.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de comparación con otros modelos OCR en la información proporcionada. Como referencia cualitativa (no incluida en la documentación del autor), OCR clásicos como Tesseract emplean pipelines con modelos de lenguaje y soportan más idiomas, pero no son SNNs; no se dispone de cifras verificadas procedentes de la búsqueda para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo reconoce 0–9 y A–Z en mayúsculas; no maneja acentos, minúsculas ni otros alfabetos.
- La segmentación por proyección vertical exige texto impreso en una única línea con letras separadas; el texto manuscrito o con letras pegadas rompe el pipeline.
- Entrenado principalmente con datos sintéticos: en fotografías reales (sombras, perspectiva, baja resolución) es necesario un ajuste fino con imágenes del dominio.
- Sin modelo de lenguaje: no corrige confusiones contextuales como `O`/`0`, `I`/`1` o `S`/`5`, que son las más frecuentes según la model card.
- La licencia presenta una contradicción: la ficha de Hugging Face indica CC-BY-NC-4.0 (no comercial) mientras que la model card declara Apache-2.0. Debe aclararse con el autor antes de cualquier uso comercial.
- Riesgo de alucinación acotado a la clasificación de glifos segmentados: puede asignar una clase incorrecta cuando la segmentación falla, sin señal de error contextual.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validación externa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-snn-ocr
- DOI: https://doi.org/10.57967/hf/12697
- Autores (ORCID): https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337, https://orcid.org/0009-0007-7839-0749
