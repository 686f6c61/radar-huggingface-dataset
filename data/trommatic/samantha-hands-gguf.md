# trommatic/samantha-hands-gguf

## Resumen

Samantha hands (GGUF) es un modelo de seleccion de herramientas (tool picker) desarrollado por trommatic para Turing, un asistente de IA local y ligero que se ejecuta en el ordenador del usuario. El modelo recibe una peticion en lenguaje natural y decide que herramienta invocar y con que parametros. Deriva de Qwen2.5-0.5B-Instruct, al que se ha aplicado un LoRA fusionado y una cuantizacion Q8_0 que reduce el archivo a aproximadamente 506 MB.

Con 494 millones de parametros, es un modelo disenado para entornos con poca memoria (2 a 4 GB de RAM), con soporte para llama.cpp y llama-cpp-python. Su relevancia actual reside en el creciente interes por asistentes locales y agentes de escritorio: un selector de herramientas pequeno permite orquestar acciones del sistema sin dependencias de la nube. El autor publica resultados de evaluacion sobre 484 frases de prueba no vistas, con un 82% de acierto en la herramienta correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-0.5B-Instruct con LoRA fusionado) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version de 506 MB) |

## Arquitectura y entrenamiento

Samantha hands parte de Qwen2.5-0.5B-Instruct, un transformer denso de 494 millones de parametros, sobre el que se entreno un adaptador LoRA. El adaptador se fusiono posteriormente con los pesos base y el resultado se cuantizo a Q8_0 en formato GGUF, con un tamano final de 506 MB. No se detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La funcion especifica del modelo es clasificar y estructurar peticiones en herramientas: el autor lo describe como el selector de herramientas de Turing v10.36.2. El entrenamiento esta orientado a la tarea de invocacion de herramientas y no a razonamiento general. En la misma release portable existen dos variantes adicionales: una de 283 MB para entornos de 500 MB de memoria y otra de 1,5B parametros para equipos con 4 GB de memoria o mas, todas evaluadas sobre 900 frases.

## Capacidades

- Seleccion de herramientas (tool picking) a partir de peticiones en lenguaje natural.
- Generacion de llamadas estructuradas con nombre de herramienta y parametros.
- Compatible con el ecosistema llama.cpp y llama-cpp-python.
- Uso en dispositivo (on-device) pensado para escritorio Windows y Linux; macOS usa la variante 1.5B MLX.
- Integracion con el asistente Turing mediante instalador automatico.
- Compatibilidad con endpoints segun los metadatos del Hub (`endpoints_compatible`).
- No orientado a razonamiento complejo, matematicas avanzadas ni generacion de codigo extensa, segun el propio autor.

## Casos de uso

- Asistentes de escritorio locales: el modelo actua como capa de enrutamiento entre la peticion del usuario y las funciones del sistema (abrir aplicaciones, gestionar archivos), aprovechando su baja huella de memoria para ejecutarse en equipos con 2 a 4 GB de RAM.
- Automatizacion de tareas personales con privacidad total: al ejecutarse completamente en local via llama.cpp, permite decidir acciones del equipo sin enviar las peticiones a servidores externos.
- Orquestacion de agentes ligeros: puede servir como primer clasificador que decide que herramienta o subsistema concreto debe procesar una entrada antes de invocar un modelo mayor.
- Distribucion por instaladores automaticos: integrado en el instalador de Turing (Windows PowerShell y Linux shell), demuestra un caso real de empaquetado de un modelo GGUF para usuarios finales sin conocimientos tecnicos.
- Evaluacion como baseline: para desarrolladores que quieren comparar la calidad de selectores de herramientas pequenos frente a variantes de 1,5B o modelos generales como Qwen2.5-0.5B-Instruct sin adaptar.
- Entornos con restricciones de hardware: en minipc, Raspberry Pi o contenedores con poca memoria donde un modelo de 0,5B cuantizado a Q8_0 cabe en aproximadamente 0,5 GB y se carga con llama-cpp-python.
- Prototipado rapido de pipelines de function calling: el modelo puede validar el formato de llamadas antes de sustituirlo por un modelo mayor en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acierto en 484 frases de prueba no vistas | 82% (395 de 484) |
| Concordancia con el adaptador original en 20 prompts fijos | 16 de 20 |
| Acierto en 900 frases (esta variante) | 591 |
| Acierto en 900 frases (variante de 283 MB) | 563 |
| Acierto en 900 frases (variante 1.5B) | 792 |
| Solicitudes selladas (sealed requests) | No ejecutado aun; el 94% citado para Turing corresponde a la variante 1.5B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,5 GB para los pesos Q8_0; el autor indica que es el modelo que los instaladores descargan en equipos con 2 a 4 GB de memoria.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y entornos de escritorio modestos. La variante de 1,5B esta destinada a equipos con 4 GB o mas.
- Cabe en cualquier GPU consumer actual, dado su tamano; no se requiere GPU dedicada.
- Opciones de despliegue: llama.cpp, llama-cpp-python, formato GGUF estandar; los instaladores de Turing lo descargan y arrancan la interfaz de chat automaticamente.
- Latencia y throughput: no disponibilidad de mediciones publicadas; el tamano del archivo (506 MB) y el formato Q8_0 permiten cargas rapidas en portatiles modestos, aunque no se cita cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Fuente | Rendimiento en tarea |
|---|---|---|---|---|---|
| Samantha hands GGUF (este) | 494 M | GGUF Q8_0 | Apache 2.0 | trommatic/samantha-hands-gguf | 82% en 484 frases |
| Samantha hands 283 MB | No disponible | GGUF | No disponible en la informacion | Release portable de Turing | 563/900 frases |
| Samantha hands 1.5B MLX | 1,5 B | MLX | No disponible en la informacion | trommatic/samantha-hands-1.5b-mlx | 792/900 frases; 94% citado para Turing |
| Qwen2.5-0.5B-Instruct (base) | 494 M | safetensors / GGUF | Apache 2.0 | Qwen | No evaluado en esta tarea especifica |

## Limitaciones y advertencias

- No realiza razonamiento general ni matematicas complejas; el propio autor indica que su proposito se limita a elegir herramientas.
- El acierto en la tarea es del 82% en frases no vistas, por lo que una de cada cinco peticiones puede enrutarse incorrectamente.
- Los fallos restantes del adaptador original se deben a formulaciones ambiguas; el modelo no desambigua bien entradas vagas.
- No se ha ejecutado aun sobre las solicitudes selladas, por lo que la calidad en ese conjunto no esta verificada.
- El modelo por si solo no implementa comprobaciones de confirmacion antes de ejecutar acciones de escritura, envio o borrado; la confirmacion corresponde a la aplicacion Turing. El autor recomienda anadir un mecanismo de confirmacion propio si se integra fuera de ella.
- No figuran datos de sesgos, idiomas soportados ni evaluaciones de alucinacion. La licencia Apache 2.0 permite uso comercial, pero la cuantizacion Q8_0 puede variar ligeramente el comportamiento respecto al adaptador original.
- El repo esta orientado a llama.cpp; no se proporcionan versiones safetensors del modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/trommatic/samantha-hands-gguf
- Repositorio Turing: https://github.com/nulljosh/turing
- Release portable: https://github.com/nulljosh/turing/releases/tag/portable
- Documentacion de benchmarks: https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md
- Variante 1.5B MLX: https://huggingface.co/trommatic/samantha-hands-1.5b-mlx
- Demo web: https://turing.jaybulb.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
