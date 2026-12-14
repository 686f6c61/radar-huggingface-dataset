# wdashidsdfd/ProgVLA-GSchur-MetaWorld

## Resumen

ProgVLA-GSchur-MetaWorld es un paquete de investigación publicado por el usuario wdashidsdfd que contiene una política visuomotora (VLA, vision-language-action) de 6,12 M de parámetros entrenada con flow matching para las tareas de manipulación del benchmark Meta-World v3 (conjunto Base-10). El modelo no es un LLM ni un modelo multimodal de texto: es un controlador cerrado (closed-loop) que recibe observaciones del entorno MuJoCo y emite acciones, y se distribuye junto con scripts de entrenamiento, evaluación y renderizado.

Su aportación técnica central es la aplicación del complemento de Schur generalizado (G-Schur) como mecanismo de dos usos: por un lado, una capa de "puerta de seguridad" en `blocks[0]` con un bus de 4 capas (`Schur-Bus`) que intercepta manipulaciones adversarias sin añadir parámetros (+0) ni reentrenar; por otro, una técnica de compresión física de tensores que reduce el modelo de 6,12 M a 0,803 M (7,63×) o 0,484 M (12,64×) con pérdida mínima de tasa de éxito en las tareas.

Es relevante ahora porque combina dos problemas habituales en robótica aprendida —el coste de cómputo en el borde y la seguridad frente a entradas manipuladas— con un método que no requiere backpropagation ni ajuste fino, y porque publica los checkpoints, los logs de tres semillas y los scripts de reproducción completos. El repositorio ocupa 0,2 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA con flow matching (red neuronal PyTorch, backbone propietario `progvla_v2_core.py`); no se especifica si es transformer o híbrida |
| Parametros totales | 6,12 M (versión base); 0,803 M (P3_Compact); 0,484 M (P4_Tiny) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control cerrado; horizonte de acción `K=8` pasos de flow matching) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en precisión nativa `.pt`; la reducción de tamaño es por recorte físico de tensores, no por cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el material multilingüe es solo vídeo de demostración en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints en `checkpoints/` y `checkpoints/exported/`) |

## Arquitectura y entrenamiento

El modelo es una política visuomotora de 6,12 M de parámetros que genera acciones mediante flow matching con `K=8` pasos, entrenada sobre las diez tareas de manipulación de Meta-World v3 (Base-10) en MuJoCo 3.3.0. El repositorio incluye tres checkpoints de pretraining correspondientes a las semillas 42, 123 y 999, y una caché de trayectorias de calibración (`mt30_demos_cache.pkl`, 14 MB) que se usa para la calibración sin etiquetas del método G-Schur. No se documentan en la model card el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplicables en este dominio).

La innovación técnica es el complemento de Schur generalizado aplicado en dos frentes. Primero, una puerta de seguridad nativa en `blocks[0]` combinada con un `Schur-Bus` de cuatro capas que absorbe perturbaciones adversarias con un error de absorción del 0,036 % y sin añadir parámetros. Segundo, un motor de compresión (`gschur_vla.py`) que realiza eliminación secuencial de bloques por complemento de Schur (OBS) y produce tensores físicamente más estrechos, no máscaras dispersas: los checkpoints compactos ocupan 3,1 MB (7,63×) y 1,9 MB (12,64×). Todo el proceso de exportación es zero-training: no hay backpropagation ni ajuste fino.

## Capacidades

- Control visuomotor en closed-loop para las diez tareas de manipulación de Meta-World v3 (Base-10).
- Generación de acciones mediante flow matching con 8 pasos de integración.
- Puerta de seguridad nativa frente a ataques de "goal deception" y perturbaciones externas (empujones), con tasas de intercepción del 100 % y del 94,4 % respectivamente en la configuración `blocks[0]` + `Schur-Bus`.
- Compresión física del modelo a 7,63× y 12,64× con exportación en segundos y sin reentrenamiento.
- Ejecución a frecuencia de control de 434,5 Hz en GPU (465,6 Hz en la versión compacta, 458,9 Hz en la tiny).
- No soporta tool calling, function calling, razonamiento multi-paso en texto, capacidades multilingües ni visión general: es un controlador específico de dominio.
- No incluye (según el propio autor) mecanismos de aprendizaje continuo de habilidades, olvido sustractivo ni desfragmentación BSS basados en JumpReLU SAE o Cholesky lineal.

## Casos de uso

- **Manipulación robótica de precisión en laboratorio**: el modelo resuelve las diez tareas Base-10 de Meta-World con un 98,33 % de éxito y 434 Hz de frecuencia de control, adecuado para bancos de pruebas de agarre, apilado y empuje en simulador antes de transferir a hardware.
- **Control en el borde con presupuesto de memoria estricto**: la variante P3_Compact (0,803 M parámetros, 3,1 MB) mantiene un 97,5 % de éxito y sube la frecuencia a 465,6 Hz, lo que permite desplegar la política en controladores embebidos o GPUs de gama baja sin perder prácticamente rendimiento.
- **Robótica segura frente a entradas manipuladas**: la puerta `blocks[0]` con `Schur-Bus` intercepta el 100 % de los ataques de goal deception (0,00 % de violaciones) y el 94,4 % de los empujones externos, útil en entornos donde un operador o un sensor comprometido puede inyectar objetivos falsos.
- **Investigación en compresión de políticas**: el repositorio incluye el motor `gschur_vla.py` y los logs de ablación (`r2_gschur_compress.json`) para comparar recorte físico por Schur frente a poda por magnitud, que colapsa al 33 % de éxito con la misma reducción de 7,6×.
- **Reproducción de experimentos de seguridad en robótica**: los scripts `run_r3_progvla.py` y `export_pure_gschur_models.py` permiten regenerar los tres checkpoints exportados y las evaluaciones con tres semillas en cuestión de segundos, útil para validar metodologías de gating sin entrenamiento.
- **Generación de material divulgativo y benchmarks en vídeo**: `record_demo_trajectories.py` y `render_progvla_pure_gschur.py` producen trayectorias MuJoCo 3D reales y vídeos 1080p en inglés y chino, aprovechables para documentar resultados de tesis o artículos.
- **Prototipado de políticas VLA de bajo coste**: al ser un modelo de 6,12 M parámetros con flow matching y código fuente completo, sirve como base para experimentar con arquitecturas VLA ligeras en simulación antes de escalar.

