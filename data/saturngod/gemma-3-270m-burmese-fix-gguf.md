# saturngod/gemma-3-270m-burmese-fix-GGUF

## Resumen

Gemma 3 270M Burmese dictation cleanup es un ajuste fino del modelo instructivo Gemma 3 270M de Google, publicado por el desarrollador saturngod (autor de la aplicacion de dictado para macOS SagarTan). El modelo no es un asistente conversacional generalista: es un componente especializado que toma una transcripcion de voz en birmano (o birmano con incrustaciones en ingles) y la "limpia" antes de que se escriba en el campo de texto, aplicando correcciones dictadas por el propio hablante, eliminando muletillas y tartamudeos, convirtiendo listas habladas en lineas numeradas y anadiendo puntuacion.

La relevancia practica reside en el caso de uso: dictado offline en escritorio con llama.cpp, para un idioma de bajos recursos como el birmano, donde los modelos ASR suelen producir texto sin puntuar y con errores de espaciado. Un modelo de 268 millones de parametros es barato de ejecutar en local y rapido en CPU, lo que encaja con un flujo de dictado en tiempo real.

Arquitectura transformer decoder-only de la familia Gemma 3, con 268.098.176 parametros totales y pesos distribuidos en formato GGUF. El repositorio ocupa 0,3 GB. El modelo se distribuye bajo los terminos de uso de Gemma y esta pensado exclusivamente para la tarea de limpieza de transcripciones, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (derivado de safetensors via mlx-lm) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it` y se ajusta integramente (todos los pesos) con mlx-lm, tomando como punto de partida `mlx-community/gemma-3-270m-it-bf16`. El entrenamiento usa 100.000 pares generados de texto "oido" y texto "escrito", mayoritariamente en birmano con algo de ingles, con enmascaramiento de los tokens del prompt para que la perdida se calcule solo sobre la respuesta. Aproximadamente la mitad de las frases birmanas son reales: proceden de Google FLEURS (CC BY 4.0) y se reescribieron en estilo hablado con Gemini. El generador de datos esta en la carpeta `Gemma/` del repositorio SagarTan.

La innovacion no esta en la arquitectura sino en el diseno de la tarea y del conjunto de datos: se modela explicitamente el par (transcripcion cruda, texto final corregido) con reglas de negocio concretas (correcciones del hablante, eliminacion de "borra eso", listas numeradas, nombres de marca en ingles como KBZPay, puntuacion sin alterar espaciado ni digitos). El prompt de inferencia usa el formato de turnos de Gemma (`<start_of_turn>user` / `<start_of_turn>model`) y recomienda decodificacion greedy.

## Capacidades

- Limpieza de transcripciones de dictado en birmano: aplica correcciones del hablante ("5 horas no, 6 horas" pasa a "6 horas").
- Eliminacion de muletillas, tartamudeos y ordenes de borrado ("borra lo que acabo de decir").
- Conversion de listas habladas en lineas numeradas.
- Normalizacion de nombres de aplicaciones y marcas conocidas al ingles (por ejemplo, la marca de pago KBZPay).
- Insercion de puntuacion sin modificar el espaciado ni los digitos.
- Manejo de mezcla birmano-ingles dentro de la misma frase.
- Inferencia offline con llama.cpp, compatible con endpoints.
- No documentado: tool calling, function calling, razonamiento multi-paso, vision, audio, modo thinking. El modelo no esta disenado para ello.

## Casos de uso

- Dictado en escritorio macOS: SagarTan usa el modelo para limpiar lo escuchado antes de escribirlo, de modo que el usuario obtiene texto puntuado y sin muletillas en lugar de una transcripcion cruda.
- Correccion de notas de voz transcritas: se pasa la salida del ASR como unico turno de usuario y se obtiene una version corregida con las enmiendas que el hablante hizo en voz alta.
- Generacion de listas a partir de dictado: el hablante enumera elementos y el modelo los devuelve como lineas numeradas, util para listas de tareas o inventarios.
- Normalizacion de entidades en birmano: convierte menciones habladas de marcas y aplicaciones a su forma escrita en ingles, lo que facilita busquedas y registro posterior.
- Preprocesado en pipelines de subtitulado o actas: limpieza de transcripciones antes de almacenarlas en un sistema de gestion documental, con inferencia local y sin envio de datos a la nube.
- Prototipado de asistentes de voz de bajo coste: al ser un modelo de 270M en GGUF, sirve para validar flujos de dictado en hardware modesto antes de escalar a modelos mayores.
- Filtro de calidad en la interfaz: la app solo pega la respuesta si cada silaba birmana y cada palabra aparecen en lo escuchado y no mas a menudo; en caso contrario, pega la transcripcion original, lo que permite usar el modelo como capa de mejora con red de seguridad.

## Benchmarks y rendimiento

| Conjunto | Exacto | Mismas palabras |
|---|---|---|
| 36 comprobaciones escritas a mano | 92-94% | 92-94% |
| 300 frases de test no vistas | 64-72% | 79-85% |

"Same words" ignora espacios y puntuacion; la mayoria de los fallos restantes son una coma birmana (၁) colocada en otro lugar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 268M de parametros, las cuantizaciones GGUF habituales ocupan del orden de cientos de MB, y el repositorio completo pesa 0,3 GB.
- GPU recomendadas: no disponible. Por tamano, cabe en GPUs consumer modestas e incluso en CPU.
- Cabe en GPU consumer: si, por el tamano del modelo; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (mencionado explicitamente), inferencia offline; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/vLLM, aunque no se detalla.
- Latencia y throughput: no disponibles. El autor recomienda decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| saturngod/gemma-3-270m-burmese-fix-GGUF | 268M | no disponible | my, en | Gemma Terms of Use | GGUF |
| google/gemma-3-270m-it | 270M | no disponible | multilingue | Gemma Terms of Use | safetensors |
| mlx-community/gemma-3-270m-it-bf16 | 270M | no disponible | multilingue | Gemma Terms of Use | safetensors (bf16) |

La comparativa se limita a los modelos de los que se dispone de datos en la informacion proporcionada; no se dispone de resultados de benchmarks comparativos frente a alternativas especializadas en limpieza de dictado en birmano.

## Limitaciones y advertencias

- El modelo es pequeno y "a veces repite un elemento de una lista o entra en bucle"; el autor recomienda usar decodificacion greedy y una comprobacion de fidelidad antes de aceptar la salida.
- Solo cubre birmano e ingles; no es un modelo multilingue general.
- No esta pensado para conversacion general, razonamiento, codigo ni tool calling.
- Riesgo de alucinacion: puede introducir palabras o variar el contenido; el propio autor mitiga esto exigiendo que cada silaba y palabra hayan sido oidas.
- No modifica espaciado ni digitos por diseno; cualquier necesidad de normalizacion numerica queda fuera del alcance.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial esta sujeto a dichos terminos y a la politica de usos prohibidos de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto muy reciente y sin validacion externa.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Punto de partida del ajuste: https://huggingface.co/mlx-community/gemma-3-270m-it-bf16
- Aplicacion SagarTan: https://github.com/saturngod/SagarTan
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
