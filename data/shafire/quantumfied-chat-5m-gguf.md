# shafire/Quantumfied-Chat-5M-GGUF

## Resumen
Quantumfied Chat 5M es un modelo de lenguaje conversacional de 5,57 millones de parámetros desarrollado por shafire (Shafaet Brady Hussain, ResearchForumOnline) y publicado en Hugging Face bajo el identificador `shafire/Quantumfied-Chat-5M-GGUF`. Su propósito es actuar como tutor educativo sobre computación cuántica, generando respuestas breves a partir de un conjunto de 44 lecciones escritas por el autor. Está pensado para ejecutarse en CPU, con un archivo GGUF Q4_0 de tan solo 3,43 MB, y se distribuye en formatos compatibles con llama.cpp, Ollama y LM Studio.

El modelo emplea la arquitectura Llama (cuatro bloques Transformer, cinco cabezas de atención y vocabulario de 1.536 entradas) con pesos propios del proyecto y un tokenizador nuevo, sin derivar de ningún checkpoint de Meta. Su contexto declarado es de 512 tokens, aunque el entrenamiento se realizó con secuencias de 160 tokens como máximo, lo que limita las conversaciones largas. Se presenta explícitamente como una vista previa experimental y educativa, no como una referencia científica fiable: el propio autor advierte de que el modelo repite lecciones textualmente y puede responder con seguridad a preguntas equivocadas.

Su relevancia radica en ser un experimento de bajo coste computacional que ilustra cómo un modelo diminuto puede servir para docencia y pruebas de infraestructura (cuantización, formatos GGUF, integración con runtimes locales), más que como herramienta de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (Transformer causal, 4 bloques, 5 cabezas de atención) |
| Parámetros totales | 5.573.440 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens declarados (entrenamiento con secuencias de hasta 160 tokens) |
| Tipos de cuantización | Q4_0 (con proyección de salida Q8_0); pesos nativos V14 con escalas por fila |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF, V14 nativo (con metadatos JSON y checksums SHA256) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama con cuatro bloques Transformer, cinco cabezas de atención y un vocabulario de 1.536 entradas. Los pesos no provienen de un checkpoint de Meta: son pesos originales del proyecto ZMath, con un tokenizador propio. El entrenamiento partió de partes de la guía original V14 y se ejecutaron 1.200 pasos de optimización sobre variaciones generadas de 44 lecciones. Los pesos matriciales se cuantizaron a valores enteros entre −15 y 15, almacenados como palabras V14 con escalas por fila y decodificados antes de exportar a GGUF; los vectores de normalización permanecen en float32. La cuantización Q4_0 utiliza una proyección de salida Q8_0.

El modelo usa tokens de subpalabra ordinarios, predicción causal del siguiente token e historial de diálogo corto, a diferencia de la guía anterior que empleaba sugerencias de herramienta como un único token. La inferencia con GGUF emplea la aritmética estándar del runtime; el autor no reclama ninguna aceleración cuántica. El código ZMath y el kit de reproducción están publicados junto al modelo.

## Capacidades
- Generación de texto conversacional breve en inglés sobre computación cuántica (qubits, fase, interferencia, amplitudes de probabilidad, estudios concretos como West Burton).
- Respuestas de seguimiento usando la respuesta anterior ("tell me more") en conversaciones de dos turnos.
- Manejo de dos temas en una misma respuesta y cambio de tema entre conversaciones en pruebas controladas.
- Plantilla ChatML incluida en el archivo GGUF, sin necesidad de runner Python personalizado.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante GGUF estándar.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Docencia introductoria de computación cuántica: el modelo responde preguntas cortas sobre qubits, puertas Hadamard, fase e interferencia a partir de sus 44 lecciones, lo que permite usarlo como apoyo en aulas o talleres con hardware mínimo.
- Pruebas de infraestructura de inferencia local: al ser un GGUF de 3,43 MB, sirve para validar instalaciones de llama.cpp, Ollama o LM Studio, comprobar plantillas ChatML y medir latencia en CPU antes de desplegar modelos mayores.
- Demostración de cuantización y formatos: útil para ilustrar el flujo V14 → GGUF Q4_0, comparar tamaños de archivo y verificar checksums en pipelines de publicación de modelos.
- Experimentos educativos de evaluación: los conjuntos de prueba publicados (24 preguntas directas, 10 seguimientos, 10 respuestas con dos temas, 12 cambios de tema) permiten reproducir evaluaciones de recuperación de texto preparado en entornos docentes.
- Prototipado de asistentes temáticos de alcance cerrado: como ejemplo de chatbot especializado en un dominio concreto con huella de memoria mínima, útil para estudiar límites de modelos de 5M parámetros.
- Verificación de reproducibilidad en CPU: el autor documenta respuestas idénticas en tres runtimes Windows x64 (llama.cpp build 12969, Ollama 0.40.26 y LM Studio con llama.cpp AVX2 2.90.0), lo que lo hace adecuado para pruebas de regresión de runtime.

