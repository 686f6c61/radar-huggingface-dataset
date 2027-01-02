# xyrod6/Sleight-2B-GGUF

## Resumen

Sleight-2B-GGUF es la distribucion en formato GGUF de Sleight-2B, un modelo de 1.942.653.248 parametros (aproximadamente 2B) desarrollado por xyrod6 y especializado en "computer use": interpretar el estado de una interfaz grafica (lista de controles y comandos) y decidir la siguiente accion, como hacer clic, escribir o pulsar un atajo. El pipeline declarado en el Hub es image-text-to-text, e incluye un proyector multimodal (mmproj) necesario para procesar capturas de pantalla.

El modelo esta orientado a agentes GUI en macOS y Windows, con tags de accessibility y gui-agent, y se distribuye en cuantizaciones preparadas para llama.cpp y las aplicaciones construidas sobre el. La version publicada es la 0.3 y la licencia es Apache 2.0, lo que facilita su integracion en productos comerciales.

Su relevancia actual radica en que reduce la tarea de control de escritorio a una decision de un solo paso sobre una lista de controles etiquetados con letras, con latencias del orden de 100 ms por paso en un Apple M5 Max y con calidad casi constante en cuantizaciones de 1,1 a 2,1 GB, lo que permite ejecutarlo en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (recomendada); proyector mmproj en f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj GGUF f16 para capturas de pantalla) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo se indica que es un modelo multimodal de tipo image-text-to-text con 1.942.653.248 parametros y que su uso principal es la seleccion de acciones sobre interfaces graficas. El paquete GGUF separa el modelo de lenguaje del proyector visual: el archivo mmproj-Sleight-2B-f16.gguf (0,7 GB) solo es necesario si se van a proporcionar capturas de pantalla como entrada.

El protocolo de interaccion es especifico del modelo: se le presenta una lista de controles, cada uno con una letra, y el modelo responde con una unica letra correspondiente a la accion elegida. La model card remite a hand.py para ver como se construye la pregunta y senala que, para la version 0.3, debe llamarse a `question()` con `form=3`. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Seleccion de la siguiente accion en interfaces graficas: decidir que control pulsar, donde escribir o que atajo de teclado usar.
- Entrada multimodal: procesa capturas de pantalla mediante el proyector mmproj en f16 (0,7 GB).
- Razonamiento de un paso sobre listas de controles y comandos: en las pruebas del autor, escenarios reales con unos 50 controles y comandos.
- Soporte de macOS y Windows como plataformas objetivo (segun los tags de la model card).
- Enfoque en accesibilidad: el modelo trabaja sobre listas de controles, lo que encaja con interfaces de accesibilidad del sistema operativo.
- Capacidad conversacional declarada en los metadatos del Hub.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Idiomas: unicamente ingles.
- No se documentan en la informacion disponible capacidades de generacion de codigo general, matematicas avanzadas, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas repetitivas en escritorio: dado el arbol de accesibilidad de una aplicacion, el modelo elige el control correspondiente a la accion deseada, por ejemplo rellenar formularios o navegar por menus, con unos 100 ms por paso en Apple M5 Max.
- Agentes GUI para macOS y Windows: integrado en un bucle que captura pantalla, consulta la lista de controles y ejecuta la accion devuelta; su tamano de 2B permite ejecutarlo localmente en el puesto de trabajo sin depender de la nube.
- Herramientas de accesibilidad: control por voz o por instrucciones en lenguaje natural que se traducen en la seleccion y activacion del control adecuado a partir de la lista de controles expuesta por el sistema.
- Pruebas automatizadas de interfaz: el modelo puede seleccionar el siguiente control esperado en un recorrido de prueba, reduciendo la necesidad de selectores fragiles basados en coordenadas.
- Asistentes de escritorio con requisitos de privacidad: al ejecutarse en local con llama.cpp, las capturas de pantalla y el estado de la interfaz no salen del equipo, lo que resulta adecuado para entornos con datos sensibles.
- Prototipado rapido de agentes GUI: la disponibilidad de cuantizaciones de 1,1 a 2,1 GB permite desplegar el modelo en portatiles y estaciones de trabajo para validar flujos antes de escalar a modelos mayores.
- Soporte remoto asistido: el modelo sugiere al operador el siguiente paso a partir de la lista de controles de la sesion, con latencia baja y sin infraestructura adicional.

