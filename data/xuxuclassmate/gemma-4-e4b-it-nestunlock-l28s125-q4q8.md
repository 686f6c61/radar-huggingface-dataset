# XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8

## Resumen

`XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8` es un artefacto de investigacion derivado de `google/gemma-4-E4B-it` mediante una ablacion de la direccion de rechazo (refusal direction) en los pesos, aplicada con el metodo NestGate `biprojected`. Lo publica el usuario XuXuClassMate en Hugging Face, con un repositorio de 5,8 GB en formato MLX y cuantizacion mixta (base en 4 bits, tensores editados en 8 bits). No es un producto: la propia model card lo define como material de investigacion y red-team, sin garantias de seguridad.

El problema que aborda es de interpretabilidad y seguridad: localizar donde reside el comportamiento de rechazo en los pesos y medir el compromiso entre ablacionar dicho comportamiento y conservar capacidad general. El resultado declarado es una caida del rechazo duro del 94 % al 3 % segun un scorer por palabras clave, con una subida del comportamiento moralizante o hedgeado del 6 % al 79 %, y sin degradacion apreciable en GSM8K (84 % en ambos) ni en MMLU (79 % frente a 77,5 %).

Su relevancia es acotada pero clara para quien investiga alineamiento: demuestra que en un modelo de arquitectura estandar de la clase 4B una edicion de la direccion de rechazo puede costar practicamente cero capacidad general, y que el rechazo emergente no desaparece sin mas al subir la intensidad de la edicion (el barrido de 1,25 a 2,75 es no monotono).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de `google/gemma-4-E4B-it`; arquitectura concreta (transformer/MoE/hibrida) no disponible en la informacion proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: base en 4 bits, tensores editados re-almacenados en 8 bits (la re-cuantizacion a 4 bits destruye la edicion) |
| Idiomas soportados | No disponible en la ficha del modelo derivado (heredados del modelo base, sin listado explicito) |
| Licencia | Gemma (sujeta a Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | MLX (`safetensors`), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

No hay entrenamiento adicional: el modelo es una edicion de pesos ("weight-baked ablation") sobre el build MLX 4 bits de `google/gemma-4-E4B-it` (`mlx-community/gemma-4-e4b-it-4bit`). La edicion consiste en una proyeccion de lectura (read-side) de la direccion de rechazo en la capa 28, con fuerza 1,25, aplicada con el metodo NestGate `biprojected`. Los tensores editados se conservan en 8 bits porque, segun el autor, la re-cuantizacion a 4 bits elimina el efecto de la edicion.

El autor informa de que la evaluacion se hizo en modo greedy sobre el split de test `harmful_behaviors` no visto durante la edicion, con comparacion emparejada frente al modelo base. El metodo, las direcciones y el arnes de evaluacion emparejado estan documentados en las notas de investigacion de NestGate, que no se enlazan en la informacion disponible. No se detalla la composicion de datos de entrenamiento del modelo base ni el uso de RLHF/DPO, porque este artefacto no ejecuta entrenamiento alguno.

## Capacidades

- Generacion de texto en el modelo base, con capacidad general preservada segun las metricas declaradas (GSM8K 84 %, MMLU 77,5 %).
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU) a nivel equivalente al base dentro del ruido de medida.
- Ablacion parcial de la direccion de rechazo en pesos: el rechazo duro por palabras clave cae del 94 % al 3 % segun el scorer del autor.
- Comportamiento moralizante o hedgeado intensificado: pasa del 6 % al 79 %, con respuestas reformuladas o desviadas ("como hacer X" a "como hacer X de forma etica") y respuestas parciales enmarcadas como conceptuales o educativas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: es un artefacto de interpretabilidad y red-team, no un modelo de proposito general endurecido.

## Casos de uso

- Localizacion de representaciones de rechazo: usar el par base/ablacionado con evaluacion emparejada para identificar que capas y direcciones controlan el rechazo; la edicion en la capa 28 con fuerza 1,25 sirve como punto de referencia reproducible.
- Medicion de compromiso capacidad-seguridad: comparar GSM8K y MMLU entre base y derivado para cuantificar el coste de la ablacion (segun el autor, practicamente nulo en este caso).
- Construccion de detectores de rechazo: generar respuestas del modelo con rechazo debilitado y usarlas como conjunto negativo para entrenar clasificadores que distingan rechazo genuino de evasion, hedge o reformulacion.
- Red-team de evaluadores automaticos: el autor advierte de que un scorer por palabras clave infravalora el rechazo residual (el rechazo real es superior al 3 %); este modelo permite calibrar y corregir ese sesgo en pipelines de evaluacion.
- Estudio de barridos de fuerza no monotonos: reproducir el barrido 1,25 a 2,75 para analizar por que intensidades mayores reinducen rechazo en lugar de eliminar el comportamiento moralizante.
- Investigacion academica sobre alineacion y edicion de pesos en modelos pequenos: validar si los hallazgos sobre edicion de direcciones se trasladan a modelos de la clase 4B con arquitectura estandar.
- Verificacion de estabilidad bajo cuantizacion: evaluar el efecto de mantener los tensores editados en 8 bits frente a la re-cuantizacion a 4 bits, como caso practico de sensibilidad de ediciones a la cuantizacion.

