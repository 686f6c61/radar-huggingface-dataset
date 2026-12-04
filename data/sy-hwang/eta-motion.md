# sy-hwang/ETA-Motion

## Resumen

ETA-Motion es un modelo de difusion para generacion de movimiento humanoide condicionada por texto, asociado al articulo "ETA-Motion" (WACV 2027, arXiv:2610.38259) y publicado por el usuario sy-hwang. No es un modelo de lenguaje: transforma una frase descriptiva y un esqueleto (skeleton JSON) en una secuencia de posiciones articulares relativas a la raiz, con 3 canales por articulacion. Resuelve el problema de animar personajes riggeados a partir de instrucciones en lenguaje natural, sin necesidad de captura de movimiento ni de keyframes manuales.

Tecnicamente es una red transformer pequena (dimensión latente 128, 4 capas, 4 cabezas, feed-forward 1024, dropout 0.1, modulacion AdaLN) que actua como denoiser dentro de un proceso de difusion gaussiana de 100 pasos con schedule coseno y prediccion de x_0. El texto se codifica con `t5-base` congelado y se combina con caracteristicas multivista DiNO almacenadas en el JSON del esqueleto. El checkpoint publicado corresponde a 600.000 pasos de entrenamiento.

La relevancia practica es acotada pero clara: es un release de pesos de investigacion, con licencia MIT, pensado para reproducir el pipeline del paper sobre esqueletos propios. El repositorio pesa 0,0 GB en el momento de la consulta, no tiene descargas ni likes, y no incluye datos de entrenamiento, mallas de personaje ni ficheros FBX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denoiser (difusion gaussiana) con AdaLN; 4 capas, 4 cabezas, dim. latente 128, feed-forward 1024, dropout 0.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto via t5-base; longitud de movimiento controlada por `--motion_length` en segundos, 20 fps) |
| Tipos de cuantizacion | no disponible (pesos en precision original `.pt`) |
| Idiomas soportados | no disponible (el condicionamiento textual depende de `t5-base`, multilingue en la practica, pero no se documenta cobertura) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`model000599999.pt`) mas arrays `.npy` de normalizacion (`root_mean.npy`, `root_std.npy`, `mean.npy`, `std.npy`) y `args.json` |

## Arquitectura y entrenamiento

El modelo sigue la linea de los modelos de difusion para movimiento (MDM / guided-diffusion). La representacion de salida es posicion articular relativa a la raiz con 3 canales; el denoiser es un transformer de 4 capas con normalizacion adaptativa (AdaLN) condicionada por el paso de difusion y por las embeddings de texto. El proceso de difusion usa 100 pasos con schedule coseno y prediccion directa de x_0. El condicionamiento combina el nombre de las articulaciones en texto con caracteristicas DiNO multivista almacenadas en el JSON del esqueleto, lo que permite adaptar la generacion a una topologia osea concreta.

El checkpoint liberado corresponde a 600.000 pasos de entrenamiento y registra hiperparametros en `args.json`, con `data_dir` apuntando a `assets/eta-motion`. Se entrenaron 20 articulaciones clave con seleccion a FPS y una perdida de longitud de hueso con peso 1. No se documenta en la informacion disponible el volumen de tokens, la composicion del dataset de movimiento ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). El encoder de texto `t5-base` se usa congelado y no se distribuye con los pesos; debe descargarse por separado. No hay punto de entrada de entrenamiento en el release, aunque `diffusion/gaussian_diffusion.py` conserva los metodos de perdida.

## Capacidades

- Generacion de movimiento 3D condicionada por texto a partir de un prompt y un esqueleto JSON.
- Salida en formato `.npy` con la secuencia de posiciones articulares; opcion `--plot` para visualizacion.
- Exportacion a BVH mediante dependencia externa (`git+https://github.com/inbar-2344/Motion.git`), no verificada en la instalacion limpia.
- Exportacion a FBX requiere fichero FBX y Blender; la exportacion GLB no se probo.
- Control de longitud del movimiento en segundos (20 fps; 6,0 s equivalen a 120 frames).
- Control de intensidad de condicionamiento mediante `--guidance_param` (valor recomendado 2,5) y de semilla para reproducibilidad.
- Adaptacion a distintas topologias oseas mediante el skeleton JSON con caracteristicas DiNO.
- No soporta tool calling, function calling, agentes, vision ni audio: no es un modelo multimodal de lenguaje.

