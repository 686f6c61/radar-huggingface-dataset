# ThalisAI/solstice-albedo-lora

## Resumen
Solstice Albedo LoRA es un adaptador LoRA de text-to-image para el modelo base ThalisAI/solstice-62m-pixel-art, desarrollado por ThalisAI. Añade a ese modelo base la capacidad de generar sprites y retratos pixel art de 32×32 de un unico personaje llamado Albedo, en cinco conjuntos de ropa distintos (vestido blanco, armadura completa, chaqueta militar, vestido de gala y corsé) y en cinco vistas por conjunto (frente y espalda en proporciones de juego, frente y espalda en proporciones de pelicula, y retrato).

El adaptador es relevante para el ecosistema de generacion de pixel art de codigo abierto porque demuestra un flujo de personalizacion de bajo coste sobre un modelo de tan solo 62M de parametros, con cuantizacion de pesos en fp32 o bf16, y porque funciona tanto con el modo Regular como con el modo Turbo del modelo base. La version publicada (v2, d62-1224) se entreno con datos sinteticos y prior preservation al 50%, con una deriva minima (+0,3%) en prompts no relacionados.

El activador es el nombre `Albedo`, colocado al principio del prompt, con una fuerza recomendada de 1.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base text-to-image ThalisAI/solstice-62m-pixel-art; el entrenamiento se aplica sobre capas de atencion y MLP del transformer del modelo base |
| Parametros totales | No disponible (pesos del adaptador en formato safetensors; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image); no disponible |
| Tipos de cuantizacion | No disponible; el repositorio distribuye pesos en fp32 (`albedo.safetensors`) y bf16 (`albedo.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts son en ingles) |
| Licencia | Apache 2.0 para los pesos del adaptador; no incluye derechos sobre el personaje, nombre ni imagen |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
Se trata de un LoRA aplicado sobre un modelo text-to-image de 62M de parametros. El adaptador se entreno a rank 16 y alpha 16 sobre capas de atencion y MLP, y posteriormente se redujo a rank 6 con el comando `reduce` del trainer de la version publicada. El codigo y la carga via el nodo LoRA de Pixel Art Nodes (ComfyUI) o mediante `generate.py` del repositorio del modelo base.

La version 1.0 (d62-1224) se entreno con sprites sinteticos generados con Krea 2, reservando aproximadamente una octava parte para validacion. La version v3 de los datos sustituyo los retratos en los que el pelo tapaba la cara por redibujados que muestran ojos y boca. El entrenamiento uso prior preservation al 50% (imagenes ordinarias generadas por el modelo base sin el activador), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y mirroring activado. Se detuvo en el paso 5.000 de 5.000, elegido a ojo sobre hojas con semilla fija.

Metricas registradas: la perdida de validacion paso de 0,2337 (modelo base) a 0,1334 con el guardado publicado, con minimo de 0,1277 en el paso 2.250. En sprites ordinarios no vistos generados por el modelo base 1.0 y sin el activador, la perdida cambio un +0,3% respecto al modelo base, una medida de deriva y no de parecido con el personaje. Se publica tambien una version beta (d62-1211) en el paso 1.500 de 2.000.

## Capacidades
- Generacion de sprites pixel art de 32×32 de un personaje concreto (Albedo) en cinco conjuntos de ropa y cinco vistas por conjunto.
- Control de proporciones mediante prompts: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna de las dos para retratos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Activacion por texto: basta con incluir `Albedo` al principio del prompt, con fuerza de LoRA 1.0.
- Generacion de retratos de busto con vista de tres cuartos.
- Generacion de vistas traseras del personaje en cada conjunto de ropa.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso
- Produccion de sprites para videojuegos: generar hojas de personaje con vistas frontal y trasera en proporciones de juego para un RPG 2D, cambiando de personaje o de vestuario con el activador y el prompt de ropa.
- Creacion de retratos para dialogos: usar los prompts de retrato con vista de tres cuartos para obtener miniaturas coherentes de un mismo personaje a lo largo de una campana.
- Prototipado rapido de vestuario: probar variantes de ropa sobre un mismo personaje simplemente modificando la descripcion del vestido, sin reentrenar y manteniendo coherencia con el resto de vistas.
- Assets para prototipos y game jams: al ser un LoRA sobre un modelo de 62M de parametros, la inferencia es ligera y permite iterar cientos de semillas en poco tiempo en un equipo modesto.
- Comparacion de estilo base frente a estilo personalizado: usar el mismo prompt con y sin el adaptador para evaluar el impacto del LoRA y decidir si conviene aplicar personalizacion.
- Generacion de material de referencia para artistas: obtener siluetas y poses coherentes de un personaje en varios angulos como punto de partida antes de un redibujado manual.
- Demostraciones tecnicas de LoRA sobre modelos pequenos: servir de ejemplo reproducible de entrenamiento con prior preservation y reduccion de rango para ensenar el flujo completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de entrenamiento del adaptador:

| Metrica | Valor |
|---|---|
| Guardado publicado | 5.000 pasos de una ejecucion de 5.000 |
| Tamano del LoRA | rank 6 (entrenado a rank 16, alpha 16 y luego reducido) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes de prior por batch | 0,5 (sprites ordinarios del mismo modelo base) |
| Perdida de validacion | 0,2337 en el modelo base; 0,1334 con el guardado publicado (minimo de 0,1277 en el paso 2.250) |
| Deriva sin activador | +0,3%: perdida en 156 sprites ordinarios no vistos generados por el modelo base, con semilla 1234, frente al modelo base |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, los requisitos son los del modelo base y el adaptador anade una cantidad marginal de memoria (el archivo bf16 ocupa la mitad que el fp32).
- GPU recomendadas: no disponible; por el tamano del modelo base, cualquier GPU consumer moderna es candidata a ejecutarlo con holgura.
- Cabe en GPU consumer: si, al heredar los requisitos del modelo base de 62M de parametros; no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes (ComfyUI, repositorio github.com/thalismind/comfyui-pixel-art-nodes) o el script `generate.py` del repositorio del modelo base con la bandera `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia disponible es el propio modelo base:

| Modelo | Parametros | Adaptador | Licencia | Funcion |
|---|---|---|---|---|
| ThalisAI/solstice-62m-pixel-art | 62M | no | no detallada | text-to-image pixel art general |
| ThalisAI/solstice-albedo-lora | sobre base de 62M | LoRA rank 6 | Apache 2.0 (adaptador) | personalizacion de un personaje concreto sobre el base |
| Alternativas de terceros de personalizacion de personajes pixel art | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia: Apache 2.0 cubre unicamente los pesos del adaptador. La licencia no concede derechos sobre el personaje, el nombre ni la imagen de Albedo. El proyecto es independiente y no cuenta con el respaldo de los titulares de derechos.
- Calidad inconsistente en vistas traseras: segun la model card, los conjuntos de vestido, armadura y vestido de gala se generan correctamente de espaldas, pero la chaqueta militar conserva el detalle frontal y el vestido de corsé sale a medio girar.
- Deriva sobre prompts ajenos: aunque la deriva medida es baja (+0,3%), la model card documenta que en prompts no relacionados sin activador el LoRA sigue modificando ligeramente la salida (por ejemplo, el vestido blanco gana pelo negro largo sin cuernos ni alas, y la armadura gana ribetes dorados).
- Sesgo de personaje: el adaptador esta entrenado para un unico personaje; no es adecuado para generar personajes genericos y puede degradar resultados en prompts fuera del dominio del set de entrenamiento.
- Idiomas: los prompts de ejemplo y los datos de entrenamiento estan en ingles; no hay informacion sobre el comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion en detalles de vestuario: la model card no documenta tasas de acierto por atributo; conviene fijar semillas y revisar manualmente las hojas generadas.
- No se dispone de resultados de benchmarks estandar ni de evaluaciones cuantitativas de similitud con el personaje; las metricas publicadas miden deriva y no parecido.
- La resolucion de salida esta restringida a 32×32, lo que limita su uso directo en produccion sin reescalado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-albedo-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` en el repositorio del modelo
- Prompts exactos de la galeria: `prompts.txt` en el repositorio del modelo
- Version beta (d62-1211): subcarpeta `d62-1211/` del repositorio del modelo
