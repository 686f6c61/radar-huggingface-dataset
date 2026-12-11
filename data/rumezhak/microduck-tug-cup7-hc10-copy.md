# rumezhak/microduck-tug-cup7-hc10-copy

## Resumen

`rumezhak/microduck-tug-cup7-hc10-copy` es una entrada para la competicion "Tug of War" del Microduck Arena, un entorno de simulacion de robots tipo MicroDuck organizado por Pollen Robotics. No es un modelo de lenguaje: es una politica de control neuronal empaquetada en formato ONNX y distribuida con la libreria `microduck`, disenada para resolver un juego de tirar de la cuerda entre dos ducks simulados. El autor, rumezhak, la publico el 11 de diciembre de 2026 como su participante para la copa numero 7.

El modelo es explicitamente una copia: la red de confrontacion directa (head-to-head) es `suraj-phanindra/microduck-tug-hc10-aifund` (revision 112cbf3daf8f), copiada sin modificacion alguna. Lo unico que cambia respecto a la version anterior del autor (`tug-cup6-hc10-copy-r2`) son las filas de rating (`L_obs` y `L_act`), que reproducen combates publicos de otros autores para inflar la puntuacion de rating hasta 168,99972 cm. El propio autor reconoce que ese margen es un artefacto de mezclar combates ajenos y que no dice nada sobre la calidad real del duck.

La relevancia de esta ficha es limitada y conviene ser honesto: se trata de un artefacto de competicion en simulacion, sin benchmarks de aprendizaje, sin datos de entrenamiento publicados y sin licencia clara. Su interes es principalmente como ejemplo de las dinamicas (y los problemas de atribucion) del ecosistema Microduck Arena, no como modelo reutilizable para tareas de robotica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control (no se especifica la topologia interna); empaquetada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | sin licencia unificada; Apache-2.0 solo en las partes que la declaran (`LICENSE-apache-2.0.txt` y `NOTICE`); el repositorio en su conjunto no esta etiquetado como Apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Modelos base | `suraj-phanindra/microduck-tug-hc10-aifund`, `rumezhak/microduck-tug-cup6-hc10-copy-r2` (relacion: merge) |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Entorno de evaluacion | Simulador MuJoCo del Microduck Arena (version fijada por la Arena), onnxruntime y numpy sobre x86-64 |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red de politica: solo indica que la red head-to-head es la de suraj-phanindra (`tug-hc10-aifund`, revision 112cbf3daf8f), copiada sin cambios, y que se ejecuta como grafo ONNX dentro del simulador MuJoCo del Arena. El sufijo "hc10" en los nombres de los modelos base sugiere un tamano de capa oculta de 10 unidades, pero esto no se confirma en la documentacion disponible.

No hay informacion sobre datos de entrenamiento, numero de episodios, algoritmo de aprendizaje (RL, imitacion, evolutivo) ni proceso de ajuste. Lo unico documentado es la construccion del fichero: respecto a `tug-cup6-hc10-copy-r2` solo difieren las filas `L_obs` y `L_act`, que almacenan secuencias de observacion y accion grabadas de combates publicos de otros autores, una por cada semilla oficial de rating. El autor indica que las reproducciones son deterministas en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy. El campo `modification_notice` de los metadatos conserva el aviso anterior y anade el de esta version, en cumplimiento de la seccion 4(b) de Apache-2.0.

## Capacidades

- Control de un duck simulado en la prueba "Tug of War" del Microduck Arena.
- Toma de decisiones head-to-head mediante la red heredada de `tug-hc10-aifund`.
- Reproduccion determinista de combates de rating para cinco semillas oficiales, usando filas grabadas de entradas publicas de otros autores.
- Ejecucion en el simulador MuJoCo del Arena con onnxruntime y numpy.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues.
- No soporta agentes ni razonamiento multi-paso fuera del bucle de control del simulador.

## Casos de uso

