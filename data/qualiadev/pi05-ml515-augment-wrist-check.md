# qualiadev/pi05-ml515-augment-wrist-check

## Resumen

pi05-ml515-augment-wrist-check es un fine-tune del modelo base lerobot/pi05_base, un modelo vision-language-action (VLA) de la familia pi05 desarrollado originalmente por Physical Intelligence. Este checkpoint concreto lo publica el usuario qualiadev y no constituye una política robótica utilizable: se trata de una ejecución de verificación de pipeline de 300 pasos sobre el dataset OpenArm restock en espacio de efector final, cuyo único propósito es comprobar que el entrenamiento funciona con la aumentación de muñeca (augment_wrist) activada y que el fichero checkpoint.json registra dicha configuración.

El modelo combina un backbone de lenguaje gemma_2b con un codificador visual gemma_300m en bfloat16, y produce acciones en espacio de efector final (ee_relative) para el robot openarm-ee. La representación de estado son 20 dimensiones (pose 6D de rotación, posición xyz y gripper por cada mano) y la salida son 16 acciones futuras a 30 Hz, cada una expresada como transformación SE(3) relativa a la pose actual.

Es relevante únicamente como referencia técnica de reproducibilidad para quienes trabajan con el stack openpi y el dataset qualiadev/openarm-restock-sequences-canonical-30fps-ee-grasp. No debe emplearse en un robot real ni como base de producción: el propio autor lo declara explícitamente no evaluado y no apto para ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action), backbone gemma_2b + gemma_300m en bfloat16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max token length 200 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; solo se publican pesos JAX) |
| Idiomas soportados | no disponible (modelo orientado a condicionamiento por prompts de tarea, no a dialogo) |
| Licencia | other |
| Formato de pesos | JAX `params/` (requiere conversion a PyTorch para servir) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05, un VLA que acopla un modelo de lenguaje gemma_2b con un codificador visual gemma_300m. La cabeza de accion se entrena con flow matching (peso 1.0), con las perdidas de subtask y FAST desactivadas (0.0). El estado se introduce de forma discreta (discrete state input: True) y la longitud maxima de tokens es 200.

El entrenamiento se realizo mediante fine-tune del checkpoint lerobot/pi05_base sobre el dataset qualiadev/openarm-restock-sequences-canonical-30fps-ee-grasp (LeRobot v2.1, revision 369f20f0), con 300 pasos totales, batch de 32, 12 workers, semilla 42, FSDP sobre 1 dispositivo y schedule coseno (warmup 50 pasos, pico 2.5e-5, decaimiento a 2.5e-6). La representacion es en espacio de efector final: el estado es la pose 16 filas atras expresada como transformacion SE(3) en los ejes de la pose actual, y las acciones son 16 poses futuras (empezando 1 fila por delante) relativas a la pose actual, con valores de gripper absolutos. El control es a 30 Hz con chunk de 16 acciones (0.53 s). Las camaras usadas son wrist_left y wrist_right, sin recorte, mientras que el slot base_0_rgb se enmascara con imagen en blanco. La innovacion destacable de esta ejecucion es precisamente la verificacion de la aumentacion de muñeca (crop y rotate) y su registro en checkpoint.json.

## Capacidades

- Generacion de acciones roboticas en espacio de efector final (16 acciones por chunk a 30 Hz) condicionadas a imagenes de muñeca izquierda y derecha.
- Condicionamiento por prompt de tarea: el servidor solo acepta el prompt exacto `restock-shelf-from-front-box` y rechaza cualquier otro.
- Representacion de estado de 20 dimensiones con poses 6D y gripper por mano.
- Composicion de acciones relativas sobre la pose actual para devolver poses absolutas.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking.
- No es un modelo conversacional ni multilingue: no hay capacidades de lenguaje general utilizables.
- No entrenado para tareas distintas al restock de estanteria desde el frente.

## Casos de uso

- Verificacion de pipeline de entrenamiento: permite comprobar que una ejecucion con augment_wrist activado completa y que checkpoint.json registra la configuracion, como parte de tests de integracion del stack openpi.
- Reproducibilidad de configuraciones: sirve como referencia concreta de un run config (learning rate, schedule, batch, semilla) para replicar experimentos sobre el mismo dataset.
- Prueba de servido end-to-end: valida que el servidor de politicas arranca, lee checkpoint.json y anuncia correctamente nombres de estado, camaras, recortes, fps y prompts entrenados.
- Validacion de conversion JAX a PyTorch: al publicarse solo pesos JAX, es util para probar el flujo de conversion antes de servir.
- Referencia de representacion en espacio de efector final: documenta de forma explicita el formato de estado/accion SE(3) relativo, util para implementar el bridge de un robot openarm-ee.
- Pruebas de rechazo de prompts: valida el comportamiento del servidor al recibir prompts distintos del entrenado.
- No debe usarse como politica en robot, en produccion ni en evaluacion de rendimiento de tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated" y el directorio eval/ solo contiene resultados cuando el modelo ha sido evaluado, lo cual no es el caso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 32.3 GB e incluye pesos JAX en bfloat16, por lo que el checkpoint completo probablemente requiere del orden de decenas de GB en memoria, aunque no se confirma.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del backbone (gemma_2b + gemma_300m) se situaria en el rango de GPU de datacenter, pero no hay dato oficial.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: servidor de politicas del stack openpi (`start_policy_server.sh` en policies/openpi) tras convertir los pesos JAX a PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pi05-ml515-augment-wrist-check | no disponible (gemma_2b + gemma_300m) | 200 tokens | other | Hugging Face, 0 descargas | Checkpoint de verificacion, 300 pasos, no evaluado, no usable en robot |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva este fine-tune |
| Otros fine-tunes pi05 sobre OpenArm | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo 300 pasos: el autor indica explicitamente que no debe ejecutarse en un robot.
- No evaluado: no hay benchmarks ni validacion de tareas.
- Uso previsto declarado como "None": es una comprobacion de pipeline, no una politica.
- Solo acepta un unico prompt (`restock-shelf-from-front-box`); el servidor rechaza cualquier otro.
- Solo se publican pesos JAX; es necesaria conversion a PyTorch antes de servir.
- Licencia "other": no se detallan condiciones de uso comercial; debe revisarse antes de cualquier uso.
- Sesgos conocidos: no disponibles; al ser un modelo de control roboticos sobre un dataset concreto, hereda las limitaciones de dicho dataset.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero las acciones generadas no son fiables dado el escaso entrenamiento.
- Limitaciones de idioma y contexto: el contexto de 200 tokens y la ausencia de capacidades linguisticas generales lo inhabilitan para tareas de texto.
- No apto para produccion bajo ninguna circunstancia segun la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-ml515-augment-wrist-check
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-restock-sequences-canonical-30fps-ee-grasp/tree/369f20f0eb7d026fd2b4812afb19c130485a9ba1
