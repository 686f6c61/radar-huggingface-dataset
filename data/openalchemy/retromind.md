# openalchemy/RetroMind

## Resumen

RetroMind es un modelo de agente de videojuegos desarrollado por openalchemy que funciona como una unica politica de mando (gamepad policy) para tres titulos retro: Super Mario Bros. 3 (FC), Super Mario World (SFC) y Contra: Hard Corps (MD). El modelo observa la salida RGB del emulador cada doce fotogramas de juego y predice un estado de mando por fotograma, cubriendo menus, mapas del mundo, eleccion de rutas y gameplay sin intervencion humana.

Se construye sobre el modelo base LumineResearch/Lumine2 y emplea un codificador visual congelado de 27 bloques y un fusionador de parches, junto con una red densa recurrente de 32.190.096 parametros entrenables de controlador. El repositorio pesa aproximadamente 1,08 GB y se distribuye en formato safetensors para PyTorch, con un runner de inferencia propio (`play.py`) que no requiere cargador PEFT ni modelo de lenguaje externo.

Su relevancia actual radica en que demuestra reproduccion en bucle cerrado sobre rutas completas verificadas: 34.318 decisiones en Super Mario Bros. 3 (5 min 05 s), 20.252 en Super Mario World (11 min 06 s) y 20.405 en Contra: Hard Corps (7 min 31 s), con auditoria independiente de los 74.975 fotogramas RGB observados. Es un caso poco comun de behavior cloning aplicado a videojuegos retro con verificacion criptografica de la trayectoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual congelado de 27 bloques derivado de Lumine2 con patch merger, estado visual recurrente y red densa compartida para prediccion de bits de boton; decodificador de lenguaje, MTP y adaptadores LoRA no se usan |
| Parametros totales | 32.190.096 parametros entrenables de controlador (peso total del repo: 1,08 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el estado recurrente se mantiene entre turnos y procesa los cuatro paquetes de accion previos, con observacion cada 12 fotogramas y control nominal a 60 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

La politica procesa la salida RGB del emulador en paquetes de doce fotogramas. Un codificador visual congelado de 27 bloques con patch merger, derivado de Lumine2, genera una representacion espacial: las imagenes de FC y SFC conservan sus pixeles originales y se rellenan a 256 x 256, mientras que MD mantiene la imagen completa y anade un detalle ampliado fijo para revelar el pequeno cursor de ruta. Un estado visual recurrente transporta informacion entre turnos, y el controlador recibe ademas sus cuatro paquetes de accion anteriores y un identificador de juego. El estado recurrente se reinicia entre partidas. La salida es una red densa compartida que emite doce conjuntos de bits de boton simultaneos, con observacion nominal a 5 Hz y control a 60 Hz.

El conjunto de entrenamiento conjunto contiene 74.975 decisiones. Durante la optimizacion, el controlador aprendio a partir de las entradas demostradas previas; durante el juego, a partir de sus propias predicciones anteriores (exposure bias mitigado mediante teacher forcing parcial). AdamW actualizo la red densa 5.880 veces. No hay informacion sobre RLHF o DPO; el paradigma es behavior cloning supervisado. Una auditoria independiente verifico que los 74.975 fotogramas RGB observados, las mascaras de botones predichas y las imagenes terminales de cada ruta coinciden con la ejecucion de entrenamiento.

## Capacidades

- Generacion de acciones de mando: predice un estado de gamepad por fotograma a partir de imagenes RGB del emulador.
- Percepcion visual de videojuegos retro: codificador visual de 27 bloques con manejo de resoluciones FC, SFC y MD.
- Navegacion de menus, mapas del mundo y seleccion de rutas, no solo gameplay.
- Control en bucle cerrado con estado recurrente entre turnos y memoria de las cuatro acciones previas.
- Politica unica multi-juego: un solo juego de pesos cubre tres titulos, seleccionando consola con `fc`, `sfc` o `md`.
- Reproduccion de rutas completas verificadas: derrota de Bowser y rescate de la princesa en SMB3 y SMW; ruta Ray con jefe final derrotado y puntuacion 358.576 en Contra: Hard Corps.
- Capacidades multilingues: no disponibles (solo en).
- Tool calling, function calling y razonamiento multi-paso en lenguaje natural: no aplicables; el modelo no es un LLM generativo de texto.

## Casos de uso

- Investigacion en behavior cloning para videojuegos: el modelo sirve como referencia reproducible para estudiar imitacion de politicas sobre entornos deterministas; los scripts `verify.py` y `benchmarks.json` permiten comparar hashes de imagen, mascaras de botones y checkpoints.
- Agentes de emulacion en bucle cerrado: integrable en un pipeline con libretro (cores FCEUmm, bsnes-mercury-balanced y Blastem) para ejecutar partidas desde el encendido con doce fotogramas neutros iniciales.
- Benchmark de agentes visuales en retro-gaming: las tres rutas verificadas ofrecen una tarea de evaluacion con metrica objetiva (secuencia de hashes y estado terminal) para comparar nuevas arquitecturas.
- Automatic playtesting de romhacks y revisiones: util para comprobar si un cartucho o core concreto reproduce la misma secuencia de fotogramas, siempre que la revision coincida con los SHA-256 de `retromind.json`.
- Demostracion de inferencia multimodal de bajo coste: el modelo necesita solo una GPU CUDA con BF16 y 1,08 GB de disco, por lo que encaja en entornos de laboratorio con una unica tarjeta.
- Generacion de trazas de juego auditables: las escrituras locales de trazas y las capturas periodicas (`--diagnostics`) permiten construir datasets de acciones etiquetadas a partir de ejecuciones reproducibles.
- Estudio de escalado de politicas recurrentes: el mismo controlador de 32,19 M de parametros resuelve tres juegos distintos, lo que lo hace util para analizar transferencia entre dominios visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las rutas verificadas del autor:

| Titulo | Plataforma | Decisiones | Tiempo transcurrido | Final observado |
|---|---|---:|---:|---|
| Super Mario Bros. 3 (Japon) | FC | 34.318 | 5 min 05 s | Bowser derrotado, princesa rescatada y tour final alcanzado |
| Super Mario World (USA) | SFC | 20.252 | 11 min 06 s | Bowser derrotado, princesa rescatada y creditos alcanzados |
| Contra: Hard Corps (Japon) | MD | 20.405 | 7 min 31 s | Ruta Ray, jefe final derrotado, puntuacion 358.576 |

Las tres partidas corrieron de forma concurrente en una unica RTX 4090; el tiempo de pared incluye el avance del emulador y las escrituras locales de traza, y la politica fue mas rapida que el reloj original de la consola.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso del modelo es de aproximadamente 1,08 GB, por lo que la huella en BF16 deberia ser del orden de pocos GB incluyendo activaciones y emulador.
- GPU recomendadas: RTX 4090 (entorno de referencia). Se requiere Linux con una GPU CUDA que soporte BF16.
- Cabe en GPU de consumo: si, con una GPU CUDA compatible con BF16; la referencia usa una RTX 4090 y las tres partidas corrieron simultaneamente en ella.
- Entorno de software: Python 3.12, PyTorch 2.8.0 con CUDA 12.8, core libretro propio para cada juego.
- Opciones de despliegue: runner propio `play.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM de texto).
- Latencia y throughput: no disponibles como cifras; el autor indica que la politica corre mas rapida que el reloj original de la consola y que el tiempo de pared medido incluye el avance del emulador y las escrituras de traza.
- Disco: aproximadamente 1,08 GB para el modelo, mas el espacio de las ROMs, cores y directorios de salida de cada ejecucion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada (no se publican otros agentes de gamepad para los mismos titulos ni metricas cruzadas con alternativas). Los unicos datos de referencia son:

| Modelo | Parametros de controlador | Juegos cubiertos | Contexto / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetroMind (openalchemy) | 32.190.096 entrenables | 3 (SMB3, SMW, Contra: Hard Corps) | Estado recurrente + 4 paquetes de accion previos | No disponible | Hugging Face, safetensors, 1,08 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy restringido: el modelo se entreno con cada decision de estas tres mismas rutas. Una ejecucion correcta demuestra reproduccion en bucle cerrado bajo condiciones iniciales coincidentes, no capacidad de generalizacion.
- No hay estimacion de exito en otra revision de cartucho, una ruta no familiar, un retardo de inicio distinto ni recuperacion tras un error inesperado.
- Cada juego se probo una sola vez para esta publicacion; el resultado de SFC cubre un camino hasta el final, sin afirmar todas las salidas ni el 100 % de completado.
- Dependencia estricta de ROMs y cores concretos: los SHA-256 exactos estan en `retromind.json`; otras revisiones pueden producir fotogramas distintos y divergir la trayectoria.
- Riesgo de alucinacion en el sentido de acciones incorrectas: al ser behavior cloning, los errores de la politica no se corrigen y pueden acumularse fuera de la distribucion de entrenamiento.
- Dependencia de BF16 y entorno Linux con CUDA; el autor no documenta soporte para CPU, macOS ni otros backends.
- El repositorio no incluye juegos, binarios de emulador, grabaciones ni entradas de entrenamiento; es necesario aportar ROMs y cores propios y solo cargar binarios de core de confianza (el codigo de verificacion serializa el core bsnes en un buffer temporal por motivos de reproducibilidad).
- Licencia no declarada en la informacion disponible: no se puede confirmar si el uso comercial esta permitido.
- Solo idioma ingles en los metadatos; no aplica multilingue.
- En Super Mario World la grabacion termina en el fotograma 243.028, dentro del ultimo paquete de doce fotogramas; el verificador comprueba ademas el limite del paquete en el fotograma 243.036, lo que anade una condicion de timing adicional.
- Una ejecucion que agote el presupuesto de turnos no garantiza por si sola haber completado el juego; deben revisarse `progress.json` y el directorio `shots`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/openalchemy/RetroMind
- Configuracion de ROMs y cores: https://huggingface.co/openalchemy/RetroMind/blob/main/retromind.json
- Referencias de verificacion: https://huggingface.co/openalchemy/RetroMind/blob/main/benchmarks.json
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- PyTorch CUDA 12.8: https://download.pytorch.org/whl/cu128
