# ThalisAI/solstice-eve-lora

## Resumen

Solstice Eve LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es especializar el modelo base en la generacion de sprites pixel-art de 32x32 del personaje Eve (de Stellar Blade), con su coleta alta oscura y su bodysuit verde y blanco, en la indumentaria, pose y vista que se describan en el prompt.

El adaptador se entrena sobre 208 sprites sinteticos de 32x32 RGBA generados con Krea 2 Turbo y los LoRA de pixel-art del mismo autor. Incorpora dos palabras clave de control de proporciones (`game proportions` y `film proportions`) que permiten alternar entre una cabeza grande con cuerpo corto (estilo sprite clasico) y una figura esbelta con cabeza pequena. Es relevante porque demuestra un flujo completo de generacion de assets pixel-art con un modelo de solo 62M de parametros, ejecutable en 1,0-1,4 GB de VRAM con el codificador de texto ligero.

El LoRA tiene rango 16, se distribuye en safetensors (fp32 y bf16) y esta pensado para usarse con el script `generate.py` del modelo base o mediante el nodo LoRA de Pixel Art Nodes en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M; rango 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion Sources and rights |
| Formato de pesos | safetensors (`eve.safetensors` en fp32 y `eve.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a los pesos del modelo base Solstice 62M (release d62-1211, variante Regular), un modelo de difusion text-to-image de 62 millones de parametros. El LoRA solo es compatible con los pesos d62-1211 y, segun la model card, tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza si se sobrepasa.

El entrenamiento se realizo con 208 sprites de 32x32 RGBA generados localmente con Krea 2 Turbo y los LoRA de pixel-art del autor, a partir de prompts que nombran al personaje y describen la indumentaria. Cada outfit se dibujo en ocho direcciones, como retratos de cabeza y hombros y como sprites de cuerpo completo en dos proporciones (una tal cual se pedia y otra con una frase que forzaba cabeza grande y cuerpo corto). La model card menciona que el primer outfit se dibujo tambien con una variante adicional, aunque el texto queda truncado. El entrenamiento emplea las palabras clave `game proportions` y `film proportions` como etiquetas de control de proporciones, y los retratos se entrenaron sin ninguna de las dos.

## Capacidades

- Generacion de sprites pixel-art de 32x32 del personaje Eve a partir de prompts en texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequena).
- Generacion de cuerpo completo en vistas frontal, tres cuartos, lateral y trasera, y retratos de cabeza y hombros.
- Soporte de cuatro indumentarias entrenadas: bodysuit verde y blanco, armadura de combate plateada, cazadora bomber negra y vestido rojo con botas altas.
- El prefijo `pixel art, 32px, ` lo anade automaticamente `generate.py`; no es necesario escribirlo en el prompt.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingue documentado.

## Casos de uso

- Generacion de assets para videojuegos 2D: el LoRA produce sprites de 32x32 en ocho direcciones y dos proporciones, lo que permite poblar hojas de sprites de un personaje concreto sin modelado manual.
- Prototipado rapido de personajes: con un prompt de una linea y una semilla se obtienen variantes de indumentaria y pose para evaluar direcciones artisticas antes de invertir en pixel art manual.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postproceso (escalado, paleta, exportacion) dentro de un flujo automatizado.
- Generacion de retratos para dialogos o retratos de interfaz: los retratos de cabeza y hombros llenan el encuadre y se leen con claridad, adecuados para cuadros de dialogo o avatares.
- Creacion de contenido derivado o fan art: el adaptador reproduce la indumentaria y el peinado del personaje en poses y vistas arbitrarias, util para ilustracion o material promocional no comercial.
- Evaluacion de tecnicas de adaptacion de bajo rango: al ser un LoRA de rango 16 sobre un modelo de 62M, sirve como caso de estudio reproducible de fine-tuning eficiente en modelos de difusion pequenos.
- Despliegue en entornos con VRAM limitada: con el codificador de texto `prism-60m` el conjunto corre en 1,0-1,4 GB de GPU, lo que permite generar sprites en GPUs de gama baja o en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica de deriva: en 256 sprites ordinarios no vistos, el LoRA incrementa la loss del modelo base en un 3,06 % cuando el prompt no incluye el nombre del personaje.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU usando el codificador de texto `prism-60m` (Solstice Prism 60M); el codificador por defecto es gated y no se especifica su consumo.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente con el codificador ligero; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con el codificador `prism-60m`.
- Opciones de despliegue: script `generate.py` del modelo base; nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Eve LoRA (este) | LoRA rango 16 sobre base de 62M | No aplica | Sin benchmarks; +3,06 % de loss en prompts sin nombre | Apache 2.0 (pesos) | Hugging Face, 0 descargas |
| Solstice 62M (modelo base) | 62M | No aplica | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Krea 2 Turbo + pixel-art LoRA | No disponible | No aplica | No disponible | No disponible en la informacion | Hugging Face (LoRA del mismo autor) |

No se dispone de datos suficientes para comparar con otros adaptadores de personaje de la misma categoria.

## Limitaciones y advertencias

- Riesgo de deriva: en prompts sin el nombre `Eve`, el LoRA incrementa la loss del modelo base un 3,06 % en 256 sprites no vistos; aparecen artefactos como plumas anadidas en caballeros o pixeles sueltos junto a una manzana.
- A fuerza 0,5 el LoRA tine el pelo; la fuerza recomendada es 1,0.
- Los retratos pueden tenir el pelo de color verde azulado oscuro.
- Las palabras clave de proporciones no deben usarse en retratos: se entrenaron sin ellas.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista de la orientacion exacta.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; en las variantes Turbo el efecto puede sobrepasarse y requiere bajar la fuerza.
- Restricciones de licencia: los pesos son Apache 2.0, pero los derechos sobre el personaje Eve (Stellar Blade) quedan sujetos a la seccion Sources and rights de la model card; el uso comercial del personaje puede estar restringido.
- Los prompts de ejemplo estan en ingles; no hay soporte multilingue documentado.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o ser de tamano minimo; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-eve-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto ligero: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
