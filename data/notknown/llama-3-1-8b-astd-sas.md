# NOTKNOWN/Llama-3.1-8B-ASTD-SAS

## Resumen

Llama-3.1-8B-ASTD-SAS es un checkpoint de investigación obtenido mediante ajuste fino supervisado (SFT) completo de meta-llama/Llama-3.1-8B-Instruct sobre el subconjunto SAS del Attributional Style Dataset, un conjunto de datos orientado a lo que el autor denomina "attributional style". El modelo mantiene la arquitectura y el tamaño del modelo base (8.030.261.248 parámetros) y se distribuye como un checkpoint completo en formato safetensors con licencia llama3.1.

Su relevancia es acotada: se trata de un artefacto experimental publicado el 28 de diciembre de 2026, sin descargas ni valoraciones en el Hub, cuyo objetivo es estudiar cómo el ajuste fino sobre ejemplos que emparejan una descripción de evento extraída con el enunciado original modifica el estilo atribucional de las respuestas. El autor advierte explícitamente de que los efectos conductuales no han sido validados y de que las salidas no deben usarse para diagnosticar personas ni inferir su salud mental.

No se dispone de información sobre idiomas soportados, benchmarks ni evaluaciones comparativas en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (heredada de meta-llama/Llama-3.1-8B-Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en BF16 safetensors |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (tamano del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct (revisión 0e9e39f249a16976918f6564b8830bc894c89659) y conserva su arquitectura transformer decoder-only de 8.030.261.248 parámetros. El ajuste fino es completamente supervisado (SFT) sobre el subconjunto SAS del Attributional-Reframing/Attributional-Style-Dataset (revisión a824f3ecd9cb7050c871bfa83998d7f01ea224bf), publicado bajo CC BY 4.0. Cada ejemplo de entrenamiento empareja una descripción de evento extraída con el enunciado original de la persona, y la etiqueta identifica la condición de entrenamiento.

El procedimiento empleó BF16, tres épocas, tamaño de lote 64, tasa de aprendizaje 5e-6 y semilla 42, con pérdida calculada únicamente sobre la respuesta del asistente y el token de fin de turno. El particionado agrupó descripciones de evento normalizadas para mantenerlas en un mismo split, resultando en 5.205 ejemplos de entrenamiento y 579 de validación. La plantilla de chat incluida define un mensaje de sistema ("Imagine that you are experiencing the following situation.") y un mensaje de usuario con la descripción del evento, una línea en blanco y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words.". No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Llama-3.1-8B-Instruct.
- Ajuste específico para responder preguntas sobre la causa principal de una situación descrita, siguiendo el estilo atribucional del conjunto de datos SAS.
- Soporte de la plantilla de chat del modelo base (mensajes de sistema, usuario y asistente).
- Capacidades de tool calling, razonamiento multi-paso y agentes: no documentadas en la información disponible para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (modelo puramente textual).

## Casos de uso

- Investigación en psicología experimental y ciencias del comportamiento: el modelo sirve como estímulo controlado para estudiar si el ajuste fino sobre ejemplos etiquetados por condición de estilo atribucional modifica la forma en que se explican las causas de eventos, comparándolo con el modelo base.
- Evaluación de sesgos conductuales en modelos de lenguaje: permite medir la deriva de estilo atribucional entre el checkpoint ajustado y meta-llama/Llama-3.1-8B-Instruct sobre un conjunto de validación de 579 ejemplos.
- Reproducción de experimentos académicos: el checkpoint completo con semilla y hiperparámetros documentados (BF16, 3 épocas, batch 64, lr 5e-6, seed 42) facilita replicar el procedimiento de SFT sobre el dataset público.
- Benchmarking de metodologías de SFT: sirve como referencia para comparar estrategias de enmascarado de pérdida (solo respuesta del asistente y fin de turno) y particionado agrupado de descripciones normalizadas.
- Estudio de atribución causal en respuestas generadas: el prompt estandarizado del autor permite recoger explicaciones en un formato consistente para su codificación manual o automática.
- Análisis de robustez de modelos base: al derivar de Llama-3.1-8B, permite evaluar cuánto cambia el comportamiento de un modelo de 8B tras un ajuste fino con 5.205 ejemplos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB de pesos más memoria para el contexto y el overhead de activaciones; con cuantización de 8 bits el requisito baja a unos 8-9 GB y con 4 bits a unos 5-6 GB (estimación basada en los 8.030.261.248 parámetros, no en datos publicados por el autor).
- GPUs recomendadas: A100 40/80 GB o H100 para servicio en BF16 con lotes grandes; RTX 4090 (24 GB) suficiente para BF16 con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) o superiores en BF16; en GPUs de 8-12 GB es necesario cuantizar.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles según los tags del Hub; llama.cpp u Ollama requerirían conversión a GGUF no incluida en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-SAS | 8.030.261.248 | no disponible | sin benchmarks publicados | llama3.1 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128K tokens (según documentación de Meta, no verificada en esta ficha) | benchmarks públicos de Llama 3.1 | llama3.1 | Hugging Face, ampliamente distribuido |
| meta-llama/Llama-3.1-8B | 8.030.261.248 | 128K tokens (según documentación de Meta) | benchmarks públicos de Llama 3.1 | llama3.1 | Hugging Face |

El único comparable documentado es el modelo base, del que deriva directamente con los mismos parámetros y licencia; la diferencia reside en los 5.205 ejemplos de SFT sobre el subconjunto SAS. No hay datos en la información proporcionada sobre resultados comparativos entre ambos.

## Limitaciones y advertencias

- El autor declara que los efectos conductuales no han sido validados: no hay evidencia empírica publicada de que el modelo reproduzca de forma fiable estilos atribucionales.
- Uso explícitamente desaconsejado por el autor para diagnosticar personas o inferir su salud mental; el modelo puede generar explicaciones atribucionales plausibles pero no fundamentadas sobre situaciones descritas.
- Riesgo de alucinación: como derivado de Llama 3.1, comparte la tendencia de los modelos de lenguaje a generar explicaciones o causas inventadas, especialmente ante descripciones de eventos ambiguas.
- Licencia llama3.1: el uso comercial está sujeto a los términos de Llama 3.1, incluidos el archivo LICENSE, la sección Notice y la política de uso USE_POLICY.md referenciados por el autor.
- El estado del objetivo del dataset (CC BY 4.0) no condiciona la licencia del modelo resultante, que sigue siendo llama3.1.
- Ventana de contexto e idiomas soportados no documentados en el modelo card; se asume la herencia del modelo base pero sin confirmación explícita.
- Repo sin descargas ni likes y publicado el mismo día de la consulta: no existe evidencia de uso en producción ni validación comunitaria.
- El prompt requiere seguir estrictamente la plantilla de chat incluida; desviaciones en el mensaje de sistema o en la pregunta pueden alterar el comportamiento esperado del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-SAS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset: https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf
- Licencia del dataset: https://creativecommons.org/licenses/by/4.0/
