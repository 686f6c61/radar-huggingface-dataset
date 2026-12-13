# zachttang/pi05-fold-cloth-lora-100pct

## Resumen

`pi05-fold-cloth-lora-100pct` es un checkpoint de inferencia derivado del modelo fundacional de robotica pi0.5 (pi05) de Physical Intelligence, publicado por el usuario zachttang a traves del ecosistema OpenPI. Se trata de un ajuste fino mediante LoRA sobre el checkpoint base `pi05_base`, especializado en una unica tarea de manipulacion: doblar un mantel por la mitad ("Fold the tablecloth in half."). El modelo no es un LLM de proposito general, sino una politica visuomotora (vision-language-action, VLA) que recibe imagenes de camaras y estado articular y emite acciones de robot.

El repositorio contiene exclusivamente el checkpoint mas reciente del entrenamiento (paso 13619), en formato Orbax para JAX, con un tamano total de 12,7 GB. Incluye solo los directorios `params/` y `assets/` necesarios para inferencia, con las estadisticas de normalizacion y los identificadores de episodios seleccionados; se excluyen el optimizador y el estado de entrenamiento. La configuracion empleada (`pi05_fold_cloth_real_lora`) aplica adaptacion conjunta de articulaciones y pinza estilo ALOHA, con acciones de articulacion en delta y tres camaras: `cam_high`, `cam_wrist_left` y `cam_wrist_right`.

Su relevancia es acotada pero clara para la comunidad de robotica open source: demuestra el flujo completo de ajuste fino LoRA de un VLA fundacional sobre un robot real con OpenPI, y sirve como referencia reproducible (seed 42, batch 128, 7,5 epocas) para quien quiera replicar o adaptar el pipeline. No se han publicado resultados de evaluacion ni se ha especificado licencia, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 con adaptadores LoRA sobre checkpoint base pi05 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint Orbax en precision de entrenamiento) |
| Idiomas soportados | en (instrucciones en ingles) |
| Licencia | no disponible (el autor no la ha especificado) |
| Formato de pesos | Orbax (JAX), directorios `params/` y `assets/` |
| Tamano del repositorio | 12,7 GB |
| Checkpoint incluido | paso 13619 (solo el mas reciente) |
| Camaras de entrada | `cam_high`, `cam_wrist_left`, `cam_wrist_right` |
| Tipo de acciones | articulaciones en delta y pinza (adaptacion ALOHA) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, la politica VLA de Physical Intelligence que combina un backbone vision-language con un experto de accion para generar comandos motores de alta frecuencia a partir de imagenes e instrucciones en lenguaje natural. Sobre ese checkpoint base (`gs://openpi-assets/checkpoints/pi05_base/params`) se aplica un ajuste fino con LoRA, de modo que solo se entrenan los adaptadores de bajo rango y el resto de pesos permanece congelado. La configuracion concreta, `pi05_fold_cloth_real_lora`, adapta el modelo al espacio de acciones de un robot tipo ALOHA (articulaciones y pinza) y produce acciones de articulacion en delta.

El entrenamiento se ejecuto con el run `fold_cloth_100pct_s42_bs128_e7.5_72565`, con semilla 42, tamano de batch 128 y un presupuesto de 7,5 epocas, alcanzando el paso 13619. El conjunto de datos corresponde a demostraciones reales de la tarea de doblar el mantel, con tres vistas de camara. El repositorio no documenta el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores; al tratarse de una politica de imitacion, lo habitual en este tipo de pipelines es el aprendizaje por imitacion supervisado, pero no se confirma en la informacion disponible. Los `assets/` incluyen estadisticas de normalizacion y los IDs de episodios seleccionados, imprescindibles para reproducir la inferencia.

## Capacidades

