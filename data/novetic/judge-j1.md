# novetic/judge-j1

## Resumen

Novetic Judge J1 es un artefacto experimental de investigación publicado por Novetic en diciembre de 2026 bajo el identificador `novetic/judge-j1`. Su propósito declarado es comparar respuestas candidatas no vacías a partir de características de pasaje y pregunta, devolviendo una puntuación donde valores mayores indican mayor relevancia estimada. No es un modelo generativo: la model card lo describe explícitamente como una comparación léxica con parámetros de inferencia almacenados en SafeTensors, orientada a la clasificación o ranking de respuestas candidatas.

El artefacto se distribuye como un paquete que incluye parámetros de inferencia en SafeTensors, un archivo `requirements.txt`, un `example.py` ejecutable en CPU y un fichero `SHA256SUMS` para verificación de integridad. La model card indica que se omiten los estados de optimizador, lo que sugiere que no se publican pesos de entrenamiento completos sino únicamente los parámetros necesarios para la inferencia.

Su relevancia actual es limitada y de carácter estrictamente investigador: el propio autor lo etiqueta como experimental, con cero descargas y cero likes en el momento de la consulta, y advierte de que se requiere evaluación independiente adicional antes de cualquier despliegue. El resultado medido que se reporta es de 1.650 puntos sobre 1.978 pares de desarrollo de SQuAD v1.1, contabilizando 170 empates con medio crédito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card lo describe como comparación léxica basada en características de pasaje y pregunta; no se especifica arquitectura de red neuronal) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | cc-by-sa-4.0 para los parámetros del modelo; Apache 2.0 para el código de Novetic |
| Formato de pesos | SafeTensors (parámetros de inferencia; se omite el estado del optimizador) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de transformer, MoE ni SSM. Define el artefacto como una comparación léxica que opera sobre características de pasaje y pregunta para puntuar respuestas candidatas no vacías. Los parámetros se derivan de SQuAD v1.1 (Rajpurkar, Zhang, Lopyrev y Liang), cuyos pasajes de Wikipedia y preguntas se convierten en pesos de características bajo licencia CC BY-SA 4.0. No se reportan detalles sobre número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO.

Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El paquete incluye únicamente parámetros de inferencia en SafeTensors, un script de ejemplo para ejecución local en CPU y sumas SHA256 para verificación de integridad; se indica explícitamente que se omite el estado del optimizador.

## Capacidades

- Ranking de respuestas candidatas no vacías: asigna una puntuación de relevancia estimada a cada candidata a partir de características de pasaje y pregunta.
- Comparación léxica entre respuestas: el mecanismo declarado es de comparación léxica, no generación de texto.
- Ejecución local en CPU mediante el ejemplo incluido (`example.py`) con Python 3.12 en un entorno virtual limpio.
- Verificación de integridad de los archivos mediante `SHA256SUMS`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, modo de pensamiento, visión ni audio.

## Casos de uso

- Evaluación de sistemas de question answering extractivo: el artefacto puede puntuar respuestas candidatas generadas por otro sistema sobre un pasaje y una pregunta, ordenándolas por relevancia estimada, siempre que se acepte su naturaleza léxica y se valide con datos propios.
- Filtrado previo de candidatas en pipelines de QA: dado un conjunto de respuestas no vacías a una misma pregunta, se pueden descartar las de menor puntuación antes de una etapa de verificación más costosa.
- Reproducción de la evaluación reportada: el ejemplo incluido permite reproducir el flujo sobre pares de SQuAD v1.1 y comprobar la puntuación de 1.650 sobre 1.978 pares con 170 empates a medio crédito.
- Investigación sobre ranking léxico: sirve como línea base experimental para comparar métodos de selección de respuestas basados en características de pasaje y pregunta.
- Auditoría de integridad de artefactos: el paquete con `SHA256SUMS` permite verificar que los parámetros descargados no han sido alterados antes de ejecutar el ejemplo.
- Docencia y experimentación en entornos sin GPU: al ejecutarse en CPU con Python 3.12, es adecuado para prácticas de evaluación de QA en máquinas sin acelerador.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| Puntuacion total | 1.650 puntos | 1.978 pares de desarrollo de SQuAD v1.1 |
| Empates contabilizados | 170 (medio credito cada uno) | Mismos pares |
| Origen de alternativas | Otras preguntas del mismo pasaje | Mismos pares |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados reportados se refieren únicamente a la evaluación limitada descrita en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio se reporta como 0.0 GB y el recuento de parámetros no está verificado, por lo que no debe inferirse VRAM a partir de esos datos.
- GPU recomendadas: no disponibles; la model card indica que el ejemplo se ejecuta localmente en CPU.
- Cabe en GPU de consumo: no disponible como dato confirmado; el flujo documentado es de ejecución en CPU.
- Opciones de despliegue: ejecución local con Python 3.12 en un entorno virtual limpio, mediante `python example.py` tras instalar `requirements.txt` y descargar los archivos con la CLI de Hugging Face (`hf download novetic/judge-j1 --local-dir judge-j1`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ranking de respuestas candidatas basado en características de pasaje y pregunta) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La comparación léxica puede premiar respuestas no respaldadas por el pasaje, según advierte la propia model card.
- No existe calibración con preferencias humanas.
- Los resultados reportados (1.650 puntos sobre 1.978 pares de SQuAD v1.1) corresponden a una evaluación limitada; se requiere testing independiente adicional antes de cualquier despliegue.
- El artefacto está etiquetado como experimental y de investigación; no se documenta un pipeline de uso en producción.
- Licencia de los parámetros: CC BY-SA 4.0, que impone obligaciones de atribución y compartición bajo la misma licencia; el código de Novetic usa Apache 2.0. Deben conservarse los avisos de los autores originales (SQuAD v1.1, Rajpurkar et al.) y el archivo `WEIGHTS-LICENSE.txt`.
- No se documentan idiomas soportados, longitud de contexto ni tipos de cuantización, lo que impide evaluar su comportamiento fuera del escenario de SQuAD v1.1 en inglés.
- El recuento de parámetros no está verificado y el tamaño del repositorio es 0.0 GB; no deben extraerse conclusiones de tamaño ni de requisitos de memoria a partir de esos datos.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/judge-j1
- SQuAD Explorer (Rajpurkar, Zhang, Lopyrev y Liang): https://rajpurkar.github.io/SQuAD-explorer/
