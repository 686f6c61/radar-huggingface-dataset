# stealth-model/pixel-canary

## Resumen

Pixel Canary es el nombre en clave con el que se distribuyó inicialmente un modelo de lenguaje orientado a programación y razonamiento, identificado posteriormente como Callstack Apex. El desarrollo corresponde a Callstack (Polonia), aunque la model card procede de Stealth Models, un tercero que documenta el modelo a partir de estudios de tokenizador y de razonamiento. La relevancia de esta ficha es doble: por un lado describe un modelo especializado en React Native; por otro, ilustra un caso de atribución técnica, ya que el análisis del vocabulario y de las capacidades de razonamiento apuntó a una base Qwen antes de que el desarrollador lo confirmara públicamente el 1 de octubre de 2026.

Según la información disponible, el modelo parte de una base de la familia Qwen (el estudio de razonamiento de Stealth Models sitúa a Qwen3.8-Flash como el más cercano) sobre la que se aplicó un post-entrenamiento específico para React Native. La ventana de contexto declarada es de 262.144 tokens, la entrada es únicamente texto y la velocidad medida en las pruebas de Stealth Models ronda los 255 tokens por segundo.

Un dato crítico para cualquier evaluación: no hay pesos publicados. Callstack sirve Apex como API alojada, de modo que el repositorio de Hugging Face no contiene artefactos descargables (tamaño de 0,0 GB) y las capacidades reales solo pueden comprobarse a través de ese servicio. Todo lo que sigue debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (base de la familia Qwen según análisis de tokenizador y razonamiento; post-entrenamiento para React Native) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (sin pesos publicados; inferencia solo vía API alojada) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (según metadatos del repositorio) |
| Formato de pesos | No disponible (no se distribuyen pesos) |
| Modalidad de entrada | Texto |
| Tool calling | Desconocido ("unknown" en la model card) |
| Velocidad medida | Aproximadamente 255 tok/s (pruebas de Stealth Models) |
| Acceso | API alojada por Callstack |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna: no se especifican número de parámetros, tipo de transformer, uso de mezcla de expertos ni composición del dataset. Lo que sí está documentado es el linaje: un estudio de tokenizador de AI時短ラボ (26 de septiembre de 2026) vinculó el vocabulario del modelo con Qwen, y un estudio de razonamiento de Stealth Models (29 de septiembre de 2026) situó a Qwen3.8-Flash como el modelo más próximo en comportamiento, dos días antes de que Callstack confirmara que Apex es una base Qwen con post-entrenamiento para React Native.

No se han publicado cifras de tokens de entrenamiento, composición del corpus ni detalles sobre RLHF, DPO u otras técnicas de alineación. Tampoco hay información sobre innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). La velocidad de unos 255 tok/s corresponde a la API alojada, no a una implementación local reproducible.

## Capacidades

- Generación de texto y razonamiento: la model card lo etiqueta explícitamente como modelo de razonamiento y los benchmarks de StealthMark incluyen pruebas de razonamiento visual y de personajes.
- Programación: especializado en React Native mediante post-entrenamiento, según la revelación de Callstack.
- Capacidades visuales: los resultados de StealthMark incluyen pruebas de "inteligencia visual" (por ejemplo, Selfie 74,1 y Beach 61,4), aunque la entrada declarada es solo texto; la naturaleza exacta de estas pruebas no está detallada.
- Tool calling: desconocido; la model card lo marca como "unknown".
- Agentes y razonamiento multi-paso: no documentado de forma explícita.
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Desarrollo de aplicaciones React Native: generación y refactorización de componentes, hooks y navegación, aprovechando el post-entrenamiento específico del modelo en este framework.
- Migración de código entre plataformas: traducción de patrones de React web a React Native y adaptación de APIs de UI, un escenario donde el ajuste específico aporta ventaja frente a modelos generalistas.
- Revisión de código en pipelines de CI: integración vía API para detectar errores comunes en componentes móviles antes de fusionar cambios; la ventana de 262.144 tokens permite analizar módulos completos en una sola pasada.
- Asistentes de documentación técnica: generación de guías y ejemplos de integración para librerías móviles a partir de código fuente extenso.
- Análisis de repositorios grandes: con 262.144 tokens de contexto puede procesar árboles de ficheros y múltiples módulos para responder preguntas sobre arquitectura de una app.
- Prototipado rápido de pantallas: generación de código de UI a partir de descripciones en lenguaje natural para equipos que trabajan con React Native.
- Evaluación comparativa de modelos: útil como referencia en estudios de atribución y de rendimiento frente a la familia Qwen, dado el interés documental que ha generado.

