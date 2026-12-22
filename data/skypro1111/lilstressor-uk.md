# skypro1111/lilstressor-uk

## Resumen

lilstressor-uk es un modelo neuronal compacto de 22,6 millones de parámetros desarrollado por skypro1111 para la colocación automática de acentos (stress) en texto en ucraniano. Resuelve un problema específico del procesamiento del idioma ucraniano: el acento es móvil y semánticamente distintivo (por ejemplo, *за́мок* "castillo" frente a *замо́к* "cerradura"), lo que complica la síntesis de voz (TTS) y otras tareas de procesamiento fonológico. A diferencia de enfoques basados en diccionarios o analizadores morfológicos, funciona de forma puramente neuronal sobre texto UTF-8 sin preprocesado externo.

El modelo está diseñado para inferencia en tiempo real en CPU y en navegador mediante WebAssembly, con un tiempo declarado de 8,6 ms por frase en un hilo de CPU y 5,2 ms en cuatro hilos usando ONNX Runtime. Se publica bajo licencia Apache-2.0 en formato ONNX FP32 y PyTorch, con un tamaño de repositorio de 0,2 GB. Es relevante ahora porque ofrece una alternativa ligera a transformadores grandes (560M-12B parámetros) para una tarea concreta de acentuación, manteniendo según el autor el 95,4 % del Macro-F1 oficial de XLM-RoBERTa-Large en el benchmark UNLP 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal no autorregresiva con tokenizador de caracteres y hashing de palabras y n-gramas (FNV-1a); detalles de capas no disponibles |
| Parametros totales | 22,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX FP32 y PyTorch) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX FP32 y PyTorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal no autorregresiva que opera directamente sobre texto crudo en UTF-8. Utiliza un tokenizador determinista a nivel de carácter combinado con hashing FNV-1a de palabras y n-gramas, lo que según la model card preserva al 100 % puntuación, mayúsculas, espacios e inserciones en otros idiomas sin necesidad de preprocesado externo. No emplea diccionarios ni analizadores morfológicos, ni tokens de tipo `unk`. La tarea se formula como clasificación de tokens (token-classification) para decidir la posición del acento en cada palabra ucraniana polisílaba.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor publica un dataset de entrenamiento abierto bajo licencia CC-BY-SA-4.0 y un benchmark abierto denominado UK-StressBench v1. La innovación técnica destacada es la combinación de un modelo muy pequeño con un régimen estricto de un solo acento por palabra ("single-stress TTS mode"), pensado para evitar múltiples acentos en una misma palabra que resultan problemáticos en TTS.

## Capacidades

- Colocación de acentos en texto ucraniano con un único acento por palabra polisílaba (modo TTS estricto).
- Resolución de homógrafos acentuales (por ejemplo, *за́мок* frente a *замо́к*) mediante contexto.
- Procesamiento directo de texto UTF-8 sin preprocesado, preservando puntuación, mayúsculas y espacios.
- Salida con marca de acento configurable (por ejemplo, `+` antes o después de la vocal).
- Inferencia por lotes (`stress_batch`) y análisis con confianza y top-2 alternativas por palabra (`analyze`).
- Ejecución en CPU vía ONNX Runtime, en PyTorch (CPU/CUDA/MPS) y en navegador vía WebAssembly SIMD.
- Interfaz de línea de comandos (CLI) con soporte de entrada por stdin para procesamiento en streaming.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo inserta un único acento por palabra polisílaba en el texto de entrada antes de pasarlo al motor TTS, evitando ambigüedades de pronunciación y errores de entonación en palabras homógrafas.
- Aplicaciones web en el navegador: al ejecutarse en WebAssembly SIMD de forma 100 % local, puede integrarse en editores de texto, correctores o herramientas educativas que acentúan texto ucraniano sin enviar datos a un servidor.
- Procesamiento por lotes en servidores sin GPU: con 8,6 ms por frase en un hilo de CPU, es adecuado para pipelines de normalización de texto o preparación de corpus de audio a gran escala en infraestructura modesta.
- Sistemas de lectura asistida y accesibilidad: ayuda a personas con dificultades de lectura o aprendices de ucraniano a identificar la sílaba tónica en textos largos.
- Integración en pipelines de datos para entrenamiento de modelos de voz: permite anotar automáticamente acentos en transcripciones antes de alinear audio y texto.
- Herramientas de corrección y edición lingüística: el análisis con confianza y top-2 alternativas permite señalar palabras ambiguas para revisión humana, útil en publicaciones o subtitulado.
- Procesamiento en dispositivos edge: su tamaño de 22,6 M de parámetros y su formato ONNX permiten desplegarlo en dispositivos con recursos limitados donde un transformador de 560M o superior no cabría.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark UNLP 2025 Ukrainian Word Stress (régimen estricto de un solo acento por palabra, modo TTS). Todos los valores están marcados como no verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| Official Macro-F1 (Heteronyms) | 80,94 |
| PR#3 Macro-F1 (Doublet-Aware) | 87,44 |
| Heteronym Accuracy | 92,91 |
| Word Accuracy | 97,10 |
| Unambiguous Word Accuracy | 99,46 |
| Sentence Accuracy | 77,68 |

