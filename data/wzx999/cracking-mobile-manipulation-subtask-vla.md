# wzx999/Cracking-Mobile-Manipulation-Subtask-VLA

## Resumen

Cracking-Mobile-Manipulation-Subtask-VLA es un checkpoint de un modelo vision-language-action (VLA) orientado a manipulacion movil robotica, publicado por wzx999 (Zixuan Wang y colaboradores del PKU-VaLuE-Lab). El modelo forma parte del proyecto "Cracking Mobile Manipulation: From Failure Diagnosis to Agentic Robot System" y actua como subpolitica de subtareas dentro de un sistema robotico agentico. Se construye sobre el backbone de lenguaje y vision `Qwen/Qwen3-VL-4B-Instruct`, al que se anade una cabeza de accion basada en un Diffusion Transformer (DiT) con flow-matching y atencion cruzada por capas.

El checkpoint publicado corresponde a la epoca 2 del entrenamiento (`steps_20830_pytorch_model.pt`), dentro de un schedule coseno de 10 epocas. Se ha entrenado sobre 115 conjuntos de datos puros de RoboCasa365 (65 de preentrenamiento atomico, 18 de tareas objetivo atomicas y 32 de subtareas compuestas online), con un horizonte de accion de 50 pasos y un espacio de accion de 12 dimensiones en deltas de efector final.

Es relevante porque combina un VLM de 4B con una cabeza de difusion para control continuo, lo que permite generar trayectorias de accion multimodales a partir de observaciones visuales de 224x224. Su licencia Apache-2.0 y su integracion con el ecosistema StarVLA lo hacen reutilizable para investigacion en manipulacion movil. El repositorio pesa 16,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QwenPI: backbone Qwen3-VL-4B-Instruct + cabeza de accion DiT con flow-matching y atencion cruzada por capas (36 capas) |
| Parametros totales | no disponible (repo de 16,4 GB; backbone declarado de 4B, total no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`steps_20830_pytorch_model.pt`) |

Dimensiones adicionales de la cabeza de accion: `vl_hidden_dim=2560`, `cross_attention_dim=2560`, `num_layers=36`, `num_attention_heads=40`, `attention_head_dim=64`, `action_dim=12` (`delta_ee`), `state_dim=16`, `action_horizon=50`. Resolucion de observacion: 224x224 (`train_bicubic`).

## Arquitectura y entrenamiento

El modelo sigue el diseno QwenPI: un backbone vision-language `Qwen3-VL-4B-Instruct` que procesa observaciones visuales y contexto linguistico, y una cabeza de accion Diffusion Transformer de 36 capas con flow-matching. La cabeza usa atencion cruzada por capas contra las representaciones del VLM (`cross_attention_dim=2560`), 40 cabezas de atencion de dimension 64 y un horizonte de prediccion de 50 pasos de accion. El espacio de accion es de 12 dimensiones en deltas del efector final (`delta_ee`), con un vector de estado de 16 dimensiones.

