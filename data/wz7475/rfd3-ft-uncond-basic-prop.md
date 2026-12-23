# wz7475/rfd3-ft-uncond-basic-prop

## Resumen

`wz7475/rfd3-ft-uncond-basic-prop` es un conjunto de seis checkpoints de RFdiffusion3 (RFD3) obtenidos mediante ajuste fino incondicional sobre propiedades estructurales de proteinas. Lo publica el usuario wz7475 como material reproducible del paper de "property steering" sobre RFD3, y cada checkpoint corresponde a una propiedad concreta (SASA, contenido de helice secundaria `ss_helix` y radio de giro `radius_gyration`) y a una direccion (grupo alto o grupo bajo), sin anadir nuevas entradas ni flags al modelo: la direccion viene determinada unicamente por el checkpoint.

El modelo parte del checkpoint base publicado `rfd3_latest.ckpt` (epoca 570, pesos EMA) y se ajusta durante 10 epocas (`epoch-0580`, semilla 42, experimento Hydra `finetune_prop_uncond`) sobre los 240 disenos de un unico grupo de la propiedad. El grupo alto genera el brazo `ftu_up_e10` y el grupo bajo el brazo `ftu_down_e10`. Es relevante ahora porque permite estudiar hasta que punto el ajuste fino incondicional desplaza propiedades globales de proteinas generadas sin condicionamiento explicito, un punto clave para evaluar si el "steering" de propiedades en modelos generativos de proteinas funciona sin modificar la arquitectura.