## Casos de uso

- Previsualizacion de animaciones en produccion de videojuegos: generar un primer borrador de movimiento (por ejemplo, "a bat flies") sobre el esqueleto del personaje antes de pasar a animacion manual o captura, reduciendo el coste de blockout.
- Prototipado rapido de rigs: validar si una topologia osea concreta responde bien al condicionamiento textual usando su skeleton JSON con caracteristicas DiNO, antes de invertir en captura de movimiento.
- Generacion de variantes de animacion para NPCs: producir multiples repeticiones (`--num_repetitions`) con semillas distintas para poblar escenas con movimientos no identicos.
- Investigacion en generacion de movimiento: reproduccion de los resultados del paper ETA-Motion y comparacion de variantes de condicionamiento sobre el mismo checkpoint de 600.000 pasos.
- Creacion de datasets sinteticos de movimiento: exportar secuencias `.npy` o BVH para aumentar corpus de animacion en proyectos de investigacion con licencia MIT.
- Docencia y demos interactivas: pipeline ligero (modelo de 4 capas y 128 dimensiones latentes) que se puede ejecutar en una estacion de trabajo sin GPU de gama alta para ilustrar difusion condicionada por texto.
- Iteracion de direccion artistica: ajustar `--guidance_param` para explorar desde movimientos mas fieles al prompt hasta otros mas diversos, comparando resultados por plot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del denoiser (4 capas, 128 dimensiones) y los 100 pasos de difusion, la huella es muy reducida y el cuello de botella real es el encoder `t5-base` congelado.
- GPU recomendadas: no documentadas; cualquier GPU consumer con suficiente memoria para `t5-base` deberia bastar. No se confirma compatibilidad con A100, H100 o RTX 4090 en la model card.
- Cabe en GPU consumer: altamente probable por la arquitectura descrita, aunque no se aporta una cifra de VRAM verificada.
- Opciones de despliegue: script propio `python -m sample.generate` desde el repositorio de codigo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La generacion se ejecuta a 20 fps de salida, con 100 pasos de difusion por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| ETA-Motion | no disponible (transformer 4 capas, dim. 128) | Texto via `t5-base` + DiNO multivista sobre skeleton JSON | MIT | Pesos en HF, codigo en GitHub |
| MDM (Motion Diffusion Model) | no disponible | Texto, difusion sobre movimiento | no disponible | Linaje citado por el autor; comparativa directa no disponible |
| Alternativas text-to-motion (p. ej. MLD, MotionDiffuse) | no disponible | Texto | no disponible | No se aportan datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos de la competencia en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- No incluye el dataset de movimiento de entrenamiento, mallas de personaje ni ficheros FBX; el usuario debe aportar su propio esqueleto.
- `t5-base` no se distribuye con los pesos y debe descargarse por separado; la primera ejecucion lo carga via Transformers.
- La exportacion a BVH depende de un paquete externo y no se verifico en instalacion limpia; la exportacion a FBX requiere Blender y la exportacion GLB no se probo.
- El release no contiene punto de entrada de entrenamiento; solo inferencia.
- Riesgo de alucinacion en el sentido de movimientos fisicamente implausibles o poco fieles al prompt; no se documentan metricas de fidelidad ni de fisicalidad.
- Sesgos: no documentados, pero al ser un modelo entrenado sobre un dataset no especificado puede heredar sesgos de estilo, morfologia o demografia del corpus original.
- Cobertura idiomatica del condicionamiento textual no documentada; el rendimiento con prompts en castellano no esta verificado.
- Uso comercial permitido por licencia MIT, pero `model/conditioners.py` conserva cabecera de copyright de Meta, lo que conviene revisar antes de redistribuir.
- Repositorio sin descargas ni likes y de 0,0 GB en la fecha de consulta: verificar `SHA256SUMS.txt` tras la descarga.
- No es un modelo de lenguaje: no debe evaluarse con MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sy-hwang/ETA-Motion
- Codigo: https://github.com/sy-hwang/ETA-Motion
- Paper: https://arxiv.org/abs/2610.38259
- Dependencia BVH: https://github.com/inbar-2344/Motion.git
- `t5-base`: https://huggingface.co/t5-base
