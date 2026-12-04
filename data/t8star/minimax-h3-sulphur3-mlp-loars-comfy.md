# t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy

## Resumen
Minimax-H3-Sulphur3-MLP-Loars-Comfy es una coleccion de adaptadores LoRA de tipo MLP-only, convertidos por el usuario t8star para usarse con el modelo base Sulphur-3 (SulphurAI/Sulphur-3) en flujos de trabajo de ComfyUI. No se trata de un modelo fundacional ni de un reentrenamiento: el autor declara explicitamente que son conversiones independientes de LoRAs originalmente creadas para MiniMax H3, en las que se conservan unicamente las rutas MLP/FFN y se eliminan los parches del lado de la atencion.

El objetivo es ofrecer una alternativa cuando los LoRA originales de H3 aplicados sobre Sulphur-3 producen cortes duros inesperados, deformaciones estructurales o inestabilidad visible. La hipotesis, inspirada en observaciones empiricas de TenStrip, es que los parches de atencion sobre un modelo base ya ajustado o hibrido pueden degradar la coherencia del fotograma, mientras que la ruta MLP puede retener parte del movimiento, estilo y caracteristicas de audio.

El repositorio pesa 0,4 GB e incluye nueve archivos safetensors organizados en dos variantes: versiones de rango original (`_MLP`) que preservan el rango y los tensores retenidos, y versiones de rango adaptativo (`_MLP_R8`) que aplican una descomposicion SVD por capa con un objetivo de energia del 99,5 % y un tope de rango 8. La relevancia actual es acotada: es material de experimentacion para la comunidad de generacion de video imagen-a-video, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base Sulphur-3; solo modulos MLP/FFN |
| Parametros totales | no disponible (el tamano del repo es 0,4 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los archivos se distribuyen en safetensors; el modelo base se usa en BF16 segun la validacion del autor) |
| Idiomas soportados | zh, en |
| Licencia | other / per-file-upstream-terms (terminos por archivo heredados del upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Los archivos son adaptadores LoRA de bajo rango que modifican exclusivamente las capas MLP/FFN del modelo base Sulphur-3. No hay reentrenamiento: el autor parte de LoRAs existentes creados para MiniMax H3 (Cinematic V2, Combat V2, Combat V3, Motion Repair V2, VBVR I2V V2, Male POV, LMS R2) y realiza una conversion que elimina los modulos de atencion, AdaLN y otros componentes no MLP, conservando los tensores A/B de las capas MLP.

La variante `_MLP_R8` aplica una descomposicion en valores singulares (SVD) sobre el incremento efectivo `ΔW = (alpha / rank) × B × A` de cada capa, seleccionando el rango minimo que acumula aproximadamente el 99,5 % de la energia (suma de valores singulares al cuadrado), con un rango objetivo entre 4 y 8 y limitado por el tamano de la matriz de entrada. El alpha exportado de cada capa se iguala al nuevo rango. El autor advierte que esta reduccion de rango no equivale a bajar la intensidad del LoRA ni garantiza mayor estabilidad, nitidez o velocidad de muestreo.

## Capacidades
- Aplicacion de estilos visuales sobre el modelo base Sulphur-3 en tareas de generacion de video imagen-a-video (I2V).
- Transferencia de estilo cinematografico (variante Cinematic V2) y de combate (Combat V2 y V3).
- Reparacion de continuidad de movimiento (Motion Repair V2).
- Control de perspectiva subjetiva masculina (Male POV) en escenas I2V.
- Ajuste de referencia guiada y realce de detalle (LMS R2), aunque el autor aclara que esta version no sustituye el flujo original.
- Compatibilidad con cargadores de LoRA de ComfyUI para MiniMax H3 conectados a la ruta MODEL de S3.
- No incluye capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision mas alla del pipeline I2V.

## Casos de uso
- Generacion de video I2V con estetica cinematografica: aplicar `H3电影感V2_S3_MLP` sobre Sulphur-3 en ComfyUI para obtener tomas con iluminacion calida y encuadre de cine, comparando contra el LoRA original con la misma semilla y receta de muestreo.
- Correccion de cortes duros en tomas I2V: usar la variante MLP cuando el LoRA original produce un salto no deseado en un fotograma concreto (el autor documenta un caso a 1,46 s con 72 fotogramas a 24 fps) y evaluar si el corte desaparece con el mismo seed.
- Experimentacion controlada de compatibilidad LoRA/modelo base: emplear la version `_MLP` de rango original como primer paso para validar si la ruta MLP-only resuelve el problema antes de recurrir a la reduccion de rango.
- Reduccion de peso de adaptadores para entornos con VRAM limitada: los archivos `_MLP_R8` son mas pequenos que sus equivalentes de rango original, lo que facilita cargar varios adaptadores en memoria durante pruebas, aunque el autor no garantiza mejor rendimiento.
- Reparacion de continuidad en secuencias generadas: aplicar Motion Repair V2 MLP R8 sobre tomas donde el movimiento entre fotogramas se rompe, manteniendo el resto de la receta fija para aislar el efecto.
- Pruebas de estilo de combate en video: usar Combat V3 MLP (rango original o R8) para escenas de accion, verificando primero a nivel de tensor y loader que la conversion carga correctamente en ComfyUI.
- Investigacion de metodologia de conversion LoRA: el repositorio sirve como referencia tecnica para quien quiera replicar el filtrado MLP-only y la reduccion de rango por energia SVD en otros adaptadores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una validacion cualitativa: en una prueba I2VA con Sulphur-3 en BF16, 448×256, 24 fps, 72 fotogramas, 20 pasos Euler/simple, CFG 1 y fuerza de LoRA 0,8, el LoRA original Cinematic V2 produjo un corte no deseado alrededor de 1,46 s, mientras que las versiones MLP de rango original y R8 no mostraron ese corte en la misma muestra, aunque con un estilo de luz calida mas debil. El resto de archivos solo se verifico a nivel de nombres de capas, dimensiones de tensor y carga en ComfyUI, sin validacion de video individual.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Sulphur-3 y de la resolucion y numero de fotogramas. El repo de LoRA ocupa 0,4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. La validacion del autor se realizo en BF16 sin especificar GPU.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base, no de los LoRA.
- Opciones de despliegue: ComfyUI con un cargador de LoRA compatible con MiniMax H3, conectado a la ruta MODEL de Sulphur-3. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador de video.
- Latencia y throughput: no disponibles. El autor solo documenta la receta de muestreo (20 pasos, CFG 1) sin tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Sulphur3-MLP-Loars-Comfy (este repo) | LoRA MLP-only para Sulphur-3 | no disponible (0,4 GB) | no aplica | other / per-file-upstream-terms | Hugging Face |
| LoRA originales de MiniMax H3 (Cinematic V2, Combat, etc.) | LoRA completos (atencion + MLP) | no disponible | no aplica | segun autor original | Civitai y Hugging Face |
| TenStrip MMH3_Sulphur3Eros_Loras-MLP-energy-patches | LoRA MLP-only con criterio de energia | no disponible | no aplica | no disponible | Hugging Face |
| SulphurAI/Sulphur-3 | Modelo base I2V | no disponible | no disponible | no disponible | Hugging Face |

La comparativa es cualitativa: no hay datos publicos de parametros, contexto ni benchmarks para estos adaptadores en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo fundacional ni un reentrenamiento; son conversiones de LoRA existentes y su calidad esta acotada por el LoRA de origen.
- Solo una variante (Cinematic V2, en sus dos versiones MLP) fue validada con render de video real. El resto solo se verifico a nivel de tensor, hash y carga en ComfyUI.
- La mejora observada (desaparicion del corte a 1,46 s) no se ha demostrado reproducible con otras semillas, precisiones, doble muestreo, Corrector o combinaciones de LoRA.
- El estilo de luz calida del LoRA original se debilita en las versiones MLP.
- La reduccion de rango R8 no garantiza mayor estabilidad, nitidez ni velocidad; puede degradar capas clave y el autor recomienda volver al rango original en ese caso.
- Acumular varios LoRA MLP puede desviar el estilo, ignorar el prompt o afectar al dialogo.
- El archivo LMS R2 es una derivacion local no estandar y no sustituye el flujo original de referencia guiada; incluye la eliminacion de 50 elementos AdaLN.
- No deben usarse como LoRA de aceleracion de 4 u 8 pasos ni cargarse en el nodo del Corrector de Sulphur.
- Licencia por archivo heredada del upstream: es responsabilidad del usuario revisar los terminos de cada LoRA original antes de uso comercial.
- Riesgo de alucinacion visual y artefactos propio de los pipelines I2V; no hay evaluacion sistematica de sesgos.
- Idiomas declarados zh y en, aunque el modelo es de video y no de texto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy
- Modelo base Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- Licencias por archivo: https://huggingface.co/t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy/blob/main/LICENSES.md
- Manifest con SHA-256 y detalle de conversion: https://huggingface.co/t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy/blob/main/manifest.json
- Notas de TenStrip sobre parches MLP por energia: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Cinematic V2 (TuTu_1018) en Civitai: https://civitai.com/models/2890588?modelVersionId=3417955
- Combat Base V2 (JOKER141): https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2
- Combat V3 (FourBunny) en Civitai: https://civitai.com/models/2853878?modelVersionId=3500497
- Motion Repair V2 (JOKER141): https://huggingface.co/JOKER141/MiniMax-H3-General-Motion-Continuity-Repair
- VBVR I2V V2 (LiconStudio): https://huggingface.co/LiconStudio/Minimax-H3-VBVR
- Male POV (rmanb2) en Civitai: https://civitai.com/models/2966380?modelVersionId=3361122
- Documentacion LMS R2 (Alissonerdx): https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/docs/lms.md
