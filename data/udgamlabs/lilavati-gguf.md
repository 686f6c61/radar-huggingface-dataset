# udgamlabs/Lilavati-GGUF

## Resumen

Lilavati-GGUF es la distribucion en formato GGUF de Lilavati, un modelo de lenguaje de 95 millones de parametros entrenado desde cero por Udgam Labs (laboratorio de investigacion independiente) para resolver problemas matematicos de enunciado escrito. En lugar de responder directamente con un numero, el modelo genera un programa corto en Python que calcula la solucion, que despues se ejecuta en un interprete. El repositorio incluye tambien Lilavati-Checker, un segundo modelo del mismo tamano que puntua cada programa generado con una probabilidad de ser correcto, lo que permite aplicar votacion entre varios intentos.

El modelo base tiene 94.732.876 parametros y esta especializado exclusivamente en problemas de nivel escolar (grade-school word problems). No es un chatbot ni un modelo de proposito general: su unico flujo de trabajo es convertir un enunciado en codigo ejecutable. La version GGUF esta cuantizada a 8 bits (Q8_0) y ocupa 102 MB por fichero, lo que permite ejecutarla en CPU, en movil y directamente en el navegador mediante WebAssembly.

La relevancia de esta ficha radica en su enfoque program-aided con modelos diminutos: demuestra que un modelo de 95M puede resolver problemas aritmeticos con verificacion externa y votacion, sin necesidad de GPUs dedicadas. La licencia Apache-2.0 y la publicacion de pesos, datos y limitaciones lo hacen util como referencia reproducible para investigacion en razonamiento matematico de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (entrenado desde cero; detalles especificos no disponibles) |
| Parametros totales | 94.732.876 (Lilavati y Lilavati-Checker, cada uno) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el modelo base udgamlabs/Lilavati |

## Arquitectura y entrenamiento

Lilavati es un transformer de 95M de parametros entrenado desde cero por Udgam Labs. El modelo base genera, a partir de un enunciado matematico, una funcion Python que se cierra con tres acentos graves y se ejecuta en un sandbox. Lilavati-Checker, tambien de 95M de parametros y entrenado desde cero, recibe la pregunta, el programa y el resultado de su ejecucion, y responde "yes" o "no" segun la probabilidad de que el programa sea correcto. La puntuacion de cada programa se obtiene dividiendo la probabilidad de " yes" entre la suma de las probabilidades de " yes" y " no", y varias muestras votan ponderando por estas puntuaciones (la model card cita resultados con 8 y 48 intentos).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el enfoque program-aided combinado con un verificador separado y votacion ponderada: el modelo no calcula aritmetica directamente, sino que delega el calculo en un interprete Python, lo que reduce errores de calculo a costa de depender de la ejecucion segura del codigo generado. Los ficheros GGUF se generaron con `convert_hf_to_gguf.py` (commit `d7a695e`) con `--outtype q8_0`, redondeando unicamente los pesos a 8 bits sin otros cambios.

## Capacidades

- Generacion de programas Python a partir de enunciados matematicos de nivel escolar, con cierre mediante tres acentos graves.
- Resolucion de problemas aritmeticos de varios pasos mediante ejecucion del programa generado en un interprete externo.
- Puntuacion de programas: Lilavati-Checker asigna una probabilidad de correccion a cada programa y su resultado.
- Votacion entre multiples intentos ponderada por las puntuaciones del checker (configuraciones de 8 y 48 intentos documentadas).
- Ejecucion en navegador mediante wllama (llama.cpp compilado a WebAssembly) y en Pyodide dentro de un Web Worker.
- Ejecucion nativa con llama.cpp mediante `llama-completion` y los ficheros GGUF.
- No soporta tool calling generico ni function calling fuera del flujo de generacion de codigo.
- No soporta agentes multi-paso ni razonamiento conversacional: no es un chatbot.
- Capacidades multilingues limitadas al ingles.
- Sin soporte de vision ni audio.

## Casos de uso

