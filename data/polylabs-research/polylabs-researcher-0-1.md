# Polylabs-research/polylabs-researcher-0.1

## Resumen

PolyLabs Researcher 0.1 (nombre interno "One False Signal") es un modelo experimental neuro-simbólico desarrollado por PolyLabs Research que resuelve un problema acotado de diseño experimental con ruido: identificar al líder (o al último, o a un vecino de un piloto de referencia) en un conjunto de 7 pilotos ordenados, cuando el instrumento de comparación por pares puede mentir exactamente una vez. En lugar de usar un LLM generalista, combina una red neuronal muy pequeña (dos planificadores de 181 parámetros cada uno) con un motor de comprobación exacta que enumera todas las permutaciones compatibles y certifica la conclusión.

La relevancia del modelo es metodológica: demuestra que un sistema híbrido de 39.648 parámetros entrenables (frente a 676.896 coeficientes en mapas densos equivalentes) puede alcanzar el peor caso óptimo de 13 comparaciones para ganador o último con una mentira, y 19 para los objetivos de vecino, verificado exhaustivamente sobre 283.568 casos de orden y posición de mentira con 0 errores. Todo el paquete (motor JavaScript, planificadores y verificador Python independiente) es reproducible y ejecutable en navegador sin servidor.

El contexto, la arquitectura de transformer y los parámetros totales convencionales no aplican en el sentido habitual: no es un modelo de lenguaje de gran escala, sino un sistema de decisión con un lector en inglés basado en patrones de palabras y caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: dos planificadores MLP (13 entradas, 12 unidades ocultas, 181 escalares entrenados cada uno) mas motor de busqueda exacta y lector basado en patrones de palabras/caracteres |
| Parametros totales | 39.648 escalares entrenables en representaciones ajustadas (lector + planificadores); 676.896 coeficientes en mapas densos equivalentes |
| Parametros activos | No es MoE; solo uno de los planificadores ejecuta por objetivo (181 escalares) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo de texto) |
| Tipos de cuantizacion | No disponible (sin pesos cuantizables de gran escala) |
| Idiomas soportados | Ingles (lector de instrucciones); interfaz y codigo en ingles |
| Licencia | Dual: apache-2.0-and-cc-by-4.0 |
| Formato de pesos | JSON (`planner.json`) y modulos JavaScript; verificador independiente en Python 3 (biblioteca estandar) |

## Arquitectura y entrenamiento

El sistema se divide en cuatro componentes. El lector en ingles usa patrones de palabras y caracteres junto con puntuaciones de accion aprendidas para proponer una interpretacion de la instruccion, que el usuario confirma o sobrescribe; se distribuye con inferencia en Python y en navegador. Dos planificadores neurales comparten una arquitectura de 13 entradas y 12 unidades ocultas, con 181 escalares entrenados cada uno; un conmutador fijo elige el planificador de ganador/ultimo o el de vecino segun el objetivo, y solo se ejecuta uno por objetivo.

Sobre los planificadores, un motor de busqueda mantiene el conjunto de ordenaciones compatibles con las respuestas observadas y el supuesto de una unica mentira, muestra pares de ordenes en conflicto como testigos, y se detiene cuando todas las ordenaciones restantes implican el mismo resultado. Un verificador Python independiente recalcula el certificado a partir del transcript JSON. No se han publicado datos sobre volumen de entrenamiento, composicion del dataset ni metodos de RLHF/DPO. La documentacion indica que el lector es sustancialmente mayor que un planificador de comparaciones y que no interviene ningun LLM alojado ni pesos de IBM.

## Capacidades

- Planificacion de comparaciones por pares para cuatro objetivos: ganador, ultimo y los dos vecinos inmediatos de un piloto de referencia (incluido el caso "nadie").
- Certificacion exacta de conclusiones bajo el supuesto de una mentira, con testigos de conflicto mostrados al usuario.
- Lectura de instrucciones en ingles mediante patrones, con interpretacion propuesta, confirmacion o sobrescritura del usuario.
- Ejecucion local en navegador (archivo `index.html` descargable) o en Node 22 sin instalacion de paquetes.
- Modo adversario: un segundo programa busca la continuacion legal mas larga dada una mentira elegida por el jugador.
- Benchmark exhaustivo local ("Test all orders") sobre las 5.040 ordenaciones por objetivo.
- Verificacion de transcripts con un verificador Python 3 independiente.
- No soporta tool calling, function calling, razonamiento multi-paso general, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia en diseno experimental: el juego "One False Signal" permite a estudiantes ver como una unica mentira expande el numero de comparaciones necesarias y por que se necesita un numero impar de respuestas repetidas para un par concreto.
- Validacion de algoritmos de busqueda bajo ruido: el modo "Test all orders" sirve como benchmark reproducible de estrategias de comparacion con tolerancia a un fallo, con resultados exportables en `results.json`.
- Auditoria de transcripts: el verificador Python independiente permitiria a un tercero confirmar que una conclusion certificada se sigue del historial de respuestas y del supuesto de una mentira.
- Investigacion en aprendizaje activo: la separacion entre planificador neural (181 escalares) y motor exacto es un ejemplo controlado para comparar politicas aprendidas frente a heuristicas en problemas de ordenacion.
- Prototipado rapido de interfaces de investigacion: el `index.html` sin dependencias sirve como base para demos interactivas de experimentos de decision.
- Investigacion sobre neuro-simbolico y modelos pequeños: el paquete es un caso de estudio de rendimiento extremo con parametros minimos (13 comparaciones en el peor caso para ganar/ultimo con 181 escalares por planificador).
- Reproducibilidad de estudios: la model card enlaza los estudios previos (Study 266) y el metodo completo en `METHOD.md`, lo que permite replicar tanto el entrenamiento opcional como la evaluacion.

