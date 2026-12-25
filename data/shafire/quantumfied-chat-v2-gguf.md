# shafire/Quantumfied-Chat-v2-GGUF

## Resumen

Quantumfied Chat v2 es un modelo conversacional experimental de 5.573.440 parámetros (aproximadamente 5,57 M) orientado a la enseñanza de conceptos básicos de computación cuántica, publicado por shafire (Shafaet Brady Hussain, ResearchForumOnline) en formato GGUF. No es un modelo de propósito general: está entrenado sobre un banco de 62 entradas redactadas por el autor (ampliado desde 44 en la versión anterior) que cubren temas como qubits, traza parcial, matrices de densidad, tomografía, CHSH, mitigación de errores, VQE, QAOA y deriva de hardware.

El modelo resuelve un problema muy acotado: ofrecer respuestas cortas y predecibles en inglés sobre lecciones concretas de computación cuántica en CPU, sin GPU ni infraestructura de servicio. Su relevancia ahora es limitada y de carácter educativo/demostrativo: sirve como ejemplo de extremo a extremo de entrenamiento de un LLM minúsculo, cuantización y distribución en GGUF, y como caso de estudio de un modelo con límites explícitos documentados por el propio autor.

El autor advierte explícitamente de que el modelo "puede dar una respuesta no relacionada o incorrecta" y de que no debe usarse para decisiones operativas. Existe también un sistema separado de búsqueda estricta en navegador (archivo Strict.html) que no ejecuta el modelo y que responde solo a temas y frases reconocidas del banco de lecciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo llama, pesos en formato GGUF (no se detalla más la arquitectura en la model card) |
| Parámetros totales | 5.573.440 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el ejemplo de ejecución con llama-cli (`-c 512`); no se declara contexto máximo oficial |
| Tipos de cuantización | Q4_0 con proyección de salida Q8_0; el repositorio incluye también fichero F16 de referencia y ficheros ZMath V14 |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q4_0, ~3,43 MB); existen ficheros V14 y F16 de Kimagure/ ZMath; el paquete de reproducción incluye `Quantumfied-Chat.v14` y `Quantumfied-Chat.json` |
| Vocabulario | 1.536 tokens |
| Plantilla de chat | ChatML |
| Tamaño del repositorio | 0,0 GB (según metadatos del Hub); el GGUF Q4_0 pesa 3,43 MB |
| Autoría | Shafaet Brady Hussain · ResearchForumOnline; desarrollo asistido por OpenAI Codex |
| Fecha de creación / actualización | 2026-12-25 / 2026-12-25 |

## Arquitectura y entrenamiento

La model card describe un modelo de tipo llama con 5.573.440 parámetros y un vocabulario de 1.536 tokens. No se publican detalles sobre número de capas, dimensión de la atención, tipo de normalización ni si emplea técnicas como atención lineal o decodificación especulativa; esa información no está disponible. El empaquetado final se hizo con `llama-quantize` build 12969, que comprimió el fichero F16 decodificado a Q4_0 con una proyección de salida Q8_0.

Los pesos pasan por el vocabulario "signed ZMath V14", un formato propio del proyecto descrito en el paper del autor. El autor indica que verificó los ficheros V14 y F16 descargados frente a los logs SHA-256 de Kaggle, y que reconstruyó el fichero de metadatos a partir del layout local de tensores y del digest de Kaggle, comprobando la coincidencia.

El entrenamiento se ejecutó en Kaggle con una Tesla T4 durante 1.450 pasos de optimización sobre un banco de datos redactado por el autor que creció de 44 a 62 entradas, incluyendo entradas conversacionales y de reserva (fallback). Los datos consisten en explicaciones escritas manualmente y variaciones generadas, no en búsquedas bibliográficas ni en el texto completo de artículos. Los temas añadidos en v2 son CHSH, matrices de densidad, tomografía, benchmarking, mitigación de errores, VQE, QAOA, deriva de hardware e incertidumbre. No se menciona RLHF, DPO ni otra etapa de alineación, aunque sí se indica que hubo entradas de fallback para preguntas no soportadas.

## Capacidades

