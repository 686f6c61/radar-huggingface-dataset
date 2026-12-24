# Tileward-Inc/Tileward-Kimi-K3-TWX2.5

## Resumen

Tileward-Kimi-K3-TWX2.5 es una version comprimida del modelo Kimi K3 de Moonshot AI, un transformer de gran escala con 2,8 billones de parametros totales. El modelo lo desarrolla Tileward Inc. y se distribuye como un artefacto cuantizado derivado del modelo base `moonshotai/Kimi-K3`. La compresion TWX2.5 reduce el peso en disco para 1.007,9 GB, un 35 % menos (factor 1,5x) que la publicacion original de Moonshot AI de 1.560,9 GB, pero ya almacenada en un formato de prevalencia de 4 bits.

La relevancia de esta version reside en que demuestra que es posible rebajar el almacenamiento de un modelo de 2,8 T de parametros sin apenas degradar la calidad: declara 90,5 en MMLU (5-shot) frente a 91,1 del original. El modelo no se publica en el hub de Hugging Face y solo se distribuye bajo peticion, lo que condiciona su disponibilidad para investigacion y produccion. No consta el numero de parametros activos (si es una arquitectura MoE), la longitud de contexto nativa, los idiomas soportados ni la composicion exacta del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de gran escala (detalle de capas y atencion no disponibles) |
| Parametros totales | 2,8 billones (2.800.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cache de 90 % por tarjeta se informa en tokens) |
| Tipos de cuantizacion | 4 bits (formato propietario TWX2.5); TWX3 disponible en otra variante |
| Idiomas soportados | no disponible |
| Licencia | Other - licencia `kimi-k3` (enlace al LICENSE del modelo base) |
| Formato de pesos | no disponible (no publicados; empaquetado Tileward TWX2.5) |

## Arquitectura y entrenamiento

El modelo base, `moonshotai/Kimi-K3`, es un transformer de 2,8 billones de parametros publicado por Moonshot AI. Tileward no ha entrenado el modelo desde cero: aplica un proceso de compresion propio denominado TWX2.5, que reduce los pesos a 1.007,9 GB mediante un almacenamiento de 4 bits. La model card no detalla la arquitectura interna de atencion (si usa atencion densa, sparse, linear o hibrida), ni la distribucion de capas, ni el numero de cabezas. Tampoco aporta el numero de tokens de entrenamiento ni la composicion del dataset.

La informacion tecnica disponible se centra en las metricas de compresion y en las pruebas de fidelidad frente al original. En una sesion con ocho tarjetas graficas, la version TWX2.5 reduce la carga por tarjeta de 191,7 GiB a 127,3 GiB y triplica la capacidad de la cache de inferencia (de 1.467.558 a 3.945.603 tokens al 90 % por tarjeta). Mide tambien la coincidencia de siguiente palabra con el original en un 88,6 %, lo que ayuda a cuantificar la divergencia generativa. No hay informacion sobre si se aplico RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de texto general, evaluada con MMLU 5-shot (90,5 de precision declarada).
- Razonamiento de multiples pasos con esfuerzo de razonamiento variable: la model card menciona "low / high thinking effort", lo que indica la existencia de un modo de razonamiento controlable.
- Uso de herramientas: la model card reporta 596 de 600 llamadas a herramientas correctas en modo de bajo esfuerzo y 595 de 600 en alto esfuerzo.
- Redaccion de documentos con manejo de datos factuales: la model card mide un 0,9 % de datos inventados frente al 1,0 % del original.
- Generacion de codigo y matemáticas: no hay evaluaciones especificas declaradas en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es `text-generation`.
- El modelo base puede contener etiquetas en sus mensajes; la model card no menciona etiquetas think en este espacio.

## Casos de uso

- Razonamiento complejo y analisis documental: el modelo esta pensado para tareas que requieren cadenas de razonamiento largas con modo de "thinking" configurable. Usado en pipelines de analisis de informes extensos, permite ajustar el esfuerzo de razonamiento para equilibrar latencia y precision.
- Agentes con uso de herramientas: con 596/600 llamadas correctas, es adecuado para agentes que invocan APIs, bases de datos o funciones en flujos multi-paso. La alternativa de bajo y alto esfuerzo permite elegir entre coste y exactitud en cada paso del agente.
- Generacion documental con datos verificables: el modelo declara un 0,9 % de hechos inventados en tareas de redaccion, lo que lo hace apropiado para generacion de borradores a partir de un corpus controlado, siempre que se valide posteriormente.
- Servicio de inferencia de alto contexto: al triplicar la capacidad de la cache (3,9 M tokens al 90 % en ocho tarjetas), amplia el escenario de atencion de conversaciones muy largas o procesamiento de repositorios completos.
- Investigacion comparativa de cuantizacion: dado que publica la coincidencia de siguiente palabra (88,6 %) y las cifras frente al original, sirve como referencia para estudiar cuantos puntos de calidad se pierden con un factor de compresion de 1,5x.
- Despliegue en entornos con memoria limitada: el menor peso por tarjeta (127,3 GiB frente a 191,7 GiB) permite servir el modelo con menos nodos o en configuraciones de memoria mas estrictas si se dispone de acceso a los pesos bajo peticion.

