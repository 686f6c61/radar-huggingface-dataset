# vishwaGW/Skyworld

## Resumen

SkyWorld es un modelo del mundo (world model) condicionado por acciones, desarrollado por el autor independiente vishwaGW y publicado bajo licencia Apache-2.0. Su objetivo es predecir el siguiente fotograma que verá la cámara de un robot a partir de unos pocos fotogramas pasados y una secuencia de comandos de movimiento. Una única interfaz cubre tanto drones (movimiento de cámara de 6 grados de libertad) como robots terrestres (bases con ruedas y humanoides, con comandos de velocidad de base y control de cabeza).

El modelo combina un tokenizador VAE convolucional que comprime fotogramas RGB de 64×64 a latentes de 8×16×16 con un transformer sobre parches latentes de 2×2 que alterna atención espacial y atención temporal causal, entrenado mediante flow matching rectificado y diffusion forcing. Los checkpoints publicados son pequeños (unos 4 M de parámetros para el modelo de dinámica y 0,93 M para el tokenizador) y se entrenaron en CPU sobre datos sintéticos generados por renderizadores procedurales propios.

Su relevancia radica en que demuestra que el pipeline completo (tokenización, dinámica condicionada por acción, evaluación contrafactual) aprende a seguir comandos con recursos mínimos, y en que libera la suite de entrenamiento completa y los resultados crudos de evaluación. No obstante, el propio autor advierte de que son checkpoints de investigación y no son aptos para decisiones de seguridad en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador VAE convolucional + transformer sobre parches latentes 2×2 con atención espacial y atención temporal causal alternadas, embeddings rotatorios, SwiGLU y condicionamiento AdaLN; entrenado con flow matching rectificado y diffusion forcing |
| Parametros totales | 3,99 M (modelo de dinámica); 0,93 M (tokenizador VAE); 1,42 M (sonda de escena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 8 fotogramas en el rollout autorregresivo; contexto de evaluación de 4 fotogramas reales |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de visión/robótica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con archivos JSON de configuración y estadísticas latentes adjuntos) |

## Arquitectura y entrenamiento

El tokenizador es un VAE convolucional con pérdida de reconstrucción ℓ1 y un término KL pequeño, que comprime cada fotograma RGB de 64×64 a un latente de 8×16×16. El modelo de mundo es un transformer sobre parches latentes de 2×2 que alterna atención espacial (dentro de un fotograma) y atención temporal causal (entre fotogramas), con embeddings rotatorios y SwiGLU. Se entrena con flow matching rectificado y diffusion forcing, asignando a cada fotograma su propio nivel de ruido. Cada capa se condiciona mediante AdaLN al nivel de ruido del fotograma, a la acción que entra en el fotograma, al estado del robot, a la fuente de datos y a la encarnación (embodiment); cada encarnación tiene su propio codificador de acciones. El rollout es autorregresivo, fotograma a fotograma, con 8 pasos de Euler y ventana deslizante de 8 fotogramas.

Las acciones y el estado se definen así: para drones, acción `[vx, vy, vz, wx, wy, wz]` en marco de cámara y estado de gravedad en cámara; para robots terrestres (con ruedas o humanoides), acción `[vx, vy, wz, head_yaw_rate, head_pitch_rate]` en marco de base (x adelante, y izquierda, z arriba) y estado con gravedad en cámara más yaw y pitch de cabeza. Los modelos terrestres se condicionan a los comandos enviados al robot, no al movimiento resultante, de modo que "comando adelante con vista detenida" se aprende como bloqueo por obstáculo.

