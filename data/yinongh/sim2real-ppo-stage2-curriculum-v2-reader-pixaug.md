# yinongh/sim2real-ppo-stage2-curriculum-v2-reader-pixaug

## Resumen

El modelo `yinongh/sim2real-ppo-stage2-curriculum-v2-reader-pixaug` es un conjunto de checkpoints de un refinador de acciones (action refiner) entrenado con PPO para una tarea de robótica de inserción de clavija en enchufe (peg-in-hole) con orientación inclinada, sobre un brazo Franka en el simulador Isaac Gym. No es un modelo de lenguaje: es un artefacto de aprendizaje por refuerzo para control robótico, publicado por el usuario yinongh en Hugging Face el 11 de diciembre de 2026.

La política base —una diffusion policy CNN-UNet que consume profundidad y lecturas de fuerza (wrench) con un oráculo 3D AGOS, identificada como run `20261114_134557`— permanece congelada; este repositorio contiene únicamente el refinador entrenado en la etapa 2 de un currículo, que se apoya sobre un checkpoint de la etapa 1. El refinador es "ciego" (blind), es decir, no recibe entrada visual directa en su definición de política, aunque el pipeline incluye aumentación de píxeles del oráculo AGOS durante el entrenamiento.

Su relevancia es acotada y muy específica: documenta un flujo de sim2real con currículo por fases para una tarea de ensamblaje de precisión, con checkpoints intermedios cada 10 actualizaciones de PPO y una evaluación cerrada sobre conectores vistos, no vistos y reales. No hay información sobre arquitectura interna del refinador, número de parámetros ni licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Refinador de acciones sobre política base de difusión (CNN-UNet con profundidad y wrench); arquitectura interna del refinador no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (diccionario `torch.save` con claves `actor`, `critic`, `normalizer`, estados del optimizador, `iteration`, `config`, `base_checkpoint`, `base_state_sha256`) |

## Arquitectura y entrenamiento

El refinador se entrena con PPO sobre una política base congelada de tipo diffusion policy (CNN-UNet) que procesa mapas de profundidad y lecturas de fuerza, con un oráculo 3D AGOS. La etapa 2 arranca desde el checkpoint `stage1_start/iteration_01200.pt` (continuación con reader aumentado de píxeles, run `refiner200_ppo_reader_cont_pixaug/20261130_144435`) y se ejecuta con `SCOPE=frozen`, es decir, solo se actualiza el refinador.

El entrenamiento usa 7 rangos × 1024 entornos en GPU A100, con 50 actualizaciones por fase. El currículo ensancha el giro de inicio de contacto de 90° a 180° (180° a partir de la fase 24) y mueve la ventana de activos por la biblioteca en orden A → B → C → D, con puerta de avance cuando la tasa de éxito agrupada en la ventana de entrenamiento alcanza ≥ 0,8. La aumentación de píxeles del oráculo AGOS emplea `occlusion_prob` 0,3, desplazamiento de 3 px, `erode_prob` 0,8 y `shift_std_px` 0,5. El entrenamiento se detuvo manualmente durante la fase 41; el último checkpoint completo es `stage2/phase_0040/iteration_03250.pt`.

## Capacidades

- Control robótico de inserción peg-in-hole con orientación inclinada sobre brazo Franka en Isaac Gym.
- Refinamiento de acciones sobre una política base congelada (no sustituye a la política base; requiere cargarla aparte).
- Operación con entradas desplegables en modo visual: cámara AGOS más un calendario de dropout de profundidad.
- Generalización evaluada a conectores no vistos y a conectores reales, además de los vistos en entrenamiento.
- No soporta tool calling, function calling, agentes de múltiples pasos, capacidades multilingües ni modos de razonamiento tipo etiquetas think: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni generación de texto.

## Casos de uso

- Investigación en sim2real para ensamblaje de precisión: usar los checkpoints de la etapa 2 como punto de partida para reproducir el currículo A → B → C → D y estudiar la transferencia de simulación a conectores reales.
- Evaluación comparativa de refinadores: cargar `stage2/phase_0040/iteration_03250.pt` junto con la política base y ejecutar el protocolo Closed-loop Sim2Real Eval v1 en modo `MODE=visual` para obtener la curva éxito-actualización.
- Estudio de robustez a oclusión y ruido de píxeles: la aumentación AGOS configurada permite analizar cómo afectan `occlusion_prob` y `erode_prob` a la tasa de éxito en conectores no vistos.
- Análisis de currículos por fases: los checkpoints cada 10 actualizaciones (iteraciones 1210–3250, fases 0–40) permiten trazar la evolución del rendimiento y detectar mesetas o colapsos durante el entrenamiento.
- Reutilización del refinador en tareas de inserción similares: al ser un refinador sobre política congelada, puede probarse como capa de ajuste fino sobre otras políticas base de la misma familia, siempre que se respete la interfaz de observaciones.
- Docencia y reproducción de PPO a gran escala: la configuración de 7 rangos × 1024 entornos en A100 sirve como referencia para montar entrenamientos distribuidos de RL robótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una tabla de éxito frente a actualizaciones para checkpoints cada 200 actualizaciones en `eval/`, pero indica que estará disponible "once the sweep completes"; no se incluyen cifras. El protocolo de evaluación es: semilla 0, 12 entornos × 3 rondas = 36 intentos por activo, con 5 activos vistos, 5 no vistos y 14 conectores reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,8 GB, pero no se desglosa el tamaño por checkpoint ni el de la política base (que no está incluida).
- GPU de entrenamiento documentadas: A100 (7 rangos × 1024 entornos).
- GPU recomendadas para inferencia: no disponible; al tratarse de una política de difusión CNN-UNet más un refinador, se requiere una GPU con soporte CUDA, pero no se especifica modelo ni memoria.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: carga mediante `torch.load(path, map_location="cpu", weights_only=False)`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de referencia de la misma categoría (refinadores PPO para peg-in-hole sobre Isaac Gym) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con MMLU, HumanEval, GSM8K ni métricas similares.
- La política base no está incluida en el repositorio; sin ella, los checkpoints del refinador no son utilizables de forma autónoma.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El entrenamiento se interrumpió durante la fase 41; el último checkpoint completo es la iteración 3250 de la fase 40, por lo que no representa el final previsto del currículo.
- La evaluación cerrada se realizó con una única semilla (semilla 0) y 36 intentos por activo, lo que limita la significación estadística de las tasas de éxito.
- El refinador es "ciego" por diseño y depende de la aumentación AGOS y del calendario de dropout de profundidad; cambios en esas condiciones de despliegue pueden degradar el rendimiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de un modelo de control; el riesgo principal es la brecha sim2real en conectores reales.
- Los checkpoints son diccionarios `torch.save` con estados de optimizador, lo que implica cargas con `weights_only=False` y los riesgos de seguridad asociados a la deserialización de pickle.

## Enlaces

- Hugging Face: https://huggingface.co/yinongh/sim2real-ppo-stage2-curriculum-v2-reader-pixaug
