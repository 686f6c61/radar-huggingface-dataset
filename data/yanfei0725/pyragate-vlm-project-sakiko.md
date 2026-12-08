# yanfei0725/PyraGate-VLM-Project-Sakiko

## Resumen

PyraGate-VLM Project Sakiko es un backbone DiT (Diffusion Transformer) para generacion de video mediante flow matching, implementado integramente en PyTorch puro sin dependencias duras de diffusers ni flash-attn. Lo desarrolla el usuario yanfei0725 y se distribuye como repositorio de codigo, no como modelo con pesos publicados. La arquitectura v3.0 declara 3.653B parametros con una topologia "SDS" (single-dual-single) de doble cadena: una cadena de estructura y otra de renderizado que se comunican mediante atencion cruzada de bajo rango.

El modelo se plantea como un backbone de investigacion para sintesis de video condicionada por texto, con extensiones para inyeccion de condiciones semanticas, planes de mundo y un puente VLM. La version v3.2 (diciembre de 2026) se centra en corregir la cadena de condicionamiento semantico y en estabilizar el entrenamiento, tras detectar un bloqueo de gradientes por inicializacion a cero.

Es relevante ahora como caso de estudio de ingenieria de entrenamiento: la model card documenta con inusitada honestidad fallos concretos (mosaico por latentes no convergidos, NaN por tasa de aprendizaje excesiva, cuellos de botella de sincronizacion host-GPU) y advierte explicitamente de que la calidad de imagen aun no es aceptable y de que los pesos no se han publicado. No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con topologia SDS de doble cadena (Structure/Rendering), atencion 2+1D, RoPE 3D |
| Parametros totales | 3.653B (3.652.972.704 exactos, contados en meta device) |
| Parametros activos | no disponible (no es MoE; existe un MoE condicional opcional con α=0 por defecto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe `quant_plan.py`, que solo genera un plan de cuantizacion mixta, no ejecuta la cuantizacion) |
| Idiomas soportados | no disponible (condicionamiento de texto via UMT5-XXL Enhanced) |
| Licencia | no disponible |
| Formato de pesos | no disponible; pesos no publicados (repo de codigo, 0.0 GB) |

## Arquitectura y entrenamiento

El backbone sigue una topologia SDS: un stem compartido de 8 capas con dimension 3072, un nucleo asimetrico de doble cadena de 12 capas (cadena S de estructura con dim 1536 y JointAttention; cadena R de renderizado con dim 2304 y SpatialAttention) y un tail compartido de 8 capas. Las dos cadenas se comunican mediante modulos de bajo rango con rank=256, acoplados cada 2 capas (6 grupos de comunicacion bidireccional en total). Las FFN usan HG-ConvGLU-S, con convolucion depthwise espacial y gating GLU; la cadena R anade un operador temporal con `gate_temporal` inicializado a cero. La atencion es 2+1D con descomposicion espacio-temporal y RoPE 3D con frecuencias separadas por t/h/w en una tabla compartida fp32. La inyeccion de condiciones emplea un esquema AdaLN tipo teacher con embedder compartido de dos capas y pequenas tablas por bloque inicializadas a cero, lo que ahorra unos 1.45B parametros frente a un `Linear(dim, 6dim)` por bloque. La cabeza de salida `FullGatedTokenHead` (77,27M parametros, 22,39M entrenables) combina cabeza de campo de velocidad, cabeza auxiliar temporal y una cabeza de residuo de alta frecuencia tipo DDT, todas con puerta a cero para arrancar como identidad estricta.

El entrenamiento se realiza con Adafactor, bf16 y checkpointing de gradientes, con un bucle por etapas (`train_staged.py`) que incluye tareas de doble prior, sidecar parcial y compilacion de planes ASP. La model card documenta que en el checkpoint de step1600 los pesos de los cinco modulos de condicionamiento (plan_cond, world, n3d, asp, sidecar, dual_prior) eran exactamente cero, es decir, capacidades reservadas pero no activas. El entrenamiento sufrio dos eventos NaN (steps 2500 y 2350) localizados en una tasa de aprendizaje excesiva (lr-scale 20 reducido a 10 estabilizo el proceso); el ultimo checkpoint limpio es el step2250. El perfilado muestra que el cuello de botella no es el calculo sino la sincronizacion host (`aten::_local_scalar_dense` al 46% del tiempo), con 0,939 s/it de puro forward-backward frente a 2,74 s/step de entrenamiento real.

## Capacidades

