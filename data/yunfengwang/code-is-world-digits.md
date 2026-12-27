# yunfengwang/Code-Is-World-Digits

## Resumen

Code-Is-World-Digits es un experimento minimo de la serie "Code Is World" publicado por el usuario yunfengwang en Hugging Face. Consiste en una red recurrente de 19.082 parametros almacenada en ficheros `.npz` que se ejecuta con NumPy puro, sin dependencias de frameworks de deep learning. El modelo recibe un digito inicial y una secuencia de operaciones codificadas como letras A-H, cada una de las cuales aplica una transformacion aritmetica sobre un estado discreto de diez valores (modulo diez, doblar, complementar a nueve, sumar tres con tope, elevar al cuadrado, dividir por dos redondeando a la baja, sumar cinco modulo diez y restar dos con suelo en cero).

El modelo no es un LLM en el sentido habitual: es un juguete de investigacion para estudiar si una red recurrente pequena puede aprender un sistema de estados finitos definido por una gramatica cerrada. El autor incluye variantes entrenadas por gradiente ("fit") y variantes compiladas ("compile") que codifican directamente las transiciones de estado, ademas de una revision v2 que modifica la operacion B de doblar a triplicar. Existe una version "inferred" donde una busqueda finita sobre una familia de expresiones especificada a mano completa ejemplos faltantes antes de generar los pesos.

Su relevancia es puramente metodologica: sirve como banco de pruebas reproducible, auditable y de bajo coste computacional para estudiar inductivamente reglas simbolicas con redes recurrentes, no como herramienta de produccion. El propio autor advierte explicitamente que no debe usarse para conversacion general ni para tareas de lenguaje real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente (RNN) sobre sistema de estados finitos de 10 valores |
| Parametros totales | 19.082 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; secuencia de entrada = un digito inicial + letras A-H |
| Tipos de cuantizacion | no disponible; pesos en `float` dentro de ficheros `.npz` de NumPy |
| Idiomas soportados | no disponible (tarea simbolica, sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy) |

## Arquitectura y entrenamiento

Se trata de una red recurrente de muy pequeno tamano (19.082 parametros) que procesa un flujo de caracteres uno a uno mediante el mismo bucle de inferencia. El estado interno representa un valor discreto entre 0 y 9 y cada caracter de operacion (A-H) define una transicion determinista: A suma uno modulo diez, B dobla modulo diez (o triplica en la revision v2), C aplica 9−x, D suma tres con tope en nueve, E eleva al cuadrado modulo diez, F divide por dos redondeando hacia abajo, G suma cinco modulo diez y H resta dos con suelo en cero.

El repositorio, de 0.0 GB, contiene variantes con tres enfoques: `compile` (transiciones codificadas directamente en los pesos), `fit` (entrenamiento por gradiente sobre ejemplos del sistema) y `inferred` (busqueda finita sobre una familia de expresiones especificada a mano que rellena ejemplos faltantes antes de producir los pesos). El autor muestra un ejemplo concreto (`2ABE`): `fit_v0` predice 7, `fit_inferred` predice 6 y `fit_v2` predice 1. No se indican datos sobre numero de tokens, composicion del dataset ni metodos de ajuste como RLHF o DPO, porque el entrenamiento se realiza sobre ejemplos generados por la propia tarea simbolica.

## Capacidades

- Evaluacion de cadenas de operaciones sobre un estado entero de 0 a 9 con rejilla cerrada de diez valores.
- Inferencia sobre el mismo bucle de procesamiento caracter a caracter, sin distinguir entre caracteres de operacion.
- Ejecucion sin frameworks: los pesos se cargan en NumPy y se ejecutan con `python infer.py fit_inferred.npz 2ABE`.
- Variantes con comportamiento distinto segun entrenamiento (compilada, entrenada por gradiente o inferida con busqueda finita).
- Trazabilidad de reglas: al ser un dominio finito y enumerable, las salidas son verificables manualmente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso abierto ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de vision o audio.

## Casos de uso

- Banco de pruebas de aprendizaje simbolico: usar el sistema A-H como tarea controlada para comparar tecnicas de induccion de reglas o entrenamiento por gradiente en redes pequenas, midiendo exactitud sobre todas las combinaciones posibles.
- Verificacion de pipelines de inferencia en NumPy puro: validar el bucle `infer.py` y el formato `.npz` en entornos sin PyTorch, util como sanity check en contenedores minimos.
- Estudio de compilacion de autómatas en pesos: comparar las variantes `compile` y `fit` para analizar si una red recurrente pequena reproduce transiciones deterministas frente a una implementacion explicita.
- Investigacion sobre busqueda finita de expresiones ("inferred"): reproducir el experimento de rellenar ejemplos faltantes mediante enumeracion sobre una gramatica dada y evaluar el efecto sobre los pesos resultantes.
- Docencia introductoria de redes recurrentes: ejemplo didactico de 19.082 parametros con reglas y salidas verificables a mano (por ejemplo, `2ABE` -> 7, 6 o 1 segun variante).
- Pruebas de regresion de experimentos reproducibles: al caber en un fichero `.npz` y ejecutarse con NumPy, permite validar transportabilidad de pesos entre maquinas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tres salidas puntuales para la entrada `2ABE`: 7 con `fit_v0`, 6 con `fit_inferred` y 1 con `fit_v2`.

## Requisitos de hardware

- VRAM estimada: despreciable (menos de 1 MB para 19.082 parametros en `.npz`); ejecutable en CPU.
- GPU recomendadas: no aplica; no requiere GPU, funciona en CPU con NumPy.
- Compatible con cualquier GPU consumer o incluso sin GPU (portatil, Raspberry Pi, contenedor sin CUDA).
- Opciones de despliegue: script `infer.py` con NumPy; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, porque no es un modelo GGUF ni transformers.
- Latencia y throughput estimados: no publicados; por tamano y dominio, inferencia practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code-Is-World-Digits | 19.082 | Automata finite-state de 10 valores | Secuencia de digitos y letras A-H | Apache 2.0 | Hugging Face, `.npz` + `infer.py` |
| Modelos de juguete similares (RNN small) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria en el material proporcionado; la comparativa se marca como "no disponible".

## Limitaciones y advertencias

- Advertencia explicita del autor: no es un modelo de proposito general y no debe usarse para conversacion ni tareas de lenguaje real.
- Variantes incompatibles entre si: `fit_v0`, `fit_inferred` y `fit_v2` producen salidas distintas para la misma entrada (7, 6 y 1 en `2ABE`); no hay garantia de que la variante "correcta" sea evidente por nombre.
- Revision v2 cambia la operacion B (de doblar a triplicar), por lo que resultados entre versiones no son intercambiables.
- Dominio cerrado: solo entiende digitos y letras A-H; cualquier otro input carece de semantica.
- No se documentan sesgos, alucinacion en sentido estadistico ni metricas de robustez frente a entradas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero la propia tarea carece de utilidad de produccion.
- Repositorio de 0.0 GB y sin descargas ni likes: no hay comunidad que valide los pesos; conviene reproducir el entrenamiento antes de usarlos como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunfengwang/Code-Is-World-Digits
- Paper, blog, repositorio adicional o demo: no disponible en la informacion proporcionada.
