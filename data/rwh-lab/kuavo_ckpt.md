# RwH-Lab/Kuavo_ckpt

## Resumen

Kuavo_ckpt es un repositorio de checkpoints de politicas robóticas desarrollado por RwH-Lab para el robot humanoide Kuavo 5W. No se trata de un modelo de lenguaje al uso, sino de un conjunto de pesos de control motor entrenados mediante aprendizaje por imitación sobre un dataset privado de demostraciones (`RwH-Lab/kuavo-dataset-skill`). El repositorio publica cuatro familias de politicas (SmolVLA, MultiTask-DiT, Pi0.5 y GR00T N1.5) con cuatro checkpoints cada una, correspondientes a los pasos 5K, 10K, 15K y 20K de un entrenamiento de 20 000 actualizaciones.

Cada politica se entrena sobre 50 episodios originales repartidos en 7 tareas, con una frecuencia remuestreada de 30 a 10 Hz y un espacio de acciones de 23 dimensiones (posición futura del torso, comandos de brazo y pinza, y comandos de velocidad de base). El repositorio ocupa 356,6 GB, lo que refleja que incluye pesos completos para GR00T y DiT, además de adaptadores LoRA para SmolVLA y Pi0.5.

Su relevancia es acotada pero específica: sirve como referencia reproducible de entrenamiento de politicas VLA (vision-language-action) sobre un mismo dataset y contrato de entrenamiento, lo que permite comparar arquitecturas bajo condiciones idénticas. No obstante, el autor advierte explícitamente que no se reclama ningún éxito de tarea en simulación ni en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro politicas VLA: SmolVLA, MultiTask-DiT, Pi0.5 y GR00T N1.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada multimodal de estado y visión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `pretrained_model/`, `checkpoint_manifest.json` y ficheros de procedencia) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro arquitecturas distintas bajo un mismo contrato de entrenamiento. SmolVLA y Pi0.5 se publican como adaptadores LoRA sobre modelos base de Hugging Face cuyos IDs y revisiones fijas se registran en `provenance/model_assets.json`. GR00T N1.5 y MultiTask-DiT contienen pesos completos de politica. Todas comparten el mismo esquema de observación (estado actual de 20 dimensiones) y de acción (23 dimensiones: 4 de posición futura real del torso, 16 de comandos grabados de brazo y pinza, y 3 de comandos de velocidad de base).

El entrenamiento usa 50 episodios originales, 7 tareas, remuestreo de 30 a 10 Hz, batch global de 64 por politica, semilla 42 y 20 000 actualizaciones, sin partición de validación. Las muestras no cruzan límites de tarea. Se retienen estados de optimizador, scheduler y RNG en el servidor de entrenamiento, no en el repositorio. GR00T requiere un parche de compatibilidad incluido para preservar el texto de tarea por muestra, y tanto GR00T como DiT necesitan preprocesado letterbox de 224×224 que preserve la relación de aspecto. Los manifiestos registran el paso de origen y el tamaño y SHA256 de cada fichero, y la publicación verifica rutas remotas y hashes.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 23 dimensiones a partir de observaciones visuales y de estado.
- Ejecución de tareas manipulativas: 7 tareas entrenadas sobre el dataset privado de habilidades de Kuavo.
- Políticas multi-tarea: MultiTask-DiT y GR00T N1.5 manejan varias tareas con un único conjunto de pesos.
- Adaptación eficiente: SmolVLA y Pi0.5 se distribuyen como adaptadores LoRA, lo que reduce el peso de los artefactos publicados.
- Reproducibilidad: cada checkpoint incluye manifiesto, procedencia y versiones de runtime (`runtime_versions.json`).
- No se documentan capacidades de generación de texto, razonamiento simbólico, tool calling ni agentes conversacionales.

## Casos de uso

- Investigación comparativa de arquitecturas VLA: entrenar y evaluar SmolVLA, DiT, Pi0.5 y GR00T sobre el mismo dataset y contrato permite aislar el efecto de la arquitectura en el rendimiento de imitación.
- Reproducción de experimentos de imitación: los manifiestos con SHA256 y las versiones fijas de LeRobot/LeTools permiten reconstruir el entorno exacto de entrenamiento.
- Punto de partida para fine-tuning en el robot Kuavo 5W: los checkpoints de 20K pueden servir como inicialización para nuevas habilidades sobre el mismo hardware.
- Validación de pipelines de preprocesado: los requisitos de letterbox 224×224 y de parche de compatibilidad para GR00T son útiles para probar cadenas de datos antes de entrenamientos largos.
- Auditoría de integridad de artefactos: el diseño de watcher y las puertas de verificación de hashes sirven como referencia para publicar checkpoints de forma fiable.
- Desarrollo de sistemas de control con estado y acción heterogéneos: el esquema de 20D de estado y 23D de acción es un ejemplo concreto de modelado de torso, brazos, pinza y base móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las comprobaciones de entrenamiento offline no reclaman éxito de tarea ni en simulador ni en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (356,6 GB) incluye múltiples checkpoints y pesos completos, no el requisito de un único modelo en memoria.
- GPU recomendadas: no disponible en la información proporcionada. Los modelos base (SmolVLA, Pi0.5, GR00T N1.5) suelen requerir GPU con suficiente memoria para visión y política, pero no se especifican cifras.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el ecosistema esperado es LeRobot/LeTools, según `runtime_versions.json`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuavo_ckpt (este repo) | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face, repo de 356,6 GB |
| SmolVLA (modelo base) | no disponible | no aplica | no disponible | según modelo base | Hugging Face |
| Pi0.5 (modelo base) | no disponible | no aplica | no disponible | según modelo base | Hugging Face |
| GR00T N1.5 (modelo base) | no disponible | no aplica | no disponible | según upstream | Hugging Face |

La comparación directa no es posible con los datos disponibles: los modelos base tienen sus propias fichas y requisitos de acceso, y este repositorio solo publica adaptadores o pesos derivados.

## Limitaciones y advertencias

- No se reclama éxito de tarea: el autor indica que las comprobaciones de entrenamiento offline no garantizan funcionamiento en simulador ni en robot real.
- Dataset privado y pequeño: 50 episodios y 7 tareas limitan la generalización a habilidades no vistas.
- Sin partición de validación: no hay métrica de generalización publicada.
- Licencia no disponible: no se puede confirmar el uso comercial; además, los modelos base upstream mantienen sus propios requisitos de acceso.
- Dependencia de preprocesado específico: GR00T y DiT requieren letterbox 224×224, y GR00T necesita un parche de compatibilidad; obviarlos altera el comportamiento.
- Estado de optimizador y RNG no incluidos: no es posible reanudar el entrenamiento exactamente desde el repositorio.
- Checkpoints parciales: la presencia de un checkpoint temprano no implica que el entrenamiento completo de 20K haya finalizado.
- Idiomas y sesgos: no disponibles; al ser un modelo de control motor, la noción de sesgo lingüístico no aplica directamente, pero sí posibles sesgos de distribución del dataset privado.

## Enlaces

- Hugging Face: https://huggingface.co/RwH-Lab/Kuavo_ckpt
- Dataset referenciado: `RwH-Lab/kuavo-dataset-skill` (privado, sin URL pública confirmada)
- Documentación de watcher: `50_demos/HF_WATCHER.md` dentro del repositorio
- Contratos y parches por checkpoint: `provenance/CONTRACT.md` y `compat.py` en cada checkpoint
- Versiones de runtime: `runtime_versions.json` en el repositorio
