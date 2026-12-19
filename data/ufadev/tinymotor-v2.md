# ufadev/TinyMotor-v2

## Resumen

TinyMotor v2 es un componente de seguimiento de puntos sobre interfaces graficas (GUI point tracking) publicado por el usuario ufadev en Hugging Face. No es un modelo de lenguaje ni un sistema de vision general: es un modulo especializado que, dado un punto de pixel previamente seleccionado en una captura de pantalla, estima su nueva posicion en capturas posteriores. Se distribuye como dos pequenas redes neuronales cuyos pesos estan en formato NumPy (rank.npz y visibility.npz), con un total de 6.596 bytes de pesos, y utiliza OpenCV para calcular las caracteristicas de template matching.

El modelo resuelve un problema concreto en pipelines de automatizacion de GUI: mantener la referencia de un control (boton, enlace, campo) entre frames consecutivos sin necesidad de volver a ejecutar un modelo de grounding completo en cada frame. Segun la model card, el update mediano es de 1,99 ms en CPU (Apple M1 Pro), excluyendo la captura de pantalla, el grounding inicial y el envio del clic. En el benchmark Click Grid reportado, combinado con Dexter-1-0.8B como modelo de grounding, pasa de 309/311 hits en 60 segundos a 3.180/3.180, con un intervalo mediano entre hits de 16,67 ms frente a 148,81 ms.

