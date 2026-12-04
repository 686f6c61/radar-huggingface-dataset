# Songyao-Jin/less-fusion-lingbot-va-libero-object-dense

## Resumen

Less-fusion-lingbot-va-libero-object-dense es un checkpoint de politica robotica vision-language-action (VLA) desarrollado por Songyao-Jin y colaboradores, publicado como parte del trabajo "Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models". Se trata de un ajuste fino del modelo base lingbot-va-base sobre la suite LIBERO-Object, orientado a la evaluacion de politicas de manipulacion robotica y al arranque de nuevos entrenamientos bajo patrones de fusion de expertos.

El modelo emplea una arquitectura de mezcla de transformers (mixture-of-transformers) con conectividad densa entre expertos, es decir, sin poda de conexiones (pruning_mode: none). Cuenta con aproximadamente 5.090 millones de parametros en su transformer y se distribuye en formato diffusers con pesos bf16. Su proposito principal es servir como referencia densa frente a variantes con fusion temprana o aleatoria de capas, permitiendo medir el impacto de la conectividad redundante en el rendimiento de la politica.

Es relevante ahora porque forma parte de un estudio sistematico sobre si la conectividad completa entre expertos aporta beneficio real en modelos de politica robotica basados en mezcla de transformers. El checkpoint alcanza un 98,2 % de tasa de exito en LIBERO-Object, y sirve como punto de partida para las variantes que superan o igualan ese resultado con menos conexiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers (mezcla de expertos tipo transformer) con conectividad densa |
| Parametros totales | 5.088.872.670 (~5,09 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers); transformer/diffusion_pytorch_model.safetensors en bf16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LingBot-VA, basada en una mezcla de transformers (mixture-of-transformers) donde varios expertos transformer procesan la informacion y se combinan mediante un patron de conectividad. En este checkpoint el patron es denso (pruning_mode: none), lo que significa que se conservan todas las conexiones entre expertos. El pipeline completo incluye un VAE, un codificador de texto y un tokenizador congelados, que no se duplican en este repositorio y deben tomarse del checkpoint lingbot-va-posttrain-libero-long.

El entrenamiento parte de lingbot-va-base y aplica la receta de post-entrenamiento de LIBERO-Long sobre las demostraciones de LIBERO-Object, convertidas al formato LeRobot con layout latente mediante el script libero_hdf5_to_lerobot.py. Se realizaron 4.000 actualizaciones del optimizador con un tamano de lote efectivo de 120 (8 GPU x 1 x 15 pasos de acumulacion), usando AdamW con betas (0,9, 0,95), weight decay 0,1 y recorte de gradiente 2,0. La precision fue fp32 para los pesos maestros y bf16 para el computo. No se detalla en la informacion disponible el volumen de tokens ni la composicion exacta del dataset mas alla de las demostraciones de LIBERO-Object.

## Capacidades

- Control de robot manipulador mediante politica vision-language-action: genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Ejecucion de tareas de manipulacion de objetos en el entorno LIBERO-Object (10 tareas evaluadas).
- Evaluacion comparativa de patrones de fusion de expertos en arquitecturas mixture-of-transformers.
- Punto de partida para ajuste fino bajo patrones de fusion temprana (early-layer fusion) o aleatoria (random), mediante el lanzador scripts/less_fusion/train_libero.sh.
- Integracion con el pipeline diffusers para carga de pesos del transformer.
- Soporte de inferencia en el servidor de evaluacion del proyecto con restauracion automatica del patron de fusion denso sin flags adicionales.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, vision o audio mas alla de la observacion visual del entorno: no disponible.

## Casos de uso

