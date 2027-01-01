# ZeDakk23519/FluxKlein3MangaPatch

## Resumen

FluxKlein3MangaPatch es un paquete de recursos para ComfyUI orientado a la limpieza de paginas de manga con FLUX.3 Klein. Lo publica el usuario ZeDakk23519 y combina tres piezas: un LoRA entrenado para eliminar texto y efectos de sonido (SFX) preservando tramas de semitono, un decodificador VAE afinado que reduce artefactos en tramas a 45 grados y un nodo personalizado de ComfyUI (`FluxKlein3MangaToneMatcher`) que ajusta brillo, contraste y suavidad de puntos de la region editada para integrarla sin costuras en la imagen original.

El problema que resuelve es concreto: al retirar rotulos o lineas de accion de una pagina escaneada, los modelos generativos suelen romper la trama de semitono (efecto de laberinto o colapso) y dejar parches con brillo distinto al entorno. Aqui el VAE mantiene congelados el codificador y las capas de normalizacion por lotes, de modo que el espacio latente sigue siendo compatible bit a bit con FLUX.3 Klein original y con otros LoRA, y solo se reentrena el decodificador.

El repositorio ocupa 0,6 GB e incluye pesos en safetensors y el codigo del nodo. Es relevante para flujos de trabajo de restauracion y retoque de manga en produccion editorial, aunque el propio autor advierte de que las tramas de gradiente finas o densas siguen siendo un punto debil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX.3 Klein (modelo de difusion texto-a-imagen) + decodificador VAE afinado + nodo ComfyUI con Delta CNN y Coord-FiLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos entregados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity-license-1.0 (FLUX Kommunity License v.1.0) |
| Formato de pesos | safetensors (LoRA: `flux3_manga_screentone_v3_000015000.safetensors`; VAE: `flux2-vae-manga-dec_latest.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un LoRA de adaptacion de bajo rango aplicado sobre `black-forest-labs/flux-3-image-klein`, entrenado especificamente para limpieza de manga y preservacion de semitonos. El checkpoint publicado corresponde al paso 15000 (`_000015000.safetensors`). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El segundo componente es un VAE de solo decodificador: el codificador y todas las capas de normalizacion por lotes estan congelados al 100 %, lo que garantiza compatibilidad bit a bit del espacio latente con FLUX.3 Klein estandar y con otros LoRA. Solo se afina `vae.decoder` para mitigar el colapso de tramas de semitono a 45 grados y los artefactos en forma de laberinto.

El tercer componente es el nodo `FluxKlein3MangaToneMatcher`, que ajusta por imagen una Delta CNN diminuta junto con un Coord-FiLM de baja frecuencia (aproximadamente 80 000 parametros) sobre parches no editados de un par `(img_old, img_new)`. Con ello estima desplazamientos globales y espacialmente suaves de brillo, contraste y suavidad de puntos, y compone de forma continua la region editada sobre la imagen original. El nodo admite una mascara manual (prioritaria si ambas entradas estan conectadas) o deteccion automatica de la region editada mediante un modelo `clip_vision` DINOv3 (ViT-L o ViT-H/16+).

## Capacidades

- Eliminacion de texto y efectos de sonido (SFX) en paginas de manga mediante inpainting con FLUX.3 Klein.
- Preservacion de tramas de semitono durante la limpieza, con mejora especifica en tramas a 45 grados.
- Reduccion de artefactos de decodificacion (colapso de trama, patrones de laberinto) gracias al decodificador VAE afinado.
- Deteccion automatica de la region editada mediante DINOv3 `clip_vision`, o uso de mascara manual.
- Ajuste de color y textura de la region editada para empalmar con la imagen original (brillo, contraste y suavidad de puntos).
- Salidas del nodo: `shifted_img_new` (IMAGE), `composited_img_old` (IMAGE) y `change_mask` (MASK).
- Integracion directa en ComfyUI mediante copia de directorios, sin dependencias Python adicionales mas alla de `torch`, `numpy` y `scipy`.
- Flujos de ejemplo incrustados como metadatos en los PNG de muestra, cargables arrastrando la imagen a ComfyUI.
- Soporte de limpieza de lineas de accion y escenas de accion en manga.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling: es un paquete de imagen.

## Casos de uso

- Digitalizacion editorial de manga: retirar rotulos y SFX de paginas escaneadas antes de reentintar o traducir, manteniendo la trama de semitono intacta gracias al VAE afinado.
- Traduccion de manga con reemplazo de texto: usar la mascara de cambio generada por el nodo para localizar las cajas de texto eliminadas y componer despues el texto traducido sobre la imagen limpia.
- Limpieza de lineas de accion y onomatopeyas en escenas de accion: el LoRA esta entrenado para SFX y lineas de accion, y el nodo Tone Matcher evita que el parche quede con brillo distinto al fondo.
- Restauracion de paginas con papel sepia o texturizado: el ajuste de brillo y contraste sobre parches no editados permite empalmar la zona reparada con el tono del papel original.
- Flujos de produccion en ComfyUI: el paquete se copia sobre la instalacion local y se invoca como nodo de posprocesado de imagen, sin instalar dependencias extra.
- Deteccion automatica de zonas editadas en pipelines batch: usando DINOv3 `clip_vision` (ViT-L o ViT-H/16+) se evita definir mascaras manuales en cada pagina.
- Prototipado de retoque asistido: los PNG de muestra con metadatos de workflow permiten cargar el flujo completo y reproducir la comparativa `INPUT` → `RAW` → `VAE` → `VAE+LORA` → `Final Patched`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparativas visuales cualitativas en cuatro imagenes de muestra (`ComfyUI_00347.png`, `ComfyUI_00345.png`, `ComfyUI_00338.png` y `ComfyUI_00344.png`), sin metricas numericas (PSNR, SSIM, LPIPS u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base FLUX.3 Klein, cuyos requisitos no se detallan en la informacion proporcionada. El paquete en si ocupa 0,6 GB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo previsto por el autor), con copia directa de `ComfyUI/models/loras`, `ComfyUI/models/vae` y `ComfyUI/custom_nodes/FluxKlein3MangaToneMatcher/`. Requiere `torch`, `numpy` y `scipy`, ya presentes en ComfyUI.
- Latencia y throughput: no disponible.
- El nodo Tone Matcher esta disenado para ser ligero: su Delta CNN + Coord-FiLM tiene aproximadamente 80 000 parametros, por lo que su coste adicional es minimo frente a la inferencia de FLUX.3 Klein.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FluxKlein3MangaPatch (ZeDakk23519) | LoRA + VAE afinado + nodo ComfyUI para manga | no disponible | no disponible | sin benchmarks; muestras cualitativas | flux-kommunity-license-1.0 | Hugging Face, 0 descargas, 0 likes |
| ZeDakk23519/mangatone | Paquete dedicado a extension y restauracion de semitonos | no disponible | no disponible | recomendado por el autor para tramas de gradiente dificiles | no disponible | Hugging Face |
| black-forest-labs/flux-3-image-klein | Modelo base de difusion texto-a-imagen | no disponible | no disponible | no disponible en la informacion | flux-kommunity-license-1.0 | Hugging Face |

## Limitaciones y advertencias

- Las tramas de semitono de gradiente finas o densas siguen funcionando mal; el autor remite en esos casos a `ZeDakk23519/mangatone`.
- El paquete no es un modelo autonomo: depende de FLUX.3 Klein y de ComfyUI para ejecutarse.
- La licencia FLUX Kommunity License v.1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; el LoRA y el VAE derivan del modelo base de Black Forest Labs.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion cuantitativa de calidad.
- El repositorio no tiene descargas ni likes y se publico el 2027-01-01, por lo que no existe validacion de la comunidad.
- El nodo requiere `clip_vision` DINOv3 (ViT-L o ViT-H/16+) si se quiere deteccion automatica de la region editada; sin el, hay que aportar mascara manual.
- La deteccion automatica de la region editada puede fallar en paginas con texturas complejas; la mascara manual tiene prioridad cuando ambas entradas estan conectadas.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede inventar trazos o texturas en las zonas reparadas, especialmente en fondos con lineas finas.

## Enlaces

- Hugging Face: https://huggingface.co/ZeDakk23519/FluxKlein3MangaPatch
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Alternativa recomendada para tramas dificiles: https://huggingface.co/ZeDakk23519/mangatone
- Licencia: LICENSE.md dentro del repositorio