Su relevancia actual es acotada pero clara: demuestra que un tracker de GUI de menos de 7 KB puede acelerar de forma sustancial un agente de interfaz cuando se usa como capa de seguimiento entre predicciones de un modelo de grounding, a costa de una dependencia de NumPy y OpenCV y de un alcance funcional muy limitado (no interpreta instrucciones ni decide que control pulsar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales pequenas con pesos en NumPy: similarity ranker (v2, rank.npz) y visibility classifier (v2.1, visibility.npz); features de template matching calculadas con OpenCV |
| Parametros totales | No disponible en numero de parametros; el tamano total de pesos es de 6.596 bytes (rank.npz: 2.306 bytes; visibility.npz: 4.290 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; opera sobre pares de frames RGB del mismo tamano, con al menos 64 pixeles en cada dimension |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen directamente en formato NumPy |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | NumPy (.npz) |

## Arquitectura y entrenamiento

TinyMotor v2 combina dos componentes: un ranker de similitud (version v2, rank.npz) y un clasificador de visibilidad (version v2.1, visibility.npz). Ambos son redes neuronales pequenas con pesos almacenados en ficheros NumPy. El calculo de caracteristicas de template matching se delega en OpenCV, de modo que el modelo no implementa extraccion de features desde cero. La API expuesta (clase Tracker con metodos begin y update) devuelve estado, punto, confianza y escala, y permite un modo opcional jump=True con busqueda global para tableros pequenos con movimiento discontinuo.

Segun la model card, el ranker se entreno con ejemplos sinteticos de emparejamiento y la red de visibilidad aprende de pares de parches positivos y negativos sobre interfaces renderizadas. Las pruebas de busqueda local aproximan escalas entre 0,8 y 1,2. No se especifican el numero de tokens, el volumen del dataset, la composicion exacta ni si hubo tecnicas de RLHF o DPO; al no ser un modelo de lenguaje, esas categorias no aplican. Tampoco se detalla la arquitectura interna (numero de capas, dimensiones) de las dos redes.

## Capacidades

- Seguimiento de un punto de pixel previamente seleccionado a traves de frames consecutivos de una interfaz grafica.
- Estimacion de escala dentro del rango aproximado 0,8 a 1,2 mediante busqueda local.
- Clasificacion de visibilidad del objetivo, con abstencion cuando el punto no se encuentra (el estado de la observacion indica la situacion).
- Modo opcional de busqueda global (jump=True) para tableros pequenos con movimiento discontinuo.
- Integracion con modelos de grounding como Dexter-1-0.8B: TinyMotor no interpreta instrucciones ni decide que control pulsar, solo mantiene la referencia una vez inicializado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modos de pensamiento.

## Casos de uso

- Automatizacion de escritorio con agente de grounding: un modelo como Dexter localiza el control en el primer frame y TinyMotor mantiene la referencia en los frames siguientes durante hasta cinco pasos, reduciendo el coste de re-grounding. Es adecuado porque su update mediano es de 1,99 ms en CPU, muy por debajo de una inferencia de grounding completa.
- Rellenado de formularios en interfaces con desplazamiento: tras seleccionar un campo, el tracker sigue el control mientras la pagina se desplaza o se redimensiona, siempre que el movimiento quede dentro de la ventana de busqueda local.
- Seguimiento de controles en paneles con zoom: el rango de escala aproximado 0,8 a 1,2 cubre cambios moderados de zoom; util en visores de mapas, editores graficos o dashboards que cambian de nivel de detalle.
- Pruebas de regresion de interfaz: verificar que un boton o enlace permanece localizable entre capturas de distintas versiones de una aplicacion, usando el tracker como sonda barata en pipelines de CI.
- Grabacion y reproduccion de macros: registrar la posicion inicial de un control y reproducir clics posteriores siguiendo el punto a traves de capturas, con verificacion independiente antes de acciones consecuentes.
- Agentes de navegador en entornos con CPU: al no requerir GPU y pesar 6.596 bytes, el tracker puede ejecutarse en el mismo proceso que la captura de pantalla en entornos sin acelerador.
- Filtrado de falsos clics: el clasificador de visibilidad permite abstenerse cuando el objetivo desaparece, lo que en el benchmark reportado reduce las propuestas de clic sobre objetivos ocultos de 117/200 a 70/200.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos en Apple M1 Pro:

| Metrica | Dexter-1-0.8B | Dexter + TinyMotor v2.1 |
|---|---:|---:|
| Click Grid hits en 60 segundos | 309 / 311 | 3.180 / 3.180 |
| Intervalo mediano entre hits | 148,81 ms | 16,67 ms |
| Hits finales en 500 objetivos UI moviles | 448 / 500 | 380 / 500 |
| Propuestas de clic falsas sobre objetivos ocultos (menor es mejor) | 117 / 200 | 70 / 200 |

Notas de la model card sobre la medicion: Click Grid reutiliza una unica apariencia de objetivo; la ejecucion final uso una semilla familiar tras corregir el manejo de reintentos y la retencion de plantillas. Dexter se encargo de la seleccion inicial y del fallback. Las 500 secuencias sinteticas incluyen zoom y oclusion. Dexter busco en el frame final de forma independiente, mientras que TinyMotor siguio la prediccion inicial de Dexter durante cinco frames. El update de 1,99 ms excluye captura, grounding inicial y envio del clic. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tracker corre en CPU y sus pesos ocupan 6.596 bytes en disco.
- GPU recomendadas: no requiere GPU. El benchmark reportado se ejecuto en CPU de Apple M1 Pro.
- Cabe en cualquier equipo consumer: el requisito practico es Python 3.10 o superior con NumPy, OpenCV y Pillow, segun las dependencias del repositorio.
- Opciones de despliegue: ejecucion local desde el repositorio descargado con `python -m pip install -r requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de componente.
- Latencia y throughput estimados: update mediano de 1,99 ms en Apple M1 Pro, excluyendo captura de pantalla, grounding inicial y envio del clic. En el benchmark Click Grid, intervalo mediano entre hits de 16,67 ms con Dexter + TinyMotor v2.1.

## Comparativa con modelos similares

No se dispone de comparativas con otros trackers de GUI en la informacion proporcionada. La unica referencia de la model card es Dexter-1-0.8B, que no es un tracker equivalente sino un modelo de grounding usado como componente complementario:

| Aspecto | TinyMotor v2 | Dexter-1-0.8B |
|---|---|---|
| Funcion | Seguimiento de un punto ya seleccionado | Grounding inicial y fallback |
| Tamano de pesos | 6.596 bytes (NumPy) | No disponible |
| Ejecucion | CPU | No disponible |
| Licencia | No disponible | No disponible |
| Contexto de uso en el benchmark | Seguimiento durante cinco frames desde la prediccion de Dexter | Seleccion inicial y busqueda independiente en el frame final |

## Limitaciones y advertencias

- No interpreta instrucciones ni decide que control quiere el usuario; requiere una coordenada inicial de una persona o de un modelo de grounding.
- La puntuacion de confianza no esta calibrada, segun la propia model card.
- Puede producir falsos emparejamientos con controles similares, oclusion, fondos uniformes, movimiento fuera de la ventana de busqueda local y cambios de apariencia.
- Tras cuatro fallos consecutivos o un cambio de tamano de imagen, es necesario re-adquirir el objetivo externamente y llamar de nuevo a begin.
- Los frames deben ser RGB, del mismo tamano y de al menos 64 pixeles en cada dimension; se recomienda un tracker separado por objetivo.
- En el benchmark de 500 objetivos moviles con zoom y oclusion, la combinacion Dexter + TinyMotor obtiene 380/500 hits frente a 448/500 de Dexter solo; el tracker acelera el caso Click Grid pero no mejora la precision en ese escenario.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Antes de ejecutar acciones consecuentes, la model card recomienda verificacion independiente del punto seguido.
- No se incluyen pesos de Dexter, capturas de pantalla ni automatizacion de clics en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufadev/TinyMotor-v2
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
