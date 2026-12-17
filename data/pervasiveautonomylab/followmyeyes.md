# PervasiveAutonomyLab/FollowMyEyes

## Resumen

FollowMyEyes es un modelo de prediccion de scanpaths (trayectorias visuales) publicado por PervasiveAutonomyLab, orientado a tareas de eye-tracking y seguridad en IA. El modelo se distribuye bajo licencia MIT, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face, y ocupa un repositorio de 32,1 GB en formato PyTorch.

Los tags del repositorio indican que el modelo esta vinculado a un articulo arXiv (2604.08766) y que su caso de estudio principal es el ataque backdoor (puerta trasera) sobre sistemas de prediccion de scanpaths. Esto lo convierte en una pieza relevante para investigadores que estudian la robustez de modelos de eye-tracking frente a manipulaciones adversariales, un area poco cubierta por los modelos generativos habituales.

No se dispone de informacion publica sobre arquitectura, numero de parametros, contexto ni datos de entrenamiento en la informacion proporcionada, por lo que la ficha refleja unicamente los metadatos verificables del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 32,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. Los tags indican que se trata de un modelo de prediccion de scanpaths, lo que sugiere una arquitectura orientada a modelar secuencias de fijaciones visuales (posiblemente basada en transformers o redes recurrentes), pero no se confirma ni el tipo de bloque, ni el numero de capas, ni la dimension de los embeddings.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. El tag `backdoor-attack` y la referencia al paper arXiv 2604.08766 sugieren que el entrenamiento o la evaluacion del modelo incluye la inyeccion de un backdoor controlado, pero no se detalla el mecanismo en la informacion proporcionada.

## Capacidades

- Prediccion de scanpaths: generacion de trayectorias visuales de fijaciones oculares, segun los tags `scanpath-prediction` y `eye-tracking`.
- Modelado de comportamiento visual: adecuado para tareas de atencion visual y analisis de patrones de mirada.
- Evaluacion de seguridad: el tag `backdoor-attack` indica que el modelo se usa para estudiar ataques de puerta trasera en sistemas de eye-tracking.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.
- No se documenta soporte multilingue.

## Casos de uso

- Investigacion en seguridad de modelos de eye-tracking: el modelo permite reproducir ataques backdoor sobre sistemas de prediccion de scanpaths y evaluar su robustez frente a entradas manipuladas.
- Analisis de atencion visual en interfaces: prediccion de donde miraria un usuario ante un diseno de UI o una pagina web, util para estudios de usabilidad.
- Evaluacion de sistemas de asistencia a la conduccion: modelado de la mirada del conductor para detectar distracciones o patrones anomalos.
- Deteccion de anomalias en biometria ocular: comparacion de scanpaths generados frente a trayectorias reales para identificar comportamientos sospechosos.
- Benchmark de robustez adversarial: uso del modelo como banco de pruebas para comparar defensas contra backdoors en modelos de vision y eye-tracking.
- Investigacion academica en ciencias cognitivas: simulacion de trayectorias visuales para contrastar hipotesis sobre atencion y percepcion.
- Auditoria de pipelines de eye-tracking en produccion: verificacion de que un modelo desplegado no ha sido comprometido con puertas traseras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,1 GB, lo que sugiere pesos en precision completa o mixta; la VRAM necesaria dependera del tamano real del modelo y del lote de inferencia.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que requiera GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente memoria, pero no se confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El modelo se distribuye en formato PyTorch, por lo que el despliegue requeriria cargarlo directamente con PyTorch o convertirlo a otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La categoria (prediccion de scanpaths con analisis de backdoor) es especifica y no se han listado alternativas en los metadatos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de prediccion de scanpaths, el riesgo relevante es la generacion de trayectorias irreales, no la alucinacion textual.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Caveat para produccion: el tag `backdoor-attack` indica que el modelo puede contener o modelar una puerta trasera intencionada; no debe desplegarse en produccion sin auditar su comportamiento.
- El repositorio es muy grande (32,1 GB) y no se documenta cuantizacion, lo que puede dificultar el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/PervasiveAutonomyLab/FollowMyEyes
- Paper arXiv: https://arxiv.org/abs/2604.08766
