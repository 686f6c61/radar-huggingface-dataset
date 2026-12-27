# OpenBlock-Team/NyvexFlow-1.0

## Resumen

NyvexFlow-1.0 es un corrector iterativo neuronal diminuto (220.289 parametros en 2D y 641.057 en 3D) que aprende a proponer direcciones de descenso para la resolucion presion-Poisson dentro de un simulador de fluidos incompresibles, desarrollado por OpenBlock-Team. No predice el estado siguiente del fluido ni la presion: el simulador anfitrion calcula el residuo clasico `r = b - A p`, la red propone una direccion `z` a partir del residuo y las mascaras de fluido, solido y aire, y el host aplica un paso exacto de minimo residuo `alpha = <A z, r> / <A z, A z>`, tipicamente con 2 correcciones antes de tener una alternativa de respaldo jacobiana.

La relevancia practica reside en la formulacion: al mantener el residuo clasico, el paso exacto y el fallback, el metodo es notablemente mas seguro que una red que prediga presion o velocidad directamente, porque cualquier direccion aprendida inutil se degrada de forma controlada. Con 4 correcciones alcanza un 0,025 % de residuo en 2D a 128x128 y un 0,110 % en 3D a 64^3, frente al 29,2 % y 34,9 % que deja Jacobi con 4 iteraciones en los mismos sistemas sinteticos.

El modelo se distribuye en formato ONNX con dimensiones espaciales dinamicas y esta orientado a motores de juego y entornos interactivos donde el coste de la proyeccion de presion domina el presupuesto de fisica en tiempo real. Incluye variantes para CPU/WASM y WebGPU, checkpoints PyTorch para reentrenamiento y un solver de referencia en NumPy + ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional sobre rejilla; no se detalla la composicion exacta de capas en la informacion disponible |
| Parametros totales | 220.289 (variante 2D); 641.057 (variante 3D) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de tensores espaciales `[batch, 1, ...espacial...]` con dimensiones dinamicas (alto/ancho en 2D; profundidad/alto/ancho en 3D) |
| Tipos de cuantizacion | No disponible; todos los tensores son float32 |
| Idiomas soportados | No disponible (modelo fisico, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`nyvexflow-2d-1.0.onnx`, `nyvexflow-3d-1.0.onnx`, `nyvexflow-3d-1.0-webgpu.onnx`) y checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

NyvexFlow actua como precondicionador o generador de direcciones de busqueda dentro de un solver iterativo. Su entrada son cinco tensores float32 de igual forma espacial: `residual` (`b - A p` en celdas de fluido), mascaras `fluid`, `solid` y `air`, y `diagonal`, que contiene la diagonal del operador Poisson enmascarado `A` y cuenta vecinos de fluido y de aire (los vecinos solidos no contribuyen). La salida es la direccion de correccion `z`. En la variante WebGPU, los nodos de `AveragePool` 3D en formato NHWC se sustituyen por `Conv3D` completas (groups=1) con pesos diagonales de 1/8, porque ONNX Runtime WebGPU no soporta ese pooling 3D y, segun las mediciones del autor, calcula mal las convoluciones agrupadas.

El entrenamiento es no supervisado y sintetico. Los sistemas Poisson se generan en GPU con regiones de fluido aleatorias, tanques con superficies libres onduladas y obstaculos solidos; el termino derecho se genera como `b = A q` para que pertenezca siempre al rango del operador. La funcion de perdida es el residuo logaritmico restante tras varias correcciones desplegadas en secuencia. La variante 2D se entreno con resoluciones multiples 64/96/128/192/256 durante 3000 pasos en Kaggle con 2x T4; la 3D, con resoluciones 32/48/64/80 durante 2000 pasos en la misma plataforma. El repositorio incluye el script de entrenamiento en PyTorch y un cuaderno para Kaggle/Colab.

## Capacidades

