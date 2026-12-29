# reachomk/wheremoves-models

## Resumen

WhereMoves es una familia de cuatro modelos de robotica publicados por Om Khangaonkar y colaboradores (autoria en reachomk) sobre un backbone ViT-Small de DINOv3. Incluye dos selectores de puntos (uno estandar y otro condicionado por lenguaje) y dos modelos para RoboCasa: un trajectory WAM (World Action Model) y una policy de acciones. Resuelve el problema de seleccionar de forma informativa y eficiente puntos sobre una imagen RGB para anticipar donde ocurrira el movimiento en tareas de manipulacion robotica.

La propuesta se apoya en DINOv3 (el ViT-Small patch16 lvd1689m de timm) como extractor de features visuales y anade cabezas entrenadas especificamente para predecir trayectorias y acciones. El trajectory WAM predice 32 desplazamientos 3D futuros por punto consultado, y la policy genera 32 acciones robot de 7 dimensiones devolviendo las 16 primeras para ejecucion. Es relevante porque reduce el coste computacional de los world action models al seleccionar solo los puntos donde se espera movimiento, en lugar de procesar toda la escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small patch16) DINOv3 con cabezas especificas de seleccion de puntos y prediccion de trayectorias/acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original) |
| Idiomas soportados | no disponible (modelo multimodal vision-lenguaje condicionado por instrucciones en el selector de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura parte de `timm/vit_small_patch16_dinov3.lvd1689m`, un ViT-Small con patch de 16 y pesos DINOv3 preentrenados. Sobre ese backbone se entrenan cuatro cabezas distintas: dos selectores de puntos (estandar y condicionado por lenguaje) entrenados en dos epocas hasta el paso 301.470, y dos modelos para RoboCasa (trajectory WAM entrenado hasta el paso 100.000 y action policy hasta el paso 40.000). Los selectores reciben una imagen RGB de consulta y un numero solicitado de puntos; la variante de lenguaje acepta ademas una instruccion.

Los modelos de RoboCasa usan pesos EMA para los rollouts. El trajectory WAM predice 32 desplazamientos 3D futuros por punto de consulta, mientras que la policy genera 32 acciones robot de 7 dimensiones y devuelve las 16 primeras para ejecucion. Los selectores de puntos y el trajectory WAM incorporan los pesos de DINOv3 de Meta bajo la licencia DINOv3. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset `reachomk/wheremoves-data` ni uso de RLHF/DPO.

## Capacidades

- Seleccion de puntos informativos sobre una imagen RGB dado un numero solicitado de puntos.
- Seleccion de puntos condicionada por instruccion en lenguaje natural (variante language-conditioned).
- Prediccion de trayectorias 3D futuras por punto (32 desplazamientos 3D por punto en el trajectory WAM).
- Generacion de acciones robot de 7 dimensiones para manipulacion en RoboCasa (32 acciones generadas, 16 ejecutadas).
- Integracion con un backbone DINOv3 preentrenado para representaciones visuales robustas.
- Operacion como world action model (WAM) anticipando donde ocurrira el movimiento.

## Casos de uso

- Planificacion de trayectorias de manipulacion: el trajectory WAM predice 32 desplazamientos 3D por punto, permitiendo planificar agarres y movimientos anticipando las zonas de la escena con mayor probabilidad de movimiento.
- Politica de control en RoboCasa: la action policy produce 32 acciones de 7 dimensiones y ejecuta las 16 primeras, adecuada para control reactivo en entornos simulados de robotica de hogar.
- Seleccion de puntos para reconstruccion 3D o segmentacion: el selector estandar elige un numero fijo de puntos informativos sobre una imagen RGB, util como etapa de preprocesado en pipelines de vision robotica.
- Robotica guiada por lenguaje: la variante language-conditioned permite condicionar que puntos seleccionar segun una instruccion textual, util en asistentes domesticos con ordenes en lenguaje natural.
- Reduccion de coste de world models: usar la seleccion de puntos antes del modelo de prediccion reduce el numero de consultas, adecuado para sistemas con restricciones de computo en robotica embebida.
- Investigacion en prediccion de movimiento: los checkpoints y datasets permiten reproducir y extender resultados del paper WhereMoves para experimentos academicos sobre world action models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo completo ocupa 1,3 GB en safetensors; el checkpoint individual de ViT-Small con cabezas cabe holgadamente en GPU consumer.
- VRAM estimada para inferencia: no disponible de forma especifica en la informacion proporcionada, pero un ViT-Small de estas caracteristicas suele requerir menos de 4 GB en precision FP32 y menos de 2 GB en FP16.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es susceptible de ejecutarlo, aunque no se indica en la fuente.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone ViT-Small, aunque no hay confirmacion explicita.
- Opciones de despliegue: los pesos estan en safetensors y la libreria es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision/robotica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables especificos en la informacion proporcionada. Como referencia de la misma familia de backbone, cualquier modelo basado en ViT-Small DINOv3 (como el propio `timm/vit_small_patch16_dinov3.lvd1689m`) comparte tamano y arquitectura, pero no se han encontrado metricas comparativas publicadas para WhereMoves en la fuente.

## Limitaciones y advertencias

- Licencia `dinov3-license` (etiquetada como "other"): incorpora pesos de DINOv3 de Meta sujetos a sus terminos, por lo que el uso comercial requiere revisar `LICENSE.md`.
- Los idiomas soportados no estan declarados; la variante language-conditioned asume instrucciones pero no se especifica cobertura multilingue.
- No se publican benchmarks, lo que impide validar el rendimiento frente a alternativas.
- La policy de RoboCasa esta entrenada sobre un entorno simulado concreto; su transferencia a robots reales no esta documentada.
- El trajectory WAM y la policy usan pesos EMA de checkpoints intermedios (pasos 100.000 y 40.000), con los posibles sesgos del dataset `reachomk/wheremoves-data`.
- Riesgo de alucinacion o predicciones erroneas en escenas fuera de la distribucion de entrenamiento; no hay evaluacion de robustez documentada.
- Los selectores estan entrenados dos epocas hasta el paso 301.470; no se indica el tamano del dataset ni la diversidad de escenas.

## Enlaces

- Hugging Face: https://huggingface.co/reachomk/wheremoves-models
- Paper en arXiv: https://arxiv.org/abs/2612.36837
- Pagina del proyecto: https://reachomk.github.io/wheremoves/
- Dataset: https://huggingface.co/datasets/reachomk/wheremoves-data
- Modelo base: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Licencia DINOv3: LICENSE.md en el repositorio
- Checkpoints de selectores: standard/model.safetensors y language/model.safetensors
- Checkpoints de RoboCasa: robocasa/trajectory-wam/model.safetensors y robocasa/policy/model.safetensors
- Metadata de selectores: checkpoints.json