Según la model card, el modelo conserva el 95,4 % del Official UNLP Macro-F1 de XLM-RoBERTa-Large (560M parámetros) y es aproximadamente 25 veces más pequeño. No se han publicado en la información disponible resultados de benchmarks comparativos adicionales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo de 22,6 M de parámetros en FP32 ocupa aproximadamente 90 MB de pesos, por lo que la VRAM necesaria es mínima (no se proporciona cifra oficial).
- GPU recomendadas: cualquier GPU con soporte CUDA o MPS es suficiente; no se requieren A100 ni H100. El modo recomendado por el autor es CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU y producción), PyTorch (CPU/CUDA/MPS), WebAssembly SIMD en navegador y CLI con soporte de stdin.
- Latencia y throughput declarados: 8,6 ms por frase en 1 hilo de CPU y 5,2 ms en 4 hilos mediante ONNX Runtime. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en UNLP 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilstressor-uk | 22,6 M | No disponible | Official Macro-F1 80,94; Heteronym Accuracy 92,91 | Apache-2.0 | ONNX FP32 y PyTorch en Hugging Face |
| XLM-RoBERTa-Large (referencia citada por el autor) | 560 M | No disponible en la informacion | El autor indica que lilstressor-uk conserva el 95,4 % de su Official UNLP Macro-F1 | No disponible en la informacion | No disponible en la informacion |
| Enfoques basados en diccionario y analisis morfologico | No aplica | No aplica | No disponible | Variable | Variable |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos específicos de acentuación ucraniana.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela hasta su reproducción independiente.
- El modelo está especializado exclusivamente en ucraniano; no se ha evaluado su comportamiento en otros idiomas ni en texto mixto con inserciones de otros alfabetos.
- La precisión a nivel de frase es de 77,68, inferior a la precisión por palabra (97,10), lo que implica que errores acumulados en frases largas pueden degradar la salida global.
- El régimen estricto de un solo acento por palabra puede no cubrir casos lingüísticos donde son admisibles variantes acentuales múltiples.
- No se dispone de información sobre sesgos, tasas de alucinación en sentido estricto (la tarea es de clasificación, no generativa) ni sobre el comportamiento con nombres propios, neologismos o errores tipográficos más allá de lo mencionado en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento asociado se publica bajo CC-BY-SA-4.0, con las obligaciones de atribución y compartir igual que ello conlleva.
- El tamaño de contexto no está documentado, por lo que se desconoce el límite práctico de longitud de entrada por frase o documento.
- La información sobre cuantizaciones disponibles es limitada: solo se distribuyen pesos ONNX FP32 y PyTorch, sin versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilstressor-uk
- Demo en navegador (WASM): https://stressor.skravchenko.dev/
- Hugging Face Space: https://huggingface.co/spaces/skypro1111/lilstressor-uk
- Benchmark UK-StressBench v1 (GitHub): https://github.com/skypro1111/uk-stressbench
- Dataset del benchmark en Hugging Face: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Repositorio del código: https://github.com/skypro1111/lilstressor-uk
- Proyectos relacionados: https://github.com/skypro1111/lilnormalizer-uk · https://github.com/skypro1111/lilnormalizer-uk-rs · https://github.com/skypro1111/liltts
