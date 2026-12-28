# ThalisAI/solstice-military-vehicles-lora

## Resumen

`ThalisAI/solstice-military-vehicles-lora` es un adaptador LoRA de bajo rango para generacion de imagen texto-a-imagen, disenado para especializar el modelo base `ThalisAI/solstice-62m-pixel-art` (Solstice 62M, version d62-1224) en la representacion de vehiculos militares en pixel art de 32x32 pixeles. Lo publica el autor ThalisAI (thalismind) el 28 de diciembre de 2026 bajo licencia Apache 2.0.

El adaptador no introduce capacidades nuevas: el modelo base ya dibuja vehiculos de forma razonable. Su funcion es aumentar la consistencia y el nivel de detalle de tanques, camiones, jeeps, semiorugas, artilleria, aeronaves, helicopteros, buques, submarinos y embarcaciones, con contorno oscuro limpio, formas bajas y compactas, y orugas, ruedas y cascos legibles. Se activa mediante el prefijo de texto `military vehicle` en el prompt, de modo que puede permanecer cargado sin alterar otros sprites cuando no se usa el disparador.

Segun los metadatos del repositorio, el tamano del repo es de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion texto-a-imagen Solstice 62M; rank 8 tras reduccion desde rank 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen); no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16: `military-vehicles.safetensors` y `military-vehicles.bf16.safetensors`) |

Otros datos relevantes: pipeline `text-to-image`, version `d62-1224` publicada el 2026-12-28, modelo base `ThalisAI/solstice-62m-pixel-art` (release d62-1224 1.0, modelo Regular; compatible tambien con las variantes Turbo, donde el efecto puede ser mas fuerte).

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado a rank 16 (alpha 16) sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel, y posteriormente reducido a rank 8 mediante el comando `reduce` del entrenador de la release. Se entrenó con AdamW a 2e-4 (100 pasos de warmup y despues tasa constante), tamano de lote 16, 5.000 pasos y aumento de datos por espejo. De los checkpoints guardados cada 250 pasos, se publica el de 3.000 pasos reducido a rank 8, seleccionado visualmente sobre hojas de semilla fija frente a los de 1.500 y 5.000 pasos.

Los datos de entrenamiento proceden del conjunto `ThalisAI/solstice-military-vehicles-lora-dataset`: mas de mil sprites de un solo vehiculo generados con Krea 2 y el LoRA de pixel art del mismo autor a partir de prompts escritos (multiples disenos, colores, marcas y vistas), leidos a 32x32, revisados visualmente y descritos a mano. Los sprites marcados por un control de calidad aprendido como cortados por el marco o que tocaban ambos lados se regeneraron con reformulaciones del prompt. Se retuvo una pequena parte de prompts para validacion. La mitad de cada lote corresponde al conjunto previo (sprites planos generados por el modelo base 1.0), para que los prompts sin disparador se mantengan cercanos al base. En sprites ordinarios fuera de entrenamiento del base 1.0, la perdida sin disparador es un 0,1 % inferior a la del modelo base.

## Capacidades

