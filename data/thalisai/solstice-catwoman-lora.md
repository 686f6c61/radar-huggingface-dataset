# ThalisAI/solstice-catwoman-lora

## Resumen
Solstice Catwoman LoRA es un adaptador de bajo rango (LoRA) para el modelo base ThalisAI/solstice-62m-pixel-art, desarrollado por ThalisAI. Su funcion es anadir al modelo base la capacidad de generar sprites y bustos en pixel art del personaje Catwoman, con una代表性的 combinacion de mascara de orejas de gato negra y gafas rojas, en distintos atuendos y vistas (frontales, traseras, busto y retrato). El adaptador se distribuye en formato safetensors y ocupa un espacio minimo en disco.

El modelo base sobre el que se aplica es un generador text-to-image de 62 millones de parametros especializado en pixel art. La relevancia de esta LoRA radica en que demuestra un flujo de trabajo de personalizacion de personajes con entrenamiento sintetico, preservacion previa del 50 % y reduccion posterior de rango, con metricas de deriva controladas (+3,3 % sobre prompts sin trigger). Es un ejemplo de adaptador ligero y de bajo coste para un modelo generativo compacto.

La ficha cubre un adaptador, no un modelo generativo completo: las especificaciones de arquitectura, contexto y cuantizacion corresponden al modelo base, mientras que los datos de entrenamiento, rango y licencia del adaptador se detallan en sus propias secciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo text-to-image base de 62M de parametros (tipo difusion, segun el pipeline text-to-image) |
| Parametros totales | Modelo base: 62M. Adaptador: rango 6 (entrenado en rango 16, alpha 16, reducido despues); numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen; el texto de entrada se limita por el modelo base, no se especifica) |
| Tipos de cuantizacion | El adaptador se ofrece en fp32 (`catwoman.safetensors`) y bf16 (`catwoman.bf16.safetensors`, la mitad de tamano). Las cuantizaciones del modelo base no se detallan en la informacion disponible |
| Idiomas soportados | No disponible (no se enumeran idiomas; los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 (cubre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 6 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, en todos los bloques (`all`). Se entreno originalmente con rango y alpha 16, con preservacion previa del 50 % (la mitad de cada lote eran dibujos del propio modelo base de las captions de entrenamiento, sin el nombre del personaje), optimizador AdamW con tasa 2e-4 (100 pasos de warmup y luego constante), lote de 16 y espejado activado. Posteriormente se redujo a rango 6 con el comando `reduce` del entrenador de publicacion, cuya hoja de semillas fija coincide visualmente con el archivo de rango 16. El guardado publicado corresponde al paso 4.000 de una ejecucion de 5.000, elegido a ojo sobre hojas de semillas fijas.

Los datos de entrenamiento son sprites sinteticos de Krea 2 (cuerpo completo, de cintura para arriba, busto y retrato), con aproximadamente uno de cada diez reservado para validacion. La perdida de validacion paso de 0,1181 (modelo base) a 0,0841 (guardado publicado) sobre sprites retenidos de este conjunto. La deriva sin trigger se midio como un cambio de perdida de +3,3 % frente al base sobre 256 sprites ordinarios retenidos generados por el modelo base 1.0, sin el nombre, con semilla 1234; se considera aceptable (por debajo del 5 %). Esta metrica mide deriva, no parecido.

## Capacidades
- Generacion de sprites en pixel art de Catwoman en 32x32 con distintas vistas: cuerpo completo frontal, cuerpo completo trasero, busto y retrato.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) y sin ninguna para busto o retrato.
- Control de encuadre con terminos como `portrait`, `bust`, `waist-up` y `full body`.
- Cambio de atuendo mediante prompt: traje negro, traje morado, vestido negro, body negro y abrigo morado; la mascara de orejas de gato con gafas rojas se mantiene en todos los casos, incluso con atuendos no vistos como un impermeable amarillo.
- Funcionamiento con las variantes Regular (normal) y Turbo del modelo base.
- Compatibilidad con el nodo LoRA de Pixel Art Nodes (ComfyUI) y con el script `generate.py` del modelo base.
- Soporte de trigger: el nombre `Catwoman` debe ir primero en el prompt, con fuerza 1.0 como valor inicial.

## Casos de uso
- Generacion de assets para videojuegos indie: el adaptador produce sprites de 32x32 en vistas frontal y trasera de un mismo atuendo, listas para hojas de sprites de un juego 2D, a bajo coste y sobre un modelo de 62M que puede ejecutarse en hardware modesto.
- Prototipado rapido de personajes licenciados para proyectos fan o personales: permite comparar varios atuendos (traje negro, morado, vestido, abrigo) manteniendo la mascara y las gafas rojas, util para explorar direcciones visuales antes de encargar arte final.
- Ilustracion de avatares y retratos pixel art: con encuadres `bust` o `portrait` se generan iconos de perfil o retratos de personaje con semillas fijas, facilitando series coherentes de imagenes para foros o redes.
- Pruebas de integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, un flujo de trabajo puede cargar `catwoman.safetensors` o `catwoman.bf16.safetensors` y encadenar generacion, reescalado y postproceso para producir lotes de sprites automatizados.
- Evaluacion academica de LoRA y preservacion previa: el repositorio publica metricas de perdida de validacion, deriva sin trigger y la configuracion de entrenamiento, lo que lo convierte en un caso reproducible para estudiar como afecta el rango, el alpha y la preservacion previa a la calidad y a la deriva del modelo base.
- Educacion sobre flujos de entrenamiento sintetico: el README detalla el pipeline (Krea 2, adaptadores de personaje, captions, reduce de rango), lo que permite reutilizarlo como ejemplo didactico para entrenar adaptadores de personaje sobre modelos compactos.
- Comparacion visual de atuendos: la funcion de mantener la mascara y las gafas rojas con cambios de vestuario permite generar hojas comparativas de un personaje en distintas variantes con prompts y semillas fijos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La informacion proporcionada incluye metricas de entrenamiento, no de benchmarks estandar:

| Metrica | Valor |
|---|---|
| Guardado publicado | 4.000 pasos de una ejecucion de 5.000 |
| Tamano del LoRA | rango 6 (entrenado en rango 16, alpha 16, reducido) |
| Tasa de aprendizaje, lote | 2e-4, lote 16 |
| Imagenes previas | 0,5 de cada lote (dibujos del modelo base de las captions, sin el nombre) |
| Perdida de validacion | 0,1181 (base) frente a 0,0841 (guardado publicado) sobre sprites retenidos |
| Deriva sin trigger | +3,3 % (aceptable): perdida sobre 256 sprites ordinarios retenidos, sin trigger, frente a la perdida del base con las mismas imagenes y ruido (semilla 1234) |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros y el adaptador ocupa un espacio minimo en disco (el repositorio indica 0,0 GB), por lo que la huella en memoria deberia ser pequena; no se dan cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 62M de parametros del modelo base, pero no se confirma ni se enumeran modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI; script `generate.py` del modelo base con el parametro `--lora`; carga de un unico archivo (`catwoman.safetensors` en fp32 o `catwoman.bf16.safetensors` en bf16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre generadores text-to-image compactos de pixel art). Como referencia interna, la unica comparacion documentada es frente al modelo base sin adaptador:

| Modelo | Parametros | Contexto | Perdida de validacion en el conjunto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Catwoman LoRA (rango 6) | Base 62M; adaptador de rango 6 | No disponible | 0,0841 | Apache 2.0 | Hugging Face (ThalisAI/solstice-catwoman-lora) |
| Solstice 62M pixel art (base, sin LoRA) | 62M | No disponible | 0,1181 | No disponible en esta ficha | Hugging Face (ThalisAI/solstice-62m-pixel-art) |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de generacion de imagen, el riesgo se manifiesta como artefactos o desviaciones visuales. El adaptador tiene una deriva medida de +3,3 % sin trigger sobre prompts ordinarios, que puede afectar ligeramente a otros personajes (por ejemplo, el caballero pierde la pluma roja o una manzana pierde destellos, segun la seccion de comparaciones del README).
- Limitaciones de contexto o idioma: no se enumeran idiomas soportados; los prompts y las palabras clave de encuadre y proporciones estan en ingles. La resolucion indicada es de 32x32, adecuada para sprites pero no para imagenes de mayor tamano.
- Restricciones de licencia: Apache 2.0 cubre los pesos del adaptador, pero no concede derechos sobre el personaje, el nombre ni la imagen subyacente de Catwoman, personaje de DC Comics. El repositorio no esta afiliado ni respaldado por DC ni Warner Bros. Debe revisarse la normativa aplicable, especialmente para uso comercial.
- Caveat de entrenamiento: el adaptador se entreno con imagenes sinteticas renderizadas con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2; ninguno de esos pesos se fusiona ni se incluye en este LoRA. No se incluyen fotogramas de juego, stills de pelicula ni otras imagenes fuente.
- Requisito de trigger: el nombre `Catwoman` debe aparecer primero en el prompt, con fuerza 1.0 como punto de partida; sin el trigger, el efecto del adaptador es limitado o nulo.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el 2026-12-29, lo que indica un despliegue reciente sin validacion externa conocida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-catwoman-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=catwoman
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art de Krea 2 de ThalisAI: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-catwoman-lora/blob/main/LICENSE
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-catwoman-lora/blob/main/train-config.json
- Prompts exactos de las hojas: https://huggingface.co/ThalisAI/solstice-catwoman-lora/blob/main/prompts.txt
