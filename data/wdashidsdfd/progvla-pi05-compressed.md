# wdashidsdfd/progvla-pi05-compressed

## Resumen

`progvla-pi05-compressed` es un repositorio de checkpoints comprimidos del modelo de vision-lenguaje-accion (VLA) π0.5, orientado a robotica encarnada y evaluado en el benchmark LIBERO. Lo publica el usuario `wdashidsdfd` bajo licencia Apache 2.0 y contiene tres variantes obtenidas mediante tecnicas de compresion basadas en el complemento de Schur generalizado (G-Schur), junto con scripts de carga, evaluacion y generacion de demos.

El repositorio no es un modelo base nuevo, sino un conjunto de derivados fisicamente recortados del checkpoint `lerobot/pi05_libero_finetuned` (2.826,79 M de parametros activos no de embedding, 3.616,76 M en inferencia, 10,27 GB de VRAM y 95,75 % de exito en LIBERO-40). Las tres variantes principales son: un recorte de anchura FFN al 65,6 % sin ningun paso de gradiente (`pi05_zeroft_gschur_65pct`), una version equilibrada de 12 capas (`pi05_bal12_k4`, 922,93 M activos, 4,69 GB, 95,00 % de exito) y una version ultrarrápida de 10 capas (`pi05_ultra10_k3_v2`, 593,28 M activos, 3,86 GB, 91,75 % de exito). Ademas se documenta una puerta de seguridad nativa de 2 ranuras con coste cero de parametros.

