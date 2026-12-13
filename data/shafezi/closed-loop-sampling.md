# shafezi/closed-loop-sampling

## Resumen

Closed-Loop Adaptive Sampling on a Generative Ocean Model es un conjunto de pesos publicados por Shayesteh Hafezi y Alan Papalia que implementa un sistema de prediccion oceanica regional basado en difusion latente. No se trata de un modelo de lenguaje, sino de un modelo generativo geoespacial entrenado sobre campos de reanalisis de dos dominios costeros: el Mid-Atlantic Bight (MAB, a partir de la reanalisis Doppio) y el California Current System (CCS, a partir de CCSRA31). El paquete incluye, por cada region, un autoencoder compresivo y un denoiser latente entrenado con el objetivo EDM.

El modelo resuelve un problema concreto de oceanografia operativa: la planificacion de muestreos adaptativos en bucle cerrado. El sistema pronostica un ensemble de analisis en espacio latente, lo decodifica, planifica posiciones de muestreo a partir de la estadistica del ensemble y asimila observaciones mediante muestreo de difusion condicionado por observacion. Es relevante porque combina modelos generativos de difusion con asimilacion de datos y planificacion robotica en un mismo pipeline reproducible.

La arquitectura deriva de LaDCast (Zhuang y Duraisamy, 2025), adaptada a dominios oceanicos regionales. Cada region cuenta con un autoencoder de 256.388.460 parametros y un denoiser de 374.938.452 parametros. El modelo se distribuye bajo licencia MIT, con pesos en safetensors, y esta explicitamente marcado por los autores como modelo de investigacion, sin garantia de habilidad sobre datos en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder compresivo + denoiser latente con objetivo EDM (difusion latente) |
| Parametros totales | 256.388.460 (autoencoder) + 374.938.452 (denoiser) por region |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo geoespacial, no de secuencias de texto) |
| Tipos de cuantizacion | No disponible (inferencia en bf16 segun la model card) |
| Idiomas soportados | No aplica (no es modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (EMA de mejor checkpoint en validacion) |

## Arquitectura y entrenamiento

Cada region dispone de dos componentes. El autoencoder comprime 84 canales de entrada (20 niveles sigma cada uno de u, v, temperatura y salinidad, los campos dinamicos 2D zeta/ubar/vbar y la mascara binaria de agua) sobre el recorte del modelo (MAB 104 x 240, CCS 176 x 184) a un latente de 84 canales (MAB 13 x 30, CCS 22 x 23). El denoiser se entrena con el objetivo EDM sobre secuencias latentes de cuatro estados y genera con un schedule Karras de 20 pasos (rho 7, Heun, sigma 0.002-80, sigma_data 0.5).

El entrenamiento se realizo desde cero sobre las reanalisis Doppio (MAB) y CCSRA31 (CCS), sin redistribuir los datos originales. Los checkpoints publicados son los pesos EMA del mejor checkpoint en validacion, reindexados por nombre de parametro y convertidos a safetensors; cada `meta.json` registra epoca, perdida de validacion, numero de parametros y la ejecucion de entrenamiento de origen. La inferencia del paper se ejecuto en bf16 sobre una unica NVIDIA A40. Los hiperparametros completos estan en cada `training_config.yaml`.

## Capacidades

- Pronostico oceanico regional generativo: produce ensembles de estados oceanicos (u, v, temperatura, salinidad, zeta, ubar, vbar) en espacio latente y los decodifica a rejilla.
- Generacion de ensembles: el denoiser muestrea multiples trayectorias latentes, habilitando estimacion de incertidumbre mediante estadistica de ensemble.
- Asimilacion de datos por difusion condicionada por observacion: integra observaciones en el muestreo para producir un analisis.
- Planificacion de muestreo adaptativo: calcula posiciones de muestreo a partir de la estadistica del ensemble (por ejemplo, estrategia `a_optimal`).
- Soporte de bucle cerrado: encadena pronostico, decodificacion, planificacion y asimilacion de forma iterativa.
- Orientado a robotica marina: el pipeline `robotics` esta pensado para flotas de vehiculos de muestreo (`--nfleet`).
- Sin capacidades de texto, codigo, vision general, tool calling ni agentes linguisticos.

## Casos de uso

- Planificacion de campanas de muestreo oceanico: el sistema genera un ensemble de pronostico, calcula estadisticas y selecciona ubicaciones de muestreo con la estrategia `a_optimal` para una flota de 50 vehiculos, optimizando donde recoger observaciones.
- Asimilacion de datos en bucle cerrado: tras recoger observaciones, el modelo las asimila mediante muestreo de difusion condicionado, actualizando el analisis sin reiniciar el pipeline.
- Investigacion en asimilacion de datos con modelos generativos: permite reproducir los experimentos del paper con pesos exactos y hashes de verificacion, util para comparar metodos de asimilacion.
- Estudio de incertidumbre en pronostico regional: el ensemble latente permite cuantificar dispersion y comparar con reanalisis de referencia en MAB y CCS.
- Desarrollo de estrategias de muestreo adaptativo: el codigo permite variar estrategia (`a_optimal`, semilla, fecha inicial) para evaluar el impacto en la calidad del analisis.
- Simulacion de operaciones de flotas roboticas marinas: el pipeline `robotics` sirve para prototipar la logica de planificacion antes de desplegar vehiculos reales.
- Reproducibilidad de resultados cientificos: la suite de equivalencia del repositorio de codigo verifica que los pesos cargados reproducen las estadisticas de sonda registradas (tolerancia 1e-5) y los hashes SHA-256 de arrays redondeados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (RMSE, skill score, etc.) ni comparaciones numericas con otros modelos; solo referencia al paper arXiv:2611.05776 para los numeros completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que la inferencia del paper se ejecuto en bf16 sobre una unica NVIDIA A40 (48 GB).
- GPU recomendadas: NVIDIA A40 (referencia del paper); por tamano de parametros (~631 M por region entre autoencoder y denoiser) es probable que quepa en GPUs consumer de gama alta, pero no se confirma en la informacion disponible.
- Cabe en GPU consumer: no confirmado; el tamano de pesos agregado del repo es de 8,1 GB, lo que sugiere viabilidad en GPUs con suficiente VRAM, pero no se especifica.
- Opciones de despliegue: repositorio de codigo propio (`pip install -e .`, `tools/download_weights.py`, `experiments/run_closed_loop.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Closed-Loop Adaptive Sampling (este) | 256 M (AE) + 375 M (denoiser) por region | No aplica | No disponible en la informacion | MIT | Pesos en HF, codigo en repo propio |
| LaDCast (Zhuang y Duraisamy, 2025) | No disponible | No aplica | No disponible | Dual: Apache-2.0 / MIT | Codigo en GitHub; pesos no confirmados |
| Otros forecasteros oceanicos regionales | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa se limita a LaDCast como ancestro arquitectonico directo; no se dispone de datos de rendimiento ni de parametros de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: los autores advierten explicitamente que no tiene garantia de habilidad sobre datos en tiempo real y que no debe usarse para navegacion ni decisiones de seguridad.
- Entrenado y evaluado sobre las mismas reanalisis (Doppio y CCSRA31): el rendimiento fuera de esos dominios o epocas no esta caracterizado.
- Dominios limitados: solo MAB y CCS; no generaliza a otras regiones sin reentrenamiento.
- Sin capacidades linguisticas ni de proposito general: no es un modelo de texto, codigo ni vision; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de alucinacion en sentido generativo: al ser un modelo de difusion, puede producir estados oceanicos plausibles pero incorrectos; la verificacion contra observaciones es imprescindible.
- Restricciones de licencia: los pesos son MIT, pero el codigo adaptado de LaDCast tiene licencia dual (Apache-2.0 para terceros, MIT para contenido original) y el repositorio fija el commit upstream en lugar de redistribuirlo.
- Datos de entrenamiento no redistribuidos: las reanalisis Doppio y CCSRA31 tienen sus propias condiciones de uso.
- Los pesos de `extras/denoiser_seed1_{mab,ccs}` no se usaron en ningun resultado del paper; no deben citarse como parte de la evaluacion.
- Los hashes de verificacion solo identifican los checkpoints publicados; reentrenar produce hashes distintos.

## Enlaces

- Hugging Face: https://huggingface.co/shafezi/closed-loop-sampling
- Paper principal (arXiv:2611.05776): https://arxiv.org/abs/2611.05776
- Paper de LaDCast (arXiv:2506.09193): https://arxiv.org/abs/2506.09193
- Repositorio LaDCast: https://github.com/tonyzyl/ladcast
- Reanalisis Doppio (Wilkin et al., 2022, Progress in Oceanography 209:102919): no disponible enlace directo en la informacion
- Reanalisis CCSRA31 (Neveu et al., 2016, Ocean Modelling 99:133-151): no disponible enlace directo en la informacion