El entrenamiento emplea 115 conjuntos de datos puros de RoboCasa365: 65 de preentrenamiento atomico, 18 de tareas objetivo atomicas y 32 de subtareas compuestas online, con recorrido sin reemplazo. El checkpoint publicado corresponde a la epoca 2 de un schedule coseno de 10 epocas, con `lr_vlm=2.5e-5`, `lr_action=1e-4` y tamano de batch global de 1.536. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas continuas: produce trayectorias de 50 pasos en un espacio de accion de 12 dimensiones (deltas de efector final) a partir de observaciones visuales.
- Percepcion visual: procesa imagenes a 224x224 en modo `train_bicubic`.
- Comprension vision-lenguaje heredada del backbone Qwen3-VL-4B-Instruct.
- Ejecucion de subtareas de manipulacion movil en entornos RoboCasa365.
- Integracion como subpolitica dentro de un sistema robotico agentico (segun el titulo del proyecto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponible.

## Casos de uso

- Manipulacion movil en simulacion RoboCasa365: el modelo puede evaluarse sobre las 18 tareas atomicas objetivo con 10 ensayos por tarea (180 ensayos totales), generando acciones de efector final a partir de observaciones de 224x224.
- Subpolitica de subtareas en un sistema agentico: se usa como componente de bajo nivel que ejecuta subtareas atomicas mientras un agente de alto nivel planifica, aprovechando su horizonte de 50 pasos.
- Investigacion en VLA con backbone VLM: sirve como punto de partida para experimentos que combinen Qwen3-VL-4B con cabezas de difusion para control continuo.
- Preentrenamiento y fine-tuning sobre RoboCasa365: el checkpoint de epoca 2 puede reutilizarse como inicializacion para entrenamientos posteriores en tareas de manipulacion movil.
- Diagnostico de fallos en robotica: el proyecto marco se centra en el analisis de fallos, por lo que el modelo puede emplearse para reproducir y estudiar modos de fallo en tareas atomicas.
- Evaluacion comparativa de arquitecturas VLA: al estar integrado con StarVLA y con scripts de evaluacion multi-GPU, permite comparar QwenPI frente a otras politicas en el mismo benchmark.
- Reproduccion de resultados de investigacion: los scripts `run_robocasa_atomic_18_8gpu.sh` permiten replicar la evaluacion del paper con el checkpoint publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 16,4 GB, lo que sugiere pesos en precision completa o mixta; el backbone declarado es de 4B parametros, pero el total incluyendo la cabeza DiT no se especifica.
- GPU recomendadas: los scripts de evaluacion usan 8 GPU (`run_robocasa_atomic_18_8gpu.sh`), por lo que se asume un despliegue multi-GPU para evaluacion completa.
- Cabe en GPU consumer: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el modelo se ejecuta a traves del repositorio `Cracking-Mobile-Manipulation` (rama `training_subtask_vla`) con entornos `.venv_train` y `.venv_eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cracking-Mobile-Manipulation-Subtask-VLA | Backbone 4B + cabeza DiT (total no disponible) | no disponible | VLA para manipulacion movil | Apache-2.0 | Hugging Face, repo 16,4 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la epoca 2 de 10, por lo que no representa el modelo final del schedule de entrenamiento.
- Especifico de simulacion: entrenado exclusivamente sobre RoboCasa365; no hay evidencia de transferencia a robot real.
- Espacio de accion restringido: 12 dimensiones de deltas de efector final y estado de 16 dimensiones; no cubre otras morfologias sin reentrenamiento.
- Resolucion de observacion fija: 224x224 en modo `train_bicubic`; otras resoluciones requieren el mismo preprocesado.
- Idiomas y contexto: no disponibles, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en VLA el riesgo se traduce en acciones fisicamente invalidas.
- Sesgos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero no se aportan garantias ni evaluaciones de robustez en produccion.
- Sin descargas ni likes registrados: no hay validacion comunitaria del checkpoint.
- Dependencia de un repositorio externo y de dos entornos virtuales para su ejecucion; no hay formato GGUF ni soporte de inferencia ligera.

## Enlaces

- Hugging Face: https://huggingface.co/wzx999/Cracking-Mobile-Manipulation-Subtask-VLA
- Repositorio del proyecto: https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation
- Rama de entrenamiento y evaluacion: https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation/tree/training_subtask_vla
- Paper (PDF): https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation/blob/main/Cracking_Mobile_Manipulation__From_Failure_Diagnosis_to_Agentic_Robot_System.pdf
- RoboCasa365: https://robocasa.ai/
- BEHAVIOR-1K: https://behavior.stanford.edu/
- Harness VLA (arXiv:2607.08448): https://arxiv.org/abs/2607.08448
- StarVLA: https://github.com/starVLA/starVLA
- Contacto: wangzixuan2024@ia.ac.cn
