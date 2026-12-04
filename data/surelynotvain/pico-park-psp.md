# SURELYNOTVAIN/pico-park-psp

## Resumen

PICO PARK PSP es un demake no oficial de PICO PARK: Classic Edition, el juego cooperativo de puzles de TECOPARK, portado a la Sony PlayStation Portable por el desarrollador surelynotvain. No se trata de un modelo de inteligencia artificial ni de un sistema de aprendizaje automatico: es homebrew para PSP escrito en C sobre el motor propio del autor, Vain's C Portable Engine 3.0 (VCPE 3.0), y se juega con dos jugadores compartiendo una sola consola. El repositorio de Hugging Face actua unicamente como punto de distribucion del binario y del codigo fuente.

El proyecto incluye las 22 fases de la edicion clasica (los 20 niveles, la fase de batalla y el puzle infinito), con los layouts originales para dos jugadores, y reproduce mecanicas del original como cajas que requieren ambos gatos, llaves, puertas, botones, puentes, ascensores, resortes, ventiladores, fantasmas, el balancin, las fases de pelota, breakout, cronometros y el semaforo. La version publicada es la playtest 0.11, declarada como trabajo en curso.

Es relevante para desarrolladores interesados en homebrew de PSP, en tecnicas de portabilidad sobre motores en C y en la preservacion de juegos cooperativos en hardware antiguo. Conviene subrayar que no es un modelo de lenguaje: no tiene parametros, contexto, cuantizacion ni licencia de pesos, por lo que las secciones tecnicas habituales de esta ficha se completan indicando "no disponible" cuando el dato no aplica o no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (videojuego homebrew en C sobre Vain's C Portable Engine 3.0) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; artefactos EBOOT.PBP, GAME.PAK y MUSIC.PAK |

Datos adicionales del artefacto: tamano del repositorio de 0,0 GB, cero descargas y cero likes en el momento de la consulta, creado el 4 de diciembre de 2026 y actualizado ese mismo dia. Requiere unos 17 MB libres en la memory stick.

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. El juego es un port en C puro construido sobre Vain's C Portable Engine 3.0, el mismo motor que el autor emplea en Helltaker PSP y Awaria PSP. Esta version utiliza los modulos 3.0 del motor (sistema, PAK de datos, mezclador de audio, graficos, fuentes y arnes de pruebas) y no las revisiones 3.4 o posteriores, de modo que carece de la pantalla de carga estandar de VCPE y de soporte para PSP-1000. El codigo fuente del motor acompania al juego en el directorio `engine/`.

La logica de los niveles se verifico contra el codigo del juego original, y los recursos (musica, efectos de sonido, graficos y fuente) proceden del original. El repositorio no incluye assets ni datos de juego, y el conversor que genera `GAME.PAK` y `MUSIC.PAK` a partir del juego de PC no se distribuye. La model card declara que se emplearon asistentes de codificacion con IA de forma intensiva durante el desarrollo.

## Capacidades

- Ejecucion de las 22 fases de PICO PARK: Classic Edition con los layouts originales para dos jugadores.
- Mecanicas portadas del original: cajas cooperativas, llaves, puertas, botones, puentes, ascensores, resortes, ventiladores, fantasmas, balancin, fases de pelota, breakout, cronometros y semaforo.
- Puzles de bloques que caen de los niveles 19 y 22, con modo infinito y mejor puntuacion.
- Seleccion de nivel con mejores tiempos guardados automaticamente en `SAVE.DAT`.
- Entrada en el XMB con arte propio, icono animado (una partida del nivel 2) y musica de fondo.
- Superposicion de rendimiento: mantener SELECT muestra la tasa de fotogramas y los tiempos de actualizacion y dibujado.
- Multijugador local para dos jugadores en una sola consola: jugador 1 con botones frontales, jugador 2 con la cruceta o el stick analogico.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues en el sentido de un modelo de IA.

## Casos de uso

- Pruebas de compatibilidad en hardware real: el autor solicita a quien lo ejecute en una PSP fisica que reporte modelo, custom firmware y las cifras de la superposicion SELECT en un nivel exigente (breakout, balancin o los puzles), lo que convierte el binario en una herramienta de validacion del motor VCPE 3.0.
- Emulacion en PPSSPP: todos los niveles se jugaron de principio a fin en el emulador, por lo que sirve como referencia de ejecucion correcta antes de probar en consola.
- Desarrollo de homebrew en C para PSP: el codigo de `engine/` documenta el uso de modulos de sistema, PAK, audio, graficos y fuentes, util para quien quiera reutilizar el motor en otros ports.
- Preservacion de un juego cooperativo de PC en plataforma portatil: permite jugar la edicion clasica en una PSP con dos mandos compartidos, sin necesidad de PC.
- Analisis de tecnicas de demake: la comparacion de la logica de niveles con el codigo original y la conversion de assets a PAK resultan de interes para estudios de portabilidad.
- Evaluacion de rendimiento en hardware limitado: la superposicion de metricas permite medir fotogramas por segundo y coste de actualizacion y dibujado en un dispositivo de la generacion de PSP.
- Docencia o talleres de programacion de videojuegos en C: el proyecto ilustra un motor portable con separacion de datos y logica, aunque el conversor de assets no se incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no ofrece cifras de rendimiento; unicamente indica que la superposicion SELECT muestra la tasa de fotogramas y los tiempos de actualizacion y dibujado en tiempo de ejecucion, y pide a los probadores que reporten esos numeros en consola real.

## Requisitos de hardware

- Plataforma objetivo: Sony PlayStation Portable con capacidad de ejecutar homebrew sin firma.
- Custom firmware: ARK-4, ARK-5 u otro compatible. El firmware oficial sin entorno homebrew no puede lanzarlo.
- Espacio libre: aproximadamente 17 MB en la memory stick (o en `ef0:/` en PSP Go).
- Modelos: PSP-2000, 3000 y Street deberian funcionar, sin probar en hardware real; PSP Go deberia funcionar, sin probar; PSP-1000 no soportada por VCPE 3.0.
- Alternativa de escritorio o movil: PPSSPP, donde todos los niveles se completaron.
- No aplican VRAM, GPU dedicadas, vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de IA.
- Latencia y throughput: no disponibles; dependen del hardware y pueden medirse con la superposicion SELECT.

## Comparativa con modelos similares

No disponible en el sentido de modelos de IA. Como referencia de proyectos de la misma categoria (ports homebrew sobre el mismo motor), se puede comparar con:

| Proyecto | Motor | Plataforma | Estado |
|---|---|---|---|
| PICO PARK PSP | VCPE 3.0 | PSP (PPSSPP verificado) | Playtest 0.11, sin probar en hardware real |
| Helltaker PSP | VCPE (misma familia) | PSP | No disponible en la informacion |
| Awaria PSP | VCPE (misma familia) | PSP | No disponible en la informacion |

No se dispone de datos de parametros, contexto ni rendimiento comparables, ya que ninguno de estos proyectos es un modelo de lenguaje.

## Limitaciones y advertencias

- Version en curso: playtest 0.11, no probada en una PSP real, solo en PPSSPP.
- El nivel 21 (fase de batalla) no se ha vuelto a verificar.
- Sin soporte para PSP-1000 en VCPE 3.0 y sin pantalla de carga estandar de VCPE.
- Proyecto fan no oficial, sin afiliacion ni respaldo de TECOPARK ni de Sony; todas las marcas, personajes, arte, musica y recursos pertenecen a sus titulares.
- La licencia no consta en la informacion disponible, lo que impide confirmar condiciones de uso comercial o de redistribucion.
- El codigo fuente no incluye assets ni datos de juego, y el conversor de `GAME.PAK` y `MUSIC.PAK` no se distribuye, lo que limita la reconstruccion completa desde el repositorio.
- Requiere custom firmware; no se ejecuta en firmware oficial.
- Al actualizar hay que conservar `SAVE.DAT` para no perder tiempos y progreso.
- El uso intensivo de asistentes de codificacion con IA durante el desarrollo se declara en la propia model card; conviene revisar el codigo antes de reutilizarlo en produccion.
- No es un modelo de IA: no procede evaluar sesgos, alucinacion, contexto o idioma en el sentido habitual de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SURELYNOTVAIN/pico-park-psp
- Helltaker PSP (mismo autor y familia de motor): https://github.com/surelynotvain/helltaker-psp
- Awaria PSP (mismo autor y familia de motor): https://github.com/surelynotvain/awaria-psp
- PICO PARK: Classic Edition en Steam: https://store.steampowered.com/app/461040/PICO_PARKClassic_Edition/
- Descarga directa del juego (playtest 0.11): `PICO-PARK-PSP.zip` en el repositorio de Hugging Face
