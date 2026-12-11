# rumezhak/microduck-tug-cup6-hc10-copy

## Resumen

`microduck-tug-cup6-hc10-copy` es una entrada de la competicion Tug of War de la MicroDuck Arena, un entorno de simulacion de robots MicroDuck organizado por Pollen Robotics. El modelo participa en la copa semanal numero 6, que cerro el 11 de diciembre de 2026. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto ONNX que define la politica de control de un MicroDuck simulado en un juego de tira y afloja (tug of war) contra otros MicroDuck.

El autor, `rumezhak`, declara explicitamente que no ha entrenado ni ajustado nada. La red de confrontacion directa (head-to-head) es la de `suraj-phanindra` (`tug-hc10-aifund`), copiada sin modificacion. La unica aportacion propia es la grabacion y ensamblaje de filas de rating: para cada una de las cinco semillas oficiales de evaluacion, se reproduce el combate de la entrada publica que mejor puntua en esa semilla, almacenando observaciones y acciones como filas de lookup. Es, por tanto, un artefacto de competicion con valor practico limitado fuera del entorno de la Arena.

La relevancia es acotada: sirve como ejemplo de ingenieria de competicion en un benchmark de robotica simulado y como caso de estudio de reutilizacion de artefactos ajenos con atribucion explicita. El autor advierte que no debe cargarse en un MicroDuck fisico y que la licencia del repositorio en su conjunto no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control de robot (politica de confrontacion directa), exportada a ONNX; sin detalles de capas disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible a nivel de repositorio; Apache-2.0 solo en las partes que la portan (`LICENSE-apache-2.0.txt`, `NOTICE`) |
| Formato de pesos | ONNX (libreria `microduck`) |

## Arquitectura y entrenamiento

El artefacto es una red de politica para el simulador de la MicroDuck Arena, empaquetada en ONNX y consumida por la libreria `microduck`. La red de confrontacion directa es `suraj-phanindra/microduck-tug-hc10-aifund` (revision `112cbf3daf8f`), copiada sin cambios. Sobre esa base, `rumezhak` anade filas de lookup (`L_obs`, `L_act`) que reproducen secuencias grabadas de combates ajenos para las cinco semillas oficiales de rating: semillas 1, 2 y 3 de `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` (revision `17e14cc22edc`) y semillas 4 y 5 de `GinDuck/microduck-tug-norris-t07` (revision `b7a1ce1769df`).

No hay entrenamiento, ajuste fino ni RLHF en este repositorio. Respecto a la entrada anterior del mismo autor (`tug-cup4-hc10-copy`), solo cambian `L_obs` y `L_act`; los operadores de grafo, los pesos del actor, `L_mask`, `L_tol` y el resto de tensores permanecen inalterados. El layout de lookup procede de `greecree/microduck-tug-of-war-tug-super-v8`. La metadata `modification_notice` del fichero conserva el texto anterior y anade el aviso de esta version, conforme a la seccion 4(b) de Apache-2.0.

## Capacidades

- Control de politica para un MicroDuck simulado en la tarea de tira y afloja dentro de la MicroDuck Arena.
- Reproduccion determinista de combates de rating para las cinco semillas oficiales en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Confrontacion directa contra otras entradas de la Arena mediante la red heredada de `suraj-phanindra`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni procesa texto.
- No tiene modo thinking, vision ni audio.
- No es un modelo de proposito general: su unica funcion es la simulacion en la Arena.

## Casos de uso

- Participacion en la copa semanal de la MicroDuck Arena: la entrada esta disenada para la copa numero 6 y se evalua con el runner oficial de la Arena, sembrando el sorteo de la copa con su rating.
- Estudio de ingenieria de competicion: sirve para analizar como se combinan artefactos ajenos (red de un autor, filas de rating de otros dos) para construir una entrada con atribucion explicita.
- Referencia de layout de lookup: el uso de `L_obs` y `L_act` sobre el esquema de `greecree` puede estudiarse como patron para reutilizar secuencias grabadas en entradas de Arena.
- Evaluacion comparativa de politicas en simulacion: permite medir tasas de victoria frente a un campo amplio de oponentes (15 entradas documentadas) con semillas aleatorias y lados alternados.
- Docencia sobre reproducibilidad en simulacion: el autor documenta que las repeticiones son deterministas en x86-64 con las versiones fijadas, lo que permite reproducir resultados en ese entorno.
- Analisis de licencias y atribucion en artefactos derivados: el repositorio incluye un apartado detallado sobre que partes portan Apache-2.0 y cuales no, util como caso practico de cumplimiento en modelos compuestos.
- Prueba de integracion del runner `microduck-arena` 0.7.0: sirve para validar el pipeline de evaluacion con ONNX y MuJoCo en maquinas x86-64.

## Benchmarks y rendimiento

