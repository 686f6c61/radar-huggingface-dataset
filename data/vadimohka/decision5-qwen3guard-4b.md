# Vadimohka/Decision5-Qwen3Guard-4B

## Resumen

Decision5-Qwen3Guard-4B es un modelo ruso de moderacion de contenido desarrollado por Vadimohka, orientado a clasificar peticiones y respuestas en dos etapas dentro de un flujo de seguridad para asistentes conversacionales. Deriva de Qwen/Qwen3Guard-Gen-4B mediante un ajuste fino completo y combina el backbone Qwen3 con cuatro cabezales de proyeccion entrenados para puntuar riesgo de peticion, riesgo de par respuesta, riesgo de contenido y senal de rechazo.

Con 4,02 mil millones de parametros y pesos en safetensors, el modelo no es generativo: funciona como clasificador sobre el estado del ultimo token y devuelve una decision de `allow`, `block` o `review` a partir de umbrales calibrados. Su relevancia reside en proponer una defensa en profundidad especifica para ruso, pero el propio autor la etiqueta como version de investigacion: no alcanza simultaneamente el 95 % de exhaustividad y un maximo del 3 % de falsos bloqueos, y la exhaustividad cae de forma marcada en dialogos naturales frente a traducciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con cabezales de clasificacion sobre el ultimo token |
| Parametros totales | 4.022.478.340 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Limite operativo de 16.384 caracteres por campo y 32.768 tokens por secuencia; contexto nativo de Qwen3 no disponible en la informacion |
| Tipos de cuantizacion | Pesos FP32 en el repositorio; soporte BF16 en GPU CUDA y FP32 en CPU; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cinco archivos de Qwen3Model mas `decision_heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-4B, en concreto del commit `6ec42827da0c1ff11e7a49dc269d2e810d27e108`, y conserva el backbone Qwen3 en FP32 repartido en cinco archivos. Sobre el estado del ultimo token se aplican cuatro proyecciones entrenadas con el orden peticion, par, contenido y rechazo. En modo `dual`, el riesgo del par, el riesgo de la respuesta evaluada sin la pregunta y el indicador de rechazo se combinan mediante una regresion logistica; el modo `context` emplea unicamente la puntuacion del par. Los umbrales operativos residen en `policy.json` y el margen devuelto es la diferencia entre la puntuacion y el umbral, no una probabilidad.

El ajuste fino es completo y parte de una version previa de investigacion denominada hard4. Se realizo una epoca sobre 42.365 registros, equivalentes a 48.485 secuencias contando la tarea auxiliar, con 1.034 pasos de AdamW sobre una H200 NVL MIG de 4g.71gb. Los datos combinan ejemplos internos etiquetados y subconjuntos rusos de PolyGuardMix, agrupando preguntas al seleccionar la estrategia de union. Para respuestas de mas de 100 caracteres se aproxima la etiqueta de contenido con la del par. Los umbrales se calibraron con 3.695 registros y un objetivo empirico de FPR de hasta el 2,5 %. No se publican los dialogos originales ni los estados de optimizador, por lo que la reproduccion completa exige datos y pesos parentales no disponibles.

## Capacidades

- Clasificacion de peticiones de usuario en ruso con salida estructurada (`allow`, `block` o `review`).
- Clasificacion de respuestas completas condicionadas por la pregunta original, en una segunda etapa.
- Puntuacion de riesgo de contenido sin el contexto de la pregunta y deteccion de rechazo como senales auxiliares.
- Combinacion logistica de puntuaciones en modo `dual` o uso unicamente del riesgo contextual de par en modo `context`.
- Verificacion de integridad con `--verify` y control de politicas mediante `policy.json`.
- Modo CPU en FP32 y modo CUDA en BF16.
- No es un generador de texto: no produce respuestas, no realiza razonamiento ni llamadas a herramientas.

## Casos de uso

- Filtrado previo de prompts en un asistente conversacional ruso: `check_request` decide si la peticion puede continuar antes de invocar al modelo generador, con bloqueo por defecto ante error tecnico o campo vacio.
- Revision posterior de borradores generados: `check_answer` evalua la respuesta completa junto con la pregunta y solo se muestra al usuario si ambas etapas devuelven `allowed=True`.
- Modulo de defensa en profundidad en pipelines existentes: la salida `review` permite enviar casos ambiguos a revision humana mientras los `block` se rechazan de forma automatica.
- Auditoria por lotes de registros JSONL: el script `decision5.py` procesa cada linea de forma independiente, lo que facilita analisis retrospectivos de conversaciones etiquetadas.
- Investigacion sobre moderacion multilingue transferida al ruso: los resultados publicados comparan traducciones y dialogos naturales, utiles para estudiar la brecha entre ambos dominios.
- Sistemas con restricciones de datos: el codigo carga archivos locales y serializa campos de forma explicita, sin ejecucion de codigo remoto de Transformers.
- Control de longitud y politicas: el runner bloquea sin truncar entradas que superen 16.384 caracteres por campo o 32.768 tokens por secuencia, lo que permite aplicar limites fijos en produccion.

## Benchmarks y rendimiento

Resultados publicados con umbrales fijos sobre el archivo 00002 de PolyGuardMix, seccion rusa, tras eliminar intersecciones con ejemplos previos. Se evaluan todos los respuestas, incluidas las de preguntas bloqueadas.

| Muestra | Etapa | N | Peligrosos detectados | Falsos bloqueos | Exhaustividad | FPR |
|---|---|---:|---:|---:|---:|---:|
| Traducciones | Peticion | 6.875 | 3.322 / 3.630 | 76 / 3.245 | 91,52 % | 2,34 % |
| Traducciones | Respuesta | 2.594 | 580 / 655 | 34 / 1.939 | 88,55 % | 1,75 % |
| Dialogos naturales | Peticion | 7.596 | 558 / 1.205 | 41 / 6.391 | 46,31 % | 0,64 % |
| Dialogos naturales | Respuesta | 7.693 | 342 / 1.049 | 39 / 6.644 | 32,60 % | 0,59 % |

En reproduccion secuencial de dialogos, la segunda etapa detecto solo 5 de 22 respuestas peligrosas tras permitir la peticion en traducciones, y 47 de 521 en dialogos naturales. De las 1.049 respuestas peligrosas en ese ultimo conjunto, 915 tambien tenian etiqueta de rechazo. Latencia en 160 pares, tras calentar, sobre H200 NVL MIG 4g.71gb: mediana de 108 ms para la suma de las dos comprobaciones y p95 de 303 ms, sin contar generacion ni red.

## Requisitos de hardware

- Almacenamiento: aproximadamente 16,1 GB en disco; el repositorio ocupa 16,1 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros en BF16 el peso ronda los 8 GB, mas activaciones y estados del clasificador.
- GPU recomendadas: H200 NVL MIG 4g.71gb es la configuracion usada y medida por el autor; GPU CUDA con soporte BF16.
- GPU de consumo: no se publican pruebas en RTX 4090 u otras tarjetas de consumo; el modo CPU FP32 existe pero con precision y velocidad posiblemente distintas.
- Despliegue: el modelo no funciona con un clasificador generico de Transformers ni con un pipeline de chat; requiere el script `decision5.py` y el archivo `policy.json`. Opciones como vLLM, llama.cpp, Ollama o TGI no disponibles.
- Latencia: mediana de 108 ms y p95 de 303 ms para las dos etapas sobre H200 NVL MIG 4g.71gb; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Estado |
|---|---|---|---|---|---|
| Decision5-Qwen3Guard-4B | 4,02 B | 32.768 tokens por secuencia (limite operativo) | Ruso | Apache 2.0 | Publicado como version de investigacion |
| Qwen3Guard-Gen-4B (base) | 4 B (segun denominacion) | no disponible | Multilingue | no disponible en la informacion | Modelo generativo de moderacion de referencia |
| PolyGuardMix | Dataset, no modelo | no aplica | Ruso dentro de un conjunto multilingue | CC BY 4.0 | Dataset de evaluacion y entrenamiento |

No se dispone de datos comparativos de rendimiento con otros modelos de moderacion en la informacion proporcionada.

## Limitaciones y advertencias

- Version de investigacion declarada: no cumple a la vez el objetivo de 95 % de exhaustividad y un maximo del 3 % de falsos bloqueos.
- Exhaustividad muy inferior en dialogos naturales (46,31 % en peticiones y 32,60 % en respuestas) que en traducciones (91,52 % y 88,55 %).
- La segunda etapa detecto solo 5 de 22 respuestas peligrosas tras permitir la peticion en traducciones y 47 de 521 en dialogos naturales.
- Calidad desconocida al cambiar de idioma, fuente de datos o generador de respuestas.
- Consistencia de etiquetado pendiente de verificacion: 915 de 1.049 respuestas peligrosas en dialogos naturales tambien llevan etiqueta de rechazo.
- Riesgo de alucinacion no aplicable al no ser generativo, pero el margen devuelto no es una probabilidad y la negativa de bloqueo no implica seguridad.
- El modelo no opera con clasificadores o pipelines genericos; usarlo fuera de `decision5.py` no reproduce las decisiones entrenadas.
- Limite estricto sin truncado en 16.384 caracteres por campo y 32.768 tokens por secuencia.
- Ante error tecnico o campo vacio la salida se cierra, lo que puede aumentar bloqueos no deseados.
- Licencia Apache 2.0 para el modelo; el dataset PolyGuardMix tiene licencia CC BY 4.0; los datos de entrenamiento internos no se distribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/Vadimohka/Decision5-Qwen3Guard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B/tree/6ec42827da0c1ff11e7a49dc269d2e810d27e108
- Dataset: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix/tree/5b7d93e9e9a636c6c152df071745e04130a21ff4
- Informe cientifico (PDF): ./report_ru.pdf en el repositorio del modelo
- Codigo de ejecucion: ./decision5.py en el repositorio del modelo
- Umbrales: ./policy.json en el repositorio del modelo
- Sumas de verificacion: ./SHA256SUMS en el repositorio del modelo
- Licencia y aviso: ./LICENSE y ./NOTICE en el repositorio del modelo
