# wz7475/rfd3-ft-cond-basic-prop

## Resumen

`wz7475/rfd3-ft-cond-basic-prop` es un conjunto de checkpoints de RFdiffusion3 (RFD3) sometidos a un ajuste fino condicional para el control de propiedades en diseno de proteinas. Lo publica el usuario wz7475 y forma parte de un trabajo de "property steering" (guiado de propiedades): se entrena un modelo independiente por cada propiedad objetivo, en concreto `sasa` (area superficial accesible al disolvente), `ss_helix` (contenido de estructura secundaria helicoidal) y `radius_gyration` (radio de giro).

Los tres modelos se obtienen a partir del checkpoint base de RFD3 en la epoca 570 (`rfd3_latest.ckpt`, pesos EMA) y se ajustan durante 10 epocas adicionales (hasta `epoch-0580`) con la configuracion Hydra `finetune_prop_cond_v2`. La innovacion clave es la introduccion de un nuevo token de entrada, `prop_high`, inicializado a cero y con un 10 % de dropout de bandera durante el entrenamiento, que codifica la direccion binaria de la propiedad: `true` para el grupo alto y `false` para el grupo bajo.

Es relevante porque demuestra un mecanismo sencillo de condicionamiento binario sobre un modelo de difusion estructural ya existente, sin reentrenar desde cero, lo que permite generar proteinas sesgadas hacia valores altos o bajos de una propiedad geometrica concreta. El repo ocupa 8,1 GB y contiene tres checkpoints de aproximadamente 2,69 GB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFD3 (modelo de difusion para diseno de proteinas, con tokenizer tipo Pairformer y modulo de difusion EDM) |
| Parametros totales | no disponible (checkpoint de 2.690.284.702 bytes; el numero de parametros no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; se trata de generacion estructural) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de diseno de proteinas, no de texto) |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`.ckpt`), uno por propiedad |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RFD3: un tokenizer con codificacion de posicion relativa (`r_max: 32`, `s_max: 2`), bloques Pairformer (2 bloques en el tokenizer y 2 en el encoder de difusion, con atencion con sesgo de pares de 16 cabezas y normalizacion kq) y un modulo de difusion `RFD3DiffusionModule` con `c_token: 768`, `c_t_embed: 256`, prediccion `f_pred: edm`, `sigma_data: 16`, 2 ciclos de reciclado (`n_recycle: 2`) y atencion local de tokens desactivada. El muestreo usa el solver `af3` con 100 pasos de tiempo, `s_min: 0.0004`, `s_max: 160`, `p: 7`, `gamma_0: 0.8`, `gamma_min: 1.0`, `noise_scale: 1.003` y `step_scale: 1.5`, sin classifier-free guidance (`cfg_scale: 1.5` pero `use_classifier_free_guidance: false`).

El ajuste fino parte del checkpoint EMA de la epoca 570 y se ejecuta durante 10 epocas con el optimizador Adam (`lr: 0`, `betas: [0.9, 0.95]`, `eps: 1e-8`) y el scheduler `AF3Scheduler` (`base_lr: 0.0001`, `warmup_steps: 100`, `decay_factor: 0.95`, `decay_steps: 50000`), con `trainer.max_epochs=581`. La condicion se inyecta como una caracteristica 1D adicional (`prop_high: 1`) en el tokenizer, inicializada a cero y con un 10 % de dropout de la bandera durante el entrenamiento. Los datos de ajuste provienen de un CSV por propiedad (`sasa_clf/train_both.csv` en el caso de sasa) y la validacion usa el directorio `finetune_prop/val`. No se indica el numero de tokens ni la composicion completa del dataset.

## Capacidades

