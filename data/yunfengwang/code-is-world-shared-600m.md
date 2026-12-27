# yunfengwang/Code-Is-World-Shared-600M

## Resumen

Code-Is-World-Shared-600M es un snapshot de investigacion publicado por el usuario yunfengwang en Hugging Face. No es un transformer convencional ni un modelo de lenguaje entrenado con gradiente: es un sistema hibrido simbolico-numerico que combina una capa de recuperacion por similitud, un banco de asociaciones de 97.143 entradas, 3.110 prototipos de formulas extraidos del split de entrenamiento de GSM8K, gramatica escrita a mano y codigo Python explicito para parseo, manipulacion de simbolos y seleccion de candidatos.

El archivo `shared.safetensors` contiene 599.766.808 coeficientes numericos (sobre 600 M en sentido comercial) dominados por caracteristicas aleatorias fijas y claves de recuperacion cuantizadas, mas 14.191.366 bytes de datos simbolicos serializados. El autor advierte explicitamente de que estos son recuentos de almacenamiento, no parametros entrenables de un LLM, y que el modelo no puede cargarse con `AutoModelForCausalLM`.

Su relevancia es acotada y de tipo metodologico: ilustra una via alternativa de razonamiento simbolico con NumPy en lugar de transformers, con resultados de desarrollo prometedores en tareas BBH seleccionadas (250/250 en siete tareas) pero muy limitados en GSM8K (99/1.319) y ARC-AGI (14/400). El checkpoint es un empaquetado sin perdidas de 4,46 MB que se expande offline con `restore.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida simbolico-numerica: recuperacion por similitud, banco de asociaciones, prototipos de formulas, gramatica manual y parsers Python; no es un transformer |
| Parametros totales | 599.766.808 coeficientes numericos almacenados (recuento de almacenamiento, no parametros entrenables) mas 14.191.366 bytes de datos simbolicos serializados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; depende de la ventana de recuperacion por similitud y de la lista de turnos previos pasada a `respond` |
| Tipos de cuantizacion | Claves de recuperacion cuantizadas integradas en el checkpoint; no se documentan otros esquemas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Mixta: codigo de inferencia Apache-2.0; datos de componentes con ODbL 1.0, CC BY-SA 3.0, WTFPL y MIT; licencia agregada "mixed-data-licenses" |
| Formato de pesos | `shared.safetensors` expandido desde `shared.npz` (4,46 MB); SHA-256 de referencia `8023b45c2011a3a46ee201d875c41c8a341f079cea017f9d320f4f76429ee968` |

## Arquitectura y entrenamiento

El sistema se compone de varias capas apiladas: vectores aleatorios fijos, atributos recuperados por similitud, reglas escritas a mano y formulas de problemas de entrenamiento. La inferencia se implementa en Python con NumPy 2.5.5 y safetensors 0.8.0 mediante la clase `Network` del modulo `kernel`, que expone un metodo `respond(consulta, turnos_previos)`. El autor indica que las funciones de parseo, calculo y seleccion de candidatos dependen de codigo Python especializado, no de pesos aprendidos.

No se documenta un proceso de entrenamiento clasico (no hay datos de tokens, preentrenamiento, RLHF ni DPO). Los princippales recursos de conocimiento son el banco de asociaciones de 97.143 entradas, los 3.110 prototipos de formulas extraidos de GSM8K con cantidades abstractas a slots, bases de datos externas transformadas (paises, tabla periodica, divisiones administrativas de China, expresiones idiomaticas chinas) y un banco de gramatica escrito a mano. Un hallazgo tecnico destacable es que desactivar la atencion lexica preservo todas las salidas en las siete tareas BBH evaluadas, lo que sugiere que en esa configuracion el rendimiento proviene casi por completo de la parte simbolica.

## Capacidades

- Resolucion de un subconjunto de tareas de razonamiento simbolico tipo BBH: corchetes, expresiones booleanas, aritmetica multietapa, ordenacion de palabras y tres variantes de deduccion logica.
- Respuesta a consultas factuales sobre paises (nombres, regiones, capitales), elementos de la tabla periodica, divisiones administrativas de China y modismos chinos, mediante recuperacion por similitud.
- Conversacion de dos o mas turnos de forma acotada: el metodo `respond` acepta un historial de turnos previos.
- Generacion de respuestas cortas en chino, con ejemplos oficiales como la formula quimica del agua o su temperatura de congelacion.
-Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multietapa general: no disponibles; el medio multietapa se reduce a la aritmetica con paso de slots.
- Capacidades multilingues: limitadas a chino e ingles con vocabulario acotado a las fuentes integradas.

## Casos de uso

- Consulta de hecho de dominio cerrado: el modelo responde preguntas sobre capitales de paises, regiones o propiedades de elementos quimicos por recuperacion directa sobre el banco de asociaciones, adecuado cuando las preguntas caen dentro de las fuentes incluidas (paises, tabla periodica, divisiones de China).
- Ejercicio de aritmetica multietapa con plantillas: los 3.110 prototipos de formulas permiten resolver problemas de estructura reconocible de GSM8K abstractos a slots, util como referencia reproducible de razonamiento simbolico.
- Ensenanza y divulgacion de razonamiento simbolico: al mostrarse el parseo, la manipulacion de simbolos y la seleccion de candidatos en codigo Python legible, el sistema sirve para ilustrar arquitecturas hibridas en un curso o en una demostracion didactica.
- Evaluacion de tareas BBH concretas: las siete tareas documentos con 250/250 (corchetes, booleanos, aritmetica multietapa, ordenacion de palabras, tres variantes de deduccion logica) se pueden reproducir como test unitario de una tuberia simbolica.
- Investigacion en sistemas de recuperacion por similitud con ruido controlado: el checkpoint permite comparar el efecto de la atencion lexica y del ruido en vectores fijos sobre tareas cerradas, con un costo de 4,46 MB de almacenamiento.
- Prototipo educativo de asistente Q&A en chino sobre vocabulario restringido: sirve para exponer las limitaciones de los enfoques sin lenguaje natural y documentar los fallos (entidades confundidas, formulas mal aplicadas).

## Benchmarks y rendimiento

Resultados de desarrollo publicados en la model card, sin protocolo de evaluacion ciego:

| Tarea | Resultado | Nota |
|---|---|---|
| BBH: corchetes, expresiones booleanas, aritmetica multietapa, ordenacion de palabras y tres deducciones logicas | 250/250 en cada una de las siete tareas | Con atencion lexica desactivada se mantuvieron todas las salidas |
| GSM8K | 99/1.319 | Protocolo numerico local, sin etiquetas de test en inferencia |
| ARC-AGI public evaluation | 14/400 | Evaluacion publica |

No se han publicado resultados de MMLU, HumanEval, GSM8K con protocolo oficial ni puntuaciones de leaderboard ciego. El autor advierte que estos son resultados de desarrollo y no reclama una puntuacion universal ni de leaderboard ciego.

## Requisitos de hardware

- El sistema no ejecuta inferencia neuronal en GPU: el pipeline descrito es NumPy + safetensors en CPU.
- Tamano en disco: checkpoint empaquetado `shared.npz` de 4,46 MB; archivo expandido `shared.safetensors` con 599.766.808 coeficientes numericos mas 14,19 MB de datos simbolicos (orden de magnitud de gigabytes, aunque el repo aparece como 0,0 GB en metadatos).
- Memoria principal: plausible en portatil de consumo con 8-16 GB de RAM; el autor verifico sobre un Mac de referencia.
- GPU recomendadas: no aplican; no hay kernels CUDA ni soporte de despliegue de inferencia neuronal.
- vLLM, llama.cpp, Ollama, TGI: no compatibles porque no es un transformer y no usa tokenizador estandar.
- Latencia y throughput: no disponibles.
- Dependencias exactas: NumPy 2.5.5 y safetensors 0.8.0; bibliotecas numericas distintas pueden afectar al redondeo.

## Comparativa con modelos similares

No hay modelos equivalentes publicados con la misma arquitectura hibrida simbolico-numerica. Comparativa orientativa con alternativas de proposito general:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code-Is-World-Shared-600M | 599,77 M coeficientes almacenados + 14,19 MB simbolicos | No disponible | BBH seleccionado 250/250; GSM8K 99/1.319; ARC-AGI 14/400 | Mixta (Apache-2.0 en codigo + ODbL/CC BY-SA/MIT/WTFPL en datos) | Hugging Face, 0 descargas |
| Transformers pequenos tipo Qwen2.5-0.5B | ~500 M | 32k (segun variante) | No disponible en esta busqueda | Apache-2.0 | Amplia |
| Modelos de razonamiento simbolico basados en reglas (p. ej. SMT o Prolog) | No aplica | No aplica | Depende del dominio | Varias | Amplia |

No se dispone de cifras comparables verificadas para modelos transformers del mismo orden en las mismas tareas, por lo que no se incluyen numeros que no aparezcan en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de generacion abierta y depende de codigo Python especializado y gramatica manual.
- Reconocimiento de entidades debil: el propio autor admite que confunde entidades y aplica formulas erroneas, y que no puede responder cuando la consulta cae fuera de su vocabulario.
- Cobertura de idiomas reducida: chino e ingles, con vocabulario restringido a las fuentes incorporadas.
- Prohibido cargarlo con `AutoModelForCausalLM`: no es un transformer estandar ni sigue el formato de checkpoints de transformers.
- Licencia mixta: el codigo es Apache-2.0, pero los datos de componentes tienen licencias distintas (ODbL 1.0 con obligacion de compartir derivados, CC BY-SA 3.0 con atribucion y share-alike, MIT, WTFPL). Para uso comercial debe revisarse `DATA-LICENSES.txt` archivo por archivo.
- Resultados de desarrollo no ciegos: las metricas publicadas provienen de evaluaciones locales informadas por diagnosticos publicos, sin claims de leaderboard.
- Reemplazabilidad nula respecto a LLM: no debe usarse como sustituto de un lenguaje en produccion; el propio autor lo desaconseja adicionalmente en la nota en chino.
- Sensibilidad al entorno numerico: distintas versiones de NumPy u otras bibliotecas pueden alterar el redondeo y, con ello, la coincidencia de salidas.
- Riesgo de alucinacion fuera del banco de asociaciones: al no generar texto libre, el modo de fallo es de omision o respuesta erronea a partir de recuperacion espuria, no de invencion generativa.
- Estados patentados o dependencias ocultas: el checkpoint ocupa 0,0 GB en el repositorio y no se enumeran archivos de codigo distintos de `restore.py` y `kernel.py` en la documentacion; conviene inspeccionar el repositorio antes de integrarlo.
- Cero descargas y cero likes en el momento de la consulta (2026-12-27), sin senal de mantenimiento ni de comunidad activa.

## Enlaces

- Hugging Face: https://huggingface.co/yunfengwang/Code-Is-World-Shared-600M
- Licencias de datos: https://huggingface.co/yunfengwang/Code-Is-World-Shared-600M/blob/main/DATA-LICENSES.txt
- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- mledoze/countries: https://github.com/mledoze/countries
- Bowserinator/Periodic-Table-JSON: https://github.com/Bowserinator/Periodic-Table-JSON
- modood/Administrative-divisions-of-China: https://github.com/modood/Administrative-divisions-of-China
- pwxcoo/chinese-xinhua: https://github.com/pwxcoo/chinese-xinhua
- OpenAI GSM8K: https://github.com/openai/grade-school-math
