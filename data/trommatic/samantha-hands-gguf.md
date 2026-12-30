# trommatic/samantha-hands-gguf

## Resumen

Samantha hands (GGUF) es un modelo pequeno orientado a la seleccion de herramientas (tool picking) para el asistente de escritorio Turing v10.37.0, desarrollado por el usuario trommatic sobre la base Qwen/Qwen2.5-0.5B-Instruct. Su funcion concreta es recibir una peticion en lenguaje natural y decidir que herramienta del asistente debe ejecutarse y con que parametros, en lugar de generar texto libre.

El modelo se obtiene aplicando un LoRA sobre Qwen2.5-0.5B-Instruct, fusionandolo y cuantizandolo a Q8_0 en formato GGUF, con un peso de 506 MB y 494.032.768 parametros. Esta pensado para ejecucion local en Windows y Linux mediante llama.cpp o llama-cpp-python, en equipos con 2 a 4 GB de memoria; para macOS el autor recomienda una variante de 1.5B.

Su relevancia practica reside en que demuestra que un modelo de 0,5B puede resolver tareas acotadas de function calling en local con una tasa declarada del 82% de acierto en seleccion de herramienta sobre 484 frases de prueba no vistas, un tamano compatible con instalacion automatica desde el propio instalador de la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivado de Qwen2.5-0.5B-Instruct con LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica version publicada en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 494 millones de parametros que parte de Qwen2.5-0.5B-Instruct y se adapta mediante un LoRA, posteriormente fusionado con los pesos base y cuantizado a Q8_0. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El ajuste se orienta a una tarea concreta: elegir herramienta y argumentos.

El autor indica que el modelo coincide con el adaptador original del que se derivo en 16 de 20 prompts fijos, atribuyendo los fallos a formulaciones ambiguas. El proceso de fusion y cuantizacion introduce una perdida de calidad medible frente al adaptador original. Se publica junto a dos variantes adicionales en la release portable del proyecto Turing: una de 283 MB que funciona con 500 MB de memoria y una de 1.5B pensada para 4 GB o mas (esta ultima en formato MLX para macOS).

## Capacidades

- Seleccion de herramientas: identifica cual de las herramientas disponibles debe invocarse ante una peticion en lenguaje natural.
- Extraccion de argumentos: determina los parametros con los que ejecutar la herramienta elegida.
- Soporte de tool calling / function calling orientado a llama.cpp.
- Ejecucion on-device en CPU, orientada a equipos con 2 a 4 GB de memoria.
- Uso conversacional en el contexto de la aplicacion Turing (la model card la describe como asistente de escritorio).
- Integracion con llama-cpp-python en los instaladores de Windows y Linux.

## Casos de uso

- Asistente de escritorio local: el modelo interpreta la frase del usuario y dispara la herramienta adecuada (abrir archivos, mover objetos, ejecutar acciones definidas) dentro de Turing, sin necesidad de conexion a la nube.
- Enrutado de comandos en aplicaciones CLI: se puede colocar delante de un conjunto reducido de herramientas de linea de ordenes para traducir lenguaje natural a llamadas estructuradas con un coste de inferencia minimo.
- Automatizacion doméstica o de escritorio: predicados como "apaga el modo noche" o "busca las facturas de marzo" se resuelven con Q8_0 en CPU y un consumo de memoria inferior a 1 GB.
- Equipos de bajos recursos: con 506 MB de pesos y requisito declarado de 2 a 4 GB de RAM, encaja en portatiles antiguos, mini PCs y entornos virtualizados sin GPU.
- Punto de partida para ajustes propios: al estar bajo Apache-2.0 y sobre Qwen2.5-0.5B, sirve como base para especializar un picker de herramientas en un dominio concreto antes de escalar a modelos mayores.
- Prototipado rapido de agentes: permite validar una taxonomia de herramientas y sus descripciones con el modelo mas pequeno de la familia antes de desplegar la variante de 1.5B en macOS o entornos con mas memoria.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Metrica | Resultado |
|---|---|
| Acierto de herramienta correcta (484 frases de prueba no vistas) | 395/484 (82%) |
| Concordancia con el adaptador original (20 prompts fijos) | 16/20 |
| Acierto en 900 frases, este archivo (Q8_0, 506 MB) | 591 |
| Acierto en 900 frases, variante de 283 MB | 563 |
| Acierto en 900 frases, variante 1.5B (4 GB RAM o mas) | 792 |
| Conjunto de peticiones sealed | no ejecutado por este modelo; el 94% citado corresponde al picker de 1.5B |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras pruebas estandar de capacidades generales.

