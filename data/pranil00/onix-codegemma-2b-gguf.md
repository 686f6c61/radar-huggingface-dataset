# pranil00/ONIX-codegemma-2b-GGUF

## Resumen

ONIX-codegemma-2b-GGUF es una cuantización en formato GGUF del modelo google/codegemma-2b, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". Se trata, por tanto, de una conversión de pesos, no de un modelo entrenado desde cero: el trabajo consiste en transformar los pesos originales de CodeGemma en una representación de menor precisión (Q5_K_M) para facilitar su despliegue en hardware modesto mediante llama.cpp u Ollama.

El modelo base, CodeGemma-2b, es un modelo de Google especializado en generación de código, con 2.506.172.416 parámetros totales (aproximadamente 2,5 mil millones) y licencia Apache 2.0. La versión cuantizada ocupa 1,71 GB en disco, lo que la hace viable en equipos de consumo sin GPU dedicada de gama alta.

Su relevancia es práctica: permite ejecutar un modelo de código de Google en portátiles y estaciones de trabajo modestas con una pérdida de precisión controlada. No obstante, la información publicada por el autor es mínima y no incluye detalles sobre el proceso de cuantización, evaluación de calidad ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/codegemma-2b) |
| Parametros totales | 2.506.172.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (unica incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, por lo que la arquitectura y el entrenamiento son los del modelo base google/codegemma-2b: un transformer decoder-only especializado en código, entrenado por Google. El autor de esta conversión no aporta detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esa información debe consultarse en la model card del modelo original.

La innovación técnica de esta publicación es exclusivamente la conversión a GGUF en formato Q5_K_M, realizada según el autor sobre Apple Silicon con Metal y verificada mediante llama.cpp. El resultado es un archivo de 1,71 GB que reduce el peso de los pesos originales y permite inferencia en CPU o GPU de gama baja. No se documenta ninguna modificación de los pesos más allá de la cuantización.

## Capacidades

- Generación de código: el modelo base está especializado en completar y generar código en diversos lenguajes de programación.
- Generación de texto general: la pipeline declarada es text-generation.
- Relleno de código (fill-in-the-middle): capacidad típica de la familia CodeGemma, aunque no se confirma explícitamente en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Autocompletado de código en el editor: el modelo puede integrarse en extensiones de IDE que envíen el contexto del archivo y reciban la continuación, gracias a su tamaño reducido y a su especialización en código.
- Asistente de programación local sin conexión: al ejecutarse con Ollama o llama.cpp, permite generar fragmentos de código en entornos air-gapped donde no se puede enviar código a servicios en la nube.
- Generación de tests unitarios: se le puede pedir que, a partir de una función dada, produzca casos de prueba; su tamaño de 2,5 mil millones de parámetros es suficiente para tareas acotadas de este tipo.
- Explicación de fragmentos de código: útil en herramientas de documentación interna que resuman o comenten funciones existentes.
- Prototipado rápido en portátiles: con 1,71 GB de pesos, cabe en equipos de desarrollo sin GPU dedicada, lo que permite experimentar con pipelines de generación de código antes de escalar a modelos mayores.
- Filtrado y clasificación de código en CI: puede usarse para tareas ligeras de etiquetado o detección de patrones en revisiones automáticas, siempre que se valide su calidad en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de calidad tras la cuantización ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con la cuantización Q5_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores; también en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run pranil00/ONIX-codegemma-2b-GGUF) y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-codegemma-2b-GGUF (esta ficha) | 2,5 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Cuantización comunitaria de CodeGemma-2b |
| google/codegemma-2b | 2,5 B | no disponible | Apache 2.0 | safetensors | Modelo original de Google, pesos completos |
| Otras cuantizaciones GGUF de codegemma-2b | 2,5 B | no disponible | Apache 2.0 | GGUF (varios niveles) | Alternativas comunitarias con distintos niveles de cuantización |

No se dispone de datos de rendimiento comparado para esta cuantización concreta.

## Limitaciones y advertencias

- Es una cuantización comunitaria sin evaluación publicada: no hay garantía de que la calidad se mantenga respecto al modelo original.
- El autor no documenta el proceso de conversión más allá de indicar que se hizo con llama.cpp en Apple Silicon; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de razonamiento complejo o código poco común.
- Idiomas soportados no declarados; no se puede asumir un buen rendimiento en castellano.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base google/codegemma-2b para confirmar que la cuantización y su redistribución son conformes.
- Contexto máximo no documentado en esta ficha; debe consultarse en la model card del modelo original.
- Sin soporte declarado de tool calling ni de agentes; no apta para flujos que dependan de estas capacidades sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-codegemma-2b-GGUF
- Modelo base: https://huggingface.co/google/codegemma-2b
