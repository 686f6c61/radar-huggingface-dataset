# niklastr/pbg

## Resumen

PBG (Prefix-Conditioned Boltzmann Generators) es una coleccion de checkpoints de modelos generativos de conformaciones moleculares, concretamente peptidos, publicada por el autor de Hugging Face `niklastr` y asociada al articulo *Prefix-Conditioned Boltzmann Generators* (Rindtorff & Tong, 2026). No es un modelo de lenguaje: es un generador de Boltzmann autoregresivo implementado en JAX que muestrea conformaciones moleculares condicionadas por un prefijo, un enfoque pensado para muestrear la distribucion de Boltzmann de sistemas moleculares sin necesidad de simulacion de dinamica molecular extensiva.

El repositorio pesa 24,6 GB e incluye checkpoints entrenados (`checkpoints/<id>.ckpt`), sus padres sin entrenar (`parents/<id>.ckpt`) y una linea base ROBIN (`baselines/robin_epoch_949_time.ckpt`). El manifiesto `manifest.tsv` asigna a cada fichero su rol en el articulo (por ejemplo, "Table 1: PBG 85M (D/N 768)"), su tamano y su SHA-256. La licencia es MIT, lo que facilita su reutilizacion en investigacion y en desarrollo, aunque la ausencia de una model card detallada limita la informacion disponible sobre datos de entrenamiento, contexto y rendimiento.

Su relevancia radica en que propone una alternativa autoregresiva y condicionada por prefijo a los generadores de Boltzmann clasicos basados en normalizing flows o difusion, con implementacion en JAX y checkpoints publicos para reproducir los resultados del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de Boltzmann autoregresivo, condicionado por prefijo (implementado en JAX) |
| Parametros totales | No disponible de forma agregada; el manifiesto menciona al menos una variante de 85M (PBG 85M, D/N 768) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en formato `.ckpt` de JAX; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (modelo molecular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (checkpoints JAX); manifiesto `manifest.tsv` con rol, tamano y SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es un generador de Boltzmann autoregresivo condicionado por prefijo: el modelo genera conformaciones moleculares de forma secuencial, condicionando cada paso en un prefijo dado. El nombre tecnico del repositorio (`boltzmann-generator`, `molecular-conformations`, `peptides`, `autoregressive`) confirma que el dominio de aplicacion son conformaciones de peptidos. La implementacion esta en JAX, lo que sugiere un diseno orientado a entrenamiento e inferencia diferenciables y a aceleracion en TPU/GPU mediante el ecosistema JAX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se emplearon tecnicas de RLHF o DPO, que en cualquier caso no serian el mecanismo habitual en un generador de Boltzmann. Los checkpoints incluyen tanto modelos entrenados como sus "padres" sin entrenar, lo que permite reproducir el proceso de entrenamiento desde cero mediante `scripts/create_parent_checkpoints.py`. Tambien se publica una linea base ROBIN (`baselines/robin_epoch_949_time.ckpt`) para comparar en la Tabla 1 del articulo.

## Capacidades

- Generacion autoregresiva de conformaciones moleculares de peptidos condicionada por un prefijo.
- Muestreo de la distribucion de Boltzmann de sistemas moleculares (generador de Boltzmann).
- Checkpoints entrenados y checkpoints padre sin entrenar para reproducir el entrenamiento.
- Linea base ROBIN incluida para comparacion experimental.
- Implementacion en JAX, compatible con aceleracion en GPU y TPU.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Investigacion en generadores de Boltzmann: usar los checkpoints para reproducir los resultados de la Tabla 1 del articulo y comparar con la linea base ROBIN incluida.
- Muestreo de conformaciones de peptidos: generar ensembles conformacionales condicionados por un prefijo para estudiar la distribucion de Boltzmann de peptidos sin recurrir a dinamica molecular extensiva.
- Desarrollo de metodos autoregresivos para fisica estadistica computacional: partir del codigo y los checkpoints como base para experimentar con variantes de generadores de Boltzmann condicionados por prefijo.
- Reproducibilidad de experimentos: los checkpoints padre sin entrenar permiten reconstruir el entrenamiento desde cero y verificar los resultados publicados.
- Aceleracion en hardware especializado: al estar implementado en JAX, puede desplegarse en TPU o GPU para generar grandes volumenes de conformaciones en pipelines de investigacion.
- Comparacion de metodos generativos: usar PBG frente a ROBIN como referencia en estudios comparativos de generadores de Boltzmann en peptidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia la Tabla 1 del articulo *Prefix-Conditioned Boltzmann Generators* (Rindtorff & Tong, 2026), donde se comparan los checkpoints con la linea base ROBIN, pero los valores numericos no se proporcionan en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El manifiesto menciona una variante de 85M de parametros; el repositorio completo pesa 24,6 GB, por lo que conviene descargar solo el checkpoint necesario con `hf download niklastr/pbg checkpoints/<id>.ckpt`.
- GPU recomendadas: no disponibles. Al estar implementado en JAX, es compatible con GPU NVIDIA con CUDA y con TPU.
- Cabe en GPU de consumo: no disponible; no se especifica el requisito minimo.
- Opciones de despliegue: inferencia mediante el codigo del repositorio `NiklasTR/pbg` (JAX); no se distribuyen versiones para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PBG (este modelo) | Al menos 85M en una variante; no disponible el total | No disponible | No disponible (Tabla 1 del articulo) | MIT | Checkpoints en Hugging Face |
| ROBIN (linea base incluida) | No disponible | No disponible | Linea base de la Tabla 1 | No disponible | Incluido en el mismo repo |
| Otros generadores de Boltzmann (normalizing flows, difusion) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de dominio especifico (conformaciones de peptidos): no es un modelo de proposito general ni de lenguaje.
- La model card es muy escueta: faltan datos de entrenamiento, contexto, benchmarks numericos y guias de uso en produccion.
- Los checkpoints estan en formato `.ckpt` de JAX, sin versiones cuantizadas ni formatos estandar como GGUF o safetensors.
- El repositorio completo ocupa 24,6 GB; descargar solo el checkpoint necesario es recomendable para evitar consumo innecesario de disco.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribucion mas alla de la propia licencia.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto, al no tratarse de un modelo linguistico.
- La fecha de creacion del repositorio (2026-07-04) y la referencia al articulo de 2026 indican que se trata de material muy reciente; conviene verificar la reproducibilidad de los resultados con el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/niklastr/pbg
- Codigo: https://github.com/NiklasTR/pbg
- Dataset de muestras: https://huggingface.co/datasets/niklastr/pbg_rollouts
- Articulo de referencia: *Prefix-Conditioned Boltzmann Generators* (Rindtorff & Tong, 2026)
