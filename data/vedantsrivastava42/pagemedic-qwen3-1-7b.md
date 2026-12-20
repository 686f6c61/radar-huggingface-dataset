# vedantsrivastava42/pagemedic-qwen3-1.7b

## Resumen

PageMedic (Qwen3-1.7B) es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario vedantsrivastava42. Su proposito es convertir los informes de auditoria Lighthouse de Chrome en un diagnostico breve y priorizado sobre por que una pagina web es lenta o poco accesible, indicando que corregir primero y aportando evidencias extraidas de los propios numeros y nombres de fichero del informe.

El modelo se distribuye en dos formatos: un fichero GGUF cuantizado Q4_K_M de aproximadamente 1,1 GB para su uso con llama.cpp en Windows, Linux y macOS, y un adaptador LoRA de unos 40 MB para MLX en Mac con Apple Silicon. El entrenamiento se realizo sobre 1.277 ejemplos sinteticos con problemas plantados, y el modelo requiere desactivar el modo de razonamiento (etiquetas think) para funcionar como en el entrenamiento.

Su relevancia radica en que demuestra un caso de uso muy concreto de IA local: auditar el rendimiento web sin enviar datos a servicios externos, con un modelo de 1.700 millones de parametros que cabe en un portatil y que supera ampliamente a modelos base sin ajustar en la tarea especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajustado con LoRA |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA de 4 bits en MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, adaptador LoRA MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se ajusta con LoRA de rango 16 sobre 16 capas, durante 260 pasos con tasa de aprendizaje 1e-4 y programacion coseno, usando MLX-LM 0.32.2 sobre una base cuantizada `mlx-community/Qwen3-1.7B-4bit`. El entrenamiento completo se llevo a cabo en un Mac con M2 Pro de 16 GB de memoria unificada en aproximadamente una hora.

Los datos de entrenamiento consisten en 1.277 ejemplos del dataset `vedantsrivastava42/pagemedic-data`, generados a partir de paginas sinteticas con problemas plantados y reglas derivadas de las comprobaciones de Lighthouse. Cada ejemplo incluye una hoja de evidencias construida por el script `doctor.py` a partir del informe Lighthouse, y las respuestas se evaluan automaticamente para penalizar afirmaciones inventadas. La version GGUF se obtiene fusionando el adaptador con el modelo base, convirtiendo con llama.cpp y cuantizando a Q4_K_M.

## Capacidades

- Generacion de texto especializada en diagnosticos de rendimiento web a partir de informes Lighthouse.
- Extraccion de evidencias literales (numeros, nombres de fichero, URLs) del informe proporcionado.
- Priorizacion de problemas de rendimiento y accesibilidad por impacto estimado.
- Generacion de recomendaciones de correccion concretas (CSS critico en linea, `defer` en scripts, PurgeCSS, etc.).
- Salida estructurada con secciones de veredicto, problemas ordenados y evidencias.
- Soporte de conversacion de un solo turno orientada a la tarea; no es un modelo generalista.
- Capacidades multilingues limitadas al ingles.
- No dispone de tool calling, vision ni audio documentados.

## Casos de uso

- Auditoria local de rendimiento web: el modelo recibe la hoja de evidencias generada por `doctor.py` a partir de un informe Lighthouse y devuelve un diagnostico priorizado sin salir del ordenador, lo que permite revisar paginas confidenciales o internas sin enviar datos a terceros.
- Revision de accesibilidad en pipelines de calidad: al obtener F1 del 93,3 % en problemas de accesibilidad, puede integrarse en una etapa previa al despliegue que marque fallos de accesibilidad antes de publicar.
- Formacion de equipos frontend: con una ventana de contexto de hasta 8.192 tokens en el ejemplo de despliegue, sirve como asistente que explica por que una pagina concreta obtiene una puntuacion baja y que cambios aplicar primero.
- Monitorizacion continua de sitios propios: ejecutando Lighthouse periodicamente y pasando el informe por el modelo, se obtienen resumenes legibles para equipos no tecnicos sobre regresiones de rendimiento.
- Prototipado de herramientas de analisis web: al ser un modelo de 1,7 B con licencia Apache-2.0 y formato GGUF, es adecuado para incrustarlo en utilidades de escritorio o scripts de linea de comandos que analicen sitios de terceros.
- Educacion y documentacion tecnica: puede generar explicaciones didacticas de conceptos como `render-blocking`, `unused-css` o Core Web Vitals a partir de los datos del informe, utiles para guias internas.
- Validacion de cambios antes de desplegar: aplicando las correcciones sugeridas y volviendo a medir con Lighthouse, el autor documenta mejoras medianas de 84 a 100 en paginas sinteticas y de 72 a 76 en sitios reales, lo que permite usarlo como apoyo en revisiones de rendimiento.

