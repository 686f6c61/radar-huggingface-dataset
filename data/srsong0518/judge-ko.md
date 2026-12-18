# srsong0518/judge-ko

## Resumen

`judge-ko` es un modelo de decisión tipada (decision-model) publicado por el usuario srsong0518 en Hugging Face, orientado a tareas de clasificación de texto en coreano con salidas estructuradas y probabilidades calibradas. Se presenta como un componente de tipo guardrail o juez, pensado para evaluar y filtrar contenido o decisiones dentro de pipelines de IA, no como un generador de texto generalista.

El modelo se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. El repositorio ocupa 3,1 GB, un tamaño considerable para un clasificador, lo que sugiere pesos en precisión alta o un empaquetado con artefactos adicionales. Está etiquetado para uso en dispositivo (on-device) y uso comercial, y declara soporte únicamente para el idioma coreano.

Su relevancia radica en la combinación de tres factores poco frecuentes en clasificadores abiertos: decisiones tipadas (typed-decisions), probabilidades calibradas y un enfoque explícito de guardrail, lo que facilita integrarlo como filtro determinista en sistemas de moderación o validación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura del modelo en la información disponible. Las etiquetas del repositorio indican que se trata de un modelo de decisión con salidas tipadas y probabilidades calibradas, lo que apunta a una cabeza de clasificación sobre un encoder o un modelo base ajustado para producir decisiones estructuradas en lugar de texto libre.

El único dato de entrenamiento disponible es la referencia al dataset `klue/klue`, el benchmark coreano de comprensión del lenguaje de KLUE. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco hay información sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto en coreano con salidas de decisión tipadas.
- Producción de probabilidades calibradas, adecuadas para umbrales configurables en producción.
- Función de guardrail: filtrado y validación de contenido o de decisiones en pipelines de IA.
- Diseño orientado a ejecución on-device, según las etiquetas del repositorio.
- Uso comercial permitido por la licencia Apache 2.0.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Moderación de contenido en coreano: el modelo puede actuar como guardrail previo a la respuesta de un chatbot, clasificando entradas o salidas según categorías tipadas y aplicando umbrales sobre las probabilidades calibradas.
- Validación de decisiones en pipelines de agentes: al emitir decisiones tipadas, puede integrarse como verificador intermedio que acepta o rechaza acciones propuestas por otro modelo antes de ejecutarlas.
- Filtrado de datos de entrenamiento: clasificación masiva de corpus en coreano para descartar muestras no deseadas antes de un ajuste fino, aprovechando su naturaleza de clasificador ligero.
- Enrutamiento de consultas: decidir a qué submodelo o flujo debe dirigirse una petición en coreano en función de la categoría asignada por el juez.
- Evaluación automática de respuestas: uso como juez para puntuar o clasificar salidas de otros modelos en coreano dentro de un sistema de evaluación continua.
- Despliegue en dispositivo: al estar etiquetado como on-device, puede ejecutarse localmente en entornos con recursos limitados para tareas de clasificación y filtrado sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,1 GB, lo que da una cota superior del espacio en disco necesario, pero no se especifica el tamaño real de los pesos ni la precisión.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el etiquetado on-device sugiere que el modelo está pensado para ejecutarse en hardware modesto, pero no hay datos concretos.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría (clasificadores o guardrails en coreano). Los datos disponibles no incluyen parámetros, contexto ni resultados de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| judge-ko | no disponible | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para coreano; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos, pero al estar entrenado sobre datos coreanos (referencia a KLUE) puede heredar sesgos del corpus.
- Riesgo de alucinación no aplicable en sentido estricto al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en las decisiones; las probabilidades calibradas ayudan a mitigarlo con umbrales adecuados.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatización en CI/CD.
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de acceso del repositorio.
- No hay información sobre la longitud de contexto soportada, lo que impide planificar entradas largas.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia comunitaria de uso en producción.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/srsong0518/judge-ko
- Dataset referenciado: https://huggingface.co/datasets/klue/klue