## Benchmarks y rendimiento

La model card publica una evaluacion propia de pasos individuales sobre 700 casos con capturas reales de aplicaciones que contienen aproximadamente 50 controles y comandos:

| Cuantizacion | Tamano | Pasos correctos (de 700) |
|---|---|---|
| Q3_K_M | 1,1 GB | 666 |
| Q4_K_S | 1,2 GB | 667 |
| Q4_K_M | 1,3 GB | 667 |
| Q5_K_M | 1,5 GB | 666 |
| Q6_K | 1,6 GB | 663 |
| Q8_0 (recomendada) | 2,1 GB | 663 |

El autor indica que la cuantizacion de 2 bits se excluyo porque acierta menos de la mitad de los pasos. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Si se conoce una medida de latencia: aproximadamente 100 ms por paso en un Apple M5 Max.

## Requisitos de hardware

- VRAM estimada: entre 1,1 GB y 2,1 GB para los pesos cuantizados de Q3_K_M a Q8_0, mas 0,7 GB del proyector mmproj si se usan capturas de pantalla; hay que anadir la memoria del contexto y del servidor de inferencia.
- GPU recomendadas: no se especifican en la informacion disponible. Cualquier GPU con al menos 3-4 GB de VRAM libre puede alojar la version Q8_0 con el proyector; GPUs de gama alta (A100, H100, RTX 4090) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual con 4 GB o mas de VRAM, y tambien en Apple Silicon mediante llama.cpp o la version MLX.
- Opciones de despliegue: llama.cpp (incluido llama-server), aplicaciones basadas en llama.cpp, la version MLX para macOS (que, segun la model card, necesita aproximadamente un tercio menos de tiempo por paso) y Ollama u otros runners compatibles con GGUF.
- Latencia y throughput: alrededor de 100 ms por paso en un Apple M5 Max en las pruebas del autor; no se publican cifras de throughput en tokens por segundo ni mediciones en GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (agentes GUI de tamano 2B), por lo que no es posible establecer una comparativa numerica con alternativas. Como referencia interna, la version MLX de este mismo modelo se ofrece para macOS con aproximadamente un tercio menos de tiempo por paso que la version GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sleight-2B-GGUF (Q8_0) | 1.942.653.248 | no disponible | Apache 2.0 | GGUF | Version del autor del modelo base Sleight-2B |
| Sleight-2B-MLX | no disponible | no disponible | Apache 2.0 (segun el modelo base) | MLX | Aproximadamente un tercio menos de tiempo por paso en Mac |
| Alternativas de agentes GUI | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; las interfaces o instrucciones en castellano no estan cubiertas.
- Alcance: esta disenado para elegir un paso a partir de una lista de controles; no es un modelo generalista de texto, codigo o matematicas.
- Protocolo de entrada propio: requiere construir la pregunta con el formato del modelo (lista de controles con letras) y responder con una unica letra; la model card indica que hand.py no carga archivos GGUF por si mismo todavia.
- El proyector mmproj es imprescindible para entrada de imagen: sin el, el modelo no puede procesar capturas de pantalla.
- Cuantizaciones agresivas: la de 2 bits acierta menos de la mitad de los pasos segun el autor y no se recomienda; las cuantizaciones Q3 a Q8 muestran una degradacion ligera (663-667 de 700 frente al maximo de 667).
- Riesgo de alucinacion y errores de seleccion: en tareas de control de escritorio, un paso incorrecto puede desencadenar acciones no deseadas; conviene validar las acciones antes de ejecutarlas en produccion.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y de aviso de cambios.
- La evaluacion publicada es propia del autor (700 casos de un solo paso) y no ha sido verificada de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xyrod6/Sleight-2B-GGUF
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Seccion de versiones del modelo base: https://huggingface.co/xyrod6/Sleight-2B#versions
- Version MLX: https://huggingface.co/xyrod6/Sleight-2B-MLX
- Script de formato de pregunta: https://huggingface.co/xyrod6/Sleight-2B/blob/main/hand.py
- Pesos Q8_0: https://huggingface.co/xyrod6/Sleight-2B-GGUF/resolve/main/Sleight-2B-Q8_0.gguf
- Proyector multimodal mmproj: https://huggingface.co/xyrod6/Sleight-2B-GGUF/resolve/main/mmproj-Sleight-2B-f16.gguf
