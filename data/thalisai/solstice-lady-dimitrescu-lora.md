# ThalisAI/solstice-lady-dimitrescu-lora

## Resumen

Solstice Lady Dimitrescu LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes en estilo pixel art que reproduce el personaje Lady Dimitrescu, de Resident Evil Village, sobre el modelo base ThalisAI/solstice-62m-pixel-art. Lo publica el usuario ThalisAI y esta pensado para generar sprites de 32x32 y retratos en cinco conjuntos de ropa distintos, con proporciones de videojuego o de pelicula.

El adaptador se entrena sobre un modelo base de 62 millones de parametros especializado en pixel art, y se distribuye en formato safetensors (fp32 y bf16). Su relevancia practica es limitada pero concreta: permite generar assets de pixel art consistentes de un personaje concreto sin reentrenar el modelo base, y funciona tanto con el modo Regular como con el modo Turbo del modelo base.

El repositorio tiene un tamano de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026. La licencia del adaptador es Apache 2.0, aunque la model card advierte explicitamente de que esa licencia no concede derechos sobre el personaje, el nombre ni la imagen de Lady Dimitrescu, propiedad de Capcom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image; rank y alpha 16 en capas de atencion y MLP |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de texto) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `lady-dimitrescu.safetensors` y `lady-dimitrescu.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 (adaptador); derechos del personaje no incluidos |
| Formato de pesos | safetensors |
| Modelo base | ThalisAI/solstice-62m-pixel-art |
| Pipeline | text-to-image |
| Resolucion de salida | sprites 32x32 y retratos |
| Paso de entrenamiento | 1.500 de 2.000 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank y alpha 16 aplicado a las capas de atencion y MLP de un modelo base de difusion text-to-image de 62 millones de parametros especializado en pixel art. No se trata de un transformer autoregresivo sino de un adaptador sobre un modelo generativo de imagenes; la informacion disponible no detalla la arquitectura interna del modelo base mas alla de su tamano y su especializacion en pixel art.

El entrenamiento se realizo con 120 sprites sinteticos generados con Krea 2: 105 sprites de entrenamiento (incluidos 35 retratos) y 15 reservados para validacion. Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades del modelo base. La perdida de validacion paso de 0,1460 a 0,0894 durante el entrenamiento, y sobre 256 sprites corrientes sin el nombre del personaje la perdida cambio un +3,89% respecto al modelo base, una medida de deriva y no de parecido. El entrenamiento se detuvo en el paso 1.500 de 2.000.

## Capacidades

- Generacion de sprites de pixel art de 32x32 y retratos del personaje Lady Dimitrescu.
- Cinco conjuntos de ropa predefinidos: vestido crema con sombrero negro, vestido de noche de terciopelo granate, esmoquin negro, abrigo de montar verde bosque y corset violeta con falda lapiz.
- Control de proporciones mediante prompts: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Vistas controlables por prompt: cuerpo entero, retrato de hombros, vista frontal, vista trasera, vista de tres cuartos.
- Compatible con los modos Regular y Turbo del modelo base, con fuerza de LoRA recomendada de 1.0.
- Funciona con el nodo LoRA de Pixel Art Nodes (ComfyUI) o mediante el script `generate.py` del modelo base.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues documentadas; es un modelo puramente text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 consistentes del personaje en cinco atuendos, lo que permite poblar un juego de pixel art con un personaje reconocible sin modelar manualmente cada vista.
- Creacion de retratos de personaje para fichas y dialogos: los prompts de retrato de hombros y tres cuartos generan imagenes reutilizables como avatares o ilustraciones de dialogo en una interfaz de juego.
- Prototipado rapido de assets: al cargar un unico fichero safetensors sobre el modelo base de 62M, se pueden generar variantes de vestuario en segundos para evaluar direccion de arte antes de encargar arte final.
- Generacion de hojas de personaje (turnarounds): la model card incluye hojas con cuatro vistas por atuendo, utiles como referencia para artistas o para animacion.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postprocesado de pixel art.
- Experimentacion con LoRA de personajes: el repositorio sirve como ejemplo reproducible de entrenamiento de un adaptador de personaje con preservacion previa del 50%, util para investigadores que quieran replicar el flujo.
- Evaluacion de deriva del modelo base: los controles sin el nombre del personaje permiten medir cuanto afecta el adaptador a prompts no relacionados, un caso de uso de diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,1460 a 0,0894 y un cambio de perdida del +3,89% sobre 256 sprites corrientes sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros mas un LoRA de rank 16, la huella es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano de 62M del modelo base.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes en ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lady Dimitrescu LoRA | LoRA sobre base de 62M | no aplica (text-to-image) | sin benchmarks publicados | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel art (modelo base) | 62M | no aplica (text-to-image) | sin benchmarks publicados | no disponible en esta ficha | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | no aplica (text-to-image) | no disponible | no disponible | Hugging Face |

La informacion disponible no permite comparar rendimiento numerico con alternativas, ya que no se han publicado benchmarks. La diferencia principal frente al modelo base es la especializacion en un personaje concreto y sus cinco atuendos; frente a los LoRA de pixel art de Krea 2, el alcance es especifico de un personaje en lugar de un estilo general.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre los pesos del adaptador, pero no concede derechos sobre el personaje, el nombre ni la imagen de Lady Dimitrescu, propiedad de Capcom; el proyecto no esta afiliado ni respaldado por los titulares de derechos.
- El uso comercial requiere revisar las normas aplicables, especialmente por tratarse de un personaje protegido.
- El ala ancha del sombrero puede ocultar los ojos y los atuendos granate o violeta pueden tenar el pelo, segun advierte la model card.
- Las poses en movimiento y los objetos en la mano son menos fiables.
- El vestido crema y el sombrero pueden sugerir a Lady Dimitrescu incluso sin escribir su nombre, lo que puede afectar a prompts no relacionados.
- El entrenamiento se detuvo en el paso 1.500 de 2.000, por lo que el adaptador no esta completamente entrenado.
- La metrica de deriva (+3,89%) mide el cambio en prompts no relacionados, no el parecido con el personaje.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido de texto, ni sobre idiomas soportados; los ejemplos de prompt estan en ingles.
- El repositorio tiene cero descargas y cero likes, por lo que no hay validacion de la comunidad.
- Los avisos de licencia de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas; no se uso ningun adaptador de personaje de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lady-dimitrescu-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lady-dimitrescu
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
