# wajason/tabletop-cutlery-dp

## Resumen
`wajason/tabletop-cutlery-dp` es un checkpoint de Diffusion Policy para robótica de imitación visuomotora, desarrollado por el usuario wajason (Hsiao, Yu-Jou y cols. en el proyecto Tabletop Policy Lab). Resuelve una tarea concreta de manipulación: la colocación ordenada de cubiertos en una mesa (`HCIS-CutleryArrangement-SingleArm-v0`) dentro del simulador NVIDIA Isaac Sim, usando un brazo robot Franka. El modelo se distribuye en formato LeRobot y contiene 87,35 millones de parámetros con arquitectura de política de difusión de dos codificadores ResNet-18 con Spatial Softmax.

Su relevancia radica en el protocolo de evaluación: el agente observa únicamente cámaras RGB frontal y de muñeca (480×640, recortadas a 432×576) y 9 posiciones articulares, sin acceso a poses verdaderas de los objetos. Además, la model card reporta tasas de éxito del 94,9-97,3 % en 512 episodios agrupados, comparadas con ACT (52/64) y SmolVLA (39/64) en 64 inicios comunes, lo que lo hace interesante como referencia reproducible de políticas visuomotoras en simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión con doble codificador ResNet-18 + Spatial Softmax) |
| Parametros totales | 87.350.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors de precisión no especificada) |
| Idiomas soportados | no disponible (modelo robótico; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot); repositorio de 0,3 GB |

## Arquitectura y entrenamiento
El modelo es una Diffusion Policy visuomotora que combina dos codificadores de imagen ResNet-18 con capas Spatial Softmax para extraer representaciones de las cámaras frontal y de muñeca, fusionadas con las 9 posiciones articulares del robot como estado propioceptivo. El decodificador de difusión (10 pasos de DDIM) genera trayectorias de acción condicionadas por esas observaciones, un esquema habitual para capturar la multimodalidad de las demostraciones sin perder precisión en tareas de manipulación fina.

El entrenamiento de imitación se realizó sobre el dataset `wajason/tabletop-cutlery-img`, que contiene 377 episodios, aplicando actualizaciones EMA durante 60.000 pasos. Como innovación destacable, la model card indica la existencia de una cabeza auxiliar de localización espacial que guió el entrenamiento del codificador (error de muñeca de 0,12–0,19 cm) y que se eliminó antes de la exportación para mantener compatibilidad total con LeRobot. No se detalla en la información disponible si hubo RLHF, DPO u otras fases post-entrenamiento.

## Capacidades
- Generación de trayectorias de acción visuomotoras para manipulación robótica de un brazo Franka en Isaac Sim.
- Inferencia únicamente visual y propioceptiva: usa cámaras RGB frontal y de muñeca más 9 posiciones articulares, sin poses ground-truth.
- Ejecución de una tarea específica de colocación de cubiertos sobre mesa (`HCIS-CutleryArrangement-SingleArm-v0`).
- Muestreo de acciones mediante difusión con 10 pasos DDIM.
- Compatibilidad con el ecosistema LeRobot (carga estándar de checkpoints y pipelines).
- No dispone de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento explícito.
- No tiene capacidades de visión general (descripción de imágenes, VQA) fuera de su uso como política sensora.

## Casos de uso
- Benchmark reproducible de políticas visuomotoras: el checkpoint y su script `reproduce.py eval` permiten repetir las evaluaciones de la model card (256 inicios, semilla 42) y comparar contra ACT y SmolVLA en el mismo entorno Isaac Sim.
- Validación de entrenamiento por imitación en placas RTX 4090: la repetición independiente reportada (249/256) demuestra que el modelo es apto para verificar reproducibilidad entre GPUs con el mismo protocolo Docker.
- Base para fine-tuning de tareas de ordenación de objetos: el modelo sirve como inicialización para otras tareas tabletop del proyecto Tabletop Policy Lab, reduciendo pasos de entrenamiento EMA al partir de un punto maduro.
- Investigación en aprendizaje guiado por retroalimentación de evaluación: se integra en el marco del repositorio Tabletop Policy Lab, que describe herramientas de auditoría de trazas sobre simulaciones Isaac Sim.
- Desarrollo de políticas dependientes solo de cámara para escenarios donde no se dispone de poses de objetos (por ejemplo, configuración de robots reales con solo cámaras y sensores articulares).
- Carga y ejecución dentro de pipelines LeRobot: al seguir el formato estándar de la librería, se puede integrar en scripts de evaluación o despliegue existentes sin adaptaciones del formato de pesos.
- Estudio comparativo de arquitecturas de imitación: el repositorio compañero `wajason/tabletop-sequence-dp` (política de secuencias ordenadas) y los resultados frente a ACT y SmolVLA permiten analizar el impacto de la discusión de difusión frente a políticas basadas en transformers.

