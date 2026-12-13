# thejoyestboy/block-stack-smwm-checkpoints

## Resumen

Block Stack World Model (SMWM) es un conjunto de checkpoints para investigación en robótica de manipulación diestra, publicado por el usuario thejoyestboy en Hugging Face. El modelo resuelve una tarea concreta: controlar una mano diestra simulada en MuJoCo para apilar cuatro cajas formando una torre estable. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un artefacto de investigación en imitation learning y world models, con siete checkpoints que cubren tanto el encoder/predictor compartido (SMWM) como seis políticas de acción entrenadas con métodos distintos.

El release incluye un archivo de código fuente autocontenido y registros completos de entrenamiento y evaluación. La política recomendada para entrada RGB es RS-IMLE con destilación, que alcanza 176/200 éxitos en el panel de desarrollo (88%). El resto de políticas emplean flow matching, ACT-JEPA, TD-MPC2 y variantes de RS-IMLE, lo que convierte al repositorio en una comparativa práctica de algoritmos de control por imitación sobre un mismo entorno.

Es relevante ahora porque expone, con métricas auditadas y código reproducible, cómo distintos paradigmas de policy learning (flow matching, destilación de políticas, world models latentes) se comportan sobre una tarea de manipulación diestra con observaciones visuales de dos cámaras. El tamaño del repositorio es de 2,9 GB y los checkpoints descargables suman aproximadamente 1,25 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acciones con flow matching (FM), con encoder visual compartido y predictor de dinámica latente (SMWM); variantes ACT-JEPA y TD-MPC2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de 8 bloques de acciones pasadas en políticas visuales; 16 en la privilegiada) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura central es un world model (SMWM) con un encoder visual compartido y un predictor de dinámica latente, sobre el que se construyen seis políticas de acción. La política de flow matching usa un transformer de acciones con anchura 512, ocho capas y ocho cabezas de atención, y predice hasta 16 bloques futuros de acciones, de los que en evaluación se ejecuta uno. Cada bloque de control contiene 22 valores de dedos y 3 de muñeca, y el agente ejecuta un bloque de cinco controles (0,5 segundos) antes de volver a observar.

El entrenamiento se realizó sobre el dataset "Modified Scripted Controller 5K": 5.000 rollouts de entrenamiento más 100 rollouts de validación separados, conservando los fallos. Las acciones limpias del controlador scriptado supervisan la imitación, mientras que las acciones ejecutadas (potencialmente ruidosas) supervisan la dinámica. Las políticas visuales reciben dos cámaras de 128×128 mosaico en 128×256, en tres instantes de observación, más ocho bloques de acciones pasadas; la política privilegiada recibe estado del simulador y 16 bloques pasados. Los hiperparámetros comunes incluyen AdamW con learning rate 3e-4, weight decay 0,01, betas 0,9/0,95, 2.000 pasos de warmup, decaimiento coseno, batch efectivo 256, EMA 0,999 y dropout de historial 0,3. La política RS-IMLE se inicializó desde el profesor RGB FM de 100K actualizaciones y se entrenó 60K actualizaciones adicionales con learning rate 1e-4 y 500 pasos de warmup, aplicando destilación con rechazo de candidatos de ruido fuera de un radio RMS de 0,0063429.

## Capacidades

- Control de una mano diestra simulada en MuJoCo para apilar cuatro cajas en torre estable.
- Políticas visuales que operan únicamente con dos cámaras RGB, sin acceso al estado del simulador en inferencia.
- Política privilegiada que consume estado completo del simulador para comparación en investigación.
- Políticas basadas en flow matching con distintos números de pasos Euler (1, 3, 10) y ajustes de time shift.
- Variantes ACT-JEPA (cabecera de acción) y TD-MPC2 (prior de política con planificación).
- Checkpoint SMWM independiente para preparación de datos latentes e inicialización de entrenamientos.
- Registros completos de episodios, configuraciones y logs de entrenamiento por checkpoint.
- No soporta tool calling, agentes multi-paso ni capacidades multilingües: es un artefacto de robótica, no un modelo de lenguaje.

## Casos de uso

- Investigación en imitation learning: comparar sobre un mismo entorno y dataset seis algoritmos de policy learning (flow matching, RS-IMLE, ACT-JEPA, TD-MPC2) con métricas auditadas y código reproducible.
- Estudio de world models latentes: usar `SMWM/model.pt` para preparar datos latentes y evaluar cómo la inicialización con un world model afecta al rendimiento de políticas posteriores.
- Destilación de políticas: reproducir el pipeline RS-IMLE + destilación que parte de un profesor RGB FM de 100K actualizaciones y mejora de 168/200 a 176/200 éxitos.
- Benchmarking de manipulación diestra: emplear el panel de desarrollo de 100 escenas × 2 semillas con 1.795 controles por episodio como referencia para nuevos métodos.
- Análisis de robustez ante ruido: comparar configuraciones con noise 0 y noise 1 entre políticas visuales y privilegiadas para estudiar sensibilidad del control.
- Docencia y divulgación en robótica: el entorno simulado y los checkpoints permiten demostrar control visual de manos diestras sin hardware físico.
- Reproducibilidad de experimentos: el archivo `source.tar.gz` y los logs permiten reconstruir el pipeline completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