## Benchmarks y rendimiento

Evaluacion sobre 58 sitios web reales populares nunca vistos en entrenamiento, con puntuacion automatica frente a respuestas de referencia generadas por reglas a partir de los mismos informes Lighthouse:

| Modelo | Problemas detectados (F1) | Accesibilidad F1 | Mayor problema correcto | Enlaces / rutas inventadas |
|---|---|---|---|---|
| PageMedic (este modelo) | 83,3 % | 93,3 % | 43,1 % | 1,6 % / 1,6 % |
| Qwen3-1.7B sin ajustar, prompt detallado | 0,4 % | 4,5 % | 0 % | 3,7 % / 0 % |
| Qwen3-4B sin ajustar, prompt detallado | 11,5 % | 76,0 % | 10,3 % | 8,9 % / 0 % |

En paginas sinteticas de test reservadas: 95,8 % F1 en problemas, 100 % F1 en accesibilidad y 97,7 % en identificacion del mayor problema. Estas cifras corresponden a la version MLX; en una comprobacion sobre 8 de los sitios reales, la version GGUF obtuvo 79 % frente a 85 % de MLX en problemas, 96 % frente a 92 % en accesibilidad y ninguna ruta de fichero inventada en ambos casos.

Impacto de aplicar sus recomendaciones, medido con tres ejecuciones de Lighthouse antes y tres despues:

| Conjunto | Puntuacion mediana antes | Puntuacion mediana despues |
|---|---|---|
| 20 paginas sinteticas de test | 84 | 100 |
| 11 sitios reales (proxy local) | 72 | 76 |

En los sitios reales la mejora media fue de +3,4 puntos, con casos destacados como npmjs.com (73 a 98) y allrecipes.com (71 a 87).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para el fichero GGUF Q4_K_M; el adaptador MLX de 40 MB se aplica sobre `mlx-community/Qwen3-1.7B-4bit`, que ocupa del orden de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con llama.cpp. En Apple Silicon se ejecuta con MLX. Cualquier GPU consumer con al menos 2 GB de VRAM puede alojarlo.
- Cabe en GPU consumer: si, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server -m pagemedic-qwen3-1.7b-Q4_K_M.gguf --jinja -c 8192`), MLX en Apple Silicon con `doctor.py --adapter`, y cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo del LoRA se realizo en un M2 Pro de 16 GB en una hora, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PageMedic (Qwen3-1.7B) | 1,7 B | no disponible (ejemplo con 8.192) | 83,3 % F1 problemas, 93,3 % F1 accesibilidad | Apache-2.0 | GGUF y LoRA MLX en Hugging Face |
| Qwen3-1.7B sin ajustar | 1,7 B | no disponible | 0,4 % F1 problemas, 4,5 % F1 accesibilidad | Apache-2.0 | Hugging Face |
| Qwen3-4B sin ajustar | 4 B | no disponible | 11,5 % F1 problemas, 76,0 % F1 accesibilidad | Apache-2.0 | Hugging Face |

La comparativa muestra que el ajuste fino con LoRA sobre un modelo de 1,7 B supera ampliamente a modelos base mas grandes en la tarea especifica, a costa de perder generalidad. No se han identificado otros modelos publicos especializados en diagnosticos Lighthouse con los que comparar directamente.

## Limitaciones y advertencias

- Solo explica lo que Lighthouse ha medido; no ve el codigo fuente, por lo que los problemas de servidor o de JavaScript reciben consejos generales y no parches concretos.
- La identificacion del mayor problema es su habilidad mas debil (43,1 % en sitios reales), confundiendo a menudo problemas con costes similares.
- Entrenado con paginas sinteticas con problemas plantados y reglas derivadas de Lighthouse; puede pasar por alto problemas inusuales en sitios reales.
- Las puntuaciones de Lighthouse varian unos pocos puntos entre ejecuciones, lo que introduce ruido en las evaluaciones.
- Requiere desactivar el modo de razonamiento (etiquetas think) y espera la hoja de evidencias generada por `doctor.py`, no un informe Lighthouse en bruto ni una URL.
- Riesgo de alucinacion: aunque el entrenamiento penaliza afirmaciones inventadas y la tasa de enlaces o rutas inventadas es del 1,6 %, existe un riesgo residual; conviene revisar las lineas de evidencia y no solo los encabezados.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial.
- El autor declara no estar afiliado a Google, Chrome ni Lighthouse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedantsrivastava42/pagemedic-qwen3-1.7b
- Dataset de entrenamiento: https://huggingface.co/datasets/vedantsrivastava42/pagemedic-data
- Repositorio de codigo (Lighthouse runner, evidence builder, doctor.py): https://github.com/vedantsrivastavaCN/ai-coding-assistant
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
