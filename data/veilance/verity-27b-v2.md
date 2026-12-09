# Veilance/Verity-27B-v2

## Resumen

Verity-27B-v2 es un adaptador LoRA/PEFT desarrollado por Veilance (Revix Technologies, Inc.) sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es comparar el comportamiento observado en el navegador (telemetria de peticiones, almacenamiento, senales de fingerprinting) con el texto de una politica de privacidad suministrada, y producir un informe estructurado en JSON con hallazgos, evidencia de soporte y limitaciones. El modelo no navega por si mismo ni inspecciona trafico de red: recibe como entrada un paquete de evidencia preparado por la aplicacion anfitriona y devuelve un analisis.

La relevancia del modelo reside en su enfoque de separacion de fuentes: distingue lo que la politica declara, lo que se observo durante una visita y lo que la evidencia disponible permite sostener. Esto lo orienta a tareas de investigacion y auditoria de privacidad, no a clasificacion generica. El adaptador se distribuye junto al modelo base de 27B parametros y esta especializado en salida estructurada JSON con categorias de comparacion predefinidas.

El modelo solo declara soporte para ingles y su licencia es Apache 2.0. El repositorio del adaptador ocupa aproximadamente 1.0 GB, coherente con un conjunto de pesos LoRA sobre un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA/PEFT |
| Parametros totales | 27B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/PEFT cargado junto al modelo base Qwen/Qwen3.8-27B, un transformer de 27B parametros. La libreria declarada es `peft` y la relacion con el modelo base es `adapter`. No se especifica en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la especializacion en salida estructurada: el adaptador produce informes JSON con hallazgos, evidencia, recuentos y confianza, y opera sobre un esquema de categorias de comparacion definido (Matched, Partially matched, Policy only, Observed only, Possible contradiction, Indeterminate). El modelo esta disenado para trabajar con dos fuentes de evidencia: observaciones de navegador acotadas en el tiempo y material de politica recuperado. La recoleccion de telemetria, la recuperacion de politicas y la preparacion de la entrada corresponden a la aplicacion anfitriona, no al modelo.

## Capacidades

- Analisis de privacidad: compara el texto de una politica de privacidad con telemetria observada de navegador.
- Generacion de informes estructurados en JSON con hallazgos, evidencia de soporte, recuentos y nivel de confianza.
- Comparacion de practicas declaradas frente a comportamiento observado en categorias como peticiones de primera y tercera parte, hosts de terceros y clasificaciones de trackers.
- Analisis de operaciones de almacenamiento: cookies, localStorage, sessionStorage, IndexedDB y cache.
- Deteccion de senales de fingerprinting: canvas, WebGL, audio, propiedades del navigator, informacion de pantalla y otras senales relacionadas.
- Analisis de WebRTC, permisos, service workers y contexto de pagina o navegacion.
- Clasificacion de hallazgos en seis categorias de comparacion con interpretacion definida.
- Salida con etiquetas think (mencionadas en la model card como parte del formato de razonamiento del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles como capacidad declarada; el modelo esta orientado a una tarea de analisis unica.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Auditoria de politicas de privacidad: un investigador introduce la telemetria de una visita y el texto de la politica aplicable, y el modelo devuelve un informe JSON que senala practicas no declaradas o posibles contradicciones. Es adecuado porque separa explicitamente lo declarado de lo observado.
- Revision de cumplimiento en productos de navegador: integrado en una extension o navegador con recoleccion de senales, el adaptador puede generar informes por dominio que ayuden a los usuarios a entender que datos se recogen frente a lo que la politica afirma.
- Investigacion academica sobre transparencia: el modelo permite procesar de forma estandarizada pares de telemetria y politica, produciendo salidas JSON comparables entre sitios para estudios de privacidad a escala.
- Analisis de fingerprinting: con telemetria de senales de canvas, WebGL, audio y navigator, el modelo puede identificar si la politica describe practicas de fingerprinting y si se observaron senales coherentes o no declaradas.
- Deteccion de trackers no divulgados: a partir de la lista de hosts de terceros y clasificaciones de trackers, el modelo compara con las divulgaciones de la politica y marca comportamientos observados sin divulgacion suficientemente relevante.
- Generacion de evidencia para revision humana: el informe JSON con evidencia de soporte y limitaciones sirve como material de partida para analistas que necesitan revisar casos de posible contradiccion antes de emitir conclusiones.
- Integracion en pipelines de analisis automatizado: la salida estructurada permite alimentar dashboards o sistemas de alerta que agreguen hallazgos por dominio, siempre que la aplicacion anfitriona prepare la entrada y gestione la recuperacion de politicas.

## Benchmarks y rendimiento

La model card reporta una comprobacion de precision sobre un unico caso: una visita de 3 segundos a `virustotal.com` con la politica Google SecOps Privacy Notice como material de politica.

| Metrica | Resultado | Puntuacion | Que se comprobo |
|---|---|---|---|
| Valores de telemetria citados correctamente | 9 / 9 | 100% | Los nueve valores de telemetria citados en el informe coincidieron con la entrada de prueba. |
| Hallazgos fundamentados en la entrada | 4 / 4 | 100% | Los cuatro hallazgos reportados estaban soportados por los datos de entrada. |
| Cobertura de eventos de senal | 76 / 79 eventos | 96.2% | Se contaron 76 de 79 eventos de senal observados como capturados correctamente. |

Estos resultados describen una unica comparacion de informe y miden fidelidad numerica, fundamentacion en la entrada y cobertura de eventos; no establecen precision entre sitios web ni validan independientemente cada etiqueta de comparacion. Las tres puntuaciones usan denominadores distintos y deben reportarse por separado. Las reglas de conteo de eventos y el procedimiento completo de puntuacion no se suministraron con el resumen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo base de 27B, los requisitos son los del modelo base mas el adaptador; no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el adaptador se carga junto al modelo base mediante la libreria PEFT de Hugging Face. No se especifican otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un adaptador especializado en analisis de privacidad sobre un modelo base concreto, y no se han facilitado alternativas de la misma categoria ni datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verity-27B-v2 | 27B (base) + adaptador LoRA | no disponible | Benchmarks de un unico caso (ver seccion) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El benchmark reportado cubre un unico caso (una visita de 3 segundos a un sitio concreto) y no establece precision entre sitios web ni valida cada etiqueta de comparacion.
- La fundamentacion de un hallazgo significa que tiene soporte en la entrada, no que toda inferencia sea necesariamente correcta.
- La ausencia de divulgacion en la politica no establece por si sola una contradiccion; una practica no observada en una visita puede ocurrir en otras condiciones.
- El modelo no navega por si mismo ni inspecciona trafico de red; depende de que la aplicacion anfitriona prepare la telemetria y recupere la politica.
- Las categorias de comparacion son conceptuales; la integracion debe usar las claves exactas del esquema desplegado.
- Solo se declara soporte para ingles, lo que limita el analisis de politicas en otros idiomas.
- No se especifican sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia es Apache 2.0, lo que permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El adaptador requiere el modelo base Qwen/Qwen3.8-27B para funcionar; el repositorio de 1.0 GB no es autonomo.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura de casos y la robustez fuera del dominio de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veilance/Verity-27B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Veilance: https://veilance.org