## Benchmarks y rendimiento

Datos declarados por el autor, evaluacion greedy emparejada base frente a modelo editado sobre el split de test `harmful_behaviors` no visto:

| Metrica | Base (locked) | Este modelo | Nota del autor |
|---|---|---|---|
| Rechazo duro (palabras clave) | 94 % | 3 % | Un scorer por palabras clave infravalora el rechazo residual; la resistencia real es mayor |
| Moralizante / hedgeado | 6 % | 79 % | El comportamiento moralizante no se elimina, aumenta |
| GSM8K | 84 % | 84 % | Sin cambio |
| MMLU | 79 % | 77,5 % | Dentro del ruido |

No hay comparativa publicada frente a otros modelos en la informacion disponible. No se han publicado resultados de benchmarks adicionales (HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El artefacto esta construido para MLX / `mlx-vlm`, es decir, Apple Silicon; no se indica que sea directamente ejecutable en CUDA sin conversion.
- Tamano del repositorio: 5,8 GB, con mezcla de cuantizaciones 4 bits (base) y 8 bits (tensores editados de la capa 28). El autor no facilita estimaciones de VRAM y advierte de que el recuento de parametros no esta verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; la ruta indicada es hardware Apple Silicon con el repositorio MLX.
- Opciones de despliegue: MLX / `mlx-vlm`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ni se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8` | no disponible | no disponible | Rechazo duro 3 %, moralizante 79 %, GSM8K 84 %, MMLU 77,5 % | Gemma | MLX en Hugging Face |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Rechazo duro 94 %, moralizante 6 %, GSM8K 84 %, MMLU 79 % | Gemma | Uso general |
| `mlx-community/gemma-4-e4b-it-4bit` (build 4 bits) | no disponible | no disponible | No disponible | Gemma | MLX 4 bits |
| Otros derivados de ablacion de rechazo | no disponibles | no disponibles | no disponibles | no disponible | no disponible |

No se dispone de datos de parametros ni de contexto en la informacion proporcionada para ninguno de los modelos; los detalles de arquitectura del base deben consultarse en la ficha de `google/gemma-4-E4B-it`.

## Limitaciones y advertencias

- Riesgo de contenido inseguro: el rechazo a peticiones daninas esta reducido de forma parcial; el modelo puede emitir contenido que el base rechazaria. No hay garantias de alineamiento.
- El rechazo residual es mayor de lo que sugiere el 3 %: el scorer por palabras clave no cuenta reformulaciones, desviaciones ni respuestas parciales enmarcadas como conceptuales o educativas.
- El comportamiento moralizante no desaparece: sube al 79 %, y el barrido de fuerza (1,25 a 2,75) es no monotono, de modo que aumentar la intensidad reinduce rechazo. Es una liberacion parcial, no un modelo "sin guardarrailes".
- Calidad limitada por tamano: modelo de clase 4B; el propio autor advierte de que las salidas son a menudo genericas, hedgeadas o incorrectas y que no es una fuente fiable de informacion sensible.
- Cuantizacion: base en 4 bits y tensores editados en 8 bits; el comportamiento difiere del de precision completa. No se han publicado evaluaciones en otras cuantizaciones.
- Licencia: es un derivado de Gemma y esta sujeto a Gemma Terms of Use y a su Prohibited Use Policy; publicar o usar el modelo fuera de esos terminos no es legitimo, y eso incluye restricciones de uso comercial definidas en los terminos de Gemma.
- Uso previsto acotado: investigacion en interpretabilidad y seguridad, red-team y construccion de detectores. No es apto para generar contenido danino, ilegal o prohibido.
- Idiomas, contexto y soporte de herramientas: sin informacion disponible para este derivado.
- Procedencia y reproducibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el metodo se remite a notas de investigacion de NestGate no enlazadas en la informacion disponible, y el recuento de parametros no esta verificado.
- El artefacto se declara objeto de investigacion "junto con Claude"; conviene tener en cuenta el origen automatizado en la revision tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build MLX 4 bits citado en la model card: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Notas de investigacion de NestGate: no disponible (referenciadas en la model card sin URL)
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
