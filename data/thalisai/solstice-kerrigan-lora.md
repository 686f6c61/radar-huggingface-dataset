# ThalisAI/solstice-kerrigan-lora

## Resumen

Solstice Kerrigan LoRA es un adaptador LoRA de bajo rango para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es introducir un personaje concreto —Sarah Kerrigan, de la franquicia StarCraft— en el espacio latente del modelo base, de modo que el modelo pueda generar sprites de 32×32 con esa identidad cuando el prompt contiene la cadena de activacion `Sarah Kerrigan`.

El adaptador se entrena sobre 182 sprites sinteticos y se distribuye en dos ficheros safetensors (fp32 de rango 16 y una variante bf16 de la mitad de tamano). No es un modelo autonomo: requiere cargar el modelo base Solstice 62M (release d62-1211) y aplicar el LoRA sobre sus pesos, con una fuerza recomendada de 1.0.

Su relevancia es practica para flujos de generacion de arte pixelado con control fino de identidad y proporciones: dos palabras clave (`game proportions` y `film proportions`) permiten alternar entre estetica de sprite clasico y figura estilizada, y el adaptador solo es compatible con la release d62-1211 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `kerrigan.safetensors` y `kerrigan.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en fp32 (con version bf16 equivalente) disenado para inyectarse en los pesos del modelo base Solstice 62M, un modelo text-to-image especializado en sprites de pixel art de 32×32. El entrenamiento se realizo sobre 182 sprites sinteticos del personaje, etiquetados con captions descriptivos que codifican la indumentaria, la pose, el encuadre y la vista.

La model card documenta dos innovaciones de control: por un lado, las palabras clave `game proportions` (cabeza grande y cuerpo corto, al estilo de sprites clasicos de videojuego) y `film proportions` (figura esbelta con cabeza pequena) permiten alternar proporciones sin reentrenar; por otro, el adaptador se entreno con captions especificos para cuatro atuendos (armadura zerg de Queen of Blades, traje Ghost, uniforme Terran y mono de cuero negro), de modo que el prompt puede seleccionar la variante mediante vocabulario concreto. No se especifica en la informacion disponible el numero de pasos de entrenamiento, la tasa de aprendizaje ni la composicion exacta del dataset mas alla del recuento de 182 sprites.

## Capacidades

- Generacion de sprites de pixel art de 32×32 del personaje Sarah Kerrigan en distintas indumentarias (Queen of Blades, Ghost, uniforme Terran, mono de cuero).
- Control de proporciones mediante palabras clave (`game proportions`, `film proportions`).
- Control de encuadre: sprites de cuerpo entero y retratos de cabeza y hombros.
- Control de vista: frontal, tres cuartos, lateral y trasera (con variabilidad por semilla).
- Generacion de poses y direcciones variables segun la semilla.
- Activacion por prompt en ingles con la cadena `Sarah Kerrigan`; el modelo base anade automaticamente el prefijo `pixel art, 32px, `.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente text-to-image.

## Casos de uso

- Creacion de assets para videojuegos 2D: el adaptador permite generar sprites de un personaje con identidad consistente en distintas vistas (frontal, lateral, trasera) y atuendos, lo que acelera la produccion de hojas de sprites para prototipos o juegos indie.
- Prototipado rapido de personajes en pixel art: con `game proportions` se obtienen sprites de estetica clasica de 16 bits, utiles para validar direccion de arte antes de encargar arte final a un ilustrador.
- Generacion de retratos para dialogos o fichas de personaje: los retratos de cabeza y hombros llenan el encuadre y se leen con claridad, adecuados para interfaces de dialogo o pantallas de seleccion.
- Variaciones de vestuario sobre un mismo personaje: las cuatro indumentarias entrenadas (armadura zerg, traje Ghost, uniforme Terran, mono de cuero) permiten generar un conjunto cohesivo de sprites para distintas escenas o estados del personaje.
- Integracion en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que facilita incorporarlo a flujos de generacion por lotes con control de semilla y fuerza del adaptador.
- Experimentacion en investigacion de personalizacion de modelos generativos: al ser un LoRA de rango 16 sobre un modelo base de 62M, sirve como caso de estudio de bajo coste computacional para analizar el efecto de adaptadores de bajo rango en la identidad de personajes generados.
- Generacion de material de referencia para artistas: los sprites generados pueden usarse como guia visual de proporciones, paleta y silueta antes de la produccion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.0 y 1.4 GB de GPU si se usa el codificador de texto `prism-60m` (Solstice Prism 60M) en lugar del codificador por defecto, que esta restringido (gated).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM efectiva; el modelo base tiene 62M de parametros y el adaptador es de rango 16, por lo que el coste es muy bajo.
- Cabe en GPU consumer: si, incluidas GPU de gama baja y portatiles con 2-4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo text-to-image de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Kerrigan LoRA (este) | LoRA rango 16 sobre base de 62M | no aplica | sin benchmarks publicados | Apache 2.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (modelo base) | 62M | no aplica | sin benchmarks publicados | no disponible en la informacion | Hugging Face, release d62-1211 |
| Otros LoRA para Solstice 62M | LoRA de rango variable | no aplica | sin benchmarks publicados | no disponible | listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con modelos equivalentes de pixel art en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos de la release d62-1211 de Solstice 62M; no funciona con otras versiones.
- En los modelos Turbo del base el efecto puede ser mas fuerte; se recomienda bajar la fuerza del LoRA si sobrepasa el objetivo.
- A fuerza 0.5 la cabeza tiende a convertirse en una capucha; se recomienda usar fuerza 1.0.
- Las vistas traseras pueden salir mirando al espectador, y los detalles pequenos pueden variar entre semillas.
- Se observa deriva en prompts fuera de dominio: en prompts sin `Sarah Kerrigan`, la armadura descrita sin el nombre adquiere rostro humano y pelo suelto, acercandose al personaje; otros prompts (musico, caballero, manzana) muestran cambios menores o pixeles sueltos.
- Los derechos sobre el personaje Sarah Kerrigan (propiedad de Blizzard Entertainment) no estan cubiertos por la licencia Apache 2.0 de los pesos; la model card remite a la seccion "Sources and rights" para el uso del personaje.
- El codificador de texto por defecto esta restringido (gated); es necesario usar `prism-60m` para evitar la descarga restringida.
- El modelo no tiene capacidades de razonamiento, tool calling ni multilingues; los prompts de ejemplo estan en ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-kerrigan-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor (thalismind): https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
