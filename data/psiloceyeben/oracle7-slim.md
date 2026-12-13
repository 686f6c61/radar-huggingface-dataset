# psiloceyeben/oracle7-slim

## Resumen

Oracle7-slim 12.0.2 es un compilador geometrico-simbolico modular desarrollado por el usuario independiente psiloceyeben. A diferencia de los modelos de lenguaje convencionales, no contiene una red neuronal entrenada: se compone de partes deterministas que ejecutan sobre CPU convencional, sin GPU y sin entrenamiento. Cada respuesta que produce el sistema esta demostrada, citada o declinada de forma explicita, lo que lo situa en la categoria de sistemas verificables frente a los modelos generativos.

La version 12.0.2 se centra en reparar fallos detectados mediante recorridos de uso real: cincuenta turnos de primer uso y doce explicaciones formuladas como preguntas. Segun la model card, en 12.0.1 solo 3 de 12 explicaciones se leian de la pagina correcta, mientras que en 12.0.2 se alcanzan 12 de 12. El sistema incorpora ademas un motor de juego hibrido opcional (Dev Preview) con recetas validadas y control de revisiones.

El repositorio ocupa 5,9 GB y se distribuye con doble licencia: CC-BY-SA-4.0 para los datos y Apache-2.0 para el codigo. Esta orientado exclusivamente al idioma ingles y su pipeline declarado en Hugging Face es question-answering, aunque sus capacidades declaradas abarcan conversacion, escritura y construccion de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geometrico-simbolica modular (sin modelo de lenguaje, sin red neuronal entrenada) |
| Parametros totales | no disponible (no aplica: no hay pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-sa-4.0-data-apache-2.0-code (datos CC-BY-SA-4.0, codigo Apache-2.0) |
| Formato de pesos | no disponible (el sistema se distribuye como codigo Python y partes declarativas) |

## Arquitectura y entrenamiento

Oracle7 no emplea un transformer, MoE ni SSM. Su arquitectura es un compilador geometrico-simbolico compuesto por partes combinables que se ejecutan de forma determinista sobre CPU. No existe fase de entrenamiento: el sistema crece anadiendo partes nuevas, nunca reentrenando. Cada respuesta se genera a partir de afirmaciones que el sistema puede verificar, citar desde fuentes (por ejemplo, Wikipedia, con contraste entre dos fuentes) o declinar cuando no dispone de la informacion.

La version 12.0 introduce un unico punto de entrada conversacional (terminal o pagina web limpia) que unifica conversacion, escritura y construccion de software. Incluye un ciclo de reflexion sobre su propio trabajo en el que propone cambios que debe validar un juez externo, conservando la version anterior para revertir. El motor de juego hibrido opcional trabaja con recetas validadas (cajas, cilindros, esferas, conos, planos y veinte materiales), previsualizacion de cambios, control de revisiones y deshacer. No hay datos sobre numero de tokens de entrenamiento ni composicion de dataset porque no existe entrenamiento.

## Capacidades

- Generacion de respuestas fundamentadas: cada afirmacion se demuestra, se cita o se declina; no hay generacion libre sin respaldo.
- Conversacion multi-turno con respuestas vinculadas a las palabras del usuario y marcadas como ofrecidas; el comando `/why` explica como se alcanzo cada respuesta.
- Busqueda y contraste de fuentes: ofrece consultar informacion, lee Wikipedia, contrasta dos fuentes y conserva lo aprendido para futuras consultas.
- Escritura de frases nuevas a partir de afirmaciones verificadas, con cita y relectura antes de emitirlas; explicacion de temas en parrafos citados.
- Construccion de software: describe un programa en lenguaje natural, lo construye, lo ejecuta y lo verifica; planificacion de objetivos en pasos hacia atras.
- Reparacion de codigo: abre una carpeta o conecta a un servidor, corrige codigo hasta que pasan las pruebas del usuario y audita servidores mostrando las lineas de cada hallazgo, sin cambiar nada sin autorizacion.
- Gestion de proyectos: convierte un proyecto descrito en lenguaje natural en requisitos, cada uno juzgado por lo que realmente se ejecuto; sobrevive a reinicios y responde "where are we?" desde el registro.
- Autoevaluacion: reflexiona sobre su propio trabajo y propone cambios que un juez externo debe aprobar.
- Motor de juego hibrido (opcional): construccion de mundos 3D con recetas validadas, previsualizacion, confirmacion, control de revisiones y deshacer; conexion de IA externa (Claude Code, Codex, Cursor) mediante una puerta con registro de cada llamada.
- Sin soporte de vision, audio ni tool calling generico en el sentido de los LLM; las capacidades de integracion se limitan a las herramientas descritas.

## Casos de uso

- Atencion al cliente con respuestas verificables: el sistema responde solo cuando puede citar una fuente y declina cuando no, lo que reduce el riesgo de informacion inventada en entornos donde la exactitud es critica.
- Asistencia a desarrolladores en reparacion de codigo: se abre la carpeta del proyecto, se describe el fallo en lenguaje natural y el sistema corrige y ejecuta las pruebas hasta que pasan, mostrando que cambios se aplicaron.
- Auditoria de servidores: conexion a un servidor para revisar configuracion y mostrar las lineas exactas de cada hallazgo, sin modificar nada sin autorizacion previa, adecuado para revisiones de seguridad internas.
- Generacion de documentacion explicativa: solicitar una explicacion de un tema en un numero concreto de frases y parrafos, con cada afirmacion citada y releida antes de emitirse, util para material formativo con trazabilidad.
- Prototipado de mundos 3D: uso del motor de juego hibrido para construir escenas a partir de recetas validadas, con previsualizacion y control de revisiones, orientado a diseno de niveles o pruebas de concepto.
- Investigacion asistida con contraste de fuentes: el sistema consulta Wikipedia, compara dos fuentes y conserva el resultado con su procedencia, apropiado para verificacion de datos en flujos de investigacion.
- Planificacion de proyectos con requisitos verificables: convertir una descripcion en lenguaje natural en requisitos, ejecutar cada uno y responder al estado del proyecto desde el registro, util para equipos que necesitan trazabilidad.
- Despliegue en entornos sin GPU: al ejecutarse en CPU convencional, puede integrarse en servidores modestos o entornos air-gapped donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas internas de su propia evaluacion: en el conjunto de cincuenta turnos de primer uso, 12.0.1 completo 31 de 49 y 12.0.2 se registra en `records/12/sw48_q65.json`; en el conjunto de doce explicaciones formuladas como preguntas, 12.0.1 acerto 3 de 12 y 12.0.2 alcanza 12 de 12. El motor de juego hibrido supero 20 de 20 comprobaciones en vivo y sus 53 pruebas, verificacion de tipos y build en una instalacion limpia.

## Requisitos de hardware

- CPU convencional: el sistema declara ejecucion exclusiva en CPU, sin GPU y sin entrenamiento.
- VRAM: no aplica; no requiere memoria de GPU.
- GPU recomendadas: ninguna; no se soporta aceleracion por GPU segun la model card.
- GPU de consumo: no aplica.
- Almacenamiento: el repositorio ocupa 5,9 GB.
- Dependencias: Python con `requirements.txt`; el motor de juego hibrido requiere Node.js 20 o superior.
- Opciones de despliegue: ejecucion local mediante `python oracle7.py chat` (terminal) o `python oracle7.py --workbench 8190` (pagina web en `http://127.0.0.1:8190`, workbench completo en `/full`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oracle7-slim 12.0.2 | no aplica (sin red neuronal) | no disponible | geometrico-simbolico verificable, CPU | CC-BY-SA-4.0 datos / Apache-2.0 codigo | Hugging Face, 0 descargas, 1 like |
| Modelos LLM pequenos (categoria generica) | miles de millones | variable | generativo neuronal, GPU | variable | amplia |
| Sistemas expertos clasicos | no aplica | no disponible | reglas simbolicas | variable | limitada |
| Motores de juego con scripting | no aplica | no disponible | simulacion determinista | variable | amplia |

La comparativa directa con modelos de lenguaje no es homogenea: oracle7-slim no comparte la categoria de los LLM generativos, por lo que la comparacion se limita a enfoques simbolicos y deterministas. No se dispone de datos de rendimiento comparables con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No es un modelo de lenguaje: no genera texto libre sin respaldo y declina cuando no puede verificar, lo que limita su uso en tareas creativas o abiertas.
- Sin datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K); las metricas disponibles son internas y de autoevaluacion.
- Proyecto de autor independiente con 0 descargas y 1 like en Hugging Face; madurez y soporte comunitario limitados.
- Doble licencia: los datos estan bajo CC-BY-SA-4.0 (con obligaciones de compartir igual) y el codigo bajo Apache-2.0; es necesario revisar `DATA_LICENSES.md` antes de uso comercial.
- El motor de juego hibrido es una Dev Preview opcional con funcionalidades ausentes: no hay lenguaje natural directo a cambios de mundo, ni controladores de gameplay, ni colisiones, ni multijugador.
- Riesgo de alucinacion reducido por diseno (declina cuando no sabe), pero la calidad depende de las fuentes consultadas y del contraste entre ellas.
- El sistema crece anadiendo partes, no reentrenando; su cobertura esta acotada a las partes y fuentes disponibles.
- No se dispone de informacion sobre sesgos, latencia, throughput ni limites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/psiloceyeben/oracle7-slim
- Licencias de datos: https://huggingface.co/psiloceyeben/oracle7-slim/blob/main/DATA_LICENSES.md
- Repositorio del motor de juego hibrido: https://github.com/psiloceyeben/oracle7-hybrid-game-engine