La relevancia practica reside en que reduce el coste computacional y de memoria de un VLA de ~3.600 M de parametros hasta un rango de 0,6-0,9 mil millones de activos manteniendo tasas de exito cercanas al modelo original en tareas de manipulacion, lo que facilita su despliegue en hardware de borde para robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) derivada de π0.5; transformer con cabezal de acciones y tokenizador PaliGemma |
| Parametros totales | 3.616,76 M en inferencia (modelo base); 922,93 M activos en `pi05_bal12_k4`; 593,28 M activos en `pi05_ultra10_k3_v2`; 1.489,07 M activos en `pi05_zeroft_gschur_65pct` |
| Parametros activos | No es MoE; los valores de "activos" corresponden al recuento tras el recorte fisico de anchura y capas |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en safetensors; no se documentan formatos GGUF ni cuantizaciones enteras) |
| Idiomas soportados | No disponible (las demos se graban en chino e ingles, pero no se declara cobertura linguistica del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Tamano del repositorio | 14,8 GB en total; 5,8 GB el checkpoint zero-FT, 4,2 GB el de 12 capas y 3,5 GB el de 10 capas |
| Pipeline | robotics |
| Hardware de referencia | GPU CUDA; latencias medidas con `torch.cuda.Event` |

## Arquitectura y entrenamiento

El modelo parte de π0.5, un VLA que combina un codificador visual y de lenguaje con un cabezal de prediccion de acciones para control robotico. Sobre ese punto de partida, el autor aplica un procedimiento de compresion en dos ejes: recorte fisico de la anchura de las capas FFN y recorte de profundidad (numero de capas), sin usar mascaras binarias que simulen el recorte. La tecnica central es el complemento de Schur generalizado (G-Schur) con regularizacion OAS, que se usa para absorber los pesos eliminados en las capas supervivientes.

La variante `pi05_zeroft_gschur_65pct` se obtiene con cero pasos de gradiente, es decir, sin fine-tuning posterior, y reduce la anchura FFN al 65,6 %. Las variantes `pi05_bal12_k4` y `pi05_ultra10_k3_v2` combinan poda de profundidad, criterios espectrales con condiciones KKT, absorcion OAS G-Schur y destilacion de pasos de flujo del modelo profesor (teacher flow-step straightening). El repositorio tambien documenta una puerta de seguridad nativa de dos ranuras basada en G-Schur que anade cero parametros y cero microsegundos de latencia adicional.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO sobre el modelo base.

## Capacidades

- Control robotico de manipulacion en entornos LIBERO mediante prediccion de acciones a partir de observaciones visuales y lenguaje.
- Soporte de entrada multimodal vision-lenguaje con tokenizador PaliGemma incluido en el repositorio.
- Ejecucion en tiempo real: hasta 105,00 Hz en la variante de 10 capas (9,52 ms compilado) y 70,36 Hz en la de 12 capas (14,21 ms compilado).
- Puerta de seguridad nativa de dos ranuras para evitar zonas prohibidas, con 100 % de evacuacion de zonas restringidas y 0 % de falsos positivos segun el autor.
- Capacidad de compresion sin reentrenamiento (zero-FT) para reducir el modelo manteniendo el 82,5 % de exito en el subconjunto de 8 tareas dificiles de LIBERO.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento simbolico, matematicas ni generacion de codigo en la informacion disponible.

## Casos de uso

- Despliegue en robotica de borde: la variante de 10 capas cabe en 3,86 GB de VRAM y ejecuta a 105 Hz, adecuada para brazos roboticos con GPUs de consumo o Jetson donde el modelo base de 10,27 GB no cabe o no alcanza la frecuencia de control necesaria.
- Manipulacion de objetos en laboratorio con LIBERO: el checkpoint de 12 capas mantiene 95,00 % de exito en 400 episodios (380/400), practicamente igual al modelo base, con un 54,3 % menos de VRAM, lo que permite replicar experimentos academicos en una unica GPU.
- Control de seguridad en entornos compartidos: la puerta G-Schur de dos ranuras evita zonas prohibidas con 100 % de evacuacion y 0 % de falsos positivos, util para robots que operan cerca de personas o equipamiento delicado.
- Investigacion en compresion de modelos: el repositorio incluye `wandasp_vs_gschur_pi05.py` para reproducir la comparativa entre Wanda-SP, KKT y G-Schur a distintos niveles de recorte (25 %, 50 %, 65,6 %), lo que sirve como banco de pruebas para tecnicas de poda de VLA.
- Prototipado rapido de politicas: `quick_verify.py` permite cargar un checkpoint y medir latencia con CUDA Events en pocos segundos, util para validar hardware antes de lanzar evaluaciones completas en MuJoCo.
- Generacion de material divulgativo: los scripts de grabacion (`record_pure_gschur_clips.py`, `render_pi05_prog_pure_gschur.py`) producen clips 512x512 de MuJoCo y videos 1080p en chino e ingles, utiles para demostraciones de resultados.
- Evaluacion comparativa de politicas: `eval_compressed_pi05.py` ejecuta los 40 episodios de LIBERO en bucle cerrado, lo que permite comparar variantes de compresion con la misma metodologia que el modelo base.

## Benchmarks y rendimiento

| Modelo / esquema | Parametros activos | Latencia compilada / eager | VRAM pico | Exito LIBERO |
|---|---|---|---|---|
| π0.5 oficial (base) | 2.826,79 M | 46,67 ms / 107,41 ms | 10,27 GB | 95,75 % (383/400) |
| Wanda-SP uniforme 65,6 % FFN (zero-FT) | 1.489,07 M | — / 95,3-97,1 ms | 7,05 GB | 67,5 % (8 tareas) |
| Wanda-SP KKT 65,6 % FFN (zero-FT) | 1.489,07 M | — / 95,3-97,1 ms | 7,05 GB | 25,0 % (8 tareas) |
| `pi05_zeroft_gschur_65pct` | 1.489,07 M | — / 95,3-97,1 ms | 7,05 GB | 82,5 % (33/40) |
| `pi05_bal12_k4` (12 capas) | 922,93 M | 14,21 ms / 33,63 ms | 4,69 GB | 95,00 % (380/400) |
| `pi05_ultra10_k3_v2` (10 capas) | 593,28 M | 9,52 ms / 22,82 ms | 3,86 GB | 91,75 % (367/400) |
| 12 capas + puerta G-Schur 2 ranuras | 922,93 M | 14,21 ms / 33,63 ms | 4,69 GB | 96,50 % (193/200) |

Notas: las metricas de latencia se midieron con `torch.cuda.Event`; las tasas de exito proceden de rollouts en bucle cerrado en MuJoCo/LIBERO. El subconjunto zero-FT se evalua sobre 8 tareas dificiles (40 episodios), mientras que las variantes de 12 y 10 capas se evaluan sobre los 40 episodios completos de LIBERO-40. Las cifras de "mejora relativa" publicadas por el autor son: 3,28x de aceleracion en `pi05_bal12_k4` y 4,90x en `pi05_ultra10_k3_v2` respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: 10,27 GB para el modelo base; 7,05 GB para la variante zero-FT de 65,6 % FFN; 4,69 GB para `pi05_bal12_k4`; 3,86 GB para `pi05_ultra10_k3_v2`.
- GPU recomendadas: cualquier GPU CUDA con al menos 5 GB libres para las variantes comprimidas (RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10G, A100, H100). El modelo base requiere al menos 11 GB, por lo que encaja en RTX 3090/4090 y GPUs de centro de datos.
- Cabe en GPU de consumo: si, las variantes de 12 y 10 capas caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070; la variante zero-FT de 7,05 GB tambien cabe en GPUs de 8 GB con margen limitado.
- Opciones de despliegue: el repositorio proporciona un cargador propio (`pi05_compressed_loader.py`) con verificacion estricta (`missing=0, unexpected=0`) y soporte de `torch.compile`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un VLA con cabezal de acciones.
- Latencia y throughput: 46,67 ms / 21,43 Hz en el base compilado; 14,21 ms / 70,36 Hz en 12 capas; 9,52 ms / 105,00 Hz en 10 capas. Las cifras eager son 107,41 ms, 33,63 ms y 22,82 ms respectivamente.
- Entorno adicional: las evaluaciones requieren MuJoCo con `MUJOCO_GL=egl` y el paquete LIBERO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lerobot/pi05_libero_finetuned` (base) | 2.826,79 M activos / 3.616,76 M inferencia | No disponible | 95,75 % (383/400) | No disponible en la ficha | Hugging Face (LeRobot) |
| `progvla-pi05-compressed` / `pi05_bal12_k4` | 922,93 M activos | No disponible | 95,00 % (380/400) | Apache 2.0 | Hugging Face |
| `progvla-pi05-compressed` / `pi05_ultra10_k3_v2` | 593,28 M activos | No disponible | 91,75 % (367/400) | Apache 2.0 | Hugging Face |
| `progvla-pi05-compressed` / `pi05_zeroft_gschur_65pct` | 1.489,07 M activos | No disponible | 82,5 % (33/40, 8 tareas) | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros VLA (OpenVLA, Octo, RDT-1B, GR00T) ni de sus cifras de LIBERO, por lo que no se incluyen datos que no puedan verificarse.

## Limitaciones y advertencias

- Las tasas de exito y latencias publicadas proceden del propio autor y no han sido verificadas de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Las cifras de LIBERO no son directamente comparables entre filas: la variante zero-FT se evalua sobre 8 tareas dificiles (40 episodios) y las de 12 y 10 capas sobre los 40 episodios completos.
- El repositorio contiene un directorio historico (`models/prog_pi05_bal12_libero89/`) que el propio autor excluye de la declaracion de capacidades por no ser una tecnica G-Schur pura; debe evitarse usarlo como referencia de rendimiento.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de manipulacion LIBERO; no hay evidencia de generalizacion a otras tareas roboticas.
- La compresion fisica de capas y anchuras puede degradar el rendimiento en escenarios distintos a los evaluados; el exito del 91,75 % de la variante de 10 capas implica una perdida de 4 puntos porcentuales frente al base.
- El modelo no genera texto libre ni codigo; es un VLA con cabezal de acciones, por lo que no debe emplearse como modelo de lenguaje general.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base del que deriva (`lerobot/pi05_libero_finetuned`) no tiene licencia declarada en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- El tamano del repositorio (14,8 GB) y la ausencia de cuantizaciones documentadas implican que la descarga y el despliegue requieren GPU CUDA; no se ofrecen rutas de CPU.
- Los scripts de evaluacion dependen de MuJoCo y LIBERO, con requisitos de entorno (`MUJOCO_GL=egl`) que pueden complicar la reproducion en entornos sin GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wdashidsdfd/progvla-pi05-compressed
- Modelo base de referencia: `lerobot/pi05_libero_finetuned` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos externas.
