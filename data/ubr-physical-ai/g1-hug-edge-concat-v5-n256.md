# ubr-physical-ai/g1-hug-edge-concat-v5-n256

## Resumen

g1-hug-edge-concat-v5-n256 es un checkpoint de política de acción (action policy) desarrollado por ubr-physical-ai, obtenido mediante fine-tuning completo del modelo base nvidia/Cosmos3-Edge. Está entrenado para controlar un robot humanoide Unitree G1 simulado que se aproxima a una caja y la levanta con ambos brazos. El modelo consume una imagen de cámara de cabeza junto con dos cámaras de muñeca (un frame de 640x540) más un prompt de texto con la pose de la caja, y produce bloques de 16 acciones a 10 Hz con 29 valores cada uno: deltas de pose de cabeza y muñecas (traslación más rotación 6D) y apertura por mano.

El entrenamiento se realizó con el framework cosmos-framework (receta action_policy_g1_hug_edge), durante 500 iteraciones, con learning rate 5e-5 y decaimiento lineal, batch global de 2048, sobre 4 GPU NVIDIA B300. Se usaron 256 de las 965 episodios de entrenamiento del conjunto simulado g1_hug_v5 (Isaac Lab 3, cuatro alturas de soporte entre 0.65 y 0.80 m). Este checkpoint forma parte de una curva de eficiencia de datos (N = 64, 256, 965) y es relevante como caso de estudio de post-entrenamiento de modelos fundacionales de robótica en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica Cosmos3-Edge (arquitectura no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 1 frame 640x540 + prompt de texto; salida: chunks de 16 acciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto se usa para indicar la pose de la caja) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | PyTorch distributed checkpoint (`iter_000000500/model/`) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos3-Edge, un modelo fundacional de robótica de NVIDIA, y se post-entrena como política de acción. La entrada combina una imagen de cámara de cabeza situada por encima de las dos cámaras de muñeca (un único frame de 640x540) con un prompt de texto que describe la pose de la caja. La salida son chunks de 16 acciones a 10 Hz, con 29 valores por acción: deltas de traslación y rotación 6D para cabeza, muñeca derecha y muñeca izquierda, más un valor de apertura por mano. En la versión v5 las acciones corresponden a los objetivos de muñeca comandados por el controlador scripted y al cierre de mano.

El fine-tuning fue completo (full fine-tune) con cosmos-framework, 500 iteraciones, learning rate 5e-5 con decaimiento lineal y batch global de 2048, ejecutado sobre 4 GPU NVIDIA B300. Los datos provienen de 256 de los 965 episodios de entrenamiento del conjunto simulado g1_hug_v5 (Isaac Lab 3, cuatro alturas de soporte entre 0.65 y 0.80 m). El checkpoint es un punto de una curva de eficiencia de datos con subconjuntos anidados N = 64, 256 y 965 y semillas por grabación equilibradas. A presupuesto fijo de 500 iteraciones, cada demostración se ve menos veces a medida que N crece (aproximadamente 76, 19 y 5 pasadas respectivamente).

## Capacidades