## Benchmarks y rendimiento

Los datos declarados por el autor del modelo provienen del model-index de la model card. Los valores no estan verificados de forma independiente.

| Metrica | Kimi K3 (original) | Tileward TWX3 | Tileward TWX2.5 |
|---|---|---|---|
| MMLU (5-shot), precision | 91,1 | 90,9 | 90,5 |
| Peso en disco (GB) | 1.560,9 | 1.178,1 | 1.007,9 |
| Hechos inventados (menor es mejor) | 1,0 % | no disponible | 0,9 % |
| Llamadas a herramientas correctas (600, esfuerzo bajo / alto) | 598 / 597 | no disponible | 596 / 595 |
| Coincidencia de siguiente palabra | - | no disponible | 88,6 % |
| Carga por tarjeta (GiB, 8 tarjetas) | 191,7 | no disponible | 127,3 |
| Tokens de cache (90 % por tarjeta) | 1.467.558 | no disponible | 3.945.603 |

No hay resultados publicados para HumanEval, GSM8K, MMLU-Pro ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM total: 1.007,9 GB de pesos en disco, almacenados en 4 bits; el despliegue real requiere anadir KV cache y margen, por lo que se necesitan varios nodos.
- Configuracion de referencia del autor: ocho tarjetas con 127,3 GiB cargados por tarjeta, lo que sugiere GPUs de aproximadamente 141-192 GiB de memoria (clase H200 o similar).
- GPUs compatibles: la model card no lista modelos concretos. Por el volumen de cifras debe tratarse de GPUs de datacenter con >= 80 GiB y, preferiblemente, >= 140 GiB (H100 NVL, H200, B200/A100 80 GB en grupos).
- GPUs de consumo (RTX 4090, etc.): no cabe en una sola tarjeta; requeriria cientos de GB de memoria agregada y no se ofrece una opcion compatible con equipos de escritorio.
- Opciones de despliegue: no disponibles. Al no publicarse los pesos y usar un formato propietario TWX2.5, no consta soporte para vLLM, llama.cpp, Ollama, TGI ni Motores de inferencia estandar.
- Latencia y throughput: no disponibles. La model card reporta tokens de cache disponibles, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Kimi-K3-TWX2.5 | 2,8 T totales | no disponible | 90,5 | Other (kimi-k3) | Bajo peticion, pesos no publicados |
| Tileward-Kimi-K3-TWX3 | 2,8 T totales | no disponible | 90,9 | Other (kimi-k3) | Bajo peticion |
| moonshotai/Kimi-K3 | 2,8 T totales | no disponible | 91,1 | kimi-k3 | Publicado en Hugging Face |

No hay otros modelos comparables (mismo tamano o misma tarea) recogidos en la informacion disponible.

## Limitaciones y advertencias

- Los pesos no estan publicados: la model card indica que el modelo esta disponible bajo peticion, reservando una reunion de 30 minutos con un ingeniero de Tileward. Esto impide su uso inmediato, suscripcion automatica o reproduccion sin coordinacion comercial.
- Formato de cuantizacion propietario TWX2.5: al no haberse publicado herramientas, convertidores ni compatibilidad con motores de inferencia conocidos, no puede asegurarse su integracion en la infraestructura del usuario.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al derivar del modelo base, hereda los sesgos de `moonshotai/Kimi-K3`, que no estan documentados en la model card.
- Riesgo de alucinacion: la model card declara un 0,9 % de hechos inventados en la tarea de prueba, lo que no elimina la necesidad de validacion en aplicaciones criticas.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o conversacionales.
- Licencia: es `Other` (kimi-k3), enlazada al LICENSE de Moonshot AI. No es una licencia abierta estandar; deben revisarse las condiciones comerciales y de redistribucion antes de usar en produccion.
- Metricas no verificadas: los resultados de MMLU y demas cifras son declarados por el autor, no auditados por terceros.
- Compatibilidad con especificaciones del modelo base: la coincidencia de siguiente palabra del 88,6 % indica que no es una replica exacta del original; algunos comportamientos pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3-TWX2.5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Research: https://tileward.com/research/a-smaller-kimi-k3/
- Tileward research general: https://tileward.com/research/
- Tileward model library: https://tileward.com/model-library/#model-kimik3twx25
- Variante TWX3: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3-TWX3
- Sitio del autor: https://tileward.com
- Reserva de reunion para acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