- Generacion de estructuras de proteinas mediante difusion (RFD3), condicionada a la direccion binaria de una propiedad (`prop_high: true|false`).
- Control de tres propiedades geometricas: `sasa`, `ss_helix` y `radius_gyration`, con un checkpoint dedicado por propiedad.
- Generacion incondicional con la bandera pasada en la especificacion (`+specification.prop_high=true|false`).
- Difusion parcial: la bandera puede incluirse en cada entrada de un fichero de entrada de difusion parcial (`"prop_high": true|false`).
- Soporte de motivos de referencia y caracteristicas atomicas (nombres de atomo, elemento, carga, mascara, posicion, RASA atomica, donantes/aceptores activos, hotspots a nivel de atomo).
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Diseno de proteinas con alta o baja area superficial accesible al disolvente: usando el checkpoint `sasa` con `prop_high=true` se sesga la generacion hacia estructuras mas expuestas, util para disenar antigenos o superficies de union; con `prop_high=false`, hacia nucleos mas compactos.
- Ingenieria de contenido helicoidal: el checkpoint `ss_helix` permite generar proteinas con mayor o menor proporcion de helices, adecuado para disenar motivos de union helicoidales o para reducir agregacion asociada a hojas beta.
- Control de compacidad global: el checkpoint `radius_gyration` permite generar proteinas mas compactas o mas extendidas, util en diseno de dominios globulares frente a constructos elongados.
- Difusion parcial sobre motivos existentes: al aceptar `prop_high` por entrada en ficheros de difusion parcial, se puede fijar un motivo estructural y sesgar simultaneamente la propiedad del resto de la cadena.
- Generacion de bibliotecas sesgadas para cribado: los pares `ftc_up_e10` (`prop_high: true`) y `ftc_down_e10` (`prop_high: false`) permiten generar dos brazos comparables para estudiar el efecto de la propiedad en experimentos posteriores.
- Reproduccion de experimentos de guiado de propiedades: la configuracion Hydra y los registros de W&B (`rfd3-steering-basic-prop`, grupo `basic_prop_ft_cond_grid_2`) permiten reproducir cada etapa con semilla, commit y procedencia del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa aproximadamente 2,69 GB en precision de entrenamiento, por lo que la inferencia en FP32 requeriria del orden de 11 GB solo para pesos, mas activaciones y el estado del muestreador de 100 pasos.
- GPU recomendadas: no disponible; por tamano de checkpoint, GPU de datacenter como A100 o H100 son las opciones naturales, aunque no se especifica.
- Cabe en GPU de consumo: no confirmado; el peso del checkpoint (2,69 GB) sugiere que podria caber en GPUs de 16-24 GB (RTX 4090, RTX A5000) si se usa precision reducida, pero no hay datos que lo confirmen.
- Opciones de despliegue: inferencia mediante el propio RFD3 (`ckpt_path=<file>`) y descarga con `huggingface_hub` o el script `driver/ckpt.py pull`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wz7475/rfd3-ft-cond-basic-prop` | no disponible (checkpoint 2,69 GB) | no aplica | no disponible | other | Hugging Face (0 descargas, 0 likes) |
| RFdiffusion3 base (`rfd3_latest.ckpt`, epoca 570) | no disponible | no aplica | no disponible | no disponible | checkpoint base referenciado en la model card |
| RFdiffusion (version anterior) | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del proyecto RFdiffusion3 subyacente antes de emplearlo en produccion.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de uso en produccion.
- El condicionamiento es binario (grupo alto frente a grupo bajo) y no permite fijar un valor numerico concreto de la propiedad.
- Un checkpoint por propiedad: no existe un unico modelo que controle varias propiedades simultaneamente.
- El ajuste fino es corto (10 epocas) sobre un checkpoint base; no se reportan metricas de exito del guiado ni de calidad estructural.
- No se especifican sesgos, tasas de fallo ni limites de longitud de cadena.
- Los registros de entrenamiento de los tres modelos usan el logger CSV de Lightning, no W&B, lo que limita la trazabilidad comparada con la generacion.
- No apto para tareas de lenguaje, codigo, vision ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/rfd3-ft-cond-basic-prop
- Proyecto RFdiffusion3: no disponible en la informacion proporcionada
- Paper de property steering: no disponible en la informacion proporcionada
- Repositorio de codigo (`models/rfd3/scripts/experiments/basic_prop_ft_cond_grid_2`): no disponible como URL en la informacion proporcionada
- W&B: proyecto `rfd3-steering-basic-prop`, grupo `basic_prop_ft_cond_grid_2` (sin URL directa en la informacion proporcionada)
