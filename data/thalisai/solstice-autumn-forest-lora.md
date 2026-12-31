# ThalisAI/solstice-autumn-forest-lora

## Resumen

Solstice Autumn Forest LoRA es un adaptador de estilo (rank 4) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier caption de sprite pixel art en una escena completa de bosque otonal: anades el prefijo `autumn forest` delante del caption y el sujeto queda centrado sobre un fondo de arces rojos, abedules dorados, troncos altos y senderos cubiertos de hojas, todo dentro de un tile de 32x32. El adaptador pesa 0,63M de parametros en fp32 y se distribuye en safetensors, con una version bf16 de la mitad de tamano.

El modelo es relevante porque demuestra un enfoque de destilacion de estilo muy economico: en lugar de reentrenar el modelo base, un LoRA de rango 4 consigue que un generador de 62M parametros produzca composiciones de fondo coherentes que el modelo base no sabe construir. La version publicada es d62-1224 (27 de diciembre de 2026) y esta alineada con Solstice 62M 1.0, aunque tambien funciona sobre las variantes Turbo con efecto potencialmente mas fuerte. La licencia Apache 2.0 facilita su integracion en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion/transformador de generacion de imagenes text-to-image (Solstice 62M) |
| Parametros totales | 0,63M (adaptador); el modelo base tiene 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `autumn-forest.safetensors` y `autumn-forest.bf16.safetensors`) |
| Idiomas soportados | No disponible (los captions se redactan en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63M de parametros en fp32, pensado para inyectarse en el modelo base Solstice 62M en su release d62-1224 (1.0, variante Regular). La model card indica que tambien es compatible con las variantes Turbo del mismo release, donde el efecto del LoRA puede ser mas intenso y conviene bajar la fuerza. La version beta del adaptador, para d62-1211, se conserva en el subdirectorio `d62-1211/`.

Los datos de entrenamiento se construyeron a partir de los propios sprites del modelo base. Para la version 1.0 se partio de todos los sprites del set publico previo de d62-1224 (ThalisAI/solstice-prior-d62-1224-dataset), se descartaron a ojo las redibujadas que perdian o cambiaban el sujeto y cada una se amplio y redibujo con Krea 2 junto con el LoRA de pixel art del autor, en modo image-to-image a fuerza 0,9, usando como prompt el caption del sprite situado en un bosque otonal. El archivo publicado corresponde al paso 3.000 sobre el conjunto previo. No se mencionan RLHF ni DPO; el ajuste es de estilo por supervisacion de pares imagen-caption.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art de 32x32 con fondo de bosque otonal.
- Composicion de escena completa: el sujeto queda centrado y el bosque (arces rojos, abedules dorados, troncos oscuros, hojas caidas, haces de luz) llena el tile.
- Control de intensidad del estilo mediante `--lora-strength`: 0,75-1,0 produce una escena completa; 0,5 produce una escena parcial; sin el trigger `autumn forest` el resultado se mantiene cercano al modelo base.
- Generacion determinista por semilla, con `--seed` en `generate.py`.
- Compatibilidad con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento, matematicas, vision ni audio: es un modelo de generacion de imagenes.
- Idiomas: la model card no declara soporte multilingue; los ejemplos de prompts estan en ingles.

## Casos de uso

- Generacion de sprites con fondo para videojuegos: usando el prompt con el prefijo `autumn forest` y strength 0,75 se obtiene una tarjeta de escena o icono con fondo que puede usarse directamente como asset de un juego de rol o mapa de otono.
- Creacion de fondos de escena para interfaces y menus: a strength 1,0 el tile resultante es completamente opaco y sirve como fondo de tarjeta, panel o menu en una UI con estetica pixel art.
- Prototipado rapido de assets de escenario: con 0,63M de parametros el LoRA anade pocos recursos al pipeline y permite iterar sobre prompts (gato naranja, seta roja, mago con barba) y semillas para explorar variaciones de escena en minutos.
- Aumento de datos para entrenamiento de otros modelos de pixel art: los sprites con fondo generados pueden usarse como dataset sintetico de escenas de bosque otonal importado desde el Atlas de LoRAs de Solstice.
- Integracion en ComfyUI para artistas: cargando el archivo en el nodo LoRA de Pixel Art Nodes se encadena con el modelo base Solstice 62M para producir el resultado dentro de un flujo visual.
- Generacion embebida en GPU de consumo: al funcionar en 1,0-1,4 GB de memoria GPU con el encoder de texto abierto `prism-60m`, encaja en equipos modestos para generar iconos y fondos en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta evaluaciones cualitativas con semillas fijas (hojas de seed 42 y seed 43) en fuerzas 0,5, 0,75 y 1,0.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de memoria GPU segun la model card, usando el encoder de texto `prism-60m` (Solstice Prism 60M) para evitar el encoder gated por defecto.
- GPU recomendadas: no se especifican; el rango de 1,0-1,4 GB de VRAM lo hace viable en cualquier GPU RTX moderna e incluso en tarjetas integradas con suficiente memoria, segun esa cifra.
- Compatibilidad con GPU de consumo: si; el requisito de VRAM indicado cabe en GPU consumer de gama baja.
- Opciones de despliegue: script `generate.py` del repo base (con `--lora` y `--lora-strength`), ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Autumn Forest LoRA | 0,63M (LoRA rango 4 sobre base de 62M) | No aplica (text-to-image) | Sin benchmarks; evaluacion cualitativa con seeds 42 y 43 | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (modelo base) | 62M | No aplica | Genera sprites transparentes; no compone bosque otonal | No especificada en esta ficha | Hugging Face |
| Krea 2 con LoRA de pixel art de ThalisAI | No disponible | No aplica | Usado para generar los datos de entrenamiento, no como comparativa de inferencia | No disponible | Hugging Face |
| Otros LoRA de escena para Solstice 62M | No disponible | No aplica | No disponible | No disponible | Listado de LoRAs del autor en Hugging Face |

## Limitaciones y advertencias

- A strength 0,75 o superior el tile es completamente opaco: no hay fondo transparente, por lo que no sirve como sprite recortable sino como tarjeta de escena o icono con fondo.
- A strength 1,0 el sujeto se agranda menos y los haces de luz o la niebla clara pueden lavar sujetos de color claro (caso de la calavera en la semilla 42); 0,75 se describe como el ajuste mas limpio y 1,0 como mas brillante y cargado.
- A strength 0,5 la escena es parcial e inconsistente entre sujetos: algunos llevan solo hojas en el suelo y otros no muestran bosque.
- El sujeto "arbol" permanece verde dentro del bosque y no se vuelve otonal; a strength 1,0 los haces de luz lo confunden con los troncos.
- Sin el prefijo `autumn forest` el LoRA apenas altera el resultado; con el prefijo pero sin LoRA, el modelo base solo anade hojas o naranja disperso sin construir escena.
- Riesgo de alucinacion y sesgos: no hay documentacion al respecto en la model card; al ser un modelo de 62M con LoRA de rango 4, la fidelidad de detalles finos depende del modelo base.
- Compatibilidad de version: los archivos publicados solo encajan con los pesos d62-1224 (1.0); para la beta hay que usar los archivos de `d62-1211/`. Sobre las variantes Turbo el efecto puede sobrepasar el objetivo y conviene reducir la fuerza.
- El texto encoder por defecto es gated; para evitar esa descarga hay que anadir `--text-encoder prism-60m`.
- No se declara el comportamento del adaptador con prompts en otros idiomas distintos del ingles.
- Uso comercial permitido por Apache 2.0, siempre que se cumplan las condiciones de la licencia del modelo base y de los componentes asociados (Krea 2, encoder de texto), cuyas licencias no se detallan en esta informacion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ThalisAI/solstice-autumn-forest-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset del prior set: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice Prism 60M (encoder de texto): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=autumn-forest
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
