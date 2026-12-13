# zachttang/pi05-fold-cloth-lora-50pct

## Resumen

pi05-fold-cloth-lora-50pct es un checkpoint de inferencia derivado de OpenPI, el framework de politica robotica de Physical Intelligence, especializado en la tarea de doblar un mantel por la mitad. No es un modelo de lenguaje: es una politica visuomotora entrenada con aprendizaje por imitacion sobre el modelo base pi05, adaptada mediante LoRA a un conjunto de datos real de manipulacion con brazos ALOHA. El autor del repositorio es el usuario de Hugging Face zachttang, no Physical Intelligence.

El checkpoint corresponde a la ejecucion `fold_cloth_50pct_s42_bs128_e7.5_72567`, con configuracion `pi05_fold_cloth_real_lora`, semilla 42, tamano de lote 128 y un presupuesto de 7,5 epocas. Se conserva unicamente el ultimo checkpoint LoRA (paso 6779), empaquetado en formato Orbax con los subdirectorios `params/` y `assets/` necesarios para inferencia; se excluyen el optimizador y el estado de entrenamiento.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un ajuste fino LoRA sobre pi05 para una tarea de deformacion de tela, un dominio especialmente dificil por la variabilidad del objeto y la oclusion. El repositorio ocupa 12,7 GB y no registra descargas ni likes en el momento de la consulta. No se han publicado resultados de evaluacion ni se ha especificado licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica visuomotora pi05 (OpenPI) con adaptacion LoRA; detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en precision de entrenamiento) |
| Idiomas soportados | en (instruccion de tarea en ingles) |
| Licencia | no disponible (el autor no la ha especificado) |
| Formato de pesos | Orbax (checkpoints JAX), subdirectorios `params/` y `assets/` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `gs://openpi-assets/checkpoints/pi05_base/params` y se adapta con LoRA a la tarea "Fold the tablecloth in half." La configuracion `pi05_fold_cloth_real_lora` emplea adaptacion de articulaciones y pinza de tipo ALOHA, acciones de articulacion en modo delta y tres camaras: `cam_high`, `cam_wrist_left` y `cam_wrist_right`. La politica consume observaciones visuales multimodales y produce comandos motores de bajo nivel.

El entrenamiento se ejecuto con semilla 42, lote de 128 y 7,5 epocas, alcanzando el paso 6779. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, el volumen de episodios ni si hubo etapas de RLHF o DPO (poco habituales en politicas de imitacion). Los `assets/` incluyen estadisticas de normalizacion e identificadores de episodios seleccionados, lo que sugiere un filtrado previo del conjunto de datos. La carga requiere el codigo y la configuracion personalizados de OpenPI correspondientes a esta ejecucion.

## Capacidades

- Ejecucion de una politica visuomotora para doblar un mantel por la mitad a partir de una instruccion en lenguaje natural.
- Control de brazos robot tipo ALOHA con acciones de articulacion y pinza en modo delta.
- Fusion de tres flujos de camara (vista superior y dos vistas de muneca) para estimacion del estado de la tela.
- Aprendizaje por imitacion sobre demostraciones reales, sin necesidad de reentrenar el modelo base completo gracias a LoRA.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling ni capacidades de agente multi-paso.
- Capacidad multilingue limitada a la instruccion en ingles usada en entrenamiento.

## Casos de uso

- Investigacion en manipulacion deformable: reproducir el ajuste LoRA sobre pi05 como linea base para experimentos de doblado de tela con brazos ALOHA, comparando semillas y presupuestos de entrenamiento.
- Evaluacion de tecnicas de adaptacion eficiente: al conservar solo el checkpoint LoRA final, sirve para medir el coste y el rendimiento de LoRA frente a ajuste completo en politicas roboticas.
- Prototipado de pipelines de inferencia OpenPI: el checkpoint permite validar la carga de Orbax, la configuracion de camaras y la normalizacion de acciones antes de desplegar en hardware real.
- Docencia y divulgacion en robotica: ejemplo concreto y acotado de politica visuomotora entrenada por imitacion, util para explicar el flujo completo de OpenPI.
- Punto de partida para ajuste adicional: al ser un LoRA sobre pi05, puede reutilizarse como inicializacion para tareas de plegado con otros tejidos o configuraciones de camara.
- Analisis de robustez ante variaciones de iluminacion y posicion de la tela: permite estudiar fallos de la politica en condiciones fuera de distribucion, aunque requiere evaluacion propia al no haber resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion aun no se han reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,7 GB, pero ese tamano incluye pesos y assets y no equivale a la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada. El stack es JAX/Orbax, por lo que se requiere compatibilidad con JAX y aceleradores soportados por OpenPI.
- Compatibilidad con GPU de consumo: no determinada; depende del tamano real de la politica base pi05 y del backend JAX empleado.
- Opciones de despliegue: carga mediante el codigo personalizado de OpenPI con la configuracion `pi05_fold_cloth_real_lora`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-fold-cloth-lora-50pct | Politica visuomotora pi05 + LoRA | no disponible | no disponible | no disponible | Hugging Face (este repo) |
| pi05 base (OpenPI) | Politica visuomotora base | no disponible | no disponible | no disponible en la informacion | Referenciado como `gs://openpi-assets/checkpoints/pi05_base/params` |
| Otras politicas de manipulacion (p. ej. RT-2, Octo) | Politicas visuomotoras | no disponible | no disponible | no disponible | No comparadas en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No se ha especificado licencia; no debe asumirse uso comercial permitido hasta que el autor la declare.
- No hay resultados de evaluacion publicados: se desconoce la tasa de exito real de la tarea de plegado.
- El checkpoint esta especializado en una unica tarea ("Fold the tablecloth in half.") y en una configuracion concreta de camaras y robot ALOHA; no generaliza a otras tareas sin reentrenamiento.
- Solo se conserva el ultimo checkpoint LoRA (paso 6779); no es posible reanudar el entrenamiento ni analizar la evolucion intermedia.
- Requiere el codigo y la configuracion personalizados de OpenPI; no es cargable con herramientas genericas de inferencia.
- Riesgo de sobreajuste al conjunto de demostraciones y a las condiciones de captura (iluminacion, tipo de tela, posicion inicial), con degradacion esperable fuera de distribucion.
- Posibles sesgos derivados de los episodios seleccionados en `assets/`; no se documenta su composicion ni criterios de filtrado.
- Al ser una politica robotica, los fallos pueden producir movimientos fisicos incorrectos; se recomienda evaluacion en entorno simulado y supervisión antes de operar hardware real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-lora-50pct
- Configuracion de entrenamiento y detalles de la ejecucion: https://huggingface.co/zachttang/pi05-fold-cloth-lora-50pct/tree/main/training
- OpenPI (framework de Physical Intelligence): no se incluye enlace en la informacion proporcionada
- Checkpoint base pi05: `gs://openpi-assets/checkpoints/pi05_base/params` (ruta de Google Cloud Storage, no URL web)
