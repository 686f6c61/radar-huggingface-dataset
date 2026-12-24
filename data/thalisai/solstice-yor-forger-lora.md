# ThalisAI/solstice-yor-forger-lora

## Resumen

Solstice Yor Forger LoRA es un adaptador LoRA de generacion de imagenes texto-a-imagen desarrollado por ThalisAI, disenado para el modelo base Solstice 62M Pixel Art. Su proposito es incorporar al modelo base la representacion del personaje Yor Forger (de Spy x Family) en estilo pixel art, con capacidad de generar sprites de 32x32 y retratos en cinco conjuntos de ropa distintos. El adaptador funciona tanto en el modo Regular como en el modo Turbo del modelo base.

El modelo resuelve el problema de especializar un modelo generativo de pixel art de 62 millones de parametros en un personaje concreto sin necesidad de reentrenar el modelo base. Con un rango y alpha de 16 y un 50% de preservacion previa, el adaptador se entrena sobre 219 sprites sinteticos de Krea 2 (incluyendo 69 retratos) y 30 de validacion.

Es relevante porque demuestra una tuberia completa de especializacion de modelos pequeños de pixel art mediante LoRA, con pesos disponibles en fp32 y bf16, y con infraestructura de despliegue especifica (Pixel Art Nodes para ComfyUI y un script `generate.py` del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre modelo de difusion texto-a-imagen |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. Se entrena con un 50% de preservacion previa para reducir el olvido catastrofico sobre el modelo base. El entrenamiento completo de 2.000 pasos sobre 219 sprites sinteticos (69 retratos incluidos) reduce la perdida de validacion de 0,1477 a 0,0814. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambia un +3,93% respecto al modelo base, lo que mide deriva (drift) y no semejanza.

Los datos de entrenamiento son imagenes sinteticas generadas con Krea 2 para esta ejecucion, es decir, no se usan fotogramas de anime ni manga. El adaptador esta disenado para funcionar con los modos Regular y Turbo del modelo base, y se recomienda usar fuerza 1,0 con el prompt empezando por "Yor Forger".

## Capacidades

- Generacion de sprites pixel art de 32x32 y retratos de personaje en cinco conjuntos de ropa predefinidos.
- Control de proporciones mediante prefijos de prompt: `game proportions` (cabeza grande, cuerpo corto), `film proportions` (figura mas alta) o ninguno para retratos.
- Generacion de vistas completas, retratos y vistas traseras del personaje.
- Funciona tanto con el modo Regular como con el modo Turbo del modelo base Solstice 62M.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Capacidad de generar el personaje en cinco conjuntos: vestido negro con rosas doradas, jersey rojo, cardigan crema, vestido burdeos y vestido negro de saten.
- No se dispone de informacion sobre tool calling, agentes, capacidades multilingues ni modos de pensamiento (modelo de imagen).

## Casos de uso

- Generacion de sprites para videojuegos indie: el modelo produce sprites de 32x32 en multiples poses y conjuntos, lo que permite poblar un juego de pixel art con un personaje consistente sin trabajo manual de pixelado.
- Creacion de retratos para avatares o fichas de personaje: los retratos head-and-shoulders con vistas tres cuartos permiten generar iconos de perfil consistentes para webs, foros o juegos.
- Prototipado rapido de personajes en pipelines de arte: al funcionar en modo Regular y Turbo, se puede iterar rapidamente con Turbo para explorar ideas y refinar con Regular.
- Generacion de hojas de personaje (character sheets): la capacidad de generar distintas vistas y conjuntos permite crear hojas de referencia para artistas o disenadores.
- Uso educativo y de investigacion: sirve como ejemplo reproducible de especializacion LoRA de un modelo de pixel art pequeno (62M), con configuracion de entrenamiento publicada.
- Integracion en flujos de ComfyUI: mediante Pixel Art Nodes, se puede incorporar al pipeline de generacion de pixel art junto con el modelo base y otros adaptadores.
- Generacion de material para proyectos no comerciales de fan art: aunque la licencia del adaptador es Apache 2.0, el uso comercial del personaje requiere verificar los derechos de la obra original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parametros, la huella es la del modelo base. Con pesos en bf16 el adaptador ocupa la mitad del tamano del fp32, pero no se publica el tamano exacto en GB (el repo aparece como 0.0 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base (62M), es razonable esperar ejecucion en GPU consumer, pero no se confirma ningun modelo concreto.
- Cabe en GPU consumer: no confirmado explicitamente, aunque el tamano del modelo base (62M) sugiere que si.
- Opciones de despliegue: Pixel Art Nodes para ComfyUI, script `generate.py` del modelo base Solstice 62M, y carga directa del adaptador mediante el nodo LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Yor Forger LoRA (este) | Adaptador sobre 62M | No disponible | No publicado | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M Pixel Art (base) | 62M | No disponible | No publicado | No disponible en la informacion | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | No disponible | No disponible | No publicado | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de comparativas cuantitativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los angulos laterales en armadura y las poses de caminata en tres cuartos con abrigo de invierno pueden girar hacia el espectador; se recomienda probar otra semilla si el angulo importa.
- El adaptador puede generar deriva sobre prompts no relacionados: se mide un +3,93% de cambio de perdida sobre 256 sprites sin el nombre del personaje, lo que mide deriva y no semejanza.
- La licencia Apache 2.0 cubre solo los pesos del adaptador y no otorga derechos sobre el personaje, nombre o imagen de Yor Forger, que pertenece a Tatsuya Endo y Shueisha. El repositorio no esta afiliado ni respaldado por dichos titulares.
- El uso comercial del personaje requiere verificar las normas aplicables; la licencia del adaptador no exime de ello.
- Los avisos de licencia de Krea 2 y del LoRA de pixel art base se aplican por separado a esas herramientas.
- No se incluyen fotogramas de anime ni manga en el repositorio; todo el entrenamiento fue con imagenes sinteticas.
- No se dispone de informacion sobre sesgos, alucinaciones, limitaciones de idioma ni restricciones de cuantizacion especificas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-yor-forger-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yor-forger
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
