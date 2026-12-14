# NTRanch/HunyuanVideo-clip_l

## Resumen

Este repositorio no contiene un modelo de lenguaje propiamente dicho, sino un espejo (mirror) de un unico archivo: el codificador de texto CLIP-L (`clip_l.safetensors`, 246.144.152 bytes) que forma parte del pipeline de generacion de video HunyuanVideo de Tencent. El autor, NTRanch, lo publica sin modificaciones con el objetivo declarado de disponer de una copia re-descargable en su infraestructura, tal y como se indica en la model card. No es un modelo de NTRanch ni un desarrollo propio.

El archivo original proviene del release reempaquetado de Comfy-Org (`Comfy-Org/Hunyuan-Video`, antes `Comfy-Org/HunyuanVideo_repackaged`), en la ruta `split_files/text_encoders/clip_l.safetensors`, con hash sha256 `660c6f5b1abae9dc498ac2d21e1347d2abdb0cf6c0c0c8576cd796491d9a6cdd`. Su funcion dentro de HunyuanVideo es la de codificador de texto auxiliar que transforma los prompts en embeddings utilizados por el modelo de difusion de video.

Por tanto, la relevancia practica es limitada para quien busque un modelo generativo: se trata de un componente (text encoder) necesario para ejecutar HunyuanVideo en entornos tipo ComfyUI, y su interes radica en la disponibilidad del archivo y en las condiciones de licencia que lo acompanan, no en capacidades autonomas de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP-L (codificador de texto, componente de HunyuanVideo) |
| Parametros totales | no disponible (el archivo pesa 246.144.152 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, presumiblemente fp16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (Tencent Hunyuan Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El archivo corresponde al codificador de texto CLIP-L empleado por HunyuanVideo, un transformer de la familia CLIP orientado a producir embeddings de texto condicionantes para el modelo de difusion de video. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO, ya que se limita a documentar la procedencia y el hash del archivo.

No se describe ninguna innovacion tecnica propia de este repositorio: es una copia binaria sin modificaciones del archivo publicado por Comfy-Org. Cualquier detalle arquitectonico relevante debe consultarse en la documentacion oficial de HunyuanVideo y de CLIP.

## Capacidades

- Codificacion de texto a embeddings para condicionar el pipeline de generacion de video HunyuanVideo.
- No genera texto, codigo ni imagenes por si mismo; es un componente interno del pipeline.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Ejecucion de HunyuanVideo en ComfyUI: el archivo se coloca en la carpeta de text encoders para que el nodo de carga de CLIP-L pueda procesar los prompts del usuario.
- Replicacion de entornos de inferencia: sirve para reconstruir un pipeline de generacion de video con los mismos pesos y verificar integridad mediante el hash sha256 indicado.
- Archivado y re-descarga: util para infraestructuras que necesitan una copia estable del archivo sin depender de la disponibilidad del repositorio original de Comfy-Org.
- Verificacion de procedencia: el hash y el tamano permiten auditar que el archivo desplegado coincide con el release upstream.
- Pruebas de compatibilidad de herramientas: permite validar cargadores de safetensors y flujos de ComfyUI frente a un archivo conocido.
- Distribucion interna controlada: equipos que ya aceptan la licencia de Tencent pueden alojar el archivo en su propia infraestructura respetando las condiciones de la misma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un codificador de texto de ~246 MB, su huella es reducida en comparacion con el modelo de difusion de video completo.
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito real vendra determinado por el modelo de difusion de HunyuanVideo, no por este archivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo habitual para este archivo), y cualquier cargador de safetensors compatible con CLIP-L.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NTRanch/HunyuanVideo-clip_l | Mirror de CLIP-L para HunyuanVideo | no disponible | no disponible | tencent-hunyuan-community | Hugging Face (mirror) |
| Comfy-Org/Hunyuan-Video | Release reempaquetado de HunyuanVideo | no disponible | no disponible | tencent-hunyuan-community | Hugging Face (upstream) |
| tencent/HunyuanVideo | Modelo base de generacion de video | no disponible | no disponible | tencent-hunyuan-community | Hugging Face (oficial) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el resto del pipeline de HunyuanVideo no produce ningun resultado util.
- La licencia Tencent Hunyuan Community License Agreement no se aplica en la Union Europea, el Reino Unido ni Corea del Sur (limitacion territorial explicita en la Seccion 3).
- El uso esta sujeto a la Acceptable Use Policy del Exhibit A de dicha licencia.
- Los receptores quedan obligados por los terminos de la licencia, incluida la seccion 3(d) sobre el archivo NOTICE.
- El repositorio no incluye informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del codificador.
- El autor declara que el archivo procede de una "warpbit-trial seat" cerrada; conviene verificar el hash sha256 antes de usarlo en produccion.
- No hay garantias de mantenimiento ni soporte por parte del autor del mirror.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/HunyuanVideo-clip_l
- Release upstream de Comfy-Org: https://huggingface.co/Comfy-Org/Hunyuan-Video
- Modelo base oficial: https://huggingface.co/tencent/HunyuanVideo
- Licencia: https://huggingface.co/tencent/HunyuanVideo/blob/main/LICENSE
