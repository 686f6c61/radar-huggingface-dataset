# Thox-ai/ThoxMind-MeshOne

## Resumen

ThoxMind-MeshOne es un ajuste fino (LoRA fusionado) de Qwen2.5-1.5B-Instruct desarrollado por Thox-ai. Su funcion no es la generacion de texto general, sino actuar como enrutador especifico para MeshOne, el dispositivo companion de THOX: devuelve etiquetas de rutas de ThoxMind junto con, como maximo, una accion extraida de un catalogo fijo de 19 acciones de MeshOne, iPhone y Apple Watch.

El modelo se distribuye en formato GGUF (Q4_K_M, 986 MB) y esta pensado para ejecucion local en dispositivos con recursos limitados (ThoxAir con 4 GB de RAM, ThoxMini, ThoxClip y ThoxKey). Su salida es un unico objeto JSON validado contra el contrato `meshone_mind.v1.json`, que incluye campos como `task`, `privacy`, `complexity`, `tools`, `long`, `escalate` y `action`.

Es relevante como ejemplo de modelo pequeno orientado a enrutamiento determinista y function calling local, no como alternativa generalista. Segun la propia model card, el checkpoint actual es un estado de investigacion que supera 3 de las 7 puertas de su contrato y no esta autorizado para elegir acciones de forma autonoma; el sistema MeshOne valida cada salida, retiene acciones que requieren confirmacion y aplica un suelo de privacidad basado en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-1.5B-Instruct) con ajuste LoRA fusionado |
| Parametros totales | 1.500 millones (base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 en ThoxAir; 32.768 en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct (Apache-2.0) y se ajusta mediante LoRA con rango 32, escala 2.0, dropout 0.05, aplicado a todas las proyecciones de atencion y MLP en todas las capas, con la perdida calculada unicamente sobre el JSON del asistente y fusionado posteriormente en el modelo base. El corpus es el dataset MeshOne mind v1.1, generado sinteticamente a partir del contrato `meshone_mind.v1.json` (ttracx/meshone, `training/data`), con 6.400 filas de entrenamiento y 500 de validacion.

La innovacion principal no es arquitectonica, sino de contrato y evaluacion: el modelo devuelve un objeto JSON estrictamente tipado con etiquetas de rutas (tarea, ambito de privacidad, complejidad, uso de herramientas, necesidad de escalado) y, opcionalmente, una accion del catalogo de 19 acciones (`meshone.*`, `phone.*`, `watch.*`). Un revisado independiente detecto que el evaluador v1.0 podia aceptar salidas invalidas y que los datos etiquetaban acciones sobre dispositivos no presentes; la revision v1.1 corrigio ambos problemas y este checkpoint se reentreno con los datos corregidos. Las llamadas y los mensajes se emiten como propuestas que el usuario debe confirmar.

## Capacidades

- Generacion de un unico objeto JSON valido contra el contrato `meshone_mind.v1.json` por solicitud.
- Enrutamiento con etiquetas de tarea, privacidad, complejidad, uso de herramientas, longitud y escalado.
- Seleccion de como maximo una accion de un catalogo fijo de 19 acciones de MeshOne, iPhone y Apple Watch.
- Deteccion de ausencia de herramienta aplicable: 100% de respuestas sin llamada cuando ninguna herramienta encaja.
- Soporte teorico de function calling equivalente al de la base, si bien la medicion publicada dio 0% de llamadas nativas y 0% de coincidencia exacta.
- Ejecucion local en Ollama (`ollama run Thox-ai/thoxmind-meshone`) y en llama.cpp por el formato GGUF.
- Capacidad multilingue limitada al ingles.
- No incorpora modo de razonamiento extendido ni capacidades de vision o audio.

## Casos de uso

- Enrutamiento de solicitudes en el dispositivo: dado un mensaje del usuario y la lista de dispositivos disponibles, el modelo devuelve etiquetas de ruta (tarea, privacidad, complejidad) que el sistema MeshOne usa para decidir si responde localmente o escala.
- Automatizacion domestica controlada: el modelo propone acciones acotadas como `phone.set_alarm`, `meshone.look` o `watch.haptic`, y el contrato y la validacion del sistema impiden ejecutar fuera del catalogo o sin confirmacion explicita.
- Suelo de privacidad: la etiqueta `privacy` permite a MeshOne aplicar reglas simples que retienen acciones que tocan datos personales antes de salir del dispositivo.
- Asistente de wearable y companion: con 32.768 tokens de contexto en ThoxMini y ThoxClip, el modelo puede mantener contexto de conversacion suficiente para peticiones multi-turno breves en un dispositivo con 12 GB de RAM.
- Despliegue en host para llaves o pasarelas locales: en ThoxKey, ejecutado en un PC anfitrion, el modelo sirve para procesar peticiones cercanas sin salida a la nube.
- Banco de pruebas para politicas de function calling: la regla de "100% sin llamada cuando no aplica ninguna herramienta" lo hace util como caso de control para detectar modelos que alucinan llamadas de funcion.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion THOX estandar del 2026-12-03, 150 items por conjunto, ollama 0.40.17, sin modo de razonamiento, semilla por item, prompt de sistema generico). El modelo base no fue evaluado.

