# ThalisAI/solstice-yelan-lora

## Resumen

Solstice Yelan LoRA es un adaptador LoRA de generacion de imagenes texto-a-imagen desarrollado por ThalisAI, especializado en la generacion de sprites y retratos en pixel art del personaje Yelan (de Genshin Impact) en cinco atuendos distintos. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de 62 millones de parametros orientado a pixel art, y funciona tanto con la variante Regular como con la variante Turbo del modelo base.

El adaptador permite generar figuras de cuerpo completo a 32x32 pixeles y retratos con proporciones de videojuego o de pelicula, usando el nombre "Yelan" como palabra de activacion al inicio del prompt. Se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0, aunque la licencia no cubre los derechos sobre el personaje ni su nombre.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino de bajo coste (LoRA de rango 16 sobre un modelo de 62M) para un dominio muy especifico como es el pixel art de personajes, con un conjunto de entrenamiento pequeno (149 sprites sinteticos) y una evaluacion cuantitativa del drift sobre prompts no relacionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base ThalisAI/solstice-62m-pixel-art (arquitectura del base no disponible) |
| Parametros totales | No disponible (el modelo base tiene 62M; el adaptador LoRA usa rango 16 y alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 (solo cubre los pesos del adaptador) |
| Formato de pesos | safetensors (yelan.safetensors en fp32 y yelan.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M. El entrenamiento se realizo con 165 sprites sinteticos generados con Krea 2, de los cuales 149 se usaron para entrenamiento (incluyendo 41 retratos) y 16 quedaron como conjunto de validacion. Se aplico un 50% de prior preservation para reducir el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 1.250 de 2.000. La perdida de validacion evoluciono de 0,1485 a 0,1045. Sobre 256 sprites ordinarios sin la palabra de activacion, la perdida cambio un +3,24% respecto al modelo base, una medida de drift que el autor indica explicitamente que no mide el parecido con el personaje. La configuracion completa de entrenamiento esta en train-config.json del repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen en pixel art a 32x32 pixeles, en formato de sprite de cuerpo completo y de retrato.
- Generacion del personaje Yelan en cinco atuendos predefinidos: traje azul marino con capa de piel blanca, vestido de noche de zafiro, trench coat de espia negro, chaqueta blanca sobre jersey azul y bikini azul y negro con chal de malla.
- Control de proporciones mediante prompts: "game proportions" (cabeza mas grande y cuerpo mas corto), "film proportions" (figura mas alta) o ninguna de las dos para retratos.
- Control de vista y encuadre: cuerpo completo, retrato de hombros a cabeza, vista frontal, tres cuartos, vista trasera y vista de frente.
- Funciona con las variantes Regular (normal) y Turbo del modelo base.
- Palabra de activacion "Yelan" como primer token del prompt.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni otros modos especiales.

## Casos de uso

- Generacion de sprites para prototipado de videojuegos: el adaptador produce sprites de 32x32 pixeles de un personaje concreto en vistas frontales, traseras y de tres cuartos, listos para usarse como assets provisionales en un juego 2D antes de contar con arte final.
- Creacion de hojas de personaje (character sheets): combinando los cinco atuendos y las cuatro vistas documentadas se pueden generar hojas de referencia coherentes para direccion de arte o para alimentar pipelines de animacion.
- Retratos para interfaces de dialogo: la generacion de retratos de hombros a cabeza en vista de tres cuartos permite poblar cuadros de dialogo en videojuegos con un personaje consistente.
- Experimentacion con LoRA sobre modelos pequenos: con 149 imagenes de entrenamiento y un modelo base de 62M, sirve como caso de estudio reproducible de ajuste fino de bajo coste y de medicion de drift mediante prior preservation.
- Investigacion sobre sesgo y derechos de imagen: el modelo permite estudiar como un LoRA de rango 16 sobre un conjunto sintetico de 149 imagenes reproduce un personaje concreto, y como la licencia Apache 2.0 del adaptador no otorga derechos sobre el personaje.
- Generacion de variantes de vestuario para narrativa visual: los cinco atuendos documentados (traje, vestido de noche, trench coat, ropa casual y bikini) cubren escenas distintas y se pueden combinar con proporciones de juego o de pelicula segun el contexto narrativo.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion dentro de un flujo de trabajo visual con el modelo base Solstice 62M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion de 0,1485 a 0,1045 en el paso 1.250 de 2.000, y un incremento de perdida del +3,24% sobre 256 sprites sin la palabra de activacion respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros y el adaptador LoRA es de rango 16, por lo que el conjunto cabe con holgura en cualquier GPU consumer; no se proporcionan cifras de VRAM medidas.
- GPU recomendadas: no se especifican. Por el tamano del modelo base (62M) y del adaptador, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, por el tamano reducido del modelo base y del adaptador, aunque no se documentan requisitos minimos.
- Opciones de despliegue: script generate.py del repositorio del modelo base; nodo LoRA de Pixel Art Nodes para ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion texto-a-imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores LoRA de pixel art de personajes en la informacion proporcionada para establecer una comparativa cuantitativa. La unica referencia directa es el modelo base ThalisAI/solstice-62m-pixel-art, sobre el que se monta el adaptador:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-yelan-lora | LoRA rango 16 sobre base de 62M | No disponible | Perdida de validacion 0,1045 (paso 1.250); drift +3,24% sobre prompts sin activacion | Apache 2.0 (solo pesos del adaptador) | Hugging Face, 0 descargas, 0 likes |
| ThalisAI/solstice-62m-pixel-art | 62M | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Yelan. El proyecto es independiente y no esta respaldado por los titulares de los derechos.
- Riesgo de drift sobre prompts no relacionados: el autor mide un +3,24% de cambio de perdida en 256 sprites ordinarios sin la palabra de activacion, lo que indica que el adaptador altera ligeramente el comportamiento del modelo base incluso fuera de su dominio.
- El conjunto de entrenamiento es muy pequeno (149 sprites sinteticos, 41 de ellos retratos), lo que limita la variedad de poses, angulos e iluminacion que el adaptador puede reproducir de forma fiable.
- En el quinto atuendo, el chal de malla puede aparecer opaco visto desde atras, y el corte de pelo bob puede ocultar un ojo en los retratos, segun advierte el propio autor.
- El adaptador esta entrenado para un unico personaje y cinco atuendos concretos; no se documenta su comportamiento con otros personajes u otros estilos.
- La resolucion de salida es de 32x32 pixeles, insuficiente para aplicaciones que requieran detalle fino.
- No se documentan idiomas soportados; los prompts de ejemplo estan en ingles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- No se han publicado benchmarks de calidad de imagen ni evaluaciones humanas de parecido con el personaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-yelan-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo del repositorio: prompts.txt (referenciado en la model card)
- Configuracion de entrenamiento: train-config.json (referenciado en la model card)
- Licencia: LICENSE (Apache 2.0, referenciado en la model card)
