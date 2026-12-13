# zachttang/pi05-fold-cloth-100pct

## Resumen

pi05-fold-cloth-100pct es un conjunto de checkpoints de inferencia derivados del modelo base pi05 (familia OpenPI) y ajustados mediante fine-tuning completo para una tarea robotica concreta: doblar un mantel por la mitad. Lo publica el usuario zachttang en Hugging Face y su relevancia es acotada: no es un modelo de lenguaje general, sino un politico visuomotor (vision-language-action) especializado en una unica instruccion de manipulacion.

El modelo parte del checkpoint pi05_base del bucket openpi-assets y se ha entrenado con el pipeline OpenPI en JAX, con semilla 42, batch size 128 y un presupuesto de 15 epocas que se traducen en 27 239 pasos de entrenamiento. La configuracion concreta, pi05_fold_cloth_real, adapta la accion a articulaciones y pinzas tipo ALOHA con acciones delta y tres camaras (cam_high, cam_wrist_left y cam_wrist_right).

El repositorio ocupa 87,1 GB y conserva checkpoints intermedios y finales en formato Orbax, cada uno con solo params/ y assets/ para inferencia (sin estado del optimizador). No se han publicado resultados de evaluacion ni se ha especificado licencia, y las descargas y likes son cero en el momento de la consulta, lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politico visuomotor pi05 de OpenPI, entrenado en JAX; detalles internos no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento Orbax, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | en (instruccion de tarea en ingles) |
| Licencia | no disponible (el autor indica que aun no se ha especificado) |
| Formato de pesos | Orbax (checkpoints JAX con params/ y assets/) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del checkpoint pi05_base de OpenPI, ejecutado con el framework OpenPI en JAX. La configuracion pi05_fold_cloth_real adapta la salida de acciones a articulaciones y pinzas con esquema ALOHA y acciones delta, y consume tres flujos de camara: cam_high, cam_wrist_left y cam_wrist_right. La tarea se define con la instruccion "Fold the tablecloth in half.".

El entrenamiento uso semilla 42, batch size 128 y 15 epocas, con checkpoints guardados en los pasos 4000, 8000, 12000, 16000, 20000, 24000 y 27239. Cada checkpoint retiene solo params/ y assets/ (estadisticas de normalizacion e identificadores de episodios seleccionados), excluyendo el estado del optimizador y de entrenamiento. No se detalla en la model card la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO; los detalles de configuracion, episodios y lanzamientos se remiten a la carpeta training/ del repositorio.

## Capacidades

- Ejecucion de una tarea robotica de manipulacion: doblar un mantel por la mitad a partir de observaciones visuales de tres camaras.
- Control de acciones en espacio de articulaciones y pinzas con acciones delta (esquema ALOHA).
- Percepcion multimodal limitada a las tres camaras configuradas (cam_high, cam_wrist_left, cam_wrist_right).
- Seguimiento de instruccion en lenguaje natural en ingles para la tarea entrenada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento general.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar los checkpoints intermedios (4000 a 27239) para estudiar la evolucion del politico a lo largo del entrenamiento y comparar curvas de exito por paso.
- Reproduccion de experimentos OpenPI: cargar el checkpoint 27239 con el codigo y la configuracion OpenPI correspondientes para replicar el run fold_cloth_100pct_s42_bs128_e15_71890 en un entorno ALOHA.
- Benchmark interno de manipulacion textil: servir como linea base especializada para comparar nuevas politicas de doblado de tela en el mismo setup de camaras y acciones.
- Fine-tuning posterior: partir de estos pesos como inicializacion para tareas relacionadas con ropa o telas, aprovechando que ya estan adaptados a acciones delta y pinzas ALOHA.
- Analisis de robustez visuomotora: evaluar como responde el politico a variaciones de iluminacion, posicion del mantel o ruido en las camaras de muneca en un laboratorio controlado.
- Docencia y divulgacion: demostrar el flujo completo de OpenPI (checkpoint base, configuracion de tarea, entrenamiento y evaluacion) en cursos de robotica o VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion aun no se han reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano del politico pi05, que no se especifica en la model card.
- GPU recomendadas: no disponible; OpenPI en JAX suele ejecutarse en GPUs de datacenter (A100, H100) para entrenamiento, pero no hay datos publicados para este checkpoint.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio de 87,1 GB incluye multiples checkpoints, no un unico peso de inferencia.
- Opciones de despliegue: carga mediante codigo OpenPI personalizado compatible con checkpoints Orbax; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un politico robotico de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-fold-cloth-100pct | no disponible | no disponible | Doblado de mantel (ALOHA, 3 camaras) | no disponible | Hugging Face, 0 descargas |
| pi05_base (OpenPI) | no disponible | no disponible | Politico VLA base | no disponible | Bucket openpi-assets |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica instruccion ("Fold the tablecloth in half.") y un unico setup de camaras; no generaliza a otras tareas sin reentrenamiento.
- Ausencia de evaluacion: no hay resultados de exito publicados, por lo que se desconoce su tasa de acierto real.
- Licencia sin especificar: no se puede asumir uso comercial; el autor indica que la licencia del checkpoint aun no se ha definido.
- Dependencia de codigo y configuracion: requiere el codigo OpenPI personalizado y la configuracion pi05_fold_cloth_real para cargar los checkpoints Orbax; no es un peso autonomo.
- Riesgo de sobreajuste al entorno de entrenamiento: sin datos de composicion del dataset ni de evaluacion, no se puede descartar un ajuste excesivo a condiciones concretas de laboratorio.
- Idioma: instrucciones solo en ingles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en la ejecucion de acciones no validas si la escena difiere de la distribucion de entrenamiento.
- Repositorio pesado (87,1 GB) con checkpoints intermedios que pueden confundir la seleccion del peso final; el paso 27239 es el ultimo disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-100pct
- Configuracion de entrenamiento del run: training/README.md dentro del repositorio
- Checkpoint base: gs://openpi-assets/checkpoints/pi05_base/params (referenciado en la model card)
- Repositorio OpenPI: no disponible en la informacion proporcionada
- Paper de pi05: no disponible en la informacion proporcionada
- Demos o blogs: no disponible en la informacion proporcionada