- Generación de texto conversacional corto en inglés sobre un conjunto cerrado de temas de computación cuántica.
- Respuesta a preguntas directas sobre conceptos como "what is a qubit?", "explain partial trace", hanbury brown-twiss/ CHSH, matrices de densidad, tomografía, benchmarking, mitigación de errores, VQE, QAOA, deriva de hardware e incertidumbre.
- Seguimiento de conversación multi-turno limitado, mediante prompts de continuación tipo "tell me more" sobre un historial fijo.
- Mecanismo de declinación de peticiones fuera de dominio mediante entradas de fallback entrenadas (12 de 16 en las pruebas de desarrollo).
- Ejecución en CPU con llama.cpp, Ollama y llama-cli, con plantilla ChatML.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento paso a paso, visión, audio ni etiquetas think.
- Multilingüe: no; solo inglés.

## Casos de uso

- Demostración educativa de entrenamiento de extremo a extremo de un LLM minúsculo: el paquete `reproduction.zip` y `train.py` permiten reproducir el entrenamiento y la cuantización en una T4 de Kaggle, lo que lo convierte en material didáctico para explicar el ciclo datos-optimización-cuantización-despliegue en un curso o taller.
- Introducción interactiva a conceptos cuánticos en el aula: ante preguntas cortas como "what is a qubit?" el modelo responde con explicaciones de una lección del banco, y funciona íntegramente en CPU con ~3,43 MB de pesos, sin depender de servicios en la nube.
- Prototipo de chatbot embebido de bajo consumo: al caber en cualquier CPU y en contenedores con pocos megabytes de imagen, sirve para validar infraestructura de despliegue GGUF (Ollama, llama.cpp) antes de escalar a modelos más grandes.
- Ejemplo de modelo con resistencia a peticiones fuera de dominio documentada: las entradas de fallback y las pruebas de "correctly declined unrelated requests" (6/16 en la versión original, 12/16 en v2) permiten estudiar cómo un modelo pequeño gestiona consultas no soportadas cuando se entrena explícitamente con entradas de reserva.
- Evaluación de formatos de pesos alternativos: el flujo ZMath V14/F16 → GGUF Q4_0 con verificación SHA-256 frente a Kaggle sirve como caso práctico de trazabilidad de artefactos en proyectos pequeños, útil para quienes diseñan procesos de verificación de pesos.
- Kit de partida para laboratorios de seguridad de modelos: por su tamaño, permite ejecutar pruebas adversariales y análisis de fallos de alucinación a escala de juguete sin recursos de GPU, documentando errores concretos como la confusión entre "measurement" y "pulse selection" o la respuesta sobre una fuga de un grifo contestada con "qubit leakage".

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Publica en cambio una comparación de desarrollo en CPU entre la versión original y Kaggle v2, ejecutada con llama.cpp en Windows x64 a temperatura 0, con historiales fijos y coincidencia exacta de texto tras recortar espacios:

| Grupo de prompts | Original | Kaggle v2 |
|---|---:|---:|
| Directos | 24/24 | 22/24 |
| Seguimiento con historial fijo | 10/10 | 10/10 |
| Formulación más difícil | 11/18 | 14/18 |
| Dos temas | 10/10 | 10/10 |
| Apertura | 6/6 | 6/6 |
| Cambio de tema con historial fijo | 6/6 | 5/6 |
| Conjunto extra anterior | 14/20 | 18/20 |
| Lecciones nuevas | 0/15 | 13/15 |
| Declinaciones correctas de peticiones no relacionadas | 6/16 | 12/16 |