El autor publica tasas de victoria medidas con el runner oficial de la Arena (microduck-arena 0.7.0), lados alternados, semillas aleatorias y 200 combates por oponente, sobre el campo de la copa numero 6 tal como estaba el 2026-12-11. La tasa corresponde a la red `tug-hc10-aifund`.

| Oponente | Tasa de victoria |
|---|---|
| jrubiosainz `tug-cup5-g20p2-6d2f13e2` | 31.5 % |
| GinDuck `Tug Norris` (2026-12-04) | 48.0 % |
| suraj-phanindra `tug-hc10-aifund` (la red original) | 47.5 % |
| DenRakEiw `songkran-duck-tug13` | 8.2 % |
| greecree `tug-super-v11` | 70.5 % |
| azukiq `titan-v3` | 79.2 % |
| SSH111111 `tug-p12` | 82.5 % |
| HlibPlakhtii `quicksilver-tug-rating-nov18-v2` | 98.5 % |
| littlebeanhp `tug-tab-v1` | 98.5 % |
| djduecaster `dfreq-tug-specialist` | 98.8 % |
| nootxlm `tug-entry-3` | 100.0 % |
| lphatnguyen `tug-of-war-v2` | 100.0 % |
| Unique007 `tug-dat-v4` | 100.0 % |
| a1rb4Ck `tug` | 100.0 % |
| jaippolito `getting-duckie-wit-it` | 100.0 % |

Rating declarado: 168.9818 cm de media, con valores por semilla de 169.045, 169.095, 168.756, 169.462 y 168.550 cm en las semillas 1 a 5. El autor advierte que la media supera en unas pocas cienmilesimas de centimetro la de cada entrada fuente y que ese margen es un artefacto de mezclar combates de dos autores, no una medida de la calidad de traccion del duck.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es ONNX y se ejecuta en CPU en el entorno documentado por el autor.
- GPU recomendadas: no aplica; la medicion se realizo en una maquina x86-64 con el runner de la Arena.
- Compatibilidad con GPU de consumo: no documentada; el flujo oficial es CPU con onnxruntime.
- Opciones de despliegue: `microduck-arena` 0.7.0 con MuJoCo, onnxruntime y numpy en versiones fijadas; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles; el autor solo reporta 200 combates por oponente en su maquina x86-64 sin cifras de tiempo.
- Reproducibilidad: determinista en x86-64 con las versiones fijadas; el redondeo de otra CPU podria romper una repeticion.

## Comparativa con modelos similares

| Modelo | Tipo | Rating / tasa | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-tug-cup6-hc10-copy` (este) | Entrada de Arena (ONNX) | 168.9818 cm; 47.5 % vs red original | No declarada a nivel de repo | Publico en HF |
| `suraj-phanindra/microduck-tug-hc10-aifund` | Red de politica (ONNX) | Base de este artefacto | No declarada | Publico en HF |
| `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` | Entrada de Arena (ONNX) | 31.5 % de victoria de este modelo frente a ella | No declarada en su card; porta NOTICE y ficheros de licencia Apache-2.0 | Publico en HF |
| `GinDuck/microduck-tug-norris-t07` | Entrada de Arena (ONNX) | 48.0 % de victoria de este modelo frente a ella | No declarada en su card; sin fichero de licencia | Publico en HF |
| `DenRakEiw/songkran-duck-tug13` | Entrada de Arena (ONNX) | 8.2 % de victoria de este modelo frente a ella | no disponible | Publico en HF |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso fuera de la simulacion de la Arena carece de sentido.
- No debe cargarse en un MicroDuck fisico; el autor lo restringe explicitamente a simulacion.
- La red de confrontacion directa no es obra del autor; es una copia sin cambios de `suraj-phanindra/microduck-tug-hc10-aifund`.
- Las filas de rating son combates grabados de `jrubiosainz` y `GinDuck`; el rating no mide la calidad de traccion de este artefacto.
- El autor no solicito permiso a `jrubiosainz`, `GinDuck` ni `suraj-phanindra`; se compromete a retirar la entrada si alguno objeta.
- La licencia del repositorio en su conjunto no esta declarada; Apache-2.0 solo cubre las partes que la portan.
- La reproducibilidad depende de x86-64 con versiones fijadas de MuJoCo, onnxruntime y numpy; otra CPU podria romper las repeticiones.
- Si el autor de la red original reemplaza su entrada, esta copia no se actualiza.
- Riesgo de alucinacion: no aplica (no genera lenguaje).
- Sesgos conocidos: no documentados; el artefacto hereda el comportamiento de la red original sin analisis de sesgo.
- Restricciones de uso comercial: no disponibles; la ausencia de licencia clara impide asumir permisos de redistribucion o uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup6-hc10-copy
- Entrada anterior del autor: https://huggingface.co/rumezhak/microduck-tug-cup4-hc10-copy
- Red original: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Fuente de las semillas 1-3: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Fuente de las semillas 4-5: https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Layout de lookup: https://huggingface.co/greecree/microduck-tug-of-war-tug-super-v8
- MicroDuck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