## Requisitos de hardware

- VRAM/RAM para inferencia: pesos Q8_0 de 506 MB; la app que lo acompaña se instala en equipos con 2 a 4 GB de memoria.
- GPU: no requiere GPU; esta diseñado para CPU con llama.cpp. No se indican GPU concretas en la informacion disponible.
- Consumer GPU: cabe en cualquier GPU consumer, e incluso en CPU. No es necesario GPU dedicada.
- Despliegue: llama.cpp, llama-cpp-python, y cualquier runtime compatible con GGUF. La model card documenta los instaladores de Turing para Windows y Linux que descargan el archivo automaticamente.
- Latencia y throughput: no disponibles.
- Variantes de memoria: 283 MB para 500 MB de RAM; 506 MB para 2-4 GB; 1.5B para 4 GB o mas (macOS, MLX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea del picker | Formato | Licencia |
|---|---|---|---|---|---|
| Samantha hands GGUF (este) | 494 M | no disponible | 591/900; 395/484 (82%) | GGUF Q8_0 | apache-2.0 |
| Samantha hands 283 MB | no disponible | no disponible | 563/900 | GGUF | apache-2.0 |
| Samantha hands 1.5B (MLX) | no disponible (1.5B por nombre) | no disponible | 792/900; 94% en sealed sin confirmar para esta variante | MLX | apache-2.0 |
| Qwen2.5-0.5B-Instruct | ~0,5 B | no disponible en la informacion | no disponible para la tarea de tool picking | safetensors/GGUF | apache-2.0 |

El Qwen2.5-0.5B-Instruct base se incluye como referencia por ser el modelo de origen; no hay datos en la informacion proporcionada que comparen su rendimiento directo en seleccion de herramientas.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo solo elige herramientas: no razona, no resuelve matematicas complejas ni escribe codigo al nivel de un modelo grande.
- La comprobacion de acciones destructivas (escribir, enviar, borrar con confirmacion) la realiza la aplicacion Turing; el GGUF por si solo no incorpora esa proteccion y hay que añadirla en el pipeline.
- Tasa de acierto del 82% en la tarea principal: implica aproximadamente un fallo en cada cinco peticiones, por lo que no es adecuado para acciones criticas sin validacion adicional.
- La cuantizacion Q8_0 provoca perdida de comportamiento respecto al adaptador original (4 discrepancias de 20 prompts fijos), especialmente con formulaciones ambiguas.
- No se han ejecutado las peticiones sealed con este archivo; el 94% citado en el material de Turing corresponde al picker de 1.5B.
- No hay informacion publicada sobre sesgos, idiomas soportados (la carjeta de modelo base apunta a uso multilingue, pero este ajuste no lo documenta) ni longitud de contexto efectiva tras la cuantizacion.
- Licencia Apache-2.0: permite uso comercial y modificacion manteniendo los avisos correspondientes; no obstante, las obligaciones derivadas del modelo base Qwen2.5-0.5B-Instruct no estan detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/trommatic/samantha-hands-gguf
- Variante 1.5B para macOS (MLX): https://huggingface.co/trommatic/samantha-hands-1.5b-mlx
- Proyecto Turing (repositorio): https://github.com/nulljosh/turing
- Documentacion de benchmarks: https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md
- Release portable con las tres variantes: https://github.com/nulljosh/turing/releases/tag/portable
- Demo en navegador: https://turing.jaybulb.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