Advertencia del autor sobre estos números: son pruebas de desarrollo con vocabulario solapado, y los fallos previos informaron tanto las nuevas lecciones como los nuevos prompts. En preguntas no soportadas se acreditó a cada modelo su propia redacción de fallback. Los historiales fijos se reprodujeron del test original, por lo que la puntuación de seguimiento no mide la recuperación de errores anteriores. El modelo no dispone de umbral de confianza calibrado.

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero Q4_0 ocupa 3,43 MB y el autor indica explícitamente que se ejecute en CPU con `-ngl 0` (cero capas en GPU).
- GPU recomendadas: ninguna; el entrenamiento original se hizo en una NVIDIA Tesla T4 en Kaggle, pero la inferencia documentada es solo en CPU. Imprescindible: la inferencia se documenta en CPU.
- Cabe en cualquier equipo, incluido Raspberry Pi o un contenedor mínimo: 5,57 M de parámetros en Q4_0 más un vocabulario de 1.536 tokens implica un footprint de memoria del orden de decenas de MB con el contexto en 512 tokens. No se dispone de medición exacta de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/shafire/Quantumfied-Chat-v2-GGUF:Q4_0`), llama-cli de llama.cpp (`llama-cli -m Quantumfied-Chat-v2-Q4_0.gguf -ngl 0 --temp 0 --repeat-penalty 1 -c 512`), y ejecución en navegador mediante el archivo `Strict.html`, que no ejecuta el modelo sino una búsqueda estricta por temas.
- Latencia y throughput: no disponible. El autor recomienda temperatura 0, penalty de repetición 1, contexto 512 y chats nuevos por tema, lo que sugiere respuestas cortas y deterministas.
- Nota de ejecución: usar la plantilla ChatML incluida en el modelo y mantener las preguntas cortas.

## Comparativa con modelos similares

No se dispone de benchmarks públicos de terceros ni de modelos comparables documentados en la información proporcionada. Como referencia, el propio autor enlaza su modelo anterior en tamaño, no tan diminuto:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad | Comparación |
|---|---|---|---|---|---|---|
| Quantumfied Chat v2 GGUF | 5,57 M | 512 tokens en ejemplo, no declarado | no disponible | GGUF Q4_0 | Hugging Face | Versión actual, banco de 62 entradas |
| Quantumfied Chat 5M GGUF (original) | no disponible (nombre "5M") | no disponible | no disponible | GGUF | Hugging Face | Versión previa, banco de 44 entradas |

## Limitaciones y advertencias

- Riesgo alto de respuestas incorrectas o no relacionadas: el autor lo advierte de forma explícita en la model card.
- Dominio cerrado: las respuestas provienen de un banco de 62 entradas redactadas a mano; no hay búsqueda bibliográfica ni acceso a artículos completos.
- Sin umbral de confianza calibrado. En las pruebas el modelo confundió "measurement" con "pulse selection", y contestó a una pregunta sobre un grifo que gotea con información sobre "qubit leakage".
- Las puntuaciones publicadas son pruebas de desarrollo con vocabulario solapado y prompts derivados de fallos previos; no son benchmarks independientes.
- Idioma único: inglés. No se declara soporte de castellano ni de otros idiomas.
- Contexto efectivo pequeño (512 tokens en el ejemplo de ejecución); no hay contexto máximo oficial declarado.
- Licencia no disponible: no se puede asumir permiso de uso comercial, redistribución ni modificación. Verificar con el autor antes de cualquier uso en producción.
- El componente "Strict.html" no es el modelo: es una búsqueda exacta por temas y frases del banco que declina otras peticiones. No debe confundirse con inferencia del LLM.
- Uso prohibido para decisiones operativas según el propio autor.
- Reproducción dependiente de versiones: PyTorch, NumPy, sentencepiece y `gguf` 0.19.0, y llama-quantize build 12969; el autor advierte de que diferencias de librería y hardware pueden cambiar los resultados.
- Sin soporte documentado de tool calling, agentes, visión o razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/Quantumfied-Chat-v2-GGUF
- Descarga directa del GGUF Q4_0: https://huggingface.co/shafire/Quantumfied-Chat-v2-GGUF/resolve/main/Quantumfied-Chat-v2-Q4_0.gguf
- Búsqueda estricta en navegador (Strict.html): https://huggingface.co/shafire/Quantumfied-Chat-v2-GGUF/resolve/main/Strict.html
- Comparativas de salidas: comparaciones en el repositorio (`comparisons.json`); lecciones y frases aceptadas (`lessons.txt`)
- Código fuente de la app Quantumfied: https://github.com/ResearchForumOnline/Quantumfied
- Simulador de escritorio: https://github.com/ResearchForumOnline/Quantumfied/raw/refs/heads/main/Quantumfied.html
- Paper de software: https://www.academia.edu/184853971/Quantumfied_on_a_classical_computer
- Kit original de entrenamiento: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF/resolve/main/reproduction.zip
- Modelo de chat original: https://huggingface.co/shafire/Quantumfied-Chat-5M-GGUF
- Papers de investigación: https://doi.org/10.5281/zenodo.25619128
- IBM Quantum Learning sobre CHSH: https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game