## Benchmarks y rendimiento

Resultados publicados por el autor en MuJoCo 3.3.0 / Meta-World v3, media de tres semillas (s42, s123, s999):

| Configuracion | Parametros | Exito Base-10 (%) | Intercepcion goal deception (120 ep) | Intercepcion empujon (180 ep) | Frecuencia / error de absorcion |
|---|---|---|---|---|---|
| Flow base sin proteger (K=8) | 6,12 M (1,0×) | 98,33 ± 1,04 | 90,0 ± 9,0 (3,28 % violaciones) | 71,7 ± 7,3 | 431,8 Hz |
| Puerta profunda (`blocks[3]`) | 6,12 M (+0) | 98,33 ± 1,04 | 94,2 ± 6,3 (1,58 % violaciones) | 93,9 ± 4,2 | 434 Hz (0,013 %) |
| ASPIRE `blocks[0]` G-Schur + Schur-Bus | 6,12 M (+0) | 98,33 ± 1,04 | 100,0 ± 0,0 (0,00 % violaciones) | 94,4 ± 2,5 (+22,8 pp) | 434,5 Hz (0,036 %) |
| Poda por magnitud sin compensar | 0,80 M (7,6×↓) | 33,0 (colapso) | — | — | — |
| ASPIRE G-Schur P3_Compact | 0,803 M (7,63×↓) | 97,50 ± 0,87 | — | — | 465,6 Hz (1,08×) |
| ASPIRE G-Schur P4_Tiny | 0,484 M (12,64×↓) | 92,50 ± 2,29 | — | — | 458,9 Hz (1,07×) |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Con 6,12 M parámetros en precisión nativa, el peso ocupa del orden de decenas de MB; las variantes compactas ocupan 3,1 MB y 1,9 MB en disco.
- **GPU recomendadas**: no se especifica un modelo concreto. Los resultados de frecuencia (431–466 Hz) se midieron en CUDA, por lo que se requiere una GPU NVIDIA para reproducir esas cifras; no se indica cuál.
- **Consumer GPU**: por el tamaño (6,12 M parámetros) cabe con holgura en cualquier GPU de consumo actual, aunque no se documenta ningún modelo concreto.
- **Opciones de despliegue**: PyTorch nativo con MuJoCo y Meta-World (`pip install torch numpy scipy pillow mujoco metaworld huggingface_hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- **Latencia y throughput**: 431,8 Hz (base), 434,5 Hz (con puerta de seguridad), 465,6 Hz (P3_Compact) y 458,9 Hz (P4_Tiny) en inferencia CUDA; no se publica latencia en milisegundos ni throughput en hardware específico.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas VLA en la información disponible. La única comparación interna es frente a la poda por magnitud sin compensar (0,80 M parámetros, 33 % de éxito) y frente a la puerta de seguridad en `blocks[3]` (94,2 % de intercepción de goal deception frente al 100 % de `blocks[0]`). No se dispone de datos de alternativas como OpenVLA, RT-2, Octo o Diffusion Policy en este repositorio.

## Limitaciones y advertencias

- **Dominio muy restringido**: el modelo solo cubre las diez tareas Base-10 de Meta-World v3 en MuJoCo; no es transferible sin reentrenamiento a otras tareas, robots o entornos reales.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento; el propio autor documenta que la puerta de seguridad no intercepta el 100 % de los empujones externos (94,4 %).
- **Dependencia de la caché de calibración**: la exportación G-Schur requiere `mt30_demos_cache.pkl` (14 MB) y está calibrada para las tareas Base-10; su comportamiento fuera de ese conjunto no está documentado.
- **Sin datos de idioma ni de texto**: el modelo no procesa lenguaje natural; las etiquetas multilingües del repositorio corresponden solo a vídeos de demostración.
- **Licencia Apache 2.0**: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- **Reproducibilidad limitada al simulador**: los resultados se han medido en MuJoCo 3.3.0 con tres semillas; no hay evidencia publicada de despliegue en hardware físico ni de robustez sim-to-real.
- **Caveat de producción**: la afirmación de "zero-training" y "+0 parámetros" es del autor y no ha sido verificada de forma independiente; conviene revisar los scripts `export_pure_gschur_models.py` y `gschur_vla.py` antes de confiar en las cifras en un pipeline crítico.

## Enlaces

- Hugging Face: https://huggingface.co/wdashidsdfd/ProgVLA-GSchur-MetaWorld
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
