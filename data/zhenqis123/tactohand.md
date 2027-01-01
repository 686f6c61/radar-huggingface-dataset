# zhenqis123/TactoHand

## Resumen

TactoHand es un modelo de vision por computador desarrollado por un equipo academico (Xi, Li, Yu, Chen y colaboradores, segun la cita del paper) y publicado por el usuario zhenqis123. Toma video RGB monoculo y predice, para ambas manos, un campo denso por vertice con cuatro magnitudes: probabilidad de contacto, proximidad continua, fuerza 3D normalizada y visibilidad. El problema que resuelve es la estimacion de interaccion mano-objeto sin sensores tactiles ni mallas 3D de entrada.

El checkpoint publicado corresponde al epoch 235 (zero-based), global step 66080, con una perdida de validacion de 0,12714 en `epoch/objective/val/total`. Se apoya en un backbone DINOv3 ViT-L (`timm/vit_large_patch16_dinov3.lvd1689m`) que procesa recortes de 256x256 sobre ventanas de 32 fotogramas muestreadas a 10 Hz. El repositorio ocupa 11,5 GB e incluye estado de entrenamiento ademas de los pesos de inferencia.

Su relevancia actual es que habilita la reconstruccion de senales pseudo-tactiles a partir de video ordinario, lo que permite entrenar y evaluar politicas roboticas y modelos de percepcion sin hardware especializado. La inferencia requiere solo RGB: no necesita assets MANO ni los datasets de entrenamiento preparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-L (DINOv3, `vit_large_patch16_dinov3.lvd1689m`) con cabeza de prediccion por vertice sobre ventanas temporales de video |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 32 fotogramas a 10 Hz (3,2 s de video); resolucion de entrada 256x256 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas de idioma del repositorio; la tarea es visual, no textual) |
| Licencia | MIT para el codigo y contribuciones propias; pesos del backbone sujetos a la DINOv3 License |
| Formato de pesos | Checkpoint `.ckpt` (estado de entrenamiento incluido) + configuracion `tactohand.yaml` |

## Arquitectura y entrenamiento

TactoHand es un modelo de vision de video construido sobre un transformer de vision ViT-L de la familia DINOv3. El backbone procesa recortes de 256x256 y la salida se explota en una ventana temporal de 32 fotogramas muestreados a 10 Hz. Sobre esa representacion, el modelo predice por cada vertice de ambas manos cuatro cantidades: probabilidad de contacto, proximidad continua, fuerza 3D normalizada y visibilidad. La prediccion es densa por vertice, no una clasificacion global de la escena.

El checkpoint liberado corresponde al epoch 235 (zero-based, es decir, epoch de entrenamiento 236), step global 66080, con perdida de validacion de 0,12714 en la metrica `epoch/objective/val/total`. El archivo `.ckpt` conserva el estado de entrenamiento, mientras que `tactohand.yaml` aporta la configuracion autonoma de inferencia. Se publica tambien un dataset de entrenamiento y recursos preparados en `zhenqis123/TactoHand`. No se detallan en la informacion disponible el numero total de tokens o clips de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Estimacion de contacto denso por vertice para las dos manos a partir de video RGB monoculo.
- Prediccion de proximidad continua, no solo binaria, entre superficie de la mano y objeto.
- Prediccion de fuerza 3D normalizada (no en newtons) asociada a cada vertice.
- Prediccion de visibilidad por vertice, util para enmascarar oclusiones.
- Procesamiento temporal de ventanas de 32 fotogramas a 10 Hz, lo que permite modelar dinamica de la interaccion.
- Funciona con entrada exclusivamente RGB: no requiere assets MANO ni datasets preparados en inferencia.
- Capacidades textuales, tool calling, agentes, razonamiento simbolico, matematicas o audio: no disponibles; es un modelo puramente visual.

## Casos de uso