Los datos de entrenamiento son 100 % sintéticos, generados por renderizadores procedurales propios del proyecto, sin licencias de terceros. Para el dominio aéreo: 96 vuelos aleatorios sobre una ciudad con ray-casting, a 10 Hz y 64×64. Para el dominio interior: 120 trayectorias, cada una en un edificio nuevo con habitaciones unidas por puertas, mobiliario y entre 1 y 5 personas (la mayoría caminando); robots con ruedas (cámara a 0,35–0,9 m) y humanoides (cámara a 1,35–1,65 m, cabeza escaneando y balanceo de marcha). El robot a veces choca contra obstáculos y un parachoques lo detiene. Cada fotograma se etiqueta con distancia libre delante, contacto frontal y persona visible más cercana. Los checkpoints se entrenaron en CPU: el tokenizador 1.200 pasos; el modelo de dinámica 4.000 pasos (56 min en aéreo, unos 80 min en interior); la sonda de escena 1.500 pasos. El modelo aéreo se entrenó con SkyWorld v0.1 (solo dron, 3,95 M de parámetros) y se actualizó al formato v0.2, que añade un codificador de acciones para robots terrestres sin usar; la actualización es exacta para entradas de dron (diferencia máxima 0,0).

## Capacidades

- Predicción de vídeo condicionada por acciones: genera futuros imaginados de la cámara del robot a partir de 4 fotogramas reales y una secuencia de comandos de 1,2 s.
- Cobertura multimodal de encarnaciones: drones (velocidad de cámara 6-DoF) y robots terrestres con ruedas o humanoides (velocidad de base más tasas de yaw y pitch de cabeza).
- Rollout autorregresivo con ventana deslizante de 8 fotogramas y 8 pasos de Euler por fotograma.
- Sonda de escena (indoor): a partir de fotogramas imaginados predice espacio libre delante, contacto frontal y persona visible más cercana.
- Evaluación contrafactual: el mismo contexto con cinco comandos distintos produce cinco futuros comparables contra el render real.
- Generación de datos sintéticos y evaluación contrafactual como parte de la suite de entrenamiento liberada.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general fuera del dominio procedural ni modo de razonamiento.

## Casos de uso

- Investigación en world models para robótica: punto de partida reproducible (código, datos procedurales, pesos y resultados crudos) para estudiar flow matching y diffusion forcing en predicción de vídeo condicionada por acción con recursos de CPU.
- Evaluación contrafactual de políticas de navegación: dado un contexto de 4 fotogramas reales, simular cinco comandos candidatos y comparar los futuros imaginados con renders reales para medir si el modelo distingue el efecto de cada comando (82,5 % en aéreo y 65,0 % en interior, frente al 20 % de azar).
- Detección de colisiones en interiores: usar la sonda de escena sobre fotogramas imaginados para estimar contacto frontal y espacio libre, con precisión balanceada del 62,5 % frente al 50,7 % de usar solo el último fotograma observado.
- Generación de datos sintéticos de navegación: los renderizadores procedurales incluidos producen trayectorias etiquetadas (distancia libre, contacto, persona más cercana) para entrenar políticas de navegación sin depender de datasets de terceros.
- Estudio de planificación basada en modelos: comparar comandos candidatos imaginando su futuro antes de ejecutarlos, en entornos simulados de ciudad aérea o edificios interiores.
- Docencia y prototipado en robótica: checkpoints de 4 M de parámetros entrenables en dos núcleos de CPU en alrededor de una hora permiten experimentar con arquitecturas de world model sin GPU.
- Análisis de la brecha simulación-real: los resultados publicados (por ejemplo, la derrota frente a copiar el último fotograma en interior, 18,1 frente a 26,2 dB) sirven como referencia para estudiar fallos de modelos generativos en escenas con poco movimiento.

## Benchmarks y rendimiento

Evaluación contrafactual: desde un contexto de 4 fotogramas reales, cada modelo recibe 5 comandos distintos de 1,2 s y cada futuro imaginado se puntúa contra el render exacto de lo que realmente hace cada comando. Se usan 24 inicios no vistos en entrenamiento (rutas de vuelo nuevas en aéreo, edificios nuevos en interior). Los corchetes son intervalos bootstrap del 95 % sobre los inicios.