El repositorio ocupa 16,1 GB y contiene seis ficheros `.ckpt` de aproximadamente 2,69 GB cada uno, con hashes SHA-256 publicados. No es un modelo de lenguaje: es un modelo de diseno generativo de proteinas basado en difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFD3 (`rfd3.model.RFD3.RFD3`): tokenizador con Pairformer (2 bloques, sin triangle attention ni triangle multiplication), modulo de difusion con sampler AF3, `c_s=384`, `c_z=128`, `c_atom=128`, `c_atompair=16` |
| Parametros totales | no disponible (cada checkpoint ocupa 2.690.278.819 bytes en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: generacion de estructuras de proteinas, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other |
| Formato de pesos | checkpoint PyTorch (`.ckpt`), seis ficheros diferenciados por propiedad y direccion |

## Arquitectura y entrenamiento

RFD3 es un modelo de difusion para generacion y diseno de estructuras de proteinas. En esta version la arquitectura es la publicada por el autor original: el tokenizador usa codificacion de posicion relativa (`r_max=32`, `s_max=2`) y dos bloques Pairformer sin atencion triangular ni multiplicacion triangular, con atencion con sesgo de pares (`n_head=16`, `kq_norm=true`). El modulo de difusion emplea el sampler AF3 con 100 pasos (`num_timesteps=100`, `min_t=0`, `max_t=1`), `sigma_data` tomado del modulo de difusion, `s_min=0.0004`, `s_max=160`, `p=7`, `gamma_0=0.8`, `gamma_min=1.0`, `noise_scale=1.003` y `step_scale=1.5`. La guia libre de clasificador esta desactivada por defecto (`use_classifier_free_guidance=false`, `cfg_scale=1.5`).

El ajuste fino parte de `rfd3_ema_init.ckpt` (pesos EMA del checkpoint base `rfd3_latest.ckpt`, epoca 570) y se ejecuta con el experimento Hydra `finetune_prop_uncond` durante 10 epocas adicionales hasta la epoca 580, semilla 42. El optimizador es Adam con `betas=(0.9, 0.95)`, `eps=1e-8` y un scheduler AF3Scheduler con `base_lr=1e-4`, `warmup_steps=100`, `decay_factor=0.95` y `decay_steps=50000`. Cada brazo se entrena sobre 240 disenos de un solo grupo de la propiedad correspondiente (grupo alto o grupo bajo). No se anaden entradas ni flags al modelo: la direccion de la propiedad queda codificada exclusivamente en los pesos del checkpoint. El entrenamiento y la generacion se registran en el proyecto de W&B `rfd3-steering-basic-prop`, grupo `basic_prop_ft_uncond_grid_1`, con commits de git identificados por brazo.

## Capacidades

- Generacion incondicional de estructuras de proteinas (backbone y secuencia) mediante difusion.
- Difusion parcial desde una estructura de entrada (partial diffusion), segun la model card.
- Ajuste fino especifico por propiedad estructural: `sasa` (area superficial accesible al disolvente), `ss_helix` (contenido de helice secundaria) y `radius_gyration` (radio de giro), cada una con dos direcciones (`up` y `down`).
- Control de direccion por seleccion de checkpoint, sin cambios en la interfaz de inferencia (`ckpt_path=<file>`).
- No dispone de tool calling, function calling, soporte de agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de "property steering" en modelos generativos de proteinas: usar los seis checkpoints para medir cuanto desplaza el ajuste fino incondicional cada propiedad respecto al modelo base, comparando la distribucion de `sasa`, `ss_helix` y `radius_gyration` en muestras generadas con cada brazo.
- Generacion de proteinas con sesgo hacia mayor contenido helicoidal: emplear `ss_helix/uncond_high/ckpt/epoch-0580.ckpt` cuando se buscan candidatos con predominio de helices alfa, por ejemplo para disenos de haz de helices o motivos de union a membrana.
- Generacion de proteinas compactas o extendidas: usar `radius_gyration/uncond_low` o `radius_gyration/uncond_high` segun se requiera un plegamiento mas compacto o mas extendido, sin condicionamiento explicito adicional.
- Diseno de proteinas con mayor o menor exposicion superficial: emplear los checkpoints de `sasa` para modular la hidrofobicidad aparente de la superficie, util en disenos de solubilidad o de interfaces de interaccion.
- Difusion parcial sobre estructuras existentes: aplicar los checkpoints en modo partial diffusion para redisenar regiones de una estructura manteniendo el resto, sesgando la propiedad global hacia arriba o hacia abajo.
- Reproducibilidad de experimentos: reejecutar el pipeline con los hashes SHA-256 publicados y los runs de W&B (`basic_prop_ft_uncond_grid_1-<propiedad>-<high|low>`) para validar resultados del paper de steering.
- Linea base para comparar metodos de condicionamiento: usar estos modelos como referencia "sin flag" frente a variantes que si incorporan `prop_high` u otras senales de condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa aproximadamente 2,69 GB, por lo que en precision de entrenamiento (fp32) el peso de los parametros ronda los 2,7 GB y el consumo total dependera del tamano de la estructura generada y del sampler de 100 pasos.
- GPU recomendadas: no disponible en la model card; RFdiffusion3 se ejecuta tipicamente en GPU con CUDA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; el peso del checkpoint (2,69 GB) es compatible con GPUs de 8-16 GB en teoria, pero no hay datos publicados de consumo real ni de tiempos.
- Opciones de despliegue: inferencia nativa de RFD3 pasando `ckpt_path=<file>`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wz7475/rfd3-ft-uncond-basic-prop | no disponible (checkpoint de 2,69 GB) | no aplica | sin benchmarks publicados | other | Hugging Face, 6 checkpoints |
| RFdiffusion3 base (`rfd3_latest.ckpt`, epoca 570, EMA) | no disponible | no aplica | no disponible en esta ficha | no disponible | checkpoint base referenciado en la model card |
| RFdiffusion (v1) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto ni rendimiento con alternativas de forma cuantitativa.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos concretos en la model card, por lo que el uso comercial requiere revisar el texto de licencia del repositorio y del modelo base RFdiffusion3.
- El ajuste fino se realiza sobre solo 240 disenos por brazo y 10 epocas, lo que puede limitar la generalizacion del desplazamiento de propiedad a distribuciones fuera de ese conjunto.
- La direccion de la propiedad no es controlable en tiempo de inferencia: requiere cargar un checkpoint distinto, lo que impide mezclar direcciones en una misma ejecucion sin cambiar de pesos.
- No hay benchmarks publicados que cuantifiquen la magnitud real del desplazamiento de cada propiedad ni la posible perdida de diversidad o de calidad estructural.
- Al ser un modelo de difusion de proteinas, no aplica ninguna de las garantias habituales de modelos de lenguaje (contexto, idiomas, tool calling); cualquier uso en pipelines biologicos requiere validacion experimental.
- El repositorio no incluye informacion sobre sesgos, alucinacion estructural ni limites de longitud de cadena; no disponible.
- Los checkpoints se publican sin versiones cuantizadas ni conversiones a otros formatos, lo que puede complicar el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/rfd3-ft-uncond-basic-prop
- Repositorio de codigo y experimento RFD3 referenciado en la model card: `models/rfd3/scripts/experiments/basic_prop_ft_uncond_grid_1` (ruta interna del repositorio del autor, sin URL publica en la informacion disponible)
- Proyecto de Weights & Biases: `rfd3-steering-basic-prop`, grupo `basic_prop_ft_uncond_grid_1` (sin URL publica en la informacion disponible)
- Paper de property steering sobre RFD3: no disponible (no se incluye enlace en la informacion proporcionada)