- Generacion de video mediante flow matching condicionada por texto, con backbone DiT de 3.653B parametros.
- Condicionamiento semantico multicapa mediante UMT5-XXL Enhanced y un refiner bidireccional.
- Puente VLM (`vlm_bridge.py`) con proyeccion 4096→3072 e inyeccion CrossAttn de bajo rango por token.
- Condicionamiento por plan de mundo y grafo causal (`plan_cond_proj`, `semantic_world_plan`), desactivado por defecto.
- Codificadores de estilo jerarquico y de alineacion por remuestreo de fotogramas de referencia.
- Backends de atencion con degradacion progresiva: flash_attn, SDPA FLASH, SDPA y math en CPU.
- Operadores de atencion lineal, mixta y VSA de bloques dispersos.
- Perdidas en dominio wavelet (LWT, WPT, DTCWPT, DCT) para regularizacion de frecuencia.
- Capacidad de instanciacion y autodiagnostico completo en CPU (92 tests).
- Tool calling, agentes, razonamiento o capacidades multilingues de lenguaje: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Investigacion en arquitecturas DiT de doble cadena: el codigo permite reproducir y modificar la topologia SDS con cadenas de estructura y renderizado separadas, util para estudiar el reparto de representacion entre geometria y apariencia.
- Estudio de estabilidad de entrenamiento en difusion: la documentacion de los fallos de NaN, el bloqueo de gradientes por inicializacion a cero y el cuello de botella de sincronizacion host sirve como referencia practica para diagnosticar problemas similares en otros proyectos.
- Base para experimentos de condicionamiento VLM en video: el puente 4096→3072 y la inyeccion CrossAttn por token permiten conectar un codificador visual-lenguaje externo a un backbone de difusion sin redisenar el modelo.
- Prototipado de perdidas en dominio wavelet: los modulos LWT, WPT, DTCWPT y DCT permiten experimentar con regularizacion frecuencial en tareas de sintesis de video.
- Desarrollo de planes de cuantizacion mixta: `quant_plan.py` ofrece un punto de partida para disenar estrategias de cuantizacion por capas con validacion de restricciones, aunque no ejecuta la cuantizacion.
- Formacion y evaluacion de pipelines de entrenamiento por etapas: el bucle `train_staged.py` con tareas de doble prior y sidecar parcial sirve como esqueleto para entrenamientos largos con reanudacion y control de checkpoints.
- Referencia para portabilidad en ROCm: la validacion en AMD Radeon RX 7900 XT con ROCm 7.2.1 sobre Windows documenta una ruta no convencional para entrenar difusion fuera del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye metricas internas de entrenamiento y diagnostico: flicker A=0,126, B=0,147 y C=0,158 en un contraste de tres programaciones sigma con la misma semilla y 20 pasos; 0,939 s/it de forward-backward frente a 2,74 s/step de entrenamiento; ahorro de 1,22 s por muestreo (9,3%) con reutilizacion A/B en la ruta X3D; y aceleracion de 1,67× en decodificacion VAE con tiled. Ninguna de estas cifras constituye una evaluacion de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 3.653B parametros, una estimacion orientativa en bf16 rondaria 7-8 GB solo para pesos, mas estados de activacion y VAE, pero no hay medicion publicada.
- GPU recomendadas: la model card solo reporta pruebas en AMD Radeon RX 7900 XT con ROCm 7.2.1 sobre Windows. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la unica prueba reportada (RX 7900 XT, 20 GB de VRAM), aunque sin datos de latencia ni calidad.
- Opciones de despliegue: no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion). El codigo se ejecuta como script de PyTorch con backends de atencion seleccionables y requiere rutas a VAE, pesos de profesor y codificador de texto via variables de entorno.
- Latencia y throughput: 0,939 s/it de forward-backward puro y 2,74 s/step de entrenamiento en el hardware citado; no hay datos de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos publicados | Estado |
|---|---|---|---|---|---|
| PyraGate-VLM Sakiko | 3.653B | no disponible | no disponible | No | Investigacion, calidad no alcanzada |
| Wan 2.x (referencia citada como profesor) | no disponible | no disponible | no disponible | Si (upstream) | Produccion |
| Otros DiT de video open source | no disponible | no disponible | no disponible | Si | Produccion |

La model card referencia pesos de profesor `Wan5B_fastwan_m85.safetensors` y un VAE `Hummingbird-Wan2.2-VAE_bf16.safetensors`, lo que sugiere una relacion de destilacion o inicializacion respecto a la familia Wan, pero no se detalla la comparacion ni se aportan metricas frente a ella. No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Calidad no alcanzada: la propia model card declara que la imagen generada presenta mosaico y que el modelo no ha convergido; no debe usarse en produccion.
- Pesos no publicados: el repositorio contiene unicamente codigo (0.0 GB); no es posible descargar el modelo.
- Licencia no especificada: sin licencia declarada, no hay autorizacion explicita para uso comercial ni redistribucion.
- Modulos de condicionamiento inactivos: en el checkpoint de step1600 los pesos de plan_cond, world, n3d, asp, sidecar y dual_prior eran exactamente cero, por lo que no contribuyen a la generacion.
- Inestabilidad de entrenamiento documentada: dos eventos NaN por tasa de aprendizaje excesiva; el ultimo checkpoint limpio es el step2250 y el muestreo comparado mostro degradacion frente a step2100.
- Sesgos conocidos: no disponible; no se ha realizado evaluacion de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero el modelo puede generar contenido visual incoherente o sin relacion con el prompt, dado su estado no convergido.
- Limitaciones de idioma: no disponible; el condicionamiento depende de UMT5-XXL, pero no se documenta cobertura linguistica.
- Dependencias de entorno: requiere rutas externas a VAE, profesor y codificador de texto; los backends acelerados (flash-attn en ROCm) exigen wheels especificos.
- Cuello de botella de rendimiento no resuelto: la sincronizacion host domina el tiempo de entrenamiento y la model card indica que cambiar de backend de atencion no lo soluciona.

## Enlaces

- Hugging Face: https://huggingface.co/yanfei0725/PyraGate-VLM-Project-Sakiko
- README en ingles (referenciado): docs/README_EN.md
- Model card detallada (referenciada): docs/MODEL_CARD.md
- Notas de version v3.2 (referenciadas): docs/V3_2_RELEASE_NOTES.md
- Repositorio de codigo: incluido en el propio repo de Hugging Face (carpetas `model/`, `tests/`, `sakiko_op/`, `model_causal/`, `model_hwm/`)
- Paper, blog o demo: no disponible
