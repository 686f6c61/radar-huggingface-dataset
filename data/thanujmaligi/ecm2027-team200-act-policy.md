# thanujmaligi/ecm2027-team200-act-policy

## Resumen

`ecm2027-team200-act-policy` es una política de robótica basada en Action Chunking with Transformers (ACT) desarrollada por el equipo AutonomousOne (Team ID ECM-200) para la Simulation Track del Singapore Embodied AI Challenge for Manufacturing (ECM 2027). Resuelve la tarea Chamber Service & Maintenance sobre el robot bimanual móvil Galbot One Golf en NVIDIA Isaac Sim 6.0.1, exponiendo el protocolo gRPC oficial `ecm27.policy.v1.Policy` para su evaluación continua de 15 minutos a 50 Hz.

El modelo combina percepción visual multi-vista (cámara de cabeza de 480x640 y dos cámaras de muñeca de 224x224, cada una procesada por un ResNet-18 de 512 dimensiones) con un estado propioceptivo de 170 dimensiones, y genera mediante un decoder Transformer de 4 capas y 8 cabezas un chunk de 50 acciones coordinadas para ambos brazos. El checkpoint entrenado ocupa 108.287.923 bytes y consigue un error L1 de validación de 0,2919 en el split `batch1`.

Es relevante como referencia reproducible y auditada de una línea base ACT para manipulación bimanual en simulación, con métricas de entrenamiento publicadas y un contenedor Docker listo para evaluación en el reto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): 3x ResNet-18 visuales + proyección 1536->256 + decoder Transformer de 4 capas y 8 cabezas + cabeza de acción 256->20 |
| Parametros totales | No disponible (checkpoint de 108.287.923 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija: 3 imágenes + estado de 170 dimensiones; salida: chunk de 50 acciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; la model card declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

La política sigue el esquema ACT clásico adaptado a manipulación bimanual. Tres cámaras (cabeza 480x640x3 RGB, muñeca izquierda y muñeca derecha 224x224x3 RGB) pasan por sendos ResNet-18 de 512 dimensiones cuyas características se concatenan (1536) y se proyectan a 256. El estado propioceptivo de 170 dimensiones se proyecta con una capa lineal 170->256. Un decoder Transformer de 4 capas y 8 cabezas procesa 50 query tokens aprendidos (50x256) junto con las características visuales y propioceptivas, y una cabeza lineal 256->20 produce un chunk de 50 acciones (20 dimensiones por paso, correspondientes a los dos efectores bimanuales).

El entrenamiento se realizó sobre el split oficial `batch1` del dataset `rocochallenge2025/ecm2027_sim_data`: 40 episodios de demostración, 40.271 muestras de entrenamiento y 10.626 de validación con stride 5. Se usó pérdida L1 y early stopping con paciencia 5. El mejor checkpoint se guardó en la época 13 (val L1 = 0,2919); la época 15 terminó con train L1 = 0,1214 y val L1 = 0,2963. No se menciona RLHF, DPO ni aumento de datos.

## Capacidades

- Generación de chunks de 50 acciones coordinadas para manipulación bimanual a partir de observaciones visuales y propioceptivas.
- Percepción visual multi-vista sincronizada (cabeza + dos muñecas).
- Control de robot bimanual móvil (Galbot One Golf) en NVIDIA Isaac Sim 6.0.1.
- Ejecución en bucle cerrado durante evaluaciones continuas de 15 minutos (45.000 pasos de control a 50 Hz).
- Exposición mediante el protocolo gRPC `ecm27.policy.v1.Policy` (edición Docker oficial `examples/policy_docker`).
- Integración con el pipeline de evaluación del ECM 2027 (señales `terminated`/`truncated` del simulador).
- No soporta tool calling, agentes de texto, razonamiento simbólico, visión generalista ni capacidades multilingües.

## Casos de uso

- Línea base reproducible para el ECM 2027: sirve como referencia auditada para que otros equipos comparen sus políticas ACT o alternativas sobre la tarea ChamberServiceTask con el mismo protocolo gRPC y las mismas métricas.
- Investigación en imitación bimanual: permite estudiar el efecto del chunking de 50 acciones y del early stopping sobre el error L1 en tareas de servicio de cámara.
- Desarrollo de pipelines de despliegue robótico en Isaac Sim: el contenedor Docker con gRPC facilita probar integraciones con el simulador sin reentrenar.
- Benchmarking de percepción multi-vista: al usar tres cámaras con ResNet-18 independientes, es útil para medir la contribución de cada vista (cabeza vs. muñecas) en tareas de precisión.
- Prototipado de control a 50 Hz: el chunk de 50 acciones permite evaluar latencias y throughput de inferencia en un escenario realista de control continuo.
- Formación y docencia en robótica de imitación: el repositorio incluye montajes visuales, GIF de rollout y curvas de entrenamiento que sirven como material didáctico.
- Punto de partida para fine-tuning en tareas de manufactura: al ser Apache 2.0 y estar entrenado sobre `ecm2027_sim_data`, se puede adaptar a subtareas concretas del reto.

## Benchmarks y rendimiento

Métricas de entrenamiento y validación publicadas en la model card (split `batch1`, 40 episodios, 40.271 muestras de train y 10.626 de validación con stride 5):

| Epoca | Train L1 | Val L1 | Mejor Val L1 | Notas |
|---|---|---|---|---|
| 01 | 0,3726 | 0,3655 | 0,3655 | Convergencia inicial |
| 04 | 0,2076 | 0,3137 | 0,3137 | Transiciones de subtarea aprendidas |
| 08 | 0,1575 | 0,3052 | 0,3052 | Refinamiento de contacto fino |
| 13 | 0,1287 | 0,2919 | 0,2919 | Mejor checkpoint guardado |
| 15 | 0,1214 | 0,2963 | 0,2919 | Última época (paciencia 5) |

Comparativa con líneas base en validación ventaneada (10 episodios):

| Metodo | L1 |
|---|---|
| Media de acciones del set de entrenamiento | 0,7030 |
| Hold-last timestep | 0,2116 |
| ACT entrenado (ep. 13) | 0,2919 |

El modelo supera la línea base de media en un 58,5 % y queda a 0,08 del hold-last, generando trayectorias bimanuales coordinadas de 50 pasos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 108 MB, por lo que la inferencia en fp32 ocuparía aproximadamente 0,5 GB de pesos más activaciones de tres ResNet-18 y un decoder pequeño.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4070, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: contenedor Docker oficial `examples/policy_docker` con servidor gRPC `ecm27.policy.v1.Policy`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput: no disponibles; el control opera a 50 Hz en el simulador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecm2027-team200-act-policy` | No disponible (checkpoint 108 MB) | 3 vistas RGB + estado 170-d, salida 50x20 | Val L1 = 0,2919 | Apache 2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | No disponible | 1 vista + estado, chunk variable | No comparable en esta tarea | MIT (repo original) | Repo GitHub |
| Políticas del ECM 2027 de otros equipos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas públicas con otras políticas del reto ECM 2027 en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo sobre 40 episodios del split `batch1`; la generalización a otras tareas o entornos no está demostrada.
- El error L1 de validación (0,2919) es peor que la línea base hold-last (0,2116), lo que indica que el chunking puede introducir deriva en horizontes largos.
- Depende estrictamente de las tres cámaras y del estado propioceptivo de 170 dimensiones del Galbot One Golf; no es portable a otras plataformas sin reentrenamiento.
- Solo funciona en NVIDIA Isaac Sim 6.0.1 y con el protocolo gRPC `ecm27.policy.v1.Policy`; no hay soporte para otros simuladores ni robots reales documentado.
- Sin cuantizaciones publicadas ni benchmarks de latencia; el rendimiento en tiempo real a 50 Hz no está verificado fuera del entorno del reto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del dataset `rocochallenge2025/ecm2027_sim_data`, cuyas condiciones de uso deben revisarse por separado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico ni multilingüismo; los tags declaran `en` pero no aplica.
- Riesgo de sobreajuste a las demostraciones: train L1 (0,1214) es menos de la mitad que val L1 (0,2963) en la época 15.

## Enlaces

- Hugging Face: https://huggingface.co/thanujmaligi/ecm2027-team200-act-policy
- Dataset: https://huggingface.co/datasets/rocochallenge2025/ecm2027_sim_data
- Paper original de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Repositorio del reto ECM 2027: no disponible en la información proporcionada
- Contenedor Docker oficial (`examples/policy_docker`): no disponible como URL en la información proporcionada
