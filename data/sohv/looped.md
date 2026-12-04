# sohv/looped

## Resumen

`sohv/looped` no es un modelo de lenguaje en sentido estricto, sino un repositorio de datos de trabajo del equipo hosh para el NDIF Looped Lens Challenge. Contiene el arbol `work/` de dos pods de GPU (`pod3/` y `pod4/`): codigo por hilo, pesos de lentes entrenadas en formato `*.safetensors`, activaciones cacheadas, tablas de resultados y logs, ademas de los listados de paquetes Python de cada pod.

El modelo base sobre el que se trabaja es `thinkingmachines/Inkling-2-Mini`, cuya revision fijada se copia en `sohv/Inkling-2-Mini-b85c3cf`. El repositorio no duplica los pesos del modelo original; su interes esta en la infraestructura de interpretabilidad (logit lens y lentes entrenadas) y en la reproducibilidad del experimento.

Por su naturaleza, es material de investigacion para estudiar mecanismos internos de un transformer mediante sondas lineales sobre activaciones. No esta pensado para inferencia ni para despliegue en produccion, y su utilidad depende de que el lector conozca el reto y el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos; el modelo base es `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos de lentes se distribuyen en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (lentes entrenadas); activaciones cacheadas y tablas de resultados en formatos no especificados |

## Arquitectura y entrenamiento

El repositorio documenta el trabajo de dos pods (`pod3/` y `pod4/`) del NDIF Looped Lens Challenge sobre `thinkingmachines/Inkling-2-Mini`. La arquitectura del modelo base no se detalla en la informacion disponible; el material del repo se centra en el entrenamiento de lentes (logit lens y variantes) sobre activaciones cacheadas, con codigo por hilo y tablas de resultados.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque el objeto del repositorio no es un modelo generativo sino el utillaje de interpretabilidad. Como salvaguarda metodologica, el autor indica que los items de benchmark de evaluacion (WorkspaceBench `multihop_st` y bancos aritmeticos) nunca se usaron para entrenar, y que los ficheros se escanearon en busca de claves de API antes de la subida.

## Capacidades

- Almacenamiento de pesos de lentes entrenadas en `*.safetensors` para analisis de activaciones.
- Codigo por hilo de cada pod, util para reproducir el pipeline de entrenamiento de lentes.
- Activaciones cacheadas que permiten reevaluar sondas sin reejecutar el modelo base.
- Tablas de resultados y logs de ejecucion para auditoria del experimento.
- Listados de paquetes Python por pod, que facilitan la reconstruccion del entorno.
- Referencia a una copia fijada del modelo base (`sohv/Inkling-2-Mini-b85c3cf`) para garantizar reproducibilidad.
- No ofrece generacion de texto, tool calling, agentes ni capacidades multilingues propias: es material de investigacion, no un modelo desplegable.

## Casos de uso

- Reproduccion de experimentos de logit lens: cargar las lentes entrenadas y las activaciones cacheadas para verificar los resultados publicados por el equipo hosh sin reentrenar.
- Estudio de mecanismos internos: usar las sondas para analizar como se representa la informacion en distintas capas de `Inkling-2-Mini`.
- Auditoria metodologica: revisar los logs y las tablas de resultados para comprobar que los items de evaluacion quedaron fuera del entrenamiento.
- Reconstruccion del entorno: a partir de los listados de paquetes Python de cada pod, recrear las dependencias exactas y repetir la ejecucion.
- Desarrollo de nuevas lentes: partir del codigo por hilo y de las activaciones cacheadas para entrenar variantes (por ejemplo, lentes no lineales) y comparar con las originales.
- Docencia e investigacion en interpretabilidad: usar el repositorio como caso de estudio de un reto colaborativo con infraestructura NDIF y pods de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene tablas de resultados del reto, pero no se proporcionan sus valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de un modelo generativo, solo lentes y activaciones.
- GPU recomendadas: no disponible; el trabajo se ejecuto en pods de GPU de NDIF, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica (no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 24,1 GB, por lo que conviene disponer de al menos ese margen antes de clonarlo.

## Comparativa con modelos similares

| Repositorio | Tipo | Modelo base | Licencia | Uso previsto |
|---|---|---|---|---|
| `sohv/looped` | Datos de trabajo e interpretabilidad | `thinkingmachines/Inkling-2-Mini` | MIT | Investigacion (logit lens) |
| `sohv/Inkling-2-Mini-b85c3cf` | Copia fijada de pesos | `thinkingmachines/Inkling-2-Mini` | no disponible | Inferencia / analisis del modelo base |
| `thinkingmachines/Inkling-2-Mini` | Modelo original | — | no disponible | Uso general del modelo |

No se dispone de informacion sobre otros repositorios comparables del mismo reto en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no se puede usar para generar texto, razonar ni atender peticiones de usuarios.
- El contenido esta incompleto: `pod1/` y `pod2/` no estan incluidos porque sus hosts no tenian GPU libre para reiniciar.
- Los pesos del modelo base no se incluyen; hay que descargarlos por separado desde la copia fijada.
- El repositorio ocupa 24,1 GB, lo que puede ser inviable en entornos con poco almacenamiento.
- La licencia MIT cubre el material del repositorio, pero no necesariamente los pesos del modelo base, cuya licencia no se especifica.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma, porque no aplican a un repositorio de datos.
- Aunque el autor indica que se escanearon claves de API antes de la subida, conviene revisar los logs y ficheros de configuracion antes de reutilizarlos en entornos sensibles.
- La utilidad del material depende de conocer el NDIF Looped Lens Challenge y la version exacta (`b85c3cf`) del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sohv/looped
- Copia fijada del modelo base: https://huggingface.co/sohv/Inkling-2-Mini-b85c3cf
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF Looped Lens Challenge: no disponible en la informacion proporcionada.