- Evaluacion de referencia en LIBERO-Object: sirve como linea base densa para medir la tasa de exito de la politica LingBot-VA en las 10 tareas de la suite, con 50 episodios por tarea, permitiendo comparar contra variantes con menos conectividad.
- Ajuste fino con fusion temprana: el checkpoint es el punto de partida documentado para entrenar la variante Early-layer fusion con N = 15, que alcanza un 99,2 % de exito, usando el lanzador de entrenamiento del repositorio.
- Ajuste fino con fusion aleatoria: igualmente sirve de inicializacion para la variante Random con rho = 0,5, que obtiene un 96,8 %, facilitando estudios de ablacion sobre conectividad.
- Investigacion sobre redundancia en mezcla de expertos: permite analizar si la conectividad densa entre expertos aporta ventajas frente a patrones podados en modelos de politica robotica, comparando curvas de aprendizaje y rendimiento final.
- Reproduccion de resultados del paper: con el pipeline de evaluacion (eval_pool_libero.sh) se pueden replicar las cifras de la Tabla 3 y la Tabla 12 del articulo en un entorno controlado.
- Desarrollo de pipelines de manipulacion en simulacion: al integrarse con LIBERO y LeRobot, el modelo puede emplearse para prototipar agentes roboticos en simulacion antes de transferir a hardware real, aunque la informacion disponible no detalla resultados en robot fisico.

## Benchmarks y rendimiento

| Suite / variante | Tasa de exito (%) |
|---|---|
| Este checkpoint (Dense) en LIBERO-Object | 98,2 |
| Early-layer fusion, N = 15 (ajustado desde este) | 99,2 |
| Random, rho = 0,5 (ajustado desde este) | 96,8 |

Datos del paper, expresados como tasa de exito en porcentaje sobre 10 tareas x 50 episodios por suite. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer ocupan 10,2 GB en bf16; se necesita VRAM adicional para el VAE, el codificador de texto y el tokenizador congelados, por lo que se recomienda al menos 24 GB para una ejecucion comoda en bf16.
- GPU recomendadas: A100 o H100 para evaluacion y ajuste fino segun la receta del autor (8 GPU en entrenamiento); RTX 4090 (24 GB) como minimo practico para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas como la RTX 4090, siempre que se gestionen los componentes congelados del pipeline; no se documenta una version cuantizada.
- Opciones de despliegue: carga via diffusers y huggingface_hub; evaluacion mediante los scripts del repositorio GitHub (eval_pool_libero.sh) integrados con LIBERO. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica robotica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO-Object | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-lingbot-va-libero-object-dense (este) | ~5,09 mil millones | no disponible | 98,2 % | Apache 2.0 | Hugging Face |
| Early-layer fusion, N = 15 (misma familia) | no disponible | no disponible | 99,2 % | Apache 2.0 | Coleccion del autor |
| Random, rho = 0,5 (misma familia) | no disponible | no disponible | 96,8 % | Apache 2.0 | Coleccion del autor |
| lingbot-va-base (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (robbyant) |

No se dispone en la informacion proporcionada de comparaciones con modelos VLA de otros autores (por ejemplo, otras politicas para LIBERO), por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El checkpoint esta especializado en LIBERO-Object; su rendimiento en otras suites (Spatial, Goal, Long) no esta garantizado y el autor indica que LIBERO-Long usa un checkpoint distinto.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre demostraciones de simulacion, puede no generalizar a entornos reales sin ajuste adicional.
- Riesgo de alucinacion y de acciones incorrectas en estados visuales no vistos durante el entrenamiento; la evaluacion se limita a 10 tareas y 50 episodios por tarea.
- Limitaciones de contexto e idioma: no disponibles; el modelo no esta pensado para generacion de texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los componentes congelados (VAE, codificador de texto, tokenizador) tomados de lingbot-va-posttrain-libero-long.
- El repositorio solo contiene el transformer; es imprescindible descargar las partes congeladas del pipeline desde el checkpoint indicado para poder ejecutar la evaluacion.
- Los pesos estan en bf16 y no se ofrecen cuantizaciones oficiales; el despliegue en hardware limitado requiere conversion manual no documentada.
- Para produccion, conviene validar el modelo en el entorno objetivo y no asumir que la tasa de exito en simulacion se traslada directamente a robot fisico.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-lingbot-va-libero-object-dense
- Paper: https://arxiv.org/abs/2611.37247
- Pagina del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Coleccion de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