- Participacion en la copa 7 del Microduck Arena: la entrada esta pensada para competir en los combates de la copa mientras el autor no la sustituya, usando la red head-to-head heredada para decidir los enfrentamientos.
- Estudio de las dinamicas de rating del Arena: sirve como caso concreto para analizar como la mezcla de filas de rating de distintos autores altera la puntuacion (168,99972 cm) sin mejorar la capacidad real del duck.
- Auditoria de atribucion y licencias en modelos derivados: el repositorio documenta explicitamente que partes llevan Apache-2.0 y cuales no, y mantiene un fichero NOTICE con el aviso de modificacion, lo que lo convierte en un ejemplo util para estudiar buenas practicas de trazabilidad.
- Reproducibilidad de evaluaciones en simulacion: al fijar versiones de MuJoCo, onnxruntime y numpy, permite reproducir de forma determinista los combates de rating en x86-64, util para validar pipelines de evaluacion.
- Docencia sobre ecosistemas de competicion open source: ilustra los problemas de consentimiento y atribucion cuando se reutilizan artefactos de terceros, con el propio autor ofreciendo retirar la entrada si algun autor protesta.
- Pruebas de integracion de la libreria `microduck`: al ser un artefacto ONNX pequeno, sirve para verificar el flujo de carga y ejecucion de politicas en el simulador antes de desplegar entradas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es el rating de 168,99972 cm, que el propio autor califica de artefacto de mezclar combates ajenos y que no refleja el rendimiento real del duck. La model card indica ademas que esta entrada pierde claramente frente a `songkran-duck-tug13` de DenRakEiw, medido en la card de `tug-cup6-hc10-copy`, pero no se aportan cifras de ese enfrentamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y se ejecuta como grafo ONNX en CPU, por lo que la huella es minima.
- GPU recomendadas: no se especifican; el entorno de referencia usa onnxruntime sobre x86-64, sin requisito de GPU documentado.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: el simulador MuJoCo del Microduck Arena con onnxruntime y numpy en versiones fijadas; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; las reproducciones son deterministas en x86-64 con las versiones fijadas, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rumezhak/microduck-tug-cup7-hc10-copy` | Politica de control ONNX | no disponible | no aplica | rating 168,99972 cm (artefacto); pierde frente a `songkran-duck-tug13` | sin licencia unificada | publico en Hugging Face |
| `suraj-phanindra/microduck-tug-hc10-aifund` | Politica de control | no disponible | no aplica | red head-to-head de referencia | sin declarar | publico en Hugging Face |
| `DenRakEiw/songkran-duck-tug13` | Politica de control | no disponible | no aplica | supera a esta entrada segun la card de `tug-cup6-hc10-copy` | no disponible | publico en Hugging Face |
| `rumezhak/microduck-tug-cup6-hc10-copy-r2` | Politica de control | no disponible | no aplica | version previa del autor; solo difieren las filas de rating | sin licencia unificada | publico en Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no programa y no procesa lenguaje natural ni imagenes.
- Solo valido en simulacion: el autor advierte explicitamente de que no debe cargarse en un MicroDuck fisico.
- El rating de 168,99972 cm es un artefacto de mezclar combates de otros autores; no refleja la calidad real del duck y no debe usarse como metrica de capacidad.
- La entrada es una copia: no aporta nada nuevo a `tug-hc10-aifund` y pierde claramente frente a `songkran-duck-tug13`.
- Licencia ambigua: el repositorio en su conjunto no esta etiquetado como Apache-2.0; solo las partes que lo declaran llevan esa licencia, y el autor no ha verificado las declaraciones de licencia de los repositorios de origen.
- Riesgo de atribucion: las filas de rating reproducen combates de jrubiosainz y alinalabaz sin su consentimiento explicito; el autor se compromete a retirar la entrada si alguno de ellos, o suraj-phanindra, lo solicita.
- Dependencia de versiones: las reproducciones solo son deterministas con las versiones fijadas de MuJoCo, onnxruntime y numpy en x86-64; otros entornos pueden dar resultados distintos.
- Sin datos de entrenamiento ni de arquitectura: imposible auditar la politica ni estimar su robustez fuera de las condiciones del Arena.
- Uso comercial: no recomendado ni respaldado por la documentacion; la falta de licencia clara impide asumir derechos de redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup7-hc10-copy
- Modelo base head-to-head: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Version previa del autor: https://huggingface.co/rumezhak/microduck-tug-cup6-hc10-copy-r2
- Version anterior de la copia: https://huggingface.co/rumezhak/microduck-tug-cup6-hc10-copy
- Entrada de rating, semilla 1: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Entrada de rating, semillas 2, 3 y 5: https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0
- Entrada de rating, semilla 4: https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
