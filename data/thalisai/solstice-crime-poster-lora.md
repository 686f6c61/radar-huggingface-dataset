# ThalisAI/solstice-crime-poster-lora

## Resumen

Solstice Crime Poster LoRA es un adaptador de estilo (LoRA) de rango 16 para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es aplicar un aspecto concreto de poster de videojuego de accion: un gran disco solar naranja detras del sujeto, iluminacion de contorno en morado y naranja, colores saturados y contornos mas marcados. Se activa anteponiendo la expresion "crime poster" a cualquier caption en el pipeline text-to-image.

El adaptador anade 2,5 millones de parametros sobre el modelo base y se distribuye en safetensors en fp32 y bf16. Es relevante porque demuestra un flujo de trabajo de personalizacion estilistica muy ligero (entrenamiento de 1.500 pasos sobre 220 sprites) que permite obtener un estilo coherente sin reentrenar el modelo base, y porque el ecosistema Solstice incluye su propio nodo de ComfyUI y un codificador de texto ligero (Prism 60M) para ejecutar la inferencia en 1,0-1,4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (solo el adaptador); el modelo base tiene 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 en los ficheros publicados; el modelo base admite ejecucion con codificador de texto alternativo |
| Idiomas soportados | no disponible (los prompts se redactan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`crime-poster.safetensors`, `crime-poster.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, 1.500 pasos y mirroring activado. El conjunto de entrenamiento consta de 220 sprites generados con Krea 2, un LoRA de pixel art propio y un LoRA de estilo de terceros de Krea 2, a partir de captions planos de 239 sujetos ordinarios y 28 figuras adultas vestidas, anadiendo terminos de poster al prompt de Krea (contornos de tinta gruesos, cel shading, iluminacion de atardecer). De 267 sprites dibujados se descartaron 47 por rejilla de pixel no limpia; 22 quedaron reservados para validacion.

La mitad de cada batch se compone del conjunto previo (los 220 sprites planos del modelo base sin el trigger), lo que limita el desplazamiento del modelo base. La perdida de validacion en los sprites reservados bajo de 0,2208 (modelo base) a 0,1754 en el paso 750 y 0,1737 en el paso 1.500; se eligio el checkpoint de 750 pasos por criterio visual (formas mas limpias y menor cambio respecto al base). Sobre 256 sprites ordinarios reservados sin trigger, la perdida del adaptador es un 3,3 % superior a la del modelo base (4,4 % en el paso 1.500).

## Capacidades

- Generacion de imagenes pixel art a partir de texto (pipeline text-to-image), con prefijo automatico `pixel art, 32px, ` anadido por `generate.py`.
- Aplicacion de un estilo de poster de accion mediante el trigger `crime poster` antepuesto al caption.
- Efecto de disco solar naranja detras del sujeto en aproximadamente la mitad de los sujetos; en el resto mantiene fondo transparente y solo aplica iluminacion morada y naranja.
- Conservacion de los colores reconocibles del sujeto (una manzana roja sigue siendo roja, un pez azul sigue siendo azul) con sombras moradas y luces naranjas.
- Control de intensidad del estilo mediante `--lora-strength` (rango recomendado 0,75-1,0; a 0,5 solo aparece un toque de color de atardecer).
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dibuja texto ni logotipos.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de generacion de imagen).

## Casos de uso

- Generacion de sprites para videojuegos de accion: anteponiendo `crime poster` a un caption de personaje (caballero, arquero, mago) se obtienen sprites con iluminacion de contorno y paleta saturada listos para integrar en una hoja de sprites, con la ventaja de que el adaptador pesa 2,5 M de parametros y se aplica sobre un modelo de 62 M ejecutable en 1,0-1,4 GB de VRAM.
- Creacion de arte promocional y posters de portada: el estilo de disco solar y luces moradas/naranjas reproduce la estetica de poster de juego de accion sin necesidad de un modelo de difusion grande.
- Prototipado rapido de direccion de arte: el rango de fuerza 0,75-1,0 permite ajustar la intensidad del estilo y comparar con el modelo base para decidir la paleta final antes de producir assets definitivos.
- Generacion de iconos y objetos con fondo transparente: en los sujetos que no reciben el disco solar, el adaptador mantiene el fondo transparente y solo anade iluminacion, util para objetos como espadas, peces o gatos en interfaces y tiendas.
- Automatizacion de pipelines de assets en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRA de Solstice 62M y generar lotes con seeds fijos (42, 43) para mantener consistencia entre variantes.
- Experimentacion en investigacion de personalizacion estilistica: el adaptador sirve como caso de estudio reproducible (configuracion completa en `train-config.json`) para evaluar LoRA de rango 16 con conjunto previo y validacion por perdida y por ojo.
- Generacion de variantes de un mismo sujeto con seeds controladas: fijando seed y caption se obtienen versiones del mismo personaje con y sin disco solar, util para pruebas A/B de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos cuantitativos son de validacion interna del entrenamiento:

| Metrica | Modelo base | LoRA paso 750 | LoRA paso 1.500 |
|---|---|---|---|
| Perdida de validacion (22 sprites reservados, con trigger) | 0,2208 | 0,1754 | 0,1737 |
| Perdida en 256 sprites ordinarios sin trigger (respecto al base) | referencia | +3,3 % | +4,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU usando el codificador de texto Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (gated) el consumo es mayor, aunque no se especifica la cifra exacta.
- GPU recomendadas: cualquier GPU consumer con al menos 1,4 GB de VRAM libre es suficiente; no se documentan requisitos de A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, dado el tamano del modelo base (62 M) y del adaptador (2,5 M).
- Opciones de despliegue: script propio `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Los parametros de muestreo usados en las imagenes de ejemplo son 30 pasos Heun y guidance 4,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Crime Poster LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) | no aplica | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62 M | no aplica | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M | Codificador de texto para Solstice | 60 M | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | Adaptadores de estilo | no disponible | no aplica | no disponible | Hugging Face (filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El disco solar aparece solo en aproximadamente la mitad de los sujetos; en el resto el fondo permanece transparente y solo se anade iluminacion morada y naranja, por lo que el resultado no es completamente determinista en cuanto a composicion.
- Los posters son opacos donde se dibuja el disco: esos sprites dejan de tener recorte transparente, lo que puede ser un inconveniente si se necesitan assets con alfa.
- El sombreado morado se filtra en sujetos claros (calavera, tetera, tronco de arbol) y las figuras pequenas (arquero, mago) se vuelven mas recargadas por la luz de contorno.
- El adaptador solo encaja con los pesos de la release d62-1211 de Solstice 62M; no es compatible con otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte de lo deseado y requiere reducir la fuerza del LoRA.
- El modelo base no dibuja este estilo a partir de las palabras solas; sin el trigger `crime poster` los resultados se mantienen cerca del base.
- No se dibuja texto ni logotipos, lo que limita su uso para carteles con tipografia.
- Los prompts estan documentados en ingles; no hay informacion sobre soporte multilingue.
- El codificador de texto por defecto es gated y requiere aceptar condiciones de acceso; la alternativa Prism 60M evita esa descarga.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento (sprites generados con Krea 2 y un LoRA de estilo de terceros) por si imponen restricciones adicionales.
- Riesgo de alucinacion de detalles en sujetos pequenos y de deriva de estilo con fuerzas superiores a 1,0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-crime-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
