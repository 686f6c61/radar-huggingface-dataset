# thewariend/Experience-Updater

## Resumen

Experience Updater es una red neuronal entrenada de forma meta que transforma experiencias pasadas (decisiones y sus resultados) en actualizaciones directas de los pesos de otro modelo, denominado Resolve-4B (4.000 millones de parámetros). Lo desarrolla TheWariend, un equipo de investigacion que publica bajo el paraguas del proyecto tinyMind, y aborda un problema clasico del aprendizaje continuo: los modelos se entrenan una vez y quedan congelados, de modo que todo lo que ocurre despues se pierde. En lugar de reentrenar o ajustar con LoRA, el updater escribe un cambio en una unica capa del modelo base a partir del historial de decisiones, en cuestion de segundos y sin sobrescribir los pesos originales.

El componente publicado en este repositorio no es el modelo de decision, sino el propio actualizador: una red de 7,9 millones de parametros que escribe sobre `mlp.down_proj` de la capa 20 de Resolve-4B. Con 32 decisiones previas, el articulo reporta un 74,9% de acierto en 53 tareas de decision no vistas, igualando a un LoRA entrenado sobre la misma capa (74,9%) pero con 14 segundos de configuracion frente a 202 segundos de entrenamiento. Es relevante porque propone una alternativa practica al ajuste fino por cliente o por flujo de trabajo: 94 MB de almacenamiento por flujo, independientemente del numero de decisiones, y la posibilidad de revertir el cambio eliminando el artefacto.

La informacion disponible corresponde a la model card y al articulo referenciado; el repositorio de Hugging Face no contiene pesos descargables (tamano 0,0 GB) y el acceso se gestiona por contacto con el equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal aprendida de meta-aprendizaje que mapea experiencias a cambios de pesos (weight editing); no se detalla la topologia interna |
| Parametros totales | 7,9 M (el actualizador); el modelo base Resolve-4B tiene 4 B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene archivos de pesos; tamano 0,0 GB) |

## Arquitectura y entrenamiento

El actualizador se entrena de forma meta a lo largo de muchos flujos de trabajo, con el modelo real dentro de la funcion de perdida, de modo que aprende un procedimiento general para adaptar un modelo a partir de sus decisiones pasadas y lo aplica a flujos que no ha visto. Tecnicamente, una red entrenada lee como responden las puntuaciones de las respuestas del modelo a cada decision pasada y decide el cambio; una resolucion regularizada escribe todas las decisiones a la vez y se refina en tres pasos. Un mapa fijo compartido por todos los flujos otorga menos peso a las direcciones en las que los casos con la misma respuesta suelen diferir. El resultado es un cambio en los pesos del modelo (no en el prompt), calculado en segundos, privado para cada flujo y reversible: antes y despues de cada ejecucion se comparan los pesos propios del modelo, y eliminar el cambio restaura el modelo original de inmediato.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el enfoque de "pesos, no prompts": el updater no necesita un modelo concreto ni una tarea concreta, solo el modelo, su senal de error y los resultados, y no esta atado a un unico modelo o tarea. Como dato de reproducibilidad, el articulo indica que repetir la ultima etapa de entrenamiento a partir de una red entrenada por separado da la misma exactitud (74,5% y 71,2%).

## Capacidades

- Actualizacion de pesos de un modelo base a partir de decisiones y resultados pasados, sin reentrenamiento ni ajuste fino clasico.
- Escritura de un unico cambio en una capa concreta (`mlp.down_proj` de la capa 20 de Resolve-4B), sin sobrescribir los pesos originales.
- Reversion instantanea del cambio eliminando el artefacto generado por flujo.
- Generalizacion a flujos de trabajo y tareas no vistos durante el meta-entrenamiento.
- Mejora progresiva a medida que crece el numero de decisiones pasadas (de 32 a 1.024 en los experimentos reportados).
- No esta ligado a una tarea o modelo especifico: requiere el modelo, su senal de error y los resultados.
- Soporte de tool calling, agentes, vision, audio, modo de razonamiento o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Personalizacion por cliente en SaaS de decision: cada cliente acumula sus propias decisiones y el updater genera un cambio de pesos privado para ese flujo, con 94 MB de almacenamiento por flujo independientemente del volumen de decisiones.
- Clasificacion con etiquetas especificas de empresa: el articulo reporta 70,8% en 27 tareas de etiquetas propias de empresa frente a 63,3% con las decisiones en el prompt, lo que lo hace adecuado para dominios donde las categorias no son estandar.
- Sistemas de triaje o enrutamiento que cambian con el tiempo: se aplica una actualizacion en segundos (13,8 s en una NVIDIA T4 con 32 decisiones) en lugar de esperar a un ciclo de reentrenamiento.
- Aprendizaje continuo en entornos con requisitos de auditoria: al comparar los pesos antes y despues de cada ejecucion y poder revertir el cambio, encaja en flujos donde hay que demostrar que el modelo base no se ha alterado de forma permanente.
- Sustitucion de LoRA en despliegues con muchos inquilinos: el articulo iguala la exactitud de LoRA (74,9% en 53 tareas) con 14 s de configuracion frente a 202 s de entrenamiento, lo que reduce el coste operativo de mantener un adaptador por flujo.
- Arranque en frio con historial escaso: con 32 decisiones el acierto pasa de 40,8% (sin decisiones) a 80,7% en 12 flujos con reglas no escritas, y con 128 decisiones llega a 93,8%, por lo que es util en dominios donde las reglas no estan documentadas.
- Investigacion en meta-aprendizaje y edicion de pesos: el componente es reutilizable como banco de pruebas para estudiar como se traduce la experiencia en cambios de parametros.