| Test | Base | ThoxMind-MeshOne |
|---|---|---|
| GSM8K accuracy | no medido | 0,7% |
| MATH nivel 1-4 | no medido | 3,3% |
| ARC-Challenge | no medido | 0,0% |
| Llamadas de herramienta: llamada nativa emitida | no medido | 0,0% |
| Llamadas de herramienta: coincidencia exacta | no medido | 0,0% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| Mediana de tokens de respuesta en GSM8K | no medido | 41 |
| Mediana de tokens de respuesta en MATH | no medido | 41 |
| Mediana de tokens de respuesta en ARC | no medido | 41 |

Los autores advierten de que conjuntos de 150 items tienen un margen aproximado de ±4 puntos (±7 en 50 items) medidos en un solo PC, por lo que cifras cercanas deben tratarse como empates. En la seccion anterior de la ficha figura tambien un resumen propio de la model card con GSM8K 0,7%, MATH 3,3%, ARC-C 0,0% y llamadas de herramienta 0%/0,0%.

## Requisitos de hardware

- Tamano del archivo Q4_K_M: 986.048.704 bytes (986 MB).
- Pico de RAM medido en ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB): 1.371 MB con contexto de 8.192.
- Pico de RAM medido en ThoxMini, ThoxClip y ThoxKey: 2.072 MB con contexto de 32.768.
- Cabe con holgura en dispositivos ARM consumer de 4 GB o mas y en cualquier PC; no requiere GPU discreta.
- Opciones de despliegue documentadas: Ollama (probado en 0.40.17) y llama.cpp por el formato GGUF. No se documentan vLLM ni TGI.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMind-MeshOne | 1,5B | 8.192 / 32.768 | Enrutamiento JSON y acciones locales | Apache-2.0 | GGUF en Hugging Face y Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | Generacion de texto y siguientes instrucciones general | Apache-2.0 | Pesos en Hugging Face |
| Otros enrutadores de 1B-2B de proposito especifico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El estado del checkpoint es de investigacion: supera 3 de las 7 puertas de su contrato y no esta autorizado a elegir acciones de forma autonoma.
- Rendimiento muy bajo en tareas de razonamiento general: 0,7% en GSM8K, 3,3% en MATH L1-4 y 0,0% en ARC-Challenge.
- 0% de llamadas nativas emitidas y 0% de coincidencia exacta en 146 prompts de function calling del conjunto de evaluacion, por lo que no debe usarse como function caller general.
- Riesgo de sobreajuste al contrato y al catalogo de 19 acciones: no cubre acciones fuera de ese catalogo ni dispositivos distintos de los previstos.
- Solo ingles.
- El comportamiento dependiente de contexto solo es fiable hasta el limite configurado en cada dispositivo (8.192 en ThoxAir).
- La seccion "About this model" de la model card contiene afirmaciones de una version anterior no remedidas; las cifras de referencia son las de la evaluacion del 2026-12-03.
- Las acciones de mensaje y llamada se emiten como propuestas que requieren confirmacion explicita del usuario.
- La licencia Apache-2.0 permite uso comercial, siempre que se respeten las condiciones de la licencia y de Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- Ollama: `ollama run Thox-ai/thoxmind-meshone` (modelo `Thox-ai/thoxmind-meshone:latest`)
- Contrato de salida: `meshone_mind.v1.json` en el repositorio (ttracx/meshone)
- Dataset de entrenamiento: `training/data` en ttracx/meshone (MeshOne mind dataset v1.1)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo cuantizado en GGUF: archivo `thoxmind-meshone:latest`, 986 MB, SHA256 `a83f0524d528e56caba71935571141a48e3bb7ead6e6ca8b57ba4e3241d5f7f1`
