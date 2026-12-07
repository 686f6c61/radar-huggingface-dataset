# zkwr1081/Moss-image-gouache-lora

## Resumen

Moss-image-gouache-lora es un adaptador LoRA de bajo rango para generacion de imagenes texto-a-imagen, desarrollado por el usuario zkwr1081. Se aplica sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT (y es compatible tambien con MOSS-Image-Base) para inducir un estilo ilustrativo de gouache vintage: formas pictoricas simplificadas, color editorial calido, texturas de escena y composiciones ilustrativas de trazo marcado. El adaptador esta pensado para el pipeline text-to-image de la libreria diffusers.

El repositorio ocupa 0,2 GB e incluye un checkpoint de 1.500 pasos (seleccionado tras comparar los checkpoints 1.000, 1.500 y 2.000 a escalas 0,7, 1,0 y 1,2), con 504 tensores LoRA. Se distribuye bajo licencia Apache 2.0 y se activa mediante el token disparador `moss_vgouache_style`, que debe colocarse al inicio del prompt. El autor prefiere MOSS-Image-SFT para inferencia, aunque el adaptador se entreno contra MOSS-Image-Base, que queda registrado como padre de entrenamiento en `adapter_config.json`.

Su relevancia radica en que es un adaptador ligero y facil de integrar, con soporte explicito para tres rutas de despliegue: Diffusers/PEFT, ComfyUI nativo (mediante un fichero con las claves reescritas) y stable-diffusion.cpp a traves de una conversion GGUF alojada en un repositorio aparte. La model card documenta los ajustes recomendados y una comparacion local de checkpoints, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusion MOSS-Image |
| Parametros totales | no disponible (adaptador de 504 tensores; fichero ComfyUI de 70,93 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible para el adaptador; existe conversion GGUF para stable-diffusion.cpp |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers/PEFT y variante ComfyUI); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas del transformer del modelo MOSS-Image. El entrenamiento se realizo contra MOSS-Image-Base, que queda como padre registrado en `adapter_config.json`, si bien los objetivos del transformer son compatibles con MOSS-Image-SFT. El checkpoint publicado corresponde al paso 1.500, elegido tras comparar localmente los pasos 1.000, 1.500 y 2.000 a escalas 0,7, 1,0 y 1,2. No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo tecnicas de regularizacion o RLHF.

La innovacion practica del repositorio es la doble distribucion de pesos: el fichero raiz `pytorch_lora_weights.safetensors` usa nombres de clave de Diffusers/PEFT, mientras que `MOSS-Image-Gouache-LoRA-ComfyUI.safetensors` contiene los mismos 504 tensores con el prefijo reescrito de `transformer.layers...` a `diffusion_model.layers...`, sin cambios en formas, dtypes ni valores. El script `scripts/convert_moss_lora_for_comfyui.py` documenta y reproduce esa conversion. Ademas, existe una conversion GGUF en un repositorio independiente para stable-diffusion.cpp.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo gouache vintage: formas pictoricas, color calido, texturas y composiciones ilustrativas.
- Aplicacion de estilo consistente mediante el token disparador `moss_vgouache_style` al inicio del prompt.
- Composicion de escenas complejas: escenas de cafe, paisajes de canon, retratos florales, bodegones y paisajes rurales, segun los ejemplos de la model card.
- Compatibilidad con dos modelos base: MOSS-Image-SFT (preferido para inferencia) y MOSS-Image-Base.
- Integracion en Diffusers/PEFT, ComfyUI nativo (commit `b1a247c` o superior) y stable-diffusion.cpp via GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al tratarse de un modelo de imagen.

## Casos de uso

- Ilustracion editorial: generar portadas o ilustraciones de articulos con estetica gouache calida y formas simplificadas, usando 30 pasos de inferencia y guidance 3,0 a 1024 x 1024.
- Creacion de assets para videojuegos o apps: producir ilustraciones de escenarios y personajes con un estilo coherente gracias al token disparador fijo.
- Prototipado de direccion de arte: explorar variantes de una composicion (bodegones, paisajes, retratos) con semilla fija (por ejemplo, semilla 42) para comparar resultados de forma reproducible.
- Generacion de material para marketing: escenas de hosteleria, productos y ambientes con paleta calida, utiles para campanas estacionales.
- Integracion en ComfyUI para flujos de trabajo de artistas: cargar el fichero ComfyUI con fuerza de modelo 1,0 y fuerza de CLIP 0,0, y encadenar el LoRA con otros nodos del grafo.
- Despliegue ligero en entornos con recursos limitados: usar la conversion GGUF con stable-diffusion.cpp para inferencia en CPU o GPU de gama baja.
- Educacion y demostraciones: mostrar como un adaptador LoRA de 70,93 MiB modifica el estilo de un modelo de difusion sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base MOSS-Image-SFT, no del adaptador (70,93 MiB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en si es muy ligero, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: Diffusers/PEFT, ComfyUI nativo (commit `b1a247c` o superior) y stable-diffusion.cpp mediante GGUF.
- Latencia y throughput: no disponibles; la model card solo fija 30 pasos de inferencia, guidance 3,0 y resolucion 1024 x 1024.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se trata de un LoRA de estilo sobre MOSS-Image, por lo que su comparacion natural seria con otros LoRA de estilo para el mismo modelo base, para los cuales no hay datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moss-image-gouache-lora | no disponible (504 tensores LoRA) | no aplica | no disponible | Apache 2.0 | Hugging Face, GGUF en repo aparte |
| Alternativas de estilo para MOSS-Image | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo autonomo: requiere cargar MOSS-Image-SFT o MOSS-Image-Base.
- El fichero raiz usa claves de Diffusers/PEFT; cargarlo directamente en ComfyUI nativo puede producir avisos de `lora key not loaded`. Para ComfyUI hay que usar el fichero especifico.
- El adaptador GGUF es para stable-diffusion.cpp, no para el cargador LoRA nativo de ComfyUI.
- El token disparador `moss_vgouache_style` debe ir al inicio del prompt; omitirlo reduce la fidelidad al estilo.
- Los ajustes recomendados (escala 1,0, 30 pasos, guidance 3,0, 1024 x 1024, prompt negativo vacio) son los validados por el autor; otros valores pueden degradar el resultado.
- No se documentan sesgos, tasas de alucinacion ni limitaciones idiomaticas; los ejemplos estan en ingles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MOSS-Image.
- El repositorio tiene pocas descargas (54) y ningun like, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zkwr1081/Moss-image-gouache-lora
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Conversion GGUF del LoRA: https://huggingface.co/axiomofmind/Moss-image-gouache-lora-GGUF
- Modelo base en GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