- Resolucion aproximada del sistema presion-Poisson en simuladores de fluidos incompresibles, integrandose como precondicionador en el bucle de proyeccion.
- Generacion de direcciones de correccion que el host combina con un paso exacto de minimo residuo, en lugar de predecir presion o velocidad directamente.
- Operacion sobre rejillas de dimensiones dinamicas: alto y ancho arbitrarios en 2D; profundidad, alto y ancho arbitrarios en 3D.
- Mecanismo de respaldo automatico a una direccion de Jacobi cuando la direccion aprendida no es utilizable.
- Ejecucion en ONNX Runtime, con variante especifica para el backend WebGPU de ONNX Runtime Web (respaldo CPU/WASM en navegador).
- Reentrenamiento y ajuste fino mediante los checkpoints PyTorch incluidos.
- No dispone de capacidades de lenguaje, vision, generacion de codigo ni tool calling; no es un modelo de proposito general.

## Casos de uso

- Simulacion de fluidos en tiempo real en juegos: la red reduce el numero de iteraciones necesarias para la proyeccion de presion, con un coste adicional de 220.289 o 641.057 parametros por paso, manteniendo el residuo bajo control gracias al paso exacto y al fallback.
- Efectos de agua y particulas en motores como Unity o Unreal: el solver de referencia en NumPy + ONNX Runtime sirve de base para portar el corrector a un compute shader o a un plugin nativo del motor.
- Demos interactivas en navegador: el ejemplo 3D con piscina y objetos arrastrables usa WebGPU cuando esta disponible y CPU/WASM en caso contrario, lo que permite distribuir simulaciones sin backend dedicado.
- Prototipado de solvers en investigacion grafica: la comprobacion de que el esquema mantiene propiedades de minimo residuo permite sustituir Jacobi o PCG por NyvexFlow sin cambiar el resto del pipeline de adveccion y proyeccion.
- Educacion y divulgacion de metodos numericos: el repositorio separa el operador, el bucle de correcciones y los scripts de validacion fuera de distribucion, lo que facilita reproducir las mediciones de residuo.
- Evaluacion de nuevos esquemas de discretizacion: la validacion fuera de distribucion cubre dominios rectangulares, fluido completo, canales finos, rejillas de pilares, fluido encerrado y terminos derechos de impulsos o baja frecuencia, util para comprobar robustez antes de integrar en un motor.
- Integracion en simuladores MAC de rejilla escalonada: en un bucle de 120 pasos con adveccion semi-lagrangiana y obstaculo circular, la divergencia media tras la proyeccion fue 0,0058 con 2 correcciones de NyvexFlow, frente a 0,0204 con Jacobi x20 y 0,0134 con Jacobi x50.

## Benchmarks y rendimiento

Residuo restante tras 4 correcciones en evaluacion sintetica (datos del autor):

| Modelo | NyvexFlow | Jacobi x4 | PCG x4 |
|---|---:|---:|---:|
| 2D, 128x128 | 0,025 % | 29,2 % | 32,6 % |
| 3D, 64^3 | 0,110 % | 34,9 % | 37,1 % |

Comprobaciones independientes en ONNX sobre las mismas familias sinteticas, con 2 correcciones:

| Resolucion | Residuo tras 2 correcciones |
|---|---:|
| 2D, 128x128 | ~0,62 % |
| 2D, 256x256 | ~0,38 % |
| 3D, 64^3 | ~0,62 % |
| 3D, 96^3 | ~0,98 % |

Validacion fuera de distribucion: mediana de residuo tras 4 correcciones de 0,10 % en 2D y 0,041 % en 3D; el caso mas dificil es fluido totalmente encerrado sin superficie libre, con un 8,7 % tras 4 correcciones, todavia por debajo del 36 % de Jacobi.