- Generación de acciones de control para un humanoide Unitree G1 simulado: chunks de 16 acciones a 10 Hz con 29 valores por acción.
- Control bimanual: deltas de pose de cabeza, muñeca derecha y muñeca izquierda (traslación más rotación 6D) y apertura por mano.
- Condicionamiento multimodal: imagen de cámara de cabeza más dos cámaras de muñeca (640x540) y prompt de texto con la pose de la caja.
- Ejecución en bucle cerrado en simulación (Isaac Lab) con evaluación sobre semilla retenida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación en eficiencia de datos para políticas robóticas: el checkpoint es un punto de una curva N = 64/256/965 que permite estudiar cómo varía el rendimiento con el número de demostraciones a presupuesto de entrenamiento fijo.
- Evaluación de post-entrenamiento de modelos fundacionales de robótica: sirve como referencia reproducible de fine-tuning completo de Cosmos3-Edge con una receta concreta (action_policy_g1_hug_edge) y configuración resuelta publicada.
- Benchmark de manipulación bimanual en simulación: el modelo se evalúa en Isaac Lab con 4 alturas de soporte y 64 robots por altura (256 episodios), lo que permite comparar políticas en condiciones controladas.
- Estudio de control de humanoides con entrada multimodal: útil para analizar cómo un modelo fundacional traduce observaciones visuales y un prompt de pose en comandos de muñeca y cierre de mano.
- Desarrollo de pipelines de datos sintéticos: el conjunto de 965 episodios con cuatro alturas de soporte y semillas por grabación puede servir de base para generar variantes y analizar su efecto en la política.
- Prototipado académico de políticas de acción condicionadas por texto: el prompt con la pose de la caja permite evaluar el condicionamiento lingüístico en tareas de manipulación, aunque solo en simulación.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en Isaac Lab sobre semilla retenida (9001): 4 alturas de soporte x 64 robots = 256 episodios. "Level" significa caja levantada, robot de pie y tilt de la caja por debajo de 20 grados.

| Altura de soporte | 0.65 / 0.70 / 0.75 / 0.80 m (de 64) | Pooled | IC 95 % | Caídas |
|---|---|---|---|---|
| Levantamientos level | 56 / 24 / 37 / 38 | 155/256 = 60.5 % | [54.4, 66.3] | 0 |

Curva de eficiencia de datos a 500 iteraciones (mismo presupuesto): 64 demos 217/256 (84.8 %), 256 demos 155/256 (60.5 %), 965 demos 145/256 (56.6 %); el demostrador scripted obtiene 256/256. Con un segundo presupuesto declarado antes de ejecutarse (2.000 iteraciones): 965 demos 247/256 (96.5 %) y 64 demos 232/256 (90.6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 27.0 GB en pesos PyTorch distributed checkpoint, lo que da una cota inferior del espacio en disco necesario; la VRAM de inferencia no se documenta.
- GPU recomendadas: no disponible para inferencia. El entrenamiento se realizó sobre 4 x NVIDIA B300.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el autor menciona un policy server que recibe `--config-file` con `config.yaml`, y requiere `action_stats.json` en inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La política emite chunks de 16 acciones a 10 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El checkpoint es un fine-tune específico de nvidia/Cosmos3-Edge para una tarea concreta (levantar una caja con un Unitree G1 simulado) y no se proporcionan referencias a otras políticas de acción del mismo tamaño o tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g1-hug-edge-concat-v5-n256 | no disponible | no disponible | 155/256 (60.5 %) en Isaac Lab | OpenMDW 1.1 | Hugging Face (0 descargas) |
| nvidia/Cosmos3-Edge (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de política de acción para G1 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación procedente de una demo de hackathon; entrenado y evaluado únicamente en simulación y nunca ejecutado en un robot real.
- No apto para uso operativo según el propio autor.
- El rendimiento a 500 iteraciones decrece al aumentar el número de demostraciones (84.8 % con 64 demos frente a 60.5 % con 256 y 56.6 % con 965), por lo que el checkpoint no es el mejor punto de la curva a ese presupuesto.
- El conjunto de entrenamiento (g1_hug_v5) es privado; solo se publican los índices de episodios y las estadísticas de normalización.
- La salida está acoplada a la convención de acciones del controlador scripted (objetivos de muñeca y cierre de mano), lo que limita su transferencia a otros controladores.
- Requiere `action_stats.json` y `config.yaml` en inferencia; sin ellos la política no es utilizable.
- Licencia OpenMDW 1.1: deben revisarse las condiciones de uso comercial en el enlace de la licencia antes de cualquier despliegue.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática; el prompt de texto se limita a la pose de la caja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubr-physical-ai/g1-hug-edge-concat-v5-n256
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Curvas y método: https://ubr-physical-ai-rescue-brain-pipeline.static.hf.space/curves.html
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Conjunto de demostraciones (privado): ubr-physical-ai/g1_hug_v5 @ c6677869
