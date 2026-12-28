# ThalisAI/solstice-scifi-vehicles-lora

## Resumen

Solstice Sci-Fi Vehicles LoRA es un adaptador LoRA de rango 8 para el modelo de generacion de imagenes Solstice 62M en su version pixel art, desarrollado por ThalisAI (thalismind). Su proposito es especializar al modelo base en la generacion de sprites de vehiculos de ciencia ficcion en pixel art de 32x32: tanques flotantes, motos a reaccion, taxis voladores, lanzaderas, caminantes, cañoneras, cargueros y camiones, con contorno limpio, ventanas legibles y motores luminosos.

El adaptador se activa anteponiendo el disparador `scifi vehicle` al caption. No introduce categorias nuevas (el modelo base ya dibuja vehiculos), sino que mejora la consistencia de estilo y el nivel de detalle. Los prompts sin el disparador permanecen practicamente inalterados, lo que permite mantener el LoRA cargado mientras se generan otros sprites.

Publicado el 28 de diciembre de 2026 bajo licencia Apache 2.0, el modelo esta pensado para flujos de trabajo de desarrollo de videojuegos y generacion de assets en pixel art, integrable mediante el script `generate.py` del modelo base o a traves de un nodo LoRA en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 62M en el modelo base; rango 8 en el adaptador (alpha 16 durante el entrenamiento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`scifi-vehicles.safetensors` en fp32 y `scifi-vehicles.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (reducido desde rango 16) entrenado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel, del modelo base Solstice 62M. El entrenamiento se realizo con AdamW a 2e-4 (100 pasos de warmup y luego tasa constante), batch de 16, 5.000 pasos con mirroring activado y una seleccion del checkpoint de 3.000 pasos por inspeccion visual con semillas fijas (el de 5.000 pasos resultaba ligeramente sobreajustado).

Los datos de entrenamiento consisten en varios cientos de sprites individuales de vehiculos generados con Krea 2 Turbo y el LoRA de pixel art del mismo autor (unas 70 disenos de vehiculos, cada uno en multiples colores, niveles de desgaste, facciones y vistas), releidos a 32x32, revisados visualmente y etiquetados a mano. Un 10 % de los prompts se reservo para validacion, y la mitad de cada lote durante el entrenamiento estaba compuesta por sprites genericos del modelo base 1.0, para que los prompts sin disparador permanezcan cerca del comportamiento original. Sobre sprites genericos fuera del conjunto de entrenamiento y sin disparador, la perdida del LoRA es solo un 0,6 % superior a la del modelo base.

## Capacidades

- Generacion de sprites pixel art de 32x32 de vehiculos de ciencia ficcion: tanques flotantes, motos a reaccion, taxis voladores, lanzaderas, caminantes de cuatro patas, cañoneras, cargueros y camiones.
- Refinamiento del estilo del modelo base: contornos mas limpios, sombreado consistente, detalle de ventanas y motores luminosos.
- Mejora por fuerza configurable: a 0,75-1,0 aplica el estilo completo; a 0,5 el efecto es sutil (contornos mas definidos y algo mas de detalle).
- Vistas laterales, frontales y tres cuartos; las vistas cenitales no estaban representadas en el conjunto.
- Conserva el desgaste en vehiculos desgastados, oxidados o parcheados.
- Compatibilidad con el LoRA sin disparador: los prompts sin `scifi vehicle` mantienen las salidas del modelo base.
- Funciona sobre las versiones Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso y conviene reducir la fuerza).
- No se documentan capacidades de generacion de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Generacion de assets para videojuegos: producir de forma rapida y consistente sprites de vehiculos para un juego de estrategia o arcade con estetica sci-fi, usando el disparador `scifi vehicle` y especificando vista y orientacion en el caption.
- Creacion de hojas de personajes y vehiculos multicolores: variar colores (plateado, rojo, amarillo, verde) y facciones manteniendo el estilo homogeneo de la coleccion.
- Prototipado visual rapido: generar referencias de diseno para artistas sin dibujar desde cero, con poses y vistas controladas.
- Produccion de sprites con desgaste y variantes de faccion: el LoRA conserva el detalle de vehiculos oxidados o parcheados, util para pasar escenarios (vehiculos nuevos frente a abandonados).
- Generacion en pipelines de ComfyUI: integrar el LoRA mediante el nodo de Pixel Art Nodes para automatizar la produccion de lotes de sprites en un flujo sin codigo.
- Experimentacion e investigacion: construir conjuntos de datos sinteticos de pixel art para entrenar o evaluar clasificadores y modelos de vision a baja resolucion, o para estudiar.
- Generacion de recursos para prototipos de juegos moviles: al ser un modelo de 62M parametros, se puede ejecutar en hardware modesto para iterar rapidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion del adaptador se baso en inspeccion visual con hojas de semilla fija (semillas 42 y 43) y en la perdida sin disparador (0,6 % superior a la del modelo base).

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 62M parametros (unos 0,12 GB en fp32, unos 0,25 GB) y el LoRA ocupa unos pocos MB en fp32 (la mitad en bf16), por lo que la inferencia cabe en practicamente cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) por el tamano reducido del modelo; tambien CPU en si.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: el script `generate.py` del modelo base (con `--lora` y `--lora-strength`), nodo LoRA en ComfyUI (Pixel Art Nodes); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de texto).
- Latencia y throughput: no disponibles; el muestreo de las imagenes de ejemplo uso 30 pasos Heun y guidance 4.0.

## Comparativa con modelos similares

No se dispone de datos sobre adaptadores LoRA comparables de vehiculos sci-fi para modelos de difusion de 62M. El referente mas directo es el propio modelo base Solstice 62M y el adaptador de pixel art de Krea 2 del mismo autor, pero no se dispone de comparativas cuantitativas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M (base) | 62M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Solstice Sci-Fi Vehicles LoRA (este) | 62M + LoRA rango 8 | no disponible | no disponible (evaluacion visual) | Apache 2.0 | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El efecto es un refinamiento, no una capacidad nueva: el sujeto, los colores y la pose provienen del caption; el LoRA solo aporta consistencia de estilo y detalle.
- Los vehiculos muy largos (bombarderos, naves de carga) pueden tocar el borde del encuadre, tal como ocurria en el conjunto de entrenamiento.
- Las vistas cenitales no estan representadas; conviene indicar vista lateral, frontal o tres cuartos en el prompt.
- En las versiones Turbo del modelo base el efecto puede ser demasiado intenso y requiere reducir la fuerza del LoRA.
- El modelo base fue entrenado con datos generados por Krea 2 Turbo y etiquetados a mano, por lo que puede heredar sesgos y errores de ese proceso; no se documentan sesgos especificos.
- No se documenta riesgo de alucinacion en el sentido de modelos de lenguaje, pero los prompts ambiguos pueden producir sprites que no correspondan a lo solicitado, como en cualquier modelo de difusion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones propias que habria que verificar por separado.
- El repositorio tiene un tamano de 0,0 GB en la informacion disponible (los pesos del LoRA son muy pequenos); no se documenta el tamano exacto de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-scifi-vehicles-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Lista de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-scifi-vehicles-lora/blob/main/LICENSE