Tiempos medidos por el autor: en una prueba con sistema de 48^3 en Chrome WebGPU, la variante de convolucion completa dejo un 1,250 % de residuo tras 2 correcciones (referencia CPU 1,251 %), pero tardo 1136 ms frente a 826 ms de CPU/WASM, por lo que no se afirma ninguna mejora de velocidad en tiempo real. Durante el entrenamiento en PyTorch/DataParallel, los tiempos fueron mas lentos que Jacobi con el mismo numero de iteraciones.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; con 220.289 parametros (2D) y 641.057 (3D) en float32, los pesos ocupan menos de 1 MB y 3 MB respectivamente, por lo que la memoria dominante es la de los tensores de rejilla y los mapas de activacion intermedios.
- GPU recomendadas: no hay recomendaciones oficiales; el autor entreno en Kaggle con 2x T4 y probo inferencia en Chrome WebGPU y en CPU/WASM.
- GPU de consumo: cabe sin problema en cualquier GPU de consumo por tamano de modelo; el cuello de botella es la resolucion de la rejilla y el coste de cada iteracion, no la capacidad de memoria.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA y otros proveedores), ONNX Runtime Web con backend WebGPU (usando el fichero `nyvexflow-3d-1.0-webgpu.onnx`), respaldo CPU/WASM en navegador, PyTorch para ajuste fino y compute shader como configuracion objetivo para produccion.
- Latencia y throughput: en 48^3 con 2 correcciones, 1136 ms con WebGPU y 826 ms con CPU/WASM segun las mediciones del autor en Chrome WebGPU; no hay cifras publicadas para GPU dedicada con CUDA ni para vLLM/TGI, que no aplican a este modelo.

## Comparativa con modelos similares

| Aspecto | NyvexFlow-1.0 (2D / 3D) | Jacobi x4 (baseline clasico) | PCG x4 (baseline clasico) |
|---|---|---|---|
| Parametros | 220.289 / 641.057 | 0 (sin parametros) | 0 (sin parametros) |
| Residuo 2D 128x128 tras 4 iteraciones | 0,025 % | 29,2 % | 32,6 % |
| Residuo 3D 64^3 tras 4 iteraciones | 0,110 % | 34,9 % | 37,1 % |
| Requisitos de hardware | ONNX Runtime, WebGPU o CPU/WASM | Cualquiera | Cualquiera |
| Licencia | Apache-2.0 | No aplica | No aplica |
| Disponibilidad | Hugging Face (ONNX + checkpoints PyTorch) | Implementaciones multiples | Implementaciones multiples |

No se han identificado en la informacion disponible otros modelos neuronales comparables de precondicionadores Poisson para simulacion de fluidos; la comparativa se limita a los baselines clasicos medidos por el autor.

## Limitaciones y advertencias

- La calidad esta demostrada sobre sistemas Poisson sinteticos y un unico bucle MAC; no hay validacion en un motor de juego en produccion.
- El tiempo de reloj depende mucho del runtime: en PyTorch/DataParallel el modelo fue mas lento que Jacobi con el mismo numero de iteraciones, y en Chrome WebGPU la variante 3D de convolucion completa fue mas lenta que CPU/WASM (1136 ms frente a 826 ms).
- La configuracion prevista son 2 correcciones en un runtime optimizado (ONNX Runtime, WebGPU o compute shader) manteniendo los tensores en GPU.
- El fluido totalmente encerrado sin superficie libre es la geometria mas debil, con un 8,7 % de residuo tras 4 correcciones.
- La convencion del operador (incluida la definicion de `diagonal`) debe coincidir con la del simulador o adaptarse; el solver de referencia en `examples/nyvexflow_solver.py` documenta el operador exacto.
- En ONNX Runtime WebGPU no se deben usar reemplazos con convoluciones agrupadas o depthwise: el autor midio que dejan un 93,7 % de residuo tras 2 correcciones en un sistema 48^3.
- No se han documentado sesgos ni riesgos de alucinacion en el sentido de modelos de lenguaje, al no ser un modelo generativo de texto; el riesgo tecnico es un residuo mayor del esperado en geometrias fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial con atribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que indica que la version 1.0 es muy reciente (creada el 23 de diciembre de 2026) y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenBlock-Team/NyvexFlow-1.0
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/OpenBlock-Team/NyvexFlow-Demo