## Benchmarks y rendimiento

| Evaluación | Protocolo | Éxitos | Tasa | IC 95 % Wilson |
|---|---|---:|---:|---|
| Ejecución pública original | Semilla 42, 256 episodios, ejecución única | 243/256 | 94,9 % | [91,5 %, 97,0 %] |
| Repetición independiente en RTX 4090 | Docker, idénticos 256 inicios | 249/256 | 97,3 % | [94,5 %, 98,7 %] |
| Agrupado entre GPUs | McNemar exacto p = 0,18 | 492/512 | 96,1 % | [94,0 %, 97,5 %] |
| Comparativa de 3 modelos (semilla 7) | 64 inicios comunes con ACT 52/64 y SmolVLA 39/64 | 61/64 | 95,3 % | [87,1 %, 98,4 %] |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 87,35 millones de parámetros y formato safetensors, la huella de pesos es inferior a 0,35 GB en FP32, pero no se especifica el consumo real de memoria durante la inferencia.
- GPU recomendadas: la model card cita una repetición independiente en RTX 4090; no indica modelos concretos de A100, H100 u otras GPUs.
- Cabida en GPU de consumo: sí, se ha evaluado en RTX 4090 según la información disponible; no hay datos sobre GPUs de gama inferior.
- Opciones de despliegue: librería LeRobot, con script de reproducción `reproduce.py eval` y entorno Docker para la evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (64 inicios comunes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wajason/tabletop-cutlery-dp` | 87,35 M | no disponible | 61/64 (95,3 %) | MIT | Hugging Face y GitHub Tabletop Policy Lab |
| ACT (referencia) | no disponible | no disponible | 52/64 (81,3 %) | no disponible | no disponible |
| SmolVLA (referencia) | no disponible | no disponible | 39/64 (60,9 %) | no disponible | no disponible |
| `wajason/tabletop-sequence-dp` | no disponible | no disponible | no disponible | MIT (según etiqueta de licencia del autor) | Hugging Face |

La comparativa solo aporta datos de los tres modelos evaluados en la model card; para ACT y SmolVLA no se dispone de sus especificaciones técnicas en la información proporcionada.

## Limitaciones y advertencias
- Tarea muy restringida: el modelo está entrenado únicamente para `HCIS-CutleryArrangement-SingleArm-v0` en Isaac Sim y no se reporta generalización a otros entornos, objetos o brazos distintos del Franka.
- No procesa texto ni lenguaje natural; los idiomas soportados figuran como no disponibles y no hay capacidad de interfaz conversacional.
- No dispone de cabeza de localización en la versión exportada (fue eliminada antes de la exportación), por lo que la evaluación depende exclusivamente de las cámaras RGB y las posiciones articulares.
- El rendimiento se mide en simulación; la transferencia al mundo real (sim-to-real) no se documenta en la información disponible.
- Sesgos conocidos: no se reportan sesgos específicos, pero la distribución del dataset (377 episodios) acota el rango de configuraciones de mesa y cubiertos cubierto.
- Riesgo de alucinación equivalente al de una política de difusión: las trayectorias generadas pueden ser plausibles pero inválidas físicamente fuera de la distribución de entrenamiento; el protocolo Wilson reportado solo acota la tasa de éxito en los inicios evaluados.
- Licencia MIT: permite uso comercial y modificación, pero la información disponible no aclara restricciones de atribución ni la licencia de los componentes de Isaac Sim utilizados para la evaluación.
- Las cifras de rendimiento provienen de la model card del autor; no se dispone de reproducción independiente por terceros en la información consultada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wajason/tabletop-cutlery-dp
- Repositorio de código, auditorías y benchmarks: https://github.com/wajason/tabletop-policy-lab
- Dataset de entrenamiento (377 episodios): https://huggingface.co/datasets/wajason/tabletop-cutlery-img
- Política compañera de secuencias ordenadas: https://huggingface.co/wajason/tabletop-sequence-dp
- Dataset compañero de secuencias ordenadas: https://huggingface.co/datasets/wajason/tabletop-sequence-img
- Listado de modelos del autor: https://huggingface.co/wajason/models
