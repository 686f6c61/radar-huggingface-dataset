# ThalisAI/solstice-black-and-white-lora

## Resumen

Solstice Black and White LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo generativo de pixel art Solstice 62M (release d62-1211). Su funcion es forzar la generacion de sprites en dos tonos (blanco con contornos negros) cuando se antepone la etiqueta `black and white` a la descripcion, independientemente de los colores mencionados en el prompt. El adaptador pesa 2,5 millones de parametros en formato fp32 y se distribuye como un unico archivo safetensors.

El modelo resuelve un problema de control de estilo en generacion text-to-image de pixel art: la necesidad de obtener sprites monocromos coherentes sin reentrenar el modelo base ni recurrir a postprocesado. Es relevante porque demuestra un flujo de entrenamiento de LoRA con preservacion de prior (prior preservation) sobre un modelo pequeno de 62M de parametros, manteniendo intactas las capacidades del modelo base cuando no se usa la etiqueta de activacion.

La arquitectura subyacente corresponde al modelo base Solstice 62M, un modelo de difusion text-to-image especializado en pixel art de 32 px. La longitud de contexto, los idiomas soportados y los parametros activos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA, rango 16, alpha 16, fp32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`black-and-white.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel (`all+pix`). El modelo base es Solstice 62M, un modelo de difusion text-to-image para pixel art de 32 px. El adaptador solo es compatible con los pesos d62-1211 Regular del modelo base.

El entrenamiento se realizo con AdamW a una tasa de aprendizaje de 2e-4, 100 pasos de calentamiento, tamano de lote 16 y 1.500 pasos totales. Los datos consisten en 253 sujetos generados por el propio modelo base a partir de captions planos; cada sprite se copio conservando su contorno y las lineas oscuras mas fuertes como tinta negra y el resto de pixeles se convirtio en blanco, obteniendo 239 pares validos. El LoRA se entreno sobre el sprite de dos tonos con el caption plano precedido de la etiqueta `black and white`, de modo que la etiqueta aprende a sobrescribir las palabras de color del caption. Se aplico preservacion de prior: la mitad de cada lote se compuso de 375 sprites planos sin la etiqueta (los 239 de los pares mas 136 adicionales). Se activo el espejado horizontal con intercambio de izquierda y derecha en el caption. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

La perdida de validacion sobre los pares reservados bajo de 0,1736 (modelo base) a 0,1266 a los 1.500 pasos. Una ejecucion anterior con un conjunto de prior mas pequeno convertia algunos sprites sin etiqueta en blancos a los 750 pasos; con el prior ampliado y el guardado a 1.500 pasos, ninguno de 32 sprites de prueba sin etiqueta cambio, por lo que se publico ese checkpoint.

## Capacidades

- Generacion de sprites de pixel art en dos tonos (blanco con contornos negros y lineas interiores negras) al anteponer `black and white` al caption.
- Sobrescritura de las palabras de color del caption: el sprite resultante es monocromo aunque el texto mencione colores concretos.
- Preservacion del comportamiento del modelo base cuando no se usa la etiqueta de activacion, lo que permite mantener el LoRA cargado para otros sprites.
- Control de intensidad del estilo mediante la fuerza del LoRA (recomendada entre 0,75 y 1,0; por debajo de 0,75 los sujetos viran uno a uno y se obtienen mezclas de sprites en color y en blanco).
- Generacion de objetos, figuras y escenas de pixel art a 32 px (arboles, setas, sillas, calaveras, caballeros, arqueros, magos, etc.).
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un adaptador text-to-image.

## Casos de uso

- Generacion de assets monocromos para videojuegos: el adaptador permite producir sprites en blanco y negro coherentes para menus, prototipos o modos de alto contraste sin postprocesado, manteniendo la etiqueta `black and white` en el prompt y una fuerza de 1,0.
- Prototipado rapido de UI y placeholders: al anteponer la etiqueta se obtienen iconos y sprites monocromos listos para maquetas, con la ventaja de que el LoRA puede permanecer cargado y solo afecta a los prompts que incluyen el disparador.
- Generacion de variaciones de estilo sobre un catalogo existente: con la misma semilla y la etiqueta activada se conservan las formas del modelo base mientras se sustituye la paleta por dos tonos, util para crear versiones alternativas de sprites ya aprobados.
- Ilustracion editorial y narrativa en pixel art: escenas monocromas para libros, articulos o juegos con estetica retro, aprovechando que los objetos (manzana, tetera, calavera) se leen mejor que las figuras humanas.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes: flujos de trabajo por lotes que combinan el adaptador con otros LoRA del ecosistema Solstice (Rarity, Tarot, White Outline, Square Frame, Outline, Film, Gold, Ice).
- Experimentacion en investigacion sobre control de estilo: el adaptador sirve como caso de estudio de entrenamiento LoRA con preservacion de prior sobre un modelo de difusion pequeno de 62M, replicable con el codigo y la receta publicados.
- Generacion de sprites para modos de accesibilidad o impresion monocroma: al forzar dos tonos se obtienen imagenes adecuadas para impresion en blanco y negro o para interfaces de alto contraste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre 24 pares reservados: 0,1736 para el modelo base frente a 0,1266 para el LoRA a 1.500 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 2,5 M de parametros en fp32 (aproximadamente 10 MB) y se suma al modelo base Solstice 62M, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un modelo base de 62M de parametros es previsible que quepa en GPU de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (con flags `--lora`, `--lora-strength`, `--prompt`, `--seed`, `--output`); nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput estimados: no disponible. La configuracion de muestreo usada en las imagenes de ejemplo es de 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (LoRA de estilo para pixel art). Como referencia del mismo ecosistema, el autor publica otros LoRA sobre el mismo modelo base (Rarity, Tarot, White Outline, Square Frame, Outline, Film, Gold, Ice), pero no se aportan metricas comparativas entre ellos.

## Limitaciones y advertencias

- Los objetos se leen mejor que las figuras: solo sobreviven como detalle interior las lineas oscuras fuertes, por lo que caballeros, arqueros y magos resultan menos legibles que una manzana, una tetera o una calavera.
- A fuerza 0,75 puede quedar algo de color residual (por ejemplo, el pico naranja de un pato o la capa verde de un arquero); para monocromo completo se recomienda fuerza 1,0.
- La etiqueta `black and white` es necesaria para activar el estilo; los prompts sin ella quedan mayormente inalterados, aunque pueden sufrir cambios pequenos en algunos sujetos.
- El adaptador solo es compatible con los pesos d62-1211 Regular del modelo base Solstice 62M; no funciona con otras versiones.
- El modelo base puede desplazar ligeramente la pose al cambiar de semilla, aunque las formas se mantienen.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin garantia; se debe conservar el aviso de licencia.
- El codificador de texto por defecto del modelo base es de acceso restringido (gated), lo que anade un paso de autorizacion en el flujo de despliegue.
- El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-black-and-white-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio del autor en GitHub: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Rarity: https://huggingface.co/ThalisAI/solstice-rarity-lora
- LoRA Tarot: https://huggingface.co/ThalisAI/solstice-tarot-lora
- LoRA White Outline: https://huggingface.co/ThalisAI/solstice-white-outline-lora
- LoRA Square Frame: https://huggingface.co/ThalisAI/solstice-square-frame-lora
- LoRA Outline: https://huggingface.co/ThalisAI/solstice-outline-lora
- LoRA Film: https://huggingface.co/ThalisAI/solstice-film-lora
- LoRA Gold: https://huggingface.co/ThalisAI/solstice-gold-lora
- LoRA Ice: https://huggingface.co/ThalisAI/solstice-ice-lora