- Resolucion de problemas matematicos escolares en produccion: el modelo convierte cada enunciado en un programa Python, se ejecuta en un sandbox y el resultado se valida con Lilavati-Checker; es adecuado porque el calculo se delega al interprete y se reduce el riesgo de errores aritmeticos del propio modelo.
- Demo educativa en navegador: cargando ambos ficheros GGUF con wllama y ejecutando el codigo en Pyodide dentro de un Web Worker, se ofrece un resolutor de problemas que funciona integramente en el dispositivo del usuario, sin backend ni GPU.
- Generacion de datasets sinteticos de problemas matematicos con solucion verificada: el par Lilavati + Checker permite filtrar programas por probabilidad de correccion y construir pares pregunta-programa-resultado de alta calidad para entrenar o evaluar otros modelos.
- Verificacion automatica de soluciones en pipelines de evaluacion: el checker puede puntuar programas generados por otros modelos o por humanos, usando la probabilidad de " yes" como metrica continua de correccion.
- Herramienta de escritorio o CLI de bajo coste: con llama.cpp en CPU, un unico equipo sin GPU puede resolver lotes de problemas con latencia aceptable, dado el tamano de 102 MB por modelo.
- Investigacion en razonamiento program-aided: al ser modelos de 95M entrenados desde cero con pesos y limitaciones publicados, sirven como linea base reproducible para estudiar votacion, verificadores y generacion de codigo en modelos pequenos.
- Integracion en aplicaciones moviles o embebidas: el tamano reducido de los ficheros Q8_0 permite incluirlos en apps que resuelven problemas matematicos sin conexion.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la comparacion entre los ficheros GGUF Q8_0 y el modelo original en float32, medida por el autor sobre las primeras 100 preguntas del conjunto de test de GSM8K:

| Metrica | Resultado |
|---|---|
| Programas identicos entre navegador (wllama 3.6.1, Chrome) y llama.cpp nativo | 100 de 100 |
| Programas identicos entre GGUF Q8_0 y float32 (un programa greedy por pregunta) | 86 de 100 |
| Respuestas identicas entre GGUF Q8_0 y float32 | 95 de 100 |
| Respuestas correctas (GGUF Q8_0 vs float32) | 59 vs 60 |
| Diferencia maxima de probabilidad del checker (GGUF vs float32, 96 programas) | 0,036 |
| Diferencia mediana de probabilidad del checker | 0,0005 |
| Coincidencia de la votacion ponderada por el checker (12 de 12 preguntas) | 12 de 12 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K frente a alternativas). Los datos anteriores miden unicamente la fidelidad de la cuantizacion Q8_0 respecto al modelo float32.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; cada fichero Q8_0 ocupa 102 MB y puede ejecutarse en CPU con unos pocos cientos de MB de RAM.
- GPU recomendadas: no aplica; cualquier GPU con soporte CUDA puede usarse con llama.cpp, pero el modelo esta disenado para CPU.
- Cabe en cualquier GPU de consumo, en movil y en navegador; no necesita GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-completion`), wllama (WebAssembly) en navegador, y el paquete Python `lilavati` con `safe_exec.py` para ejecutar y verificar programas. Ollama y LM Studio no fueron probados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion se realiza con temperatura 0 y un maximo de 320 tokens en el ejemplo de la model card.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria (modelos pequenos especializados en problemas matematicos mediante generacion de codigo) que permitan una comparacion rigurosa de parametros, contexto o benchmarks. Como referencia de categoria, el propio autor cita el conjunto de evaluacion GSM8K y el flujo program-aided, pero no ofrece cifras de modelos alternativos.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Lilavati-GGUF | 94,7M (+ 94,7M del checker) | no disponible | Program-aided con verificador y votacion | Apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un chatbot: solo genera programas Python a partir de enunciados matematicos; no mantiene conversacion.
- Punto debil documentado: numeros que deberian ignorarse en el enunciado.
- Punto debil documentado: problemas que requieren razonar hacia atras.
- Punto debil documentado: conversiones de unidades.
- Punto debil documentado: preguntas sin respuesta valida; el modelo siempre devuelve un numero.
- Solo admite ingles; no hay soporte multilingue.
- Riesgo de alucinacion en la logica del programa generado y en la seleccion de la operacion correcta.
- El codigo generado debe ejecutarse unicamente dentro de un sandbox con limite de tiempo; la model card recomienda usar `safe_exec.py` del paquete `lilavati` y Pyodide en un Web Worker.
- La cuantizacion Q8_0 introduce diferencias respecto al modelo float32: 14 de 100 programas distintos y 5 de 100 respuestas distintas en la evaluacion del autor.
- Ollama y LM Studio no fueron probados por el autor; no hay garantia de compatibilidad con esas herramientas.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del checker en sus repositorios originales.
- Los datos de evaluacion publicados son limitados (100 preguntas de GSM8K) y medidos por el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/udgamlabs/Lilavati-GGUF
- Modelo base: https://huggingface.co/udgamlabs/Lilavati
- Checker: https://huggingface.co/udgamlabs/Lilavati-Checker
- Pagina del modelo con demo en navegador: https://udgamlabs.com/models/lilavati
- Demo directa: https://udgamlabs.com/models/lilavati#try
- Notas de investigacion: https://udgamlabs.com/research/lilavati
- Repositorio del paquete Python: https://github.com/udgamlabs/lilavati
- Codigo de la demo web: /models/lilavati/lilavati-solve.js (en udgamlabs.com)
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- Pyodide: https://pyodide.org
- Sitio del laboratorio: https://udgamlabs.com