## Benchmarks y rendimiento
El autor publica resultados de coincidencia exacta con el texto de referencia en 74 respuestas de prueba, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Prueba | Coincidencias exactas |
|---|---|
| Preguntas directas | 24/24 |
| Seguimientos usando la respuesta anterior | 10/10 |
| Dos temas en una respuesta | 10/10 |
| Seis conversaciones con cambio de tema | 12/12 |
| Prompts más difíciles | 11/18 |
| Preguntas adicionales tras entrenamiento (solo llama.cpp) | 14/20 |

El propio autor advierte de que la coincidencia exacta mide recuperación de texto preparado, no conocimiento científico general, y que no existe validación independiente. En el conjunto adicional de cuatro peticiones no relacionadas, solo una recibió la respuesta de reserva prevista; una petición de previsión meteorológica produjo una explicación de amplitudes de probabilidad.

## Requisitos de hardware
- VRAM estimada: inferior a 100 MB para el archivo Q4_0 de 3,43 MB más búferes de contexto y runtime; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; el autor indica inferencia en CPU (`-ngl 0` en llama.cpp).
- Cabe en GPU consumer: sí, en cualquier modelo, aunque no es necesario.
- Opciones de despliegue: llama.cpp (`llama-cli -m Quantumfied-Chat-Q4_0.gguf -ngl 0 --temp 0 --repeat-penalty 1 -c 512`), Ollama (`ollama run hf.co/shafire/Quantumfied-Chat-5M-GGUF:Q4_0`), LM Studio (`lms import Quantumfied-Chat-Q4_0.gguf`).
- Latencia y throughput: no disponibles; el autor solo indica que tres runtimes Windows x64 produjeron respuestas idénticas, sin cifras de velocidad.
- Para respuestas reproducibles: temperatura 0, repeat penalty 1, sin mensaje de sistema y chat nuevo tras un seguimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantumfied Chat 5M | 5,57 M | 512 tokens | Tutor de computación cuántica en inglés | no disponible | GGUF en Hugging Face |
| Quantumfied Guide Llama GGUF (mismo autor) | no disponible | no disponible | Guía previa basada en sugerencias de herramienta como token único | no disponible | GGUF en Hugging Face |
| Modelos conversacionales pequeños de propósito general (por ejemplo, familias de 1B o menos) | ≥ 100 M típicamente | ≥ 2.048 tokens | Conversación general multilingüe | variable | amplia |

No se han identificado en la información disponible otros modelos comparables de 5M parámetros especializados en docencia cuántica. La comparativa con modelos de propósito general se incluye solo como referencia de categoría; no hay datos de rendimiento comparables publicados.

## Limitaciones y advertencias
- El modelo repite con frecuencia las lecciones de forma literal y puede responder con seguridad a preguntas equivocadas; el autor recomienda verificar cualquier afirmación numérica contra los artículos originales.
- No puede buscar en internet, ejecutar trabajos cuánticos ni verificar investigación nueva.
- Contexto declarado de 512 tokens y entrenamiento con secuencias de hasta 160 tokens: las conversaciones largas son poco fiables y se recomienda iniciar un chat nuevo tras un seguimiento.
- Solo inglés; no hay soporte multilingüe.
- Los resultados de evaluación miden recuperación de texto preparado, con prompts de desarrollo que influyeron en las decisiones de entrenamiento y comparten vocabulario con las lecciones; no hay validación independiente.
- En el conjunto adicional de preguntas no relacionadas, solo una de cuatro recibió la respuesta de reserva prevista.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Los runtimes probados se limitan a Windows x64 (llama.cpp build 12969, Ollama 0.40.26 y LM Studio con llama.cpp AVX2 2.90.0); la GUI de escritorio, ARM y CPU antiguas no han sido probadas.
- El estudio West Burton citado en la documentación usó geometría sintética y seis trabajos de hardware; no probó un reactor en operación ni estableció una mejora de planta.
- El modelo se presenta como vista previa experimental y educativa, no como referencia científica ni herramienta de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF
- Descarga Q4_0: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/resolve/main/Quantumfied-Chat-Q4_0.gguf
- Lecciones (44): https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/blob/main/lessons.txt
- Conversaciones de prueba: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/blob/main/results.json
- Kit de reproducción ZMath: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/resolve/main/reproduction.zip
- Pesos nativos V14: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/resolve/main/Quantumfied-Chat.v14
- Metadatos V14: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/resolve/main/Quantumfied-Chat.json
- Checksums: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/blob/main/SHA256SUMS.txt
- Código ZMath: https://github.com/ResearchForumOnline/ZMath-Code
- Preprint Quantumfied: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/blob/main/ZMath-Quantumfied.pdf
- Preprint West Burton STEP: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/blob/main/West-Burton-STEP.pdf
- Colección Zenodo: https://doi.org/10.5281/zenodo.25619128
- Evidencia en GitHub: https://github.com/ResearchForumOnline/research/tree/main/papers/quantumfied-1.0
- Guía anterior: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF
- IBM Quantum Learning (sistemas simples): https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information
- IBM Quantum Learning (sistemas múltiples): https://quantum.cloud.ibm.com/learning/en/