| Metrica | Aereo | Interior |
|---|---|---|
| El futuro del comando correcto es el más cercano de los cinco a la realidad (azar 20 %) | 82,5 % [74,2; 90,8] | 65,0 % [57,5; 71,7] |
| PSNR, comando correcto / otros comandos | 19,5 / 18,2 dB | 18,1 / 16,8 dB |
| Supera al mismo modelo sin acciones | 86,7 % | 86,7 % |
| Supera a copiar el último fotograma | 96,7 % | 35,8 % |

En interior el modelo pierde en media frente a copiar el último fotograma (18,1 frente a 26,2 dB), porque copiar es casi exacto cuando el comando no cambia la vista (parar o quedar bloqueado por un obstáculo); gana en los giros, donde la vista cambia (18,0 frente a 16,8 dB en giro a la izquierda).

Llamadas de colisión (interior): la sonda de escena lee solo los fotogramas imaginados.

| Entrada de la sonda | Precision balanceada |
|---|---|
| Último fotograma observado (sin world model) | 50,7 % [49,7; 54,0] |
| Fotogramas imaginados (SkyWorld) | 62,5 % [53,4; 72,6] |
| Fotogramas futuros reales (cota superior) | 79,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,99 M de parámetros en el modelo de dinámica y 0,93 M en el tokenizador, el peso de los tensores es de decenas de megabytes y cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; los checkpoints se entrenaron en dos núcleos de CPU durante unos 56–80 minutos, por lo que la inferencia es viable sin GPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de los pesos y la resolución de 64×64.
- Opciones de despliegue: la suite de entrenamiento y evaluación en `code/` con librería PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un world model de vídeo).
- Latencia y throughput estimados: no disponibles; el rollout usa 8 pasos de Euler por fotograma con ventana deslizante de 8 fotogramas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna del propio estudio, el modelo se compara con dos líneas base: copiar el último fotograma (superada en aéreo con 96,7 % y en interior solo en un 35,8 %) y la misma arquitectura sin acciones (superada en un 86,7 % en ambos dominios).

## Limitaciones y advertencias

- Checkpoints de investigación: unos 4 M de parámetros, resolución de 64×64, entrenados aproximadamente una hora en dos núcleos de CPU y solo con datos sintéticos; no son un world model de propósito general.
- No son aptos para decisiones de seguridad en robots reales, según advierte el propio autor.
- En interior el modelo pierde en media frente a copiar el último fotograma (18,1 frente a 26,2 dB), por lo que su ventaja se limita a escenas donde la vista cambia con el comando (giros).
- Dominio muy restringido: ciudades procedurales con ray-casting y edificios sintéticos con mobiliario y personas; no hay evidencia de generalización a imágenes reales.
- La precisión balanceada de detección de colisión con la sonda es del 62,5 %, lejos de la cota superior del 79,4 % con fotogramas futuros reales.
- Riesgo de alucinación visual: los futuros imaginados pueden divergir de la realidad, como muestra la brecha de PSNR y la tasa de acierto del 65,0 % en interior.
- El modelo aéreo procede de la versión v0.1 y conserva un codificador de acciones terrestres sin usar tras la actualización a v0.2.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento son sintéticos y generados por renderizadores propios, sin datasets de terceros.
- No hay información sobre sesgos, idiomas ni rendimiento fuera de los dominios procedurales descritos.

## Enlaces

- Hugging Face: https://huggingface.co/vishwaGW/Skyworld
- Paper (DOI): https://doi.org/10.5281/zenodo.24670178
- Vídeo aéreo contrafactual: `media/aerial_counterfactual.mp4` (en el repositorio)
- Vídeo interior contrafactual: `media/indoor_counterfactual.mp4` (en el repositorio)
- Suite de entrenamiento y evaluación: directorio `code/` del repositorio
- Resultados crudos de evaluación: directorio `results/` del repositorio
