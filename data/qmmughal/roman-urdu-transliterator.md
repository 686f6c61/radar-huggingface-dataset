# qmmughal/roman-urdu-transliterator

## Resumen
Roman Urdu Transliterator (v2) es un modelo de transliteración carácter a carácter desarrollado por Qaiser Mehmood (92 Logics) que convierte texto en roman urdu de estilo chat (por ejemplo, "mujhe kal office jana hai") a escritura urdu. Se trata de un transformer encoder-decoder de 16.630.356 parámetros entrenado desde cero en PyTorch, sin pesos preentrenados, y afinado a partir de una versión v1 sobre un corpus ampliado con una lista de préstamos ingleses redactada a mano.

La relevancia del modelo radica en que resuelve un problema práctico poco cubierto: la normalización del roman urdu, muy extendido en mensajería y redes sociales, hacia el alfabeto urdu estándar. Frente a una línea base de búsqueda en diccionario (0,0 % de coincidencia exacta) y a la versión v1 (8,2 %), la v2 alcanza un 54,0 % de coincidencia exacta y un CER de 0,048 sobre el conjunto de test oficial del dataset `qmmughal/urdu-open-lexicon`.

El modelo se distribuye con licencia CC BY-SA 4.0, ocupa 0,1 GB en el repositorio y está orientado exclusivamente al idioma urdu (`ur`). Su contexto máximo y su pipeline no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter |
| Parámetros totales | 16.630.356 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | urdu (ur); entradas en roman urdu |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento
El modelo es un transformer encoder-decoder que opera a nivel de carácter, con 16.630.356 parámetros, entrenado desde cero en PyTorch sin inicialización a partir de pesos preentrenados. La v2 se obtiene mediante ajuste fino de la v1 sobre datos que añaden una lista de préstamos ingleses elaborada expresamente para el modelo.

El conjunto de entrenamiento consta de 397.514 pares construidos a partir de `qmmughal/urdu-open-lexicon` (revisión `fd4930df`): palabras, frases, préstamos, nombres y oraciones de ejemplo, más oraciones sintéticas y ruido ortográfico generados a partir de ellos. Se incorpora una lista de préstamos ingleses redactada a mano con 1.670 palabras y frases y 3.253 grafías de chat en roman urdu (CC BY-SA 4.0, no extraída mediante scraping). El dataset fuente deriva de Wiktionary en inglés y urdu (CC BY-SA 4.0). Se eliminaron las filas que coincidían o contenían una oración de `roman_urdu_chat_test` (0 restantes); en cambio, todas las particiones de las demás configuraciones fuente y `names_loanwords_test` se usaron en entrenamiento, por lo que no constituyen una evaluación justa de este modelo. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Transliteración de roman urdu de estilo chat a escritura urdu carácter a carácter.
- Manejo de préstamos ingleses presentes en la lista elaborada (1.670 palabras y frases, 3.253 grafías).
- Normalización de ruido ortográfico en roman urdu, dado que el entrenamiento incluye variantes sintéticas de grafía.
- Procesamiento de palabras, frases, nombres y oraciones de ejemplo procedentes del léxico fuente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par roman urdu / urdu; los préstamos ingleses se transliteran, no se traducen.

## Casos de uso
- Normalización de mensajes de chat: convertir entradas de usuarios en roman urdu ("mujhe kal office jana hai") a urdu antes de alimentar un sistema de atención al cliente o un clasificador entrenado en escritura urdu.
- Moderación de contenido en plataformas sociales: llevar comentarios en roman urdu a urdu estándar para aplicar filtros y diccionarios de toxicidad existentes en ese alfabeto.
- Preparación de datos para entrenamiento: generar corpus en urdu a partir de texto romanizado recopilado en foros, SMS o transcripciones, reduciendo el trabajo manual de anotación.
- Búsqueda y recuperación documental: indexar documentos en urdu y permitir consultas escritas en roman urdu transliterándolas previamente para que coincidan con el índice.
- Accesibilidad y teclado: ofrecer a usuarios que escriben en roman urdu (por comodidad o por no tener teclado urdu) una salida en escritura urdu sin cambiar de método de entrada.
- Digitalización de formularios y encuestas: convertir respuestas abiertas escritas en roman urdu a urdu para su almacenamiento y análisis posteriores.

## Benchmarks y rendimiento
Evaluado sobre la configuración `roman_urdu_chat_test` (850 filas) de `qmmughal/urdu-open-lexicon` con el script de puntuación del propio dataset y haz de búsqueda 4.

| Sistema | Coincidencia exacta | CER |
|---|---|---|
| Búsqueda en diccionario | 0,0 % | 0,824 |
| Modelo v1 | 8,2 % | 0,197 |
| Este modelo (v2) | 54,0 % | 0,048 |

Métricas adicionales de la v2:
- Ignorando la puntuación urdu: coincidencia exacta del 60,1 %, CER de 0,042.
- Misma salida para todas las grafías de una oración: 39,0 % de los grupos.
- Todas las grafías exactamente correctas: 30,2 % de los grupos.

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores (no hay MMLU, HumanEval ni GSM8K, que no aplican a esta tarea).

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida; con 16,6 M de parámetros en fp32 los pesos ocupan aproximadamente 66 MB, y en fp16 unos 33 MB, más el estado de decodificación con haz 4. No se publican mediciones de VRAM.
- GPU recomendadas: cualquier GPU con algo de memoria libre; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en placas integradas; también es viable en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `predict.py` incluido en el repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coincidencia exacta (chat test) | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Roman Urdu Transliterator v2 | 16,6 M | no disponible | 54,0 % | 0,048 | CC BY-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Roman Urdu Transliterator v1 | no disponible (misma familia) | no disponible | 8,2 % | 0,197 | no disponible | no disponible |
| Búsqueda en diccionario (línea base) | no aplica | no aplica | 0,0 % | 0,824 | no aplica | no aplica |
| Otros modelos de transliteración urdu | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La mayoría de las oraciones de entrenamiento son sintéticas y solo ligeramente gramaticales.
- Las palabras inglesas ausentes del léxico suelen transliterarse incorrectamente al urdu.
- Palabras romanizadas cortas o ambiguas pueden mapearse a la palabra urdu equivocada (ejemplo: "kam" puede corresponder a کم o a کام).
- Las oraciones del conjunto de test fueron escritas para el benchmark y no son mensajes reales de usuarios.
- Cobertura de préstamos: la lista elaborada cubre aproximadamente el 89 % de los tokens etiquetados como ingleses en `roman_urdu_chat_test`; aunque se redactó sin leer el test, las mejoras en palabras inglesas pueden sobreestimar el rendimiento con vocabulario inglés nunca visto.
- Las particiones de las demás configuraciones fuente y `names_loanwords_test` se usaron en entrenamiento, por lo que no sirven para evaluar el modelo de forma imparcial.
- Riesgo de contaminación y de sesgo procedente de Wiktionary en inglés y urdu, incluidas sus limitaciones de cobertura léxica y posibles sesgos de sus contribuyentes.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir derivados bajo la misma licencia; debe revisarse la compatibilidad con productos propietarios.
- Riesgo de alucinación léxica en transliteraciones de palabras fuera de dominio; conviene validar la salida en producción.
- No se documenta el contexto máximo soportado, lo que limita el procesamiento de entradas largas fuera de la segmentación por oraciones o palabras.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qmmughal/roman-urdu-transliterator
- Dataset asociado: https://huggingface.co/datasets/qmmughal/urdu-open-lexicon
- Repositorio de código: no disponible
- Paper: no disponible
- Demo: no disponible