Panel de desarrollo: 100 escenas de validación × 2 semillas de muestreo, 1.795 controles por episodio, MuJoCo 3.13.0, EGL, torre de cuatro cajas mantenida sin asistencia durante diez controles.

| Política | Actualizaciones | Configuración de evaluación | Éxitos |
|---|---|---|---|
| rs-imle | 60K tras inicialización RGB FM | 1 paso, noise 0 | 176/200 (88%) |
| rgb-fm | 100K | 3 pasos Euler, time shift 2, noise 0 | 168/200 (84%) |
| privilege-fm | 100K | 10 pasos Euler, noise 1 | 160/200 (80%) |
| act-jepa | 100K | cabecera de acción, 10 pasos, noise 0 | 157/200 (78,5%) |
| td-mpc | 100K etapa 1 + 50K etapa 2 | prior de política, 10 pasos, noise 0 | 150/200 (75%) |
| smwm-fm | 100K tras inicialización del encoder | 10 pasos, noise 0 | 145/200 (72,5%) |

El autor advierte que estas cifras corresponden a la mejor evaluación de desarrollo completada entre los candidatos auditados de cada familia, no a puntuaciones de test final independiente. El mismo panel se reutilizó repetidamente, por lo que diferencias pequeñas no demuestran mejoras de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los checkpoints suman aproximadamente 1,25 GB, por lo que deberían caber en GPUs de consumo con holgura.
- GPU recomendadas: no disponible; el autor indica que CUDA es recomendable para la evaluación de políticas.
- Compatibilidad con GPU de consumo: probable dada la escala de los pesos, aunque no se documenta explícitamente.
- Opciones de despliegue: evaluación mediante `scripts/evaluate_policy.py` con PyTorch, CUDA y EGL para renderizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; el evaluador permite paralelizar con `--workers`, y existe un modo `--smoke` para comprobación de instalación que no constituye medición de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Block Stack SMWM (este) | World model + políticas de imitación | Apilado de cajas con mano diestra en MuJoCo | no disponible | Historial de 8-16 bloques | no disponible | Hugging Face, 7 checkpoints |
| ACT-JEPA | Política de imitación | Manipulación | no disponible | no disponible | no disponible | Implementación incluida como variante |
| TD-MPC2 | World model + planificación | Control continuo | no disponible | no disponible | no disponible | Implementación incluida como variante |
| Flow matching (RGB FM) | Política generativa | Manipulación visual | no disponible | no disponible | no disponible | Implementación incluida como variante |

No se dispone de datos comparativos con modelos externos al repositorio; las alternativas listadas son variantes internas del mismo release.

## Limitaciones y advertencias

- Las métricas provienen de un único panel de desarrollo reutilizado; no son puntuaciones de test final independiente y no garantizan generalización.
- El panel de evaluación usa escenas de validación del mismo dataset sintético; el rendimiento en entornos reales no está documentado.
- La licencia no está especificada, lo que impide determinar si se permite uso comercial.
- El modelo está entrenado exclusivamente para una tarea (apilado de cuatro cajas) y un simulador (MuJoCo 3.13.0); no es reutilizable como política general.
- Las políticas visuales no reciben estado del simulador, pero dependen de un renderizado EGL y de dos cámaras calibradas; cambios en la configuración de cámara pueden degradar el rendimiento.
- El código fuente aún no se ha publicado en el repositorio de GitHub del autor; hasta entonces debe usarse `source.tar.gz`.
- Riesgo de sobreajuste al controlador scriptado que generó los datos de imitación, con posibles sesgos hacia sus patrones de agarre y ordenación.
- No se documentan sesgos sociales ni de idioma por no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thejoyestboy/block-stack-smwm-checkpoints
- Archivo de código fuente: https://huggingface.co/thejoyestboy/block-stack-smwm-checkpoints/resolve/main/source.tar.gz
- Repositorio GitHub de destino (pendiente de push): https://github.com/kaifanyu/block-stack-world-model
- Manifiesto de checkpoints: https://huggingface.co/thejoyestboy/block-stack-smwm-checkpoints/blob/main/checkpoints.json
- Configuración del panel de desarrollo: https://huggingface.co/thejoyestboy/block-stack-smwm-checkpoints/blob/main/configs/development_panel.json