- Ejecucion de una tarea de manipulacion concreta: doblar un mantel por la mitad a partir de la instruccion en ingles "Fold the tablecloth in half.".
- Percepcion multivista: procesa simultaneamente las camaras `cam_high`, `cam_wrist_left` y `cam_wrist_right`.
- Generacion de acciones de robot: salidas de articulaciones en delta y control de pinza en el espacio de acciones ALOHA.
- Condicionamiento por lenguaje: acepta la instruccion textual de la tarea como entrada del modelo.
- Inferencia en JAX/Orbax mediante el codigo y la configuracion personalizados de OpenPI.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido (thinking); la informacion disponible no las contempla.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar el checkpoint como linea base reproducible para estudiar el efecto del ajuste LoRA sobre pi0.5 en una tarea de manipulacion deformable, comparando con el checkpoint base.
- Replicacion de pipelines OpenPI: servir de ejemplo completo de entrenamiento (seed, batch, epocas, configuracion de camaras) para quienes quieran montar su propio flujo de ajuste fino con JAX y Orbax.
- Evaluacion de generalizacion en tareas deformables: doblar tela es un caso dificil por la variabilidad del objeto; el checkpoint permite medir el exito de una politica entrenada con demostraciones reales.
- Punto de partida para fine-tuning posterior: al ser un adaptador LoRA sobre pi05, puede reutilizarse como inicializacion para tareas relacionadas de manipulacion de tejidos o plegado.
- Despliegue en laboratorio con robot ALOHA: integrar el checkpoint en una celda robotica de investigacion con las tres camaras y el espacio de acciones previstos.
- Docencia y divulgacion tecnica: ilustrar de forma practica como se estructura un checkpoint VLA (params, assets, estadisticas de normalizacion) y como se carga con el codigo de OpenPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion aun no se han reportado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio pesa 12,7 GB, por lo que se necesita al menos esa cantidad de memoria (mas margen para activaciones y buffers de inferencia) para cargar los pesos en precision de entrenamiento.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint y el uso de JAX, se requiere una GPU con memoria suficiente para alojar los parametros completos.
- GPU de consumo: no se puede confirmar que quepa en tarjetas consumer; depende del tamano real de parametros del modelo pi0.5 y del margen de memoria, dato no publicado.
- Opciones de despliegue: codigo y configuracion personalizados de OpenPI sobre JAX, cargando el directorio del checkpoint Orbax. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-fold-cloth-lora-100pct | VLA pi0.5 + LoRA | Doblado de mantel | no disponible | no aplica | no disponible | Hugging Face (este repo) |
| pi05_base (Physical Intelligence) | VLA pi0.5 base | Proposito general robotico | no disponible | no aplica | no disponible en esta informacion | Checkpoint referenciado en `gs://openpi-assets` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica instruccion y tarea; no es un modelo de proposito general ni un LLM conversacional.
- Sin evaluacion publicada: no hay metricas de exito ni comparaciones, por lo que su rendimiento real es desconocido.
- Licencia no especificada: el autor no ha definido licencia, lo que impide asumir derechos de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Dependencia de codigo y configuracion concretos: solo es cargable con el codigo personalizado de OpenPI y la configuracion `pi05_fold_cloth_real_lora`; no es un checkpoint portable a otros frameworks sin conversion.
- Solo checkpoint final: el repositorio retiene unicamente el paso 13619; no hay historial de entrenamiento ni posibilidad de reanudar el ajuste desde estados intermedios.
- Idioma: instrucciones unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de sobreajuste y alucinacion motora: al entrenarse con demostraciones de un entorno concreto, puede fallar ante cambios de iluminacion, tipo de tela, posicion de camara o configuracion del robot.
- Sin datos de sesgo: no se documentan analisis de sesgo, robustez ni seguridad fisica del comportamiento generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-lora-100pct
- Configuracion de entrenamiento del autor: https://huggingface.co/zachttang/pi05-fold-cloth-lora-100pct/tree/main/training (referenciado en la model card)
- Checkpoint base pi05 referenciado: `gs://openpi-assets/checkpoints/pi05_base/params`
- OpenPI (repositorio de codigo): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
