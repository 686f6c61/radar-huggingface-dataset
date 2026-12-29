# ThalisAI/solstice-carved-pumpkin-lora

## Resumen

Solstice Carved Pumpkin es un LoRA de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sujeto descrito en el prompt en una calabaza tallada estilo jack-o'-lantern: rind naranja con costillas, cara tallada con ojos y sonrisa amarillos brillantes y un tallo verde corto, manteniendo el contorno y la pose originales del sujeto. Es un adaptador de bajo rango (rank 4) con 0,63M de parametros en fp32, distribuido en formato safetensors y con licencia Apache 2.0.

El modelo es relevante dentro del ecosistema Solstice por su enfoque de estilo controlado: a diferencia del modelo base, que tiende a sustituir el sujeto completo por una calabaza al introducir la palabra "pumpkin", este LoRA conserva el sujeto y lo "talla", logrando que objetos, animales y figuras mantengan sus colores y props mientras adquieren rasgos de jack-o'-lantern. Es un ejemplo de adaptacion ligera y especializada para generacion text-to-image de pixel art, con un coste computacional minimo.

La version actual es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0 (d62-1224). Existe tambien una version beta para d62-1211 en el subdirectorio `d62-1211/`. El LoRA funciona tambien sobre los modelos Turbo, aunque con efecto potencialmente mas fuerte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 0,63M (adaptador LoRA); modelo base: 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El LoRA tiene rango 4 y 0,63M de parametros, en el mismo formato que los LoRA propios del release de Solstice 62M. Se aplica sobre el modelo base Solstice 62M (pipeline text-to-image), un modelo de generacion de pixel art de 62M de parametros. El LoRA modifica el comportamiento del modelo base mediante adaptacion de bajo rango, sin alterar la arquitectura subyacente.

Los datos de entrenamiento proceden de los propios sprites del modelo base, redibujados por un modelo de imagen. Para la version 1.0 se usaron todos los sprites del conjunto publico de referencia del modelo base 1.0 (ThalisAI/solstice-prior-d62-1224-dataset, generados por d62-1224), descartando por revision visual los redibujados que perdian o cambiaban el sujeto. Cada sprite se amplio y redibujo con Krea 2 usando el LoRA de pixel art de ThalisAI, en modo image-to-image con fuerza 0,9, manteniendo la forma y posicion originales. El archivo corresponde al checkpoint de 3.000 pasos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de imagenes pixel art text-to-image con estilo de calabaza tallada (jack-o'-lantern) aplicado al sujeto del prompt.
- Transferencia de estilo controlada: objetos y animales conservan sus colores y props mientras adquieren una cara tallada o una cabeza de calabaza.
- Personajes y figuras con armadura reciben cabeza de jack-o'-lantern manteniendo ropa y accesorios.
- Control de intensidad del efecto mediante `--lora-strength` (rango recomendado 0,5 a 1,0).
- Activacion mediante trigger word: prefijo `carved pumpkin,` en el prompt.
- Sin trigger, el comportamiento se mantiene cercano al modelo base.
- Compatible con modelos Regular y Turbo de Solstice 62M.
- No disponible: capacidades multilingues, tool calling, razonamiento o agentes.

## Casos de uso

- Generacion de assets de Halloween para videojuegos pixel art: usar el prompt con el prefijo `carved pumpkin,` sobre descripciones de objetos o enemigos para obtener sprites con estetica de calabaza tallada, manteniendo contorno y pose para integrarlos en spritesheets.
- Creacion de iconos y emoticonos tematicos: generar variaciones de objetos cotidianos (teteras, botas, frutas) convertidos en jack-o'-lanterns para packs de stickers o redes sociales.
- Prototipado rapido de conceptos visuales para produccion: generar referencias de personajes con cabeza de calabaza (caballeros, arqueros, magos) conservando armadura y props para guiar a artistas.
- Variaciones controladas de estilo sobre un dataset propio: aplicar el LoRA a captions existentes para explorar como cambia el estilo manteniendo consistencia con semillas fijas (seed 42, seed 43).
- Demos interactivas en ComfyUI: cargar el LoRA con el nodo LoRA del paquete Pixel Art Nodes para experimentar con fuerza variable (0,5, 0,75, 1,0) sobre el mismo prompt.
- Fine-tuning de estilo estacional: combinar este LoRA con otros LoRA de Solstice (Atlas de LoRA) para composiciones tematicas de vacaciones y eventos.
- Investigacion sobre adaptadores de bajo rango: usar el archivo como referencia de un LoRA rank 4 de 0,63M de parametros para estudios comparativos de eficiencia en modelos text-to-image pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con el text encoder opcional `prism-60m`, la inferencia del modelo base con el LoRA cabe en 1,0 a 1,4 GB de GPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el consumo de VRAM (1,0-1,4 GB) el conjunto es viable en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, segun el rango de memoria indicado (1,0-1,4 GB con `prism-60m`).
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con soporte de `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes (github.com/thalismind/comfyui-pixel-art-nodes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Carved Pumpkin LoRA (ThalisAI) | LoRA sobre Solstice 62M | 0,63M adaptador / 62M base | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Solstice 62M (ThalisAI) | Modelo text-to-image base | 62M | no disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA de Solstice | LoRA sobre Solstice 62M | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelos con tag base_model:adapter:ThalisAI/solstice-62m-pixel-art) |

No se dispone de datos de otros modelos de la misma categoria (modelos text-to-image pixel art con LoRA) en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo solo es compatible con los pesos d62-1224 (1.0) de Solstice 62M; los archivos de `d62-1211/` solo funcionan con la beta.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; se recomienda reducir la fuerza si sobrepasa el resultado deseado.
- El LoRA esta pensado para sprites de pixel art; su comportamiento fuera de ese dominio no esta documentado.
- El efecto puede ser sutil o ausente sin el prefijo `carved pumpkin,` en el prompt.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (es un modelo de generacion de imagenes, no textual).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y distribucion de avisos; revisar los terminos del modelo base Solstice 62M y del text encoder gated.
- Calidad del dataset: los redibujados que perdian o cambiaban el sujeto fueron descartados mediante revision visual, pero no se documenta una validacion cuantitativa.
- El modelo base tiene un text encoder gated por defecto; se requiere acceder a el o usar la alternativa `prism-60m`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-carved-pumpkin-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset prior d62-1224: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=carved-pumpkin
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