- Generacion de sprites pixel art de 32x32 de vehiculos militares: tanques, camiones, jeeps, semiorugas, artilleria, aeronaves, helicopteros, buques, submarinos y embarcaciones, desde las guerras mundiales hasta la actualidad.
- Activacion por prefijo de texto `military vehicle` delante de la caption; los prompts sin el prefijo no se alteran.
- Control de atributos por prompt: colores, piezas, vista (lateral, frontal y tres cuartos; no se entreno vista cenital), orientacion y marcas (estrellas, cruces, escarapelas), que siguen el texto.
- Detalle estilistico: contorno oscuro limpio, sombreado mas oscuro, formas bajas y compactas; orugas y ruedas de rodadura visibles en tanques, cabina y carga cuadradas en camiones, cascos largos y bajos con estela o proa en buques y submarinos.
- Disparador con intensidad ajustable: de 0,75 a 1,0 da el aspecto completo; a 0,5 el cambio se reduce a sombreado oscuro y contorno mas limpio.
- Integracion en ComfyUI mediante el nodo LoRA de `comfyui-pixel-art-nodes`.
- No dispone de capacidades de lenguaje, razonamiento, codigo, tool calling, agentes, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de assets para videojuegos de estrategia o defensa: produccion de hojas de sprites coherentes de tanques, camiones y aeronaves en 32x32 con el mismo estilo de contorno y sombreado, acelerando la creacion de unidades para prototipos o juegos indie.
- Prototipado rapido de arte conceptual para proyectos belicos: obtencion de variantes de color, orientacion y marcas (por ejemplo, camuflaje o escarapelas) sobre un mismo vehiculo sin redibujar a mano.
- Generacion de conjuntos de iconos tematicos: uso del modelo base con el LoRA cargado para crear iconos de vehiculos para interfaces, wikis o fichas de unidad, aprovechando que los prompts sin el disparador permanecen fieles al base.
- Creacion de material para simuladores o wargames de tablero digital: sprites de infanteria motorizada, artilleria y navios en vistas coherentes (lateral, tres cuartos) para fichas imprimibles o digitales.
- Flujos automatizados de contenido en ComfyUI: encadenado del nodo LoRA en `comfyui-pixel-art-nodes` para generar lotes de variantes con semillas y prompts parametrizados, util en pipelines de generacion de assets por lotes.
- Experimentacion y docencia sobre adaptadores LoRA: el repositorio incluye receta completa (rank, tasas, pasos, seleccion de checkpoint) y el dataset publicado, lo que permite reproducir o adaptar el entrenamiento a otras categorias de vehiculos.
- Ilustracion retro para divulgacion historica: generacion de ilustraciones estilizadas de vehiculos de epoca con marcas y camuflajes especificados en el prompt, manteniendo una estetica homogenea de bajo numero de pixeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparacion cualitativa: en sprites ordinarios fuera de entrenamiento del modelo base 1.0, la perdida del LoRA sin disparador es un 0,1 % inferior a la del base, y se incluyen hojas visuales comparativas (semillas 42 y 43) para evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible numericamente; al tratarse de un LoRA de 62M de parametros, los requisitos son los del modelo base Solstice 62M, mucho menores que los de modelos de difusion de miles de millones de parametros. No se proporcionan cifras de memoria en la informacion disponible.
- GPU recomendadas: no disponibles; el modelo base es de 62M de parametros, por lo que previsiblemente funciona en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no se indica de forma explicita; por tamano del base es probable en la mayoria de GPU actuales, dato sin confirmar.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con los argumentos `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; nodo LoRA en ComfyUI via `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-military-vehicles-lora | LoRA sobre Solstice 62M (texto-a-imagen) | adaptador rank 8 sobre base de 62M | no aplica | no disponible (comparacion visual) | Apache 2.0 | Hugging Face, 0 descargas |
| ThalisAI/solstice-62m-pixel-art | Modelo base texto-a-imagen pixel art | 62M | no aplica | no disponible | no disponible en la informacion | Hugging Face (referenciado) |
| Otros LoRA para Solstice 62M | Adaptadores de la misma familia | rank variable | no aplica | no disponible | no disponible | listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de rendimiento ni de especificaciones de terceros que permitan una comparativa cuantitativa con otros modelos de pixel art fuera de la familia Solstice.

## Limitaciones y advertencias

- La ganancia frente al base es de consistencia y detalle, no de sujetos nuevos: el modelo base ya dibuja vehiculos.
- Vehiculos muy largos (bombarderos, buques grandes) pueden tocar bordes del encuadre; la model card menciona esta limitacion.
- No se entreno la vista cenital: solo lateral, frontal y tres cuartos.
- A intensidad 1,0 los submarinos tienden a volverse largos y planos; se recomienda bajar a 0,75 para conservar mas del dibujo del prompt.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y superar la intencion del prompt; conviene reducir la intensidad.
- Los prompts sin el prefijo `military vehicle` no se modifican, por lo que el LoRA puede quedarse cargado sin afectar a otros sprites.
- Posible riesgo de sesgo en la representacion de vehiculos militares (predominio de disenos occidentales o de epoca, segun la generacion con Krea 2) y de alucinacion de detalles o marcas no pedidos; no hay datos publicados sobre sesgos especificos.
- Markings como estrellas, cruces y escarapelas siguen el prompt; pueden aparecer imprecisiones historicas en los simbolos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Solstice 62M y de las dependencias (Krea 2, LoRA de pixel art) por separado, ya que no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-military-vehicles-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-military-vehicles-lora-dataset
- LoRAs de pixel art de Krea 2 del autor: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
