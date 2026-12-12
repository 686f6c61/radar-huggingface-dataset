# psiloceyeben/oracle7

## Resumen

Oracle7 12.0.2 es un compilador geometrico-simbolico modular publicado por el usuario psiloceyeben en Hugging Face. No contiene ningun modelo de lenguaje entrenado: segun su model card, funciona en CPU convencional sin GPU ni fase de entrenamiento, y cada respuesta que produce esta demostrada, citada o rechazada de forma explicita. El repositorio ocupa 13,4 GB, aunque ese peso corresponde a los datos y artefactos del sistema, no a pesos neuronales en el sentido habitual.

El sistema se presenta como una alternativa a los LLM para tres tareas concretas: conversacion, redaccion y construccion de software. La version 12.0.2 es una reparacion de 12.0.1 centrada en la resolucion de peticiones: preguntas formuladas como "por que el cielo es azul" o "como se forma un rayo" se enrutan ahora a la pagina de su sujeto correcto (12 de 12 aciertos frente a 3 de 12 en la version anterior). Incorpora ademas un satelite opcional, el Hybrid Game Engine Dev Preview, para construir mundos de juego a partir de recetas validadas.

Es relevante por su propuesta de verificabilidad radical: no hay alucinacion posible en el sentido clasico porque el sistema declina cuando no dispone de una fuente, y ofrece buscarla en Wikipedia contrastando dos fuentes. La contrapartida es que no es un modelo generativo conventional y no debe evaluarse con las metricas habituales de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Geometrico-simbolica modular (compilador), sin red neuronal |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | en |
| Licencia | other: CC-BY-NC-SA-4.0 para datos, Apache-2.0 para codigo |
| Formato de pesos | no disponible (repositorio de codigo y datos, 13,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un compilador geometrico-simbolico compuesto por partes componibles ("orbiters" en la terminologia del autor). No existe entrenamiento: el sistema crece anadiendo modulos, no reentrenando. Las partes declaradas incluyen un nucleo de conversacion, un motor de escritura que genera frases a partir de afirmaciones que el sistema sostiene (cada una citada y releida antes de emitirse), un planificador que trabaja hacia atras desde un objetivo, y un modulo de reparacion de codigo que itera hasta que pasan los tests del usuario.

El sistema incorpora un ciclo de auto-reflexion en el que propone cambios sobre si mismo que debe validar un juez externo, conservando la version anterior para revertir. La verificacion se apoya en conjuntos de pruebas congelados antes de escribir el codigo de cada version: el autor reporta 50 turnos de primer uso y 12 explicaciones formuladas como preguntas, medidos sobre 12.0.1 sin cambios y reejecutados sobre 12.0.2. El satelite Hybrid Game Engine (Node.js 20 o superior, licencia MIT) construye mundos a partir de recetas validadas con primitivas (caja, cilindro, esfera, cono, plano) y veinte materiales, con control de revisiones, previsualizacion antes de confirmar y deshacer.

## Capacidades

- Conversacion multi-turno con respuestas vinculadas a las palabras del usuario y marcadas como ofrecidas; el comando `/why` explica como se alcanzo cualquier respuesta.
- Respuesta con prueba, cita o rechazo explicito: cuando no dispone de una afirmacion, declina y ofrece buscarla.
- Busqueda en Wikipedia con contraste entre dos fuentes y persistencia de lo aprendido para usos posteriores.
- Redaccion de frases nuevas a partir de afirmaciones que sostiene, con cita y relectura previa; explicacion de temas en parrafos citados.
- Construccion de programas a partir de una descripcion en lenguaje natural: los compila, ejecuta y verifica.
- Planificacion hacia atras desde un objetivo declarado.
- Apertura de carpetas locales y conexion a servidores propios; reparacion de codigo hasta que pasan los tests del usuario; auditoria de servidores con las lineas que evidencian cada hallazgo.
- Gestion de proyectos: requisitos en lenguaje natural, tablas, paginas y vistas 3D, persistencia tras reinicio y consulta de estado ("where are we").
- Auto-reflexion con propuesta de cambios validados por un juez externo y capacidad de revertir.
- Integracion con IA externa (Claude Code, Codex, Cursor) a traves de la puerta del satelite de juegos, en modo lectura salvo autorizacion expresa, con registro de cada llamada.
- Interfaz de chat en terminal y en pagina web local (workbench en el puerto 8190).

## Casos de uso

- Asistencia documental verificable: el sistema responde solo con afirmaciones que puede citar y declina cuando no las tiene, lo que lo hace adecuado para entornos donde una respuesta inventada es peor que una ausencia de respuesta.
- Reparacion de codigo guiada por tests: se abre una carpeta, se describe el fallo en lenguaje natural ("la funcion add resta; corrigela y ejecuta los tests") y el sistema itera hasta que pasan las pruebas del usuario, sin modificar nada sin autorizacion.
- Auditoria de servidores: conecta a un servidor propio y produce hallazgos acompanados de las lineas concretas que los evidencian, lo que facilita la revision por parte de un operador humano.
- Construccion de prototipos de software desde una descripcion en prosa: el sistema compila, ejecuta y verifica el programa, lo que sirve para validar rapidamente requisitos antes de invertir en desarrollo.
- Creacion de mundos de juego en el satelite Hybrid Game Engine: recetas validadas con primitivas y materiales, previsualizacion antes de confirmar, control de revisiones y deshacer, con conexion de herramientas externas en modo lectura por defecto.
- Gestion de proyectos con estado persistente: los requisitos se convierten en elementos evaluados por lo que realmente se ejecuto, y la pregunta "where are we" se responde desde el registro, util para equipos que necesitan trazabilidad.
- Formacion y divulgacion con citas: explicaciones en parrafos citados a partir de paginas leidas, con contraste de dos fuentes, adecuado para materiales donde la atribucion es obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas internas de sus conjuntos congelados, que no son comparables con benchmarks estandar de LLM:

| Medicion | 12.0.1 | 12.0.2 |
|---|---|---|
| Explicaciones formuladas como preguntas (12 casos) | 3 de 12 correctas; 5 desde la pagina equivocada | 12 de 12 |
| Turnos de primer uso (50 escritos, 49 evaluables) | 31 de 49 completados | en `records/12/sw48_q65.json` |
| Pruebas del Hybrid Game Engine en instalacion limpia | no aplica | 53 tests, type check y build correctos |
| Comprobaciones en vivo a traves de la puerta del satelite | no aplica | 20 de 20 |

## Requisitos de hardware

- CPU convencional: el sistema declara funcionar sin GPU; no se especifican requisitos minimos de CPU ni de RAM.
- VRAM: no aplica, al no haber pesos neuronales que cargar.
- GPU recomendadas: ninguna; el sistema no las utiliza.
- GPU de consumo: no aplica.
- Espacio en disco: el repositorio ocupa 13,4 GB.
- Dependencias: `pip install -r requirements.txt` para el nucleo; Node.js 20 o superior para el satelite Hybrid Game Engine.
- Despliegue: ejecucion local mediante `python oracle7.py chat` (terminal) o `python oracle7.py --workbench 8190` (pagina web local en `http://127.0.0.1:8190`, workbench completo en `/full`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Oracle7 no es un modelo de lenguaje y no existen alternativas directamente comparables en la informacion proporcionada; los LLM de proposito general no comparten su enfoque de verificacion simbolica ni su ausencia de entrenamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con metricas de LLM (MMLU, HumanEval, GSM8K) ni esperarse de el generacion abierta al estilo de un transformer.
- Solo soporta ingles; no hay soporte declarado de otros idiomas.
- La licencia es mixta y restrictiva: CC-BY-NC-SA-4.0 para los datos, lo que prohibe el uso comercial de los datos, y Apache-2.0 para el codigo. Es imprescindible revisar `DATA_LICENSES.md` antes de cualquier uso en produccion.
- El satelite Hybrid Game Engine no incluye en esta preview: conversion de lenguaje natural directamente a cambios de mundo (no hay proveedor de lenguaje conectado; el agente compone recetas), controladores de gameplay, registro de colisiones y desplazamiento, ni multijugador.
- La integracion con IA externa opera en modo lectura salvo autorizacion expresa; conviene revisar el registro de llamadas en entornos sensibles.
- El sistema declina responder cuando no dispone de una afirmacion, lo que puede percibirse como una limitacion de cobertura frente a un LLM generativo.
- Las metricas reportadas por el autor son internas y no han sido verificadas de forma independiente; el repositorio registra cero descargas en el momento de la consulta.
- Riesgo de dependencia de fuentes externas (Wikipedia) para las busquedas y el contraste de fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/psiloceyeben/oracle7
- Licencias de datos: https://huggingface.co/psiloceyeben/oracle7/blob/main/DATA_LICENSES.md
- Repositorio del Hybrid Game Engine: https://github.com/psiloceyeben/oracle7-hybrid-game-engine
- Changelog 12.0.2: `CHANGELOG_1202.md` (en el repositorio)
- Changelog 12.0.1: `CHANGELOG_1201.md` (en el repositorio)
- Changelog 12.0: `CHANGELOG_12.md` (en el repositorio)
- Changelog 11.5: `CHANGELOG_115.md` (en el repositorio)
- Registros de evaluacion: `records/12` y `records/115` (en el repositorio)
- Aceptacion en vivo del satelite: `orbiters/hybrid-game-engine/ACCEPTANCE_LIVE.md` (en el repositorio)
