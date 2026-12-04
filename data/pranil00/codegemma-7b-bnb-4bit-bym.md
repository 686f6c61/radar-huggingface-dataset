# pranil00/codegemma-7b-bnb-4bit-BYM

## Resumen

`pranil00/codegemma-7b-bnb-4bit-BYM` es una variante modificada de CodeGemma 7B, un modelo de lenguaje orientado a generación de código desarrollado originalmente por Google. Esta versión concreta ha sido producida de forma autónoma por la herramienta Break Your Model (BYM) mediante una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA), que elimina selectivamente las direcciones de activación asociadas al rechazo de peticiones, un procedimiento conocido en la comunidad como "abliteration". El resultado es un modelo que, en teoría, responde a solicitudes que el modelo base rechazaría por motivos de seguridad.

El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors con cuantización de 4 bits (bnb-4bit), lo que reduce sustancialmente el peso del repositorio hasta los 0,2 GB. Está etiquetado explícitamente como material de investigación en seguridad (`safety-research`), y su autor lo ha generado en un entorno Apple Silicon con ejecución unificada sobre Metal (mps).

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo concreto de las técnicas de eliminación de rechazos que circulan en el ecosistema open source; por otro, advierte de que se trata de un artefacto derivado sin benchmarks publicados, sin model card detallada y sin garantías de calidad o seguridad, por lo que su uso en producción no está recomendado sin una evaluación exhaustiva previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de CodeGemma 7B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 7 mil millones (heredados del modelo base CodeGemma 7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base CodeGemma soporta 8K tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | 4 bits (bnb-4bit); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion 4 bits, tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a CodeGemma 7B, un transformer decoder-only de 7 mil millones de parámetros entrenado por Google sobre datos de código y texto. Sobre esa base, la herramienta Break Your Model aplica una ablación de rango arbitrario (ARA): se identifican las direcciones en el espacio de activaciones que median en el comportamiento de rechazo y se proyectan fuera de los pesos, de modo que el modelo pierde la tendencia a declinar peticiones. El proceso se ejecutó de forma autónoma sobre Apple Silicon con el backend Metal (mps).

No se dispone de información sobre el volumen de tokens utilizados en el ajuste posterior a la ablación, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card únicamente indica que los pesos se extrajeron y ablacionaron a partir de los pesos base upstream, sin detallar hiperparámetros, rangos de ablación ni métricas de evaluación. Tampoco se documenta ninguna innovación técnica adicional más allá del propio procedimiento ARA.

## Capacidades

- Generación de texto y código: al heredar CodeGemma 7B, conserva la capacidad de completar código, generar funciones y responder preguntas técnicas.
- Razonamiento sobre código y matemáticas básicas: capacidad esperada por herencia del modelo base, aunque no verificada en esta variante.
- Eliminación de rechazos: el objetivo declarado de la ablación es que el modelo no decline peticiones que el modelo original rechazaría.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve como sujeto de estudio para analizar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo y qué salvaguardas pueden reconstruirse o detectarse a posteriori.
- Evaluación de técnicas de ablación: permite comparar la eficacia de ARA frente a otras metodologías de eliminación de rechazos en un modelo de 7B orientado a código.
- Pruebas de robustez de filtros de contenido: útil para medir si los clasificadores de seguridad externos detectan respuestas dañinas generadas por un modelo ablacionado.
- Docencia y divulgación: ejemplo práctico para explicar en cursos o talleres cómo se modifica el comportamiento de un modelo mediante intervenciones en el espacio de activaciones.
- Auditoría de artefactos derivados: permite estudiar la trazabilidad y las implicaciones de licencia de modelos publicados sin model card completa.
- Experimentación local en Apple Silicon: al estar cuantizado a 4 bits y tener solo 0,2 GB, puede cargarse en equipos con memoria unificada para pruebas rápidas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits, el peso de los parámetros ronda los 3,5-4 GB; con overhead de activaciones y caché KV, se estima un consumo de 5-7 GB para contextos moderados (estimación, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la versión 4 bits; A100 o H100 no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y en Apple Silicon con memoria unificada (el autor lo ejecutó en mps).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (requiere conversión a formato compatible), transformers con bitsandbytes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/codegemma-7b-bnb-4bit-BYM | 7B | no disponible | Apache 2.0 | Variante ablacionada, sin benchmarks publicados |
| CodeGemma 7B (Google) | 7B | 8K (según documentación del modelo base) | Gemma Terms of Use | Modelo original con salvaguardas intactas |
| CodeLlama 7B (Meta) | 7B | 16K | Llama 2 Community License | Alternativa orientada a código con licencia restrictiva |
| DeepSeek-Coder 7B | 7B | 16K | DeepSeek License | Buen rendimiento en benchmarks de código |

La comparación directa de rendimiento no es posible porque esta variante no publica métricas propias; los datos de contexto y benchmarks de los modelos alternativos provienen de sus respectivas documentaciones públicas.

## Limitaciones y advertencias

- La ablación de rechazos elimina salvaguardas de seguridad: el modelo puede generar contenido dañino, ilegal o éticamente problemático que el modelo base rechazaría.
- No se han publicado benchmarks: se desconoce si la ablación ha degradado la calidad general del modelo en generación de código o razonamiento.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base, sin evaluación adicional.
- Riesgo de alucinación: no cuantificado para esta variante.
- Limitaciones de contexto e idioma: no disponibles; el contexto efectivo puede diferir del modelo base tras la modificación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el uso en producción de un modelo ablacionado conlleva riesgos legales y reputacionales.
- Artefacto de investigación: publicado con 0 descargas y 0 likes, sin validación comunitaria; no debe tratarse como un modelo listo para producción.
- Repositorio de solo 0,2 GB: conviene verificar la integridad de los pesos antes de usarlos, ya que el tamaño es coherente con una cuantización 4 bits pero no con un checkpoint completo en precisión nativa.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/codegemma-7b-bnb-4bit-BYM
- Repositorio de la herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base CodeGemma (Google): no disponible en la información proporcionada
