# robopark/dexjoco-pretrian-checkpoints

## Resumen

DexJoCo Pick Bucket es un conjunto de checkpoints preentrenados para robótica de manipulación con mano diestra, publicado por el usuario robopark en Hugging Face. No se trata de un modelo de lenguaje, sino de dos artefactos complementarios entrenados en el simulador DexJoCo: una política de clonación de comportamiento (BC) basada en flow matching que genera acciones a partir de imágenes de cámara frontal y de muñeca, y HandChord, un códec de acciones de mano que comprime secuencias de articulaciones en un espacio latente de baja dimensión.

La política utiliza observaciones visuales de 96 x 96 píxeles, un vector de propiocepción de 23 dimensiones y produce acciones de 22 dimensiones con un horizonte de 16 pasos y 10 pasos de integración de flow matching. El códec HandChord trabaja con 16 articulaciones de la mano y un horizonte de 16, comprimiendo cada trozo en 8 escalares latentes. Ambos se entrenaron con la misma semilla (42) sobre un conjunto procesado de 98 demostraciones.

Su relevancia es acotada pero específica: sirve como referencia reproducible para investigación en imitación visual-motora con manos diestras, y el repositorio incluye configuración Hydra, normalización y manifiesto con sumas SHA-256 para verificar la integridad de los pesos. No es un modelo de propósito general ni está pensado para despliegue en producción fuera del entorno DICE-RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política BC con flow matching (visión + propiocepción) y códec HandChord de acciones de mano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 16 pasos |
| Tipos de cuantizacion | no disponible (checkpoints en precisión original, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (state dict con optimizador, scheduler, EMA y estado RNG en el caso de la política) |

## Arquitectura y entrenamiento

La política de comportamiento es un modelo de flow matching condicionado por imágenes. Consume dos cámaras (frontal y de muñeca) a resolución 96 x 96, un vector de propiocepción de 23 dimensiones y emite acciones de 22 dimensiones en un horizonte de 16 pasos, integrando el campo de flujo en 10 pasos. El checkpoint seleccionado corresponde a la época 2000 y conserva el estado completo del entrenamiento (optimizador, scheduler, EMA y RNG), lo que permite reanudar el ajuste fino. El límite de episodio usado en la configuración de evaluación guardada es de 700 pasos.

HandChord es un códec de acciones específico para la mano: toma el estado inicial medido de la mano y 16 articulaciones, y comprime cada trozo de horizonte 16 en 8 escalares latentes. Se seleccionó el paso final 20000, con una MAE de validación registrada de 1,7779712973625925 grados (métrica histórica del entrenamiento, no una reevaluación). Ambos modelos se entrenaron con clonación de comportamiento sobre un dataset procesado de 98 demostraciones del entorno Pick Bucket. No se documentan en la información disponible detalles sobre volumen de datos, aumentos ni técnicas de RLHF/DPO, que en este dominio no aplican.

## Capacidades

- Generación de acciones motoras de 22 dimensiones para un brazo robótico con mano diestra en la tarea Pick Bucket.
- Percepción visual multimodal a partir de dos cámaras (frontal y de muñeca) a 96 x 96.
- Integración de propiocepción de 23 dimensiones como condición adicional.
- Predicción multi-paso con horizonte de 16 y flow matching de 10 pasos de integración.
- Compresión y reconstrucción de secuencias de 16 articulaciones de mano mediante un espacio latente de 8 dimensiones (HandChord).
- Reanudación de entrenamiento gracias a la conservación de optimizador, scheduler, EMA y RNG en el checkpoint de política.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Reproducción de experimentos en DexJoCo: cargar `state_2000.pt` con el script `script/eval_pretrain_checkpoint.py` y ejecutar 10 episodios en 10 entornos paralelos para obtener una línea base de la tarea Pick Bucket.
- Ajuste fino supervisado: al conservar el estado del optimizador y del scheduler, el checkpoint sirve como punto de partida para reentrenar con nuevas demostraciones sin reiniciar la curva de aprendizaje.
- Investigación en códecs de acción: HandChord permite estudiar la compresión de trayectorias articulares a 8 escalares latentes y medir el error de reconstrucción en grados frente a alternativas.
- Evaluación de políticas visomotoras: comparar el rendimiento de la política BC con variantes propias bajo la misma configuración de episodio de 700 pasos y las mismas cámaras a 96 x 96.
- Aprendizaje por imitación con datos limitados: el conjunto de 98 demostraciones permite estudiar la sensibilidad de la clonación de comportamiento al tamaño del dataset en manipulación diestra.
- Integración en pipelines de simulación: usar los checkpoints como política de referencia en entornos MuJoCo/DexJoCo con `MUJOCO_GL=egl` para pruebas de estrés de control motor.
- Verificación de integridad de artefactos: el `manifest.json` con rutas, tamaños y SHA-256 facilita auditar que los pesos no han sido alterados antes de usarlos en comparaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica registrada es la MAE de validación de HandChord en el paso 20000 (1,7779712973625925 grados), que el propio autor advierte que es una métrica histórica del entrenamiento y no una evaluación nueva.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 5,9 GB e incluye dos checkpoints con estado de entrenamiento, pero el tamaño del modelo en inferencia no se documenta.
- GPU recomendadas: no especificadas por el autor. Al tratarse de un modelo de visión pequeño (entradas de 96 x 96) y un códec de mano ligero, es razonable esperar que quepa en GPUs de consumo, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado en la información disponible.
- Opciones de despliegue: inferencia mediante el script `script/eval_pretrain_checkpoint.py` del repositorio DICE-RL con MuJoCo (`MUJOCO_GL=egl`); carga de HandChord con `ChunkHandActionChord.load(..., device="cpu")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo Pick Bucket (este) | BC con flow matching + códec HandChord | Imágenes 96x96 + propiocepción 23-d | Acciones 22-d, horizonte 16 | no disponible | Hugging Face, repo de 5,9 GB |
| Políticas BC tipo Diffusion Policy | BC con difusión | Imágenes y propiocepción variables | Acciones continuas | variable según implementación | Ampliamente disponibles en investigación |
| Políticas ACT / ALOHA | Transformer con imitación | Imágenes multi-cámara | Acciones continuas | variable | Repositorios públicos de investigación |

No se dispone de resultados de benchmarks comunes que permitan una comparación cuantitativa con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El nombre del repositorio contiene una errata deliberada (`pretrian` en lugar de `pretrain`); hay que usarlo tal cual en `snapshot_download`.
- La licencia no está declarada, por lo que no se puede asumir uso comercial sin contactar con el autor.
- El checkpoint de política conserva estado de entrenamiento (optimizador, scheduler, EMA, RNG); su objetivo histórico de agente es solo metadato y la inferencia debe hacerse con el script de evaluación indicado.
- Las rutas de los YAML empaquetados son relativas al repositorio; los archivos locales originales de entrenamiento no se han modificado.
- Entrenado exclusivamente sobre 98 demostraciones de una única tarea (Pick Bucket) y una única semilla (42), lo que limita la generalización a otras tareas u objetos.
- La métrica MAE de HandChord es histórica y no ha sido reevaluada; no debe citarse como rendimiento actual.
- No hay información sobre sesgos, alucinación (concepto no aplicable a un modelo motor) ni comportamiento fuera de distribución.
- Requiere el entorno DICE-RL y dependencias de DexJoCo/MuJoCo para funcionar; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robopark/dexjoco-pretrian-checkpoints
- Dataset asociado: https://huggingface.co/datasets/robopark/dexjoco-single-arm-data