- Extraccion de senales pseudo-tactiles para entrenar politicas roboticas: a partir de videos de demostracion se obtienen mapas de contacto, proximidad y fuerza normalizada por vertice que sirven como observacion auxiliar o como recompensa en aprendizaje por imitacion.
- Analisis ergonomico y de manipulacion en videos de usuario: el modelo localiza donde y con que intensidad relativa la mano entra en contacto con objetos durante tareas de agarre.
- Teleoperacion y evaluacion de exoesqueletos: procesando video de la ejecucion se estima el patron de contacto de la mano como senal de retorno sin guantes instrumentados.
- Anotacion automatica de datasets de interaccion mano-objeto: preetiquetado de fotogramas con contacto, proximidad y visibilidad por vertice, reduciendo el coste de anotacion manual antes de revision humana.
- Vision para robots en entornos domesticos: estimar si la mano del operador o del propio robot esta tocando un objeto y con que orientacion aproximada de fuerza, para disparar acciones de agarre o liberacion.
- Investigacion en percepcion tactil simulada: generar etiquetas pseudo-tactiles sobre video real para preentrenar modelos tactiles y luego adaptarlos con datos de sensores fisicos.
- Analisis de accesibilidad y rehabilitacion: seguimiento cuantitativo de la interaccion de manos en ejercicios grabados, con salida densa por vertice y por fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo proporcionado es la perdida de validacion del checkpoint: 0,12714 en `epoch/objective/val/total` (epoch 235 zero-based, step global 66080).

## Requisitos de hardware

- El repositorio ocupa 11,5 GB e incluye estado de entrenamiento ademas de pesos de inferencia; el checkpoint cargado en memoria requiere mas VRAM que los pesos de inferencia puros, aunque no se especifica la cifra exacta.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un ViT-L con ventanas de 32 fotogramas a 256x256 implica un coste de activaciones alto por la dimension temporal.
- GPU recomendadas: no disponible. El autor publica una demo en Hugging Face ZeroGPU, lo que indica ejecucion viable en GPU compartidas tipo H200/A100/H100, aunque no se detallan.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no confirmada en la informacion disponible.
- Opciones de despliegue: el flujo documentado es cargar `tactohand.ckpt` junto con `tactohand.yaml` mediante el codigo del repositorio `BeingBeyond/Tactohand`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de listado de modelos comparables en la informacion proporcionada. Como referencia estructural, el backbone empleado es `timm/vit_large_patch16_dinov3.lvd1689m`, pero no se aportan metricas comparativas frente a otros estimadores de contacto mano-objeto.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| TactoHand (zhenqis123) | no disponible | 32 fotogramas a 10 Hz, 256x256 | MIT (codigo); DINOv3 License (backbone) | Hugging Face, GitHub, demo ZeroGPU |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las fuerzas predichas son magnitudes normalizadas, no fuerzas fisicas en newtons; no deben usarse como medida absoluta.
- La licencia MIT cubre codigo y contribuciones propias, pero el backbone deriva de DINOv3 y queda sujeto a la DINOv3 License; es necesario revisar `LICENSE-DINOv3.md` antes de un uso comercial.
- El checkpoint publicado incluye estado de entrenamiento, lo que incrementa el tamano del archivo (11,5 GB de repositorio) y complica el despliegue en entornos con memoria limitada.
- Solo se documenta inferencia a partir de video RGB monoculo en ventanas de 32 fotogramas a 10 Hz y recortes de 256x256; el comportamiento fuera de ese regimen (otras resoluciones, fps o secuencias mas largas) no esta documentado.
- No hay informacion sobre sesgos del dataset, dominios de captura cubiertos ni riesgos de alucinacion en escenarios fuera de distribucion.
- El modelo no genera texto ni razona de forma simbolica; no debe emplearse para tareas de lenguaje o agentes.
- El identificador de arXiv (2610.39585) y las fechas del repositorio (creado 2026-11-15) corresponden a la informacion proporcionada; verificar su vigencia antes de citar.
- El numero de descargas es 0 y los likes son 1, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhenqis123/TactoHand
- Demo en vivo (Hugging Face ZeroGPU): https://huggingface.co/spaces/zhenqis123/TactoHand
- Dataset y recursos de entrenamiento: https://huggingface.co/datasets/zhenqis123/TactoHand
- Codigo y guia de uso (GitHub): https://github.com/BeingBeyond/Tactohand
- Paper (arXiv): https://arxiv.org/abs/2610.39585
- Sitio del proyecto: https://zhenqis123.github.io/tactohand-site/
- Backbone DINOv3 ViT-L (timm): https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia DINOv3: LICENSE-DINOv3.md (incluida en el repositorio)
