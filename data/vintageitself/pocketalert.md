# Vintageitself/PocketAlert

## Resumen

PocketAlert (v0.1) es un clasificador de texto binario basado en regresión logística sobre presencia de palabras, con 80 parámetros en total (79 coeficientes de vocabulario más sesgo), empaquetado en un único fichero `weights.json` de 1.496 bytes. Lo desarrolla el usuario Vintageitself y está orientado a ejercicios educativos de concienciación sobre mensajes sospechosos en teléfonos y portátiles, ejecutándose localmente en JavaScript sin API, GPU ni recogida automática de mensajes.

No es un transformer ni un checkpoint de Transformers: es un artefacto propio entrenado desde cero con descenso de gradiente por lotes (350 iteraciones, tasa de aprendizaje 0,4, regularización L2 de 0,015) sobre descripciones ficticias en inglés. El autor lo describe explícitamente como una demostración de lo que la inferencia móvil de muy baja huella puede y no puede hacer, y advierte de que no es un detector de estafas validado ni un veredicto de seguridad.

Su relevancia actual es acotada pero clara: sirve como ejemplo reproducible y auditable de clasificación de texto en el dispositivo con menos de 2 KB de pesos, incluido el script de entrenamiento (`train.mjs`), los datos y la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística binaria sobre bolsa de palabras (presencia binaria de términos) |
| Parametros totales | 80 (79 coeficientes de vocabulario más sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de palabras sin ventana de contexto) |
| Tipos de cuantizacion | No aplica; los pesos se almacenan como JSON en texto plano (1.496 bytes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | JSON propio (`weights.json`), no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo es una regresión logística binaria que toma como entrada la presencia (no la frecuencia) de palabras de un vocabulario construido solo con los ejemplos de entrenamiento. La inferencia devuelve una puntuación de patrón que se compara con un umbral de 0,5 en la métrica de evaluación. El artefacto se serializa en un JSON portable de 80 parámetros, pensado para ejecutarse en JavaScript del lado del cliente sin servidor.

El entrenamiento se realizó desde cero con descenso de gradiente por lotes, 350 iteraciones, tasa de aprendizaje 0,4 y regularización L2 de 0,015. El corpus son 48 descripciones ficticias escritas a mano en inglés, repartidas en 12 familias de plantillas distintas: 32 ejemplos de 8 familias para entrenamiento y 16 ejemplos de 4 familias diferentes para prueba, sin solapamiento entre familias. El autor indica que el desarrollo y las pruebas contaron con asistencia de IA y que no se usaron mensajes reales, números de teléfono, URL, datos privados, llamadas de red ni cómputo de pago.

## Capacidades

- Clasificación binaria de texto en inglés: asigna una puntuación de patrón a descripciones ficticias de peticiones sospechosas.
- Inferencia local en el dispositivo: ejecutable en JavaScript en navegador, teléfono o portátil, sin servidor ni GPU.
- Huella mínima: 80 parámetros y 1.496 bytes de pesos, con vocabulario cerrado de 79 términos.
- Abstención en entradas desconocidas: la demo aplica umbrales de visualización más conservadores que el umbral 0,5 de la métrica binaria y se abstiene ante texto no familiar.
- Reproducibilidad completa: el repositorio incluye script de entrenamiento (`node train.mjs`), datos, pesos y evaluación.
- Sin soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Ejercicios de concienciación en seguridad: la demo permite pegar una descripción ficticia de una petición sospechosa y ver la puntuación del modelo, para discutir en formación por qué un patrón positivo no equivale a un mensaje fraudulento.
- Educación sobre límites de los clasificadores: con 80 parámetros y 32 ejemplos de entrenamiento, el modelo ilustra de forma tangible la diferencia entre una correlación léxica y una detección fiable.
- Demostración de inferencia en el dispositivo: el formato JSON de 1.496 bytes y la ejecución en JavaScript sirven para mostrar cómo se integra un clasificador en una aplicación móvil o web sin backend ni claves de API.
- Material docente de aprendizaje automático: el pipeline completo (datos sintéticos, gradiente por lotes, L2, evaluación con familias separadas) se puede recorrer y ejecutar en segundos con Node.
- Pruebas de privacidad por diseño: al no requerir red ni recogida de mensajes, encaja en talleres que enseñan a procesar texto sensible sin salir del dispositivo.
- Verificación de reproducibilidad: el par de comandos de entrenamiento y el volcado de pesos permiten auditar que la métrica reportada se obtiene a partir de los datos publicados.

## Benchmarks y rendimiento

Único dato reportado por el autor: sobre un conjunto de prueba sintético de 16 ejemplos procedentes de 4 familias de plantillas no vistas en entrenamiento, con umbral 0,5, se obtuvieron TP=7, TN=8, FP=0, FN=1, es decir, 15/16 aciertos (93,75 %). El autor subraya que esta muestra sintética tan pequeña no mide la precisión en detección real de estafas.

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud | 93,75 % (15/16) | Holdout sintético, 16 ejemplos, 4 familias |
| Verdaderos positivos | 7 | Holdout sintético |
| Verdaderos negativos | 8 | Holdout sintético |
| Falsos positivos | 0 | Holdout sintético |
| Falsos negativos | 1 | Holdout sintético |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica. El modelo no requiere GPU; los pesos ocupan 1.496 bytes en JSON.
- GPU recomendadas: ninguna. El autor indica explícitamente que no se necesita GPU ni clave de API.
- Cabe en cualquier dispositivo: teléfonos, portátiles y navegadores mediante JavaScript.
- Opciones de despliegue: ejecución directa en JavaScript con `weights.json` o uso de la demo móvil en Space sin servidor. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un checkpoint de transformers con pesos en safetensors o GGUF.
- Latencia y throughput: no disponibles. El entrenamiento reproducible se lanza con `node train.mjs`.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible; el autor no ofrece comparativa con otras alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketAlert v0.1 | 80 (79 coeficientes + sesgo) | No aplica (bolsa de palabras) | 15/16 en holdout sintético de 16 ejemplos | No disponible | JSON propio en Hugging Face |

## Limitaciones y advertencias

- No es un detector de estafas validado ni un veredicto de seguridad. El propio autor lo declara así.
- El modelo se entrenó con descripciones ficticias en inglés; no se ha entrenado con SMS auténticos.
- No debe usarse para bloquear comunicaciones, autenticación, acusaciones, decisiones de pago ni medidas automatizadas.
- La exactitud de 93,75 % procede de 16 ejemplos sintéticos de 4 familias de plantillas: no es una estimación creíble de rendimiento en el mundo real.
- Las reglas de visualización de la demo (umbrales más conservadores y abstención ante entradas desconocidas) no están cubiertas por la métrica binaria reportada.
- Un patrón con puntuación positiva puede corresponder a un mensaje legítimo, y una puntuación baja no implica que el mensaje sea seguro; el autor recomienda verificar por canales independientes de confianza.
- Solo inglés (`en`), con vocabulario cerrado de 79 términos, por lo que cualquier texto fuera de ese inventario léxico queda sin evidencia.
- Licencia no disponible para uso comercial: al no estar declarada, no se puede asumir permiso de redistribución ni de explotación comercial.
- El modelo se describe como una demostración desarrollada con asistencia de IA y no como un producto certificado.
- No se ha publicado información sobre sesgos; el vocabulario y las plantillas son sintéticos y escritos a mano, lo que introduce los sesgos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Vintageitself/PocketAlert
- No se dispone de otros enlaces (paper, blog, repositorio de código, demo) en la información proporcionada; la model card menciona un Space demo móvil sin enlace asociado disponible.
