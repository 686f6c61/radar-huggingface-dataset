# zhuhz22/RL_course_project

## Resumen

`zhuhz22/RL_course_project` es un repositorio de checkpoints publicado en Hugging Face por Hongzhou Zhu para un proyecto de curso titulado "Reward Optimization and Diffusion Consistency in Diffusion Reinforcement Learning". No es un modelo de lenguaje generativo, sino un conjunto de pesos de una red de velocidad (velocity network) de 3,62 millones de parametros entrenada para tareas sinteticas de difusion de baja dimension (1024 dimensiones), no para texto ni imagenes.

El proyecto compara tres algoritmos de aprendizaje por refuerzo aplicados a modelos de difusion y flow matching: Flow-GRPO, DiffusionNFT y DiffusionART. El objetivo es diagnosticar si el campo de velocidad actualizado por RL sigue siendo coherente con su propia distribucion de puntos finales, comparando la ODE probabilistica (PF-ODE) con la SDE inversa. El modelo base es un MLP con `hidden=384`, `depth=3`, `time_dim=64` y `linear_skip=true`.

Es relevante como material reproducible de investigacion en RL sobre modelos generativos, no como componente listo para produccion. El repositorio contiene unicamente checkpoints (2,3 GB), el paper final y un mapa de correspondencia entre figuras y ficheros; el codigo de entrenamiento y las metricas se distribuyen por separado en el tarball de entrega del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de velocidad para flow matching / difusion (`hidden=384`, `depth=3`, `time_dim=64`, `linear_skip=true`) |
| Parametros totales | 3,62 M (red de velocidad) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de dimension 1024) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `float32`, sin versiones cuantizadas) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (dict con `model`, `step`, `config`, `extra`) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa que parametriza el campo de velocidad de un modelo de flow matching sobre un espacio sintetico de 1024 dimensiones. Se evaluan dos tareas: una capa esferica (`radius=1`, `sigma=0.05`) y una mezcla de 8 modos en anillo (`ring_radius=2`, `blob_std=0.15`, `resid_std=0.05`). El entrenamiento parte de modelos deliberadamente subentrenados (ladders de preentrenamiento de hasta 5000 pasos para la esfera y 500 para el anillo) y aplica despues RL con recompensas direccionales lineales, cuadraticas o con penalizacion radial.

Se comparan Flow-GRPO, DiffusionNFT y DiffusionART, junto con lineas base como ReFL, RFT, RWR y continuacion supervisada. La matriz principal de la esfera incluye 45 ejecuciones y la del anillo 30, con 3 semillas en la mayoria de configuraciones. Tambien se realiza un barrido de coeficiente KL en Flow-GRPO (8 valores de beta x 3 semillas) y una ablacion de inicio subentrenado a 200, 300 y 500 pasos. Los checkpoints de RL son solo pesos (se elimino el estado del optimizador, pasando de 42 MB a 14 MB por fichero).

## Capacidades

- Generacion de muestras sinteticas en 1024 dimensiones mediante muestreo ODE determinista (40 o 100 pasos) desde una normal estandar.
- Modelado de distribuciones multimodales simples: capa esferica y mezcla de 8 modos en anillo.
- Optimizacion de recompensa via RL (Flow-GRPO, DiffusionNFT, DiffusionART) sobre el campo de velocidad.
- Diagnostico de coherencia entre PF-ODE y SDE inversa mediante sondas de velocidad directa.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL sobre modelos de difusion: los checkpoints permiten reconstruir las figuras 2, 3, 5, 6, 7 y 8 del paper cargando los pesos con el codigo `tdrl` del tarball de entrega y ejecutando `sample_ode`.
- Estudio de coherencia ODE/SDE en modelos de flow matching: los checkpoints de `rl_main` y `rl_kl` permiten comparar como el ajuste por RL altera la concordancia entre el campo de velocidad y la distribucion de puntos finales.
- Analisis de sensibilidad al coeficiente KL: el barrido `rl_kl` (8 valores de beta x 3 semillas) sirve para estudiar el compromiso entre recompensa y fidelidad a la distribucion preentrenada.
- Docencia en cursos de aprendizaje por refuerzo profundo: el proyecto esta disenado como entrega academica (深度强化学习及其应用, 2026312302) y los checkpoints permiten a estudiantes inspeccionar el efecto de cada algoritmo.
- Comparacion de algoritmos RL para difusion: las matrices `rl_main` y `rl_ring` permiten contrastar GRPO, NFT, ART, ReFL, RFT y RWR bajo las mismas condiciones y semillas.
- Validacion de implementaciones propias: el formato de checkpoint (`model`, `step`, `config`, `extra`) y el manifiesto SHA-256 (`manifest.csv`) facilitan verificar la integridad de pesos y configuraciones al replicar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona valores concretos de medias de muestreo ODE de 100 pasos para la escalera de preentrenamiento de la esfera (17,93 / 7,44 / 3,30 / 2,08 en los pasos 200, 300, 400 y 500) y una similitud coseno de 0,852 para ART cuadratico en la seccion 5.4, pero las metricas completas residen en el tarball de entrega (`outputs/figures/main_sphere/final_summary.csv`, `outputs/diagnostics*/`, `outputs/figures/kl_sphere/kl_summary.csv`), no en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por checkpoint (3,62 M de parametros en `float32`, unos 14 MB por fichero `.pt`); el muestreo con 2048 muestras en 1024 dimensiones requiere memoria adicional para los tensores intermedios, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; el ejemplo de la model card ejecuta el muestreo en CPU (`make_time_grid(40, "cpu")`). Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con PyTorch (`torch.load`) y el codigo `tdrl` del tarball de entrega (`tdrl.models.build_model`, `tdrl.flow.sample_ode`, `tdrl.utils.load_model_state`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje ni un modelo generativo de proposito general, sino un conjunto de checkpoints academicos de 3,62 M de parametros para experimentos sinteticos de RL sobre difusion; no hay modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde instrucciones; cualquier uso fuera de los experimentos sinteticos de difusion es inviable.
- Licencia no disponible: no se especifica permiso de uso comercial ni condiciones de redistribucion, por lo que no debe asumirse ningun derecho de uso en produccion.
- Los checkpoints de RL son solo pesos (sin estado del optimizador), por lo que no permiten reanudar el entrenamiento tal cual; solo inferencia y diagnostico.
- El codigo de entrenamiento, las metricas y los diagnosticos no estan en el repositorio de Hugging Face; sin el tarball de entrega del curso (`tdrl/`) los checkpoints no son directamente utilizables.
- El modelo esta entrenado exclusivamente sobre distribuciones sinteticas de 1024 dimensiones (capa esferica y mezcla de 8 modos en anillo); no generaliza a datos reales.
- Los resultados del paper dependen de semillas concretas y de modelos de partida deliberadamente subentrenados; las conclusiones sobre coherencia ODE/SDE no deben extrapolarse a modelos de difusion a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhuhz22/RL_course_project
- Paper final (referenciado en la model card): `paper/Diffusion_RL_Final.pdf`
- Mapa de correspondencia paper-codigo: `paper/PAPER_SOURCE_MAP.md`
- Manifiesto con SHA-256: `manifest.csv`
- Referencias arXiv citadas en los tags: arxiv:2505.05470, arxiv:2509.16117, arxiv:2610.12572, arxiv:2011.13456