## Benchmarks y rendimiento

Resultados reportados en el articulo para el Experience Updater aplicado a Resolve-4B. En 53 tareas de decision no vistas, con 32 decisiones pasadas, frente a introducir las mismas decisiones en el prompt y frente a LoRA sobre la misma capa (intervalos emparejados al 95% sobre tareas):

| Tareas | Antes | En el prompt | LoRA, misma capa | En los pesos | Pesos - prompt |
|---|---|---|---|---|---|
| Tareas de decision (53) | 66,1% | 70,3% | 74,9% | 74,9% | +4,7 [+0,8, +8,7] |
| Etiquetas especificas de empresa (27) | 44,7% | 63,3% | 70,3% | 70,8% | +7,5 [+3,7, +11,5] |

En 12 flujos cuyas reglas nunca se escriben, con 64 preguntas nuevas cada uno:

| Decisiones pasadas | En el prompt | En los pesos |
|---|---|---|
| Ninguna | 40,8% | 40,8% |
| 32 | 77,2% | 80,7% |
| 128 | 85,8% | 93,8% |

Escalado con la experiencia en 6 flujos nuevos:

| Decisiones pasadas | 32 | 128 | 512 | 1.024 |
|---|---|---|---|---|
| En los pesos | 56,0% | 78,4% | 91,4% | 95,1% |

Datos operativos del updater:

| Parametro | Valor |
|---|---|
| Parametros | 7,9 M |
| Ediciones | `mlp.down_proj` de la capa 20 del modelo congelado |
| Tiempo | 13,8 s para configurar un flujo con 32 decisiones pasadas en una NVIDIA T4 |
| Almacenamiento | 94 MB por flujo, independientemente del numero de decisiones pasadas |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El actualizador tiene 7,9 M de parametros; el coste dominante es el modelo base Resolve-4B (4 B de parametros) durante el calculo de la actualizacion.
- GPU recomendadas: el articulo reporta tiempos sobre una NVIDIA T4, que es la referencia medida (13,8 s por flujo con 32 decisiones). No se publican datos para A100, H100 u otras GPU.
- GPU de consumo: no disponible. Por el tamano del modelo base (4 B), la inferencia y el computo de la actualizacion requeririan cuantizacion o GPU con memoria suficiente, pero no hay cifras publicadas.
- Opciones de despliegue: no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI. El codigo de referencia se publica en GitHub (TheWariend/tinyMind).
- Latencia y throughput: 13,8 s para configurar un flujo con 32 decisiones pasadas en una NVIDIA T4; no hay datos de throughput ni de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Experience Updater + Resolve-4B | 7,9 M (updater) + 4 B (base) | No disponible | 74,9% en 53 tareas de decision con 32 decisiones; iguala LoRA (74,9%) | No disponible | Repositorio sin pesos; acceso por contacto |
| LoRA sobre la misma capa | Depende del rango del adaptador; no disponible | No disponible | 74,9% en las mismas 53 tareas; 202 s de entrenamiento por flujo | No disponible | Metodo ampliamente disponible |
| In-context learning (decisiones en el prompt) | Mismo modelo base | No disponible | 70,3% en las mismas 53 tareas | No disponible | Disponible sin entrenamiento |

No se dispone de datos de otros actualizadores de pesos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni archivos (tamano 0,0 GB); el acceso se gestiona mediante contacto con TheWariend, por lo que no es un modelo descargable ni reproducible de forma inmediata.
- La licencia no esta indicada, por lo que no se puede asumir uso comercial ni redistribucion.
- No se especifican idiomas soportados ni longitud de contexto; los experimentos reportados se centran en tareas de decision, no en generacion abierta.
- El actualizador depende de un modelo base concreto en los resultados publicados (Resolve-4B) y de una capa concreta (`mlp.down_proj` de la capa 20); el comportamiento en otros modelos no esta validado en la informacion disponible.
- El articulo solo compara frente a LoRA sobre la misma capa y frente a in-context learning; no hay comparativa con ajuste fino completo ni con otros metodos de edicion de pesos.
- Los resultados provienen de un unico equipo y de un numero relativamente pequeno de flujos (53 tareas de decision, 12 flujos con reglas no escritas, 6 flujos de escalado), sin evaluacion independiente.
- Riesgo de alucinacion y sesgos conocidos: no se reportan datos especificos en la informacion disponible; al tratarse de un mecanismo de edicion de pesos, cualquier sesgo presente en las decisiones pasadas puede quedar incorporado al modelo actualizado.
- El estado del meta-entrenamiento y la sensibilidad a decisiones erroneas o ruidosas en el historial no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/thewariend/Experience-Updater
- Modelo base Resolve-4B: https://huggingface.co/thewariend/Resolve-4B
- Pagina del proyecto: https://thewariend.com/research/tinymind/experience-updater
- Articulo: https://thewariend.com/research/experience-updater
- arXiv: https://arxiv.org/abs/2612.23287
- PDF en Zenodo (DOI 10.5281/zenodo.25177221): https://doi.org/10.5281/zenodo.25177221
- GitHub: https://github.com/TheWariend/tinyMind
- Web del equipo: https://thewariend.com