## Benchmarks y rendimiento

Resultados de la comprobacion exhaustiva publicados en la model card (rejilla completa por objetivo, no tareas independientes de lenguaje natural):

| Objetivo confirmado | Casos de orden y respuesta | Peor numero de comprobaciones | Media con respuestas veraces | Errores |
|---|---:|---:|---:|---:|
| Ganador | 65.520 | 13 | 12,00 | 0 |
| Ultimo | 65.520 | 13 | 12,00 | 0 |
| Justo delante de Casey | 76.264 | 19 | 14,13 | 0 |
| Justo detras de Casey | 76.264 | 19 | 14,13 | 0 |
| Total | 283.568 | 19 | no disponible | 0 |

La cota inferior conocida para un extremo con una mentira es 2n − 1 comparaciones (Pálvölgyi, teorema 4, atribuido a Ravikumar y colaboradores). La optimalidad para los objetivos de vecino queda abierta segun la model card. El lector en ingles acerto su primera opcion en 277 de 480 prompts sinteticos no ambiguos en su estudio anterior. No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K porque el modelo no es de proposito general.

## Requisitos de hardware

- VRAM: no aplica; el sistema completo corre en CPU y en navegador. El componente mas pesado es el lector de patrones, que no alcanza escala de GPU.
- GPU: innecesaria. Cualquier CPU moderna es suficiente; Node 22 ejecuta el motor sin dependencias.
- Portabilidad: archivo `index.html` autocontenido, sin cuenta, servidor ni instalacion.
- Despliegue: JavaScript (Node 22 o navegador) para el motor; Python 3 con biblioteca estandar para el verificador de certificados y la inferencia del lector; entrenamiento opcional en Python/PyTorch.
- Latencia y throughput: no disponibles como metricas publicadas. El coste dominante es el numero de comprobaciones (hasta 13 o 19 por modelo de respuesta) y la enumeracion de ordenaciones por el motor exacto.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. Sistemas genericos tipo LLM no son alternativas utiles porque la garantia de optimalidad del peor caso depende del motor exacto, no de un predictor entrenado.

| Aspecto | PolyLabs Researcher 0.1 | LLM generalista (orden de magnitud) |
|---|---|---|
| Parametros entrenables | 39.648 escalares (181 por planificador activo) | Miles de millones |
| Garantia de conclusion | Certificada por enumeracion exacta, 0 errores en 283.568 casos | No garantizada |
| Contexto | Aplica solo al espacio de 5.040 ordenaciones | Depende del modelo |
| Licencia | apache-2.0-and-cc-by-4.0 | Variable |

## Limitaciones y advertencias

- La garantia empieza solo despues de que el usuario confirma un objetivo; el lector en ingles fallo en 203 de 480 prompts sinteticos no ambiguos.
- El supuesto de una unica mentira es estricto: con dos mentiras el sistema puede dar una respuesta incorrecta declarada como unica posible ("What if I lie twice?").
- Los cuatro objetivos, el instrumento de comparacion por pares, el conjunto finito de ordenaciones y el margen de un error vienen dados; no es un sistema abierto.
- La optimalidad para los objetivos de vecino (19 comprobaciones) esta abierta; no se ha demostrado que sea el minimo.
- La comprobacion exhaustiva es finita y con prefijos compartidos; no mide rendimiento en tareas de lenguaje natural independientes.
- Idioma: solo ingles.
- Licencia dual apache-2.0 y cc-by-4.0; la model card enlaza una licencia "other" con el nombre apache-2.0-and-cc-by-4.0. Verificar compatibilidad para uso comercial en el archivo LICENSE antes de integraciones.
- Version experimental (0.1.0-rc2); la interfaz y el formato de archivoplanner.json pueden cambiar.
- La version publicada tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polylabs-research/polylabs-researcher-0.1
- Demo "One False Signal": https://huggingface.co/spaces/Polylabs-research/one-false-signal
- Descarga directa de la demo HTML: https://huggingface.co/Polylabs-research/polylabs-researcher-0.1/resolve/main/index.html?download=true
- Licencia: https://huggingface.co/Polylabs-research/polylabs-researcher-0.1/blob/main/LICENSE
- Documento de metodo (referenciado): METHOD.md en el repositorio del modelo
- Resultados completos (referenciados): results.json en el repositorio del modelo
- Documentacion del lector (referenciada): reader.md en el repositorio del modelo
- Ejemplo de ejecucion (referenciado): example.json en el repositorio del modelo
- Cota inferior citada: https://acta.sapientia.ro/content/docs/lower-bounds-for-finding-the-maximum-and.pdf
