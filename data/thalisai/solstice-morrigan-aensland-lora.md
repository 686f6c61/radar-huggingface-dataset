# ThalisAI/solstice-morrigan-aensland-lora

## Resumen
Solstice Morrigan Aensland LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M de ThalisAI. Genera sprites y retratos en 32×32 de Morrigan Aensland, personaje de videojuegos de lucha, en cinco conjuntos de ropa distintos. El adaptador se distribuye como safetensors y es compatible tanto con el modelo base Regular como con el Turbo, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.

El LoRA pesa unos 0,1 GB y se aplica sobre At hálisisAI/solstice-62m-pixel-art, un difusor de 62 millones de parametros especializado en pixel art. La relevancia actual radica en que demuestra un flujo de personalizacion ligero y reutilizable sobre modelos pequenos de generacion de imagenes, con entrenamiento documentado (rango 16, preservacion previa del 50%, tres codificadores de texto) y publicacion abierta bajo Apache 2.0. El modelo no tiene datos publicados de parametros propios del adaptador ni de contexto, por lo que estos campos se indican como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Solstice 62M |
| Parametros totales | no disponible (el archivo fp32 pesa aproximadamente 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en fp32 y bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador se entrena con rango y alpha 16 en las capas de atencion y MLP del modelo base, con preservacion previa del 50% (es decir, la mitad de los ejemplos son sprites ordinarios generados por el modelo base sin el nombre del personaje). El optimizador es AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y tasa constante, batch de 16 y espejado activado. Se publica con su rango completo de entrenamiento.

Los datos de entrenamiento son sprites sinteticos de Krea 2, con aproximadamente un octavo reservado para validacion. Cada pie de foto de entrenamiento se codifica con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El entrenamiento llego al paso 5.000 de 5.000; la perdida de validacion bajo de 0,2254 a 0,1180, con minimo de 0,1100 en el paso 3.000.

## Capacidades
- Generacion de sprites pixel art de 32×32 del personaje Morrigan Aensland en cinco conjuntos de ropa (bodysuit negro con plumas, vestido morado, blazer marfil, cazadora roja y conjunto azul medianoche).
- Generacion de retratos de cabeza y hombros, ademas de vistas de cuerpo entero en vista frontal y trasera.
- Control de proporciones mediante indicaciones como "game proportions" (cabeza grande y cuerpo corto) y "film proportions" (figura mas alta).
- Preservacion de rasgos del personaje: alas oscuras o moradas en todos los conjuntos y cabello verde.
- Compatibilidad con el modelo Turbo de 20 pasos y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script generate.py del modelo base.
- No es un modelo de texto ni de razonamiento: no dispone de generacion de codigo, matematicas ni tool calling.

## Casos de uso
- Creacion de hojas de sprites para juegos 2D independientes: el LoRA genera vistas frontal y trasera en 32×32 con semillas fijas, lo que permite construir animaciones basicas de un personaje consistente sin modelado manual.
- Prototipado rapido de personajes: con un prompt corto que incluye "Morrigan Aensland" al inicio y la descripcion del conjunto, se obtienen variantes de ropa en segundos mediante el modelo Turbo de 20 pasos.
- Generacion de retratos para dialogos o pantallas de seleccion: el prompt "head-and-shoulders portrait, three-quarter view facing left" produce retratos coherentes con el sprite de cuerpo entero.
- Pruebas de control de estilo sobre un modelo pequeno: al comparar las filas del adaptador con las del modelo base sin el nombre del personaje se evalua cuanto cambia el LoRA sobre prompts no relacionados.
- Integracion en ComfyUI mediante el nodo de Pixel Art Nodes, util para artistas que tengan flujos de trabajo node-based sin escribir codigo.
- Generacion de recursos para prototipos de moda o cosplay digital: los cinco conjuntos documentados (incluido un traje de negocios azul marino propuesto como prueba) sirven como plantillas de vestuario dentro del mismo modelo.
- Experimentacion academica con entrenamiento LoRA de bajo coste: el repositorio incluye la configuracion de entrenamiento (train-config.json) y los prompts exactos, lo que permite reproducir el proceso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion del entrenamiento, que bajo de 0,2254 a 0,1180 (minimo de 0,1100 en el paso 3.000).

## Requisitos de hardware
- El LoRA mide aproximadamente 0,1 GB, por lo que su carga en memoria es despreciable frente al modelo base.
- El modelo base tiene 62 millones de parametros; el requisito de VRAM lo marca el modelo base y el codificador de texto, no el adaptador. Con el codificador Prism 60M el consumo conjunto es moderado; con T5Gemma 2B aumenta de forma notable.
- No se dispone de datos especificos de VRAM, GPU recomendadas ni latencia en la informacion proporcionada.
- Despliegue previsto: script generate.py del modelo base, nodo LoRA de Pixel Art Nodes en ComfyUI. Otros entornos (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este adaptador.
- El modo por defecto es Turbo de 20 pasos con Prism 60M; el modo Regular con T5Gemma 2B ofrece mayor calidad a cambio de mas tiempo y de una descarga con acceso restringido del codificador.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Morrigan Aensland LoRA (este) | no disponible (adaptador sobre base de 62M) | no disponible | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| Solstice 62M pixel art (modelo base) | 62M | no disponible | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M (codificador de texto) | 60M | no disponible | no disponible en la informacion | Hugging Face |
| Solstice Prism 140M (codificador de texto) | 140M | no disponible | no disponible en la informacion | Hugging Face |

No se han identificado alternativas comparables de LoRA para pixel art de personajes en la informacion proporcionada.

## Limitaciones y advertencias
- Las poses de caminar y sentarse a veces se renderizan como poses de pie, segun la propia model card.
- El bodysuit caracteristico puede activar alas de murcielago incluso sin incluir el nombre del personaje en el prompt.
- El cuerpo de Morrigan Aensland es propiedad intelectual de su titular; aunque el LoRA se publica bajo Apache 2.0, la licencia no cubre los derechos sobre el personaje ni su uso comercial sin autorizacion del titular.
- Los prompts no relacionados pueden verse alterados por el adaptador a fuerza 1.0; la model card recomienda comparar con el modelo base para evaluar el efecto.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni rendimiento cuantitativo en benchmarks.
- El modo de calidad completa requiere T5Gemma 2B, cuya descarga esta restringida, y es mas lento que el modo Turbo.
- El adaptador esta entrenado sobre datos sinteticos de Krea 2, lo que puede introducir artefactos propios de esos datos en la generacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-morrigan-aensland-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=morrigan-aensland
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