## Benchmarks y rendimiento

Resultados publicados por Stealth Models con StealthMark 1.8.10 (puntuación global 49,5; inteligencia general 40,4; inteligencia visual 59,6):

| Prueba | Puntuación |
|---|---|
| Raccoon | 76,8 |
| Selfie | 74,1 |
| Beach | 61,4 |
| Mona Lisa | 45,9 |
| Ground Truth | 44,1 |
| Newton's Mirror | 32,7 |
| Latch | 100,0 (ejecución parcial: 1 de 5 niveles) |
| Foresight | No probado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de Latch corresponden a una ejecución parcial y no deben interpretarse como rendimiento completo.

## Requisitos de hardware

- VRAM estimada: no disponible; al no publicarse pesos ni parámetros, no es posible estimar requisitos de inferencia local.
- GPU recomendadas: no disponible por la misma razón.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: únicamente API alojada por Callstack; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 255 tok/s medidos por Stealth Models sobre el servicio alojado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pixel Canary (Callstack Apex) | No disponible | 262.144 | CC BY 4.0 (metadatos) | Solo API alojada | Base Qwen con post-entrenamiento React Native |
| Qwen3.8-Flash | No disponible | No disponible | No disponible | No disponible | Señalado como el más cercano en el estudio de razonamiento |
| Qwen3.8-27b | 27B (según denominación) | No disponible | No disponible | No disponible | Referencia de la familia Qwen 3.8 |
| Qwen3.6-27b | 27B (según denominación) | No disponible | No disponible | No disponible | Generación anterior de la familia |

Los datos de los modelos Qwen no se detallan en la información proporcionada; la comparación se limita a lo que la model card menciona.

## Limitaciones y advertencias

- No hay pesos descargables: la evaluación independiente, el ajuste fino y el despliegue propio no son posibles; todo pasa por la API de Callstack.
- La licencia CC BY 4.0 figura en los metadatos del repositorio, pero al no distribuirse pesos su aplicabilidad al uso del modelo es ambigua; conviene verificar las condiciones del servicio alojado antes de un uso comercial.
- Idiomas soportados no declarados: riesgo de rendimiento irregular fuera del inglés y del polaco, idioma del desarrollador.
- Tool calling desconocido: no debe asumirse soporte de function calling en producción sin validación previa.
- Riesgo de alucinación: no cuantificado; no hay estudios de fidelidad publicados.
- La puntuación Latch (100,0) proviene de una ejecución parcial (1 de 5 niveles) y no es representativa.
- La prueba Foresight no se ha ejecutado, por lo que la cobertura de evaluación es incompleta.
- Los benchmarks proceden de un tercero (Stealth Models) y no de Callstack; no se han replicado de forma independiente.
- El origen del modelo se estableció por inferencia (tokenizador y razonamiento) antes de la confirmación del desarrollador; los detalles de la base Qwen no han sido publicados por Callstack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stealth-model/pixel-canary
- Stealth Models: https://stealthmodels.com/
- Estudio de razonamiento: https://stealthmodels.com/pixel-canary#reasoning-comparison
- Comparativa con la familia Qwen 3.8: https://stealthmodels.com/benchmarks?models=qwen3.8-max-0902,qwen3.8-27b,pixel-canary,qwen3.8-flash,qwen3.6-27b
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Imagen social del modelo: https://stealthmodels.com/pixel-canary/assets/social-card-v3.png
