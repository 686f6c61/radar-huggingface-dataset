# RLDResearch/rld-h3-singularity-voice-lora

## Resumen

RLD H3 Singularity Voice LoRA es un adaptador LoRA de rango 64 desarrollado por RLD Research (RLD TECHNOLOGIES LLC) que se aplica sobre el modelo de generacion de video MiniMax-H3, concretamente sobre la variante Singularity V3 con el adaptador PI-4. Su funcion es condicionar el audio nativo generado por el modelo a partir de una referencia de voz, o de dos referencias ordenadas para escenas de dialogo entre dos interlocutores. El problema que resuelve es la falta de control sobre la identidad vocal en la sintesis de audio integrada en pipelines de image-to-video: sin el adaptador, el audio generado no reproduce una voz concreta, mientras que con el se ancla a un fichero de voz de referencia.

El checkpoint publicado corresponde al paso 200 de entrenamiento (`step_0200`), con rank y alpha de 64, y pesa 322.082.472 bytes (307,16 MiB). No incluye el modelo base: es exclusivamente un adaptador que debe cargarse con el resto de pesos de difusion, codificadores de texto y VAE del ecosistema MiniMax-H3. Su integracion practica se realiza en ComfyUI v0.50.0 con el nodo ComfyUI-piFlow, lo que lo convierte en una pieza orientada a produccion audiovisual con control de locutor.

Es relevante ahora porque el ecosistema de generacion de video con audio nativo esta convergiendo en H3, y este tipo de adaptadores de bajo coste (0,3 GB) permite personalizar la identidad vocal sin reentrenar el modelo de difusion completo. La licencia es la MiniMax-H3 Community License y el unico idioma declarado es el chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador sobre modelo de difusion MiniMax-H3 / Singularity V3 con adaptador PI-4); 108 pares de proyeccion |
| Parametros totales | No disponible (el adaptador pesa 322.082.472 bytes; rank 64 y alpha 64 en 108 pares de proyeccion) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Proyecciones del adaptador en BF16 con valores alpha en FP32; el modelo base asociado se distribuye en int8 (safetensors int8 y fp32 para VAE) |
| Idiomas soportados | Chino (zh) |
| Licencia | minimax-h3-community-license (tag `license: other`) |
| Formato de pesos | safetensors (`rld-h3-singularity-voice-lora-r64-s200.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 64 que modifica 108 pares de proyeccion del modelo de difusion. Se aplica sobre Singularity V3 (variante `Minimax-h3_Singularity_ref2va_v3_pruned_int8`) junto con el adaptador PI-4 (`pi_h3_1_5_4step_dwd_adapter_int8_convrot`), que debe conectarse antes que el LoRA de voz mediante `Load LakonLab Adapter` seguido de `LoraLoaderModelOnly`. Con el adaptador de voz cargado en ultimo lugar, la comprobacion de runtime del equipo de entrenamiento identifico los 108 objetivos; PI-4 puede reemplazar parches previos en 12 proyecciones. El modelo base no se incluye en el repositorio.

El entrenamiento destilo la velocidad de video de Singularity V3 y la velocidad de audio condicionada por referencia del H3 oficial, aplicando PI-4 a ambos. En ejemplos no condicionados, el estudiante sigue a Singularity en ambos canales. La segunda ejecucion utilizo 360 entradas de cache de entrenamiento procedentes de 144 escenas, mas seis escenas de desarrollo. El inventario de entrenamiento lista 42 clips de voz seca en 36 etiquetas de locutor, incluyendo 12 ficheros piloto y 30 sintetizados con edge-tts; las etiquetas no implican 36 identidades humanas independientes. La evaluacion se hizo sobre tres grabaciones de referencia en mandarin no vistas en entrenamiento, con semilla unica `20261231` y metrica de similitud de embeddings CAM++.

## Capacidades

- Condicionamiento de audio nativo en generacion de video sobre la base de una referencia de voz (caso de locutor unico).
- Condicionamiento con dos referencias ordenadas para escenas de dialogo entre dos interlocutores.
- Generacion image-to-video con audio integrado en resolucion 704 x 1248 en los presets publicados.
- Integracion en ComfyUI mediante prompts de API y workflows JSON (`single.json` y `dual.json`).
- Verificacion offline del orden del grafo de nodos con `scripts/verify_workflow_order.py`.
- Ejecucion sin referencia vocal: se puede omitir el LoRA y eliminar las conexiones de referencia de audio y las etiquetas correspondientes del prompt.
- Control de fuerza del adaptador segun preset (1,15 para locutor unico y 1,00 para dialogo).
- Generacion en pocos pasos: 3 pasos en el preset single y 4 pasos en el preset dialogue.

## Casos de uso

- Doblaje y localizacion de video corto: se toma un clip de imagen o video base, se ancla la identidad vocal del actor original mediante un fichero WAV de referencia y se generan tomas con audio sincronizado en chino, manteniendo la voz entre planos gracias al condicionamiento por embedding.
- Escenas de dialogo en produccion audiovisual: el preset `dual.json` permite asignar dos voces ordenadas a dos personajes y generar una conversacion de 158 fotogramas a 24 fps en una sola pasada de difusion.
- Prototipado rapido de personajes con voz propia: un estudio puede generar variantes de un mismo personaje cambiando solo el fichero de voz de referencia, sin reentrenar el modelo de difusion, con un coste de adaptador de 0,3 GB.
- Pipelines de generacion automatizada en ComfyUI: al exponerse como prompts de API (`/prompt`), el adaptador se integra en colas de trabajo programaticas que verifican el orden del grafo y lanzan trabajos por curl con Python 3.11.
- Generacion de contenido de marketing con prescriptor concreto: para anuncios donde un locutor concreto debe leer un guion, se condiciona la voz y se controla la fuerza del adaptador para ajustar la fidelidad frente a la naturalidad.
- Investigacion sobre condicionamiento vocal en modelos de difusion audiovisual: el adaptador y sus workflows sirven como base reproducible para comparar metricas de similitud de locutor (CAM++ cosine) entre el modelo base, el LoRA y el H3 oficial.

## Benchmarks y rendimiento

Los datos publicados corresponden a similitud de embeddings de locutor con CAM++ (coseno), con semilla `20261231` y tres grabaciones de referencia en mandarin no vistas en entrenamiento.

| Caso | Singularity | Step 200 | Official | Medida |
|---|---:|---:|---:|---|
| Voz de seleccion, fuerza 1,15 | 0,1909 | 0,6498 | 0,6652 | Clip completo |
| Hombre de cafe, fuerza 1,00 | 0,6943 | 0,7704 | 0,7671 | Clip completo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM observada en los presets publicados: picos de 56,97 GB (single) y 57,40 GB (dialogo) en una ejecucion con B200.
- No se establece un minimo de memoria: el autor indica que las cifras observadas no constituyen un requisito minimo ni una medida de latencia incremental del LoRA.
- Latencia observada en B200: 14,18 s para el preset single (3 pasos, 124 fotogramas a 24 fps) y 22,93 s para el dialogo (4 pasos, 158 fotogramas), con resolucion 704 x 1248.
- GPU recomendadas: B200 para las cifras de referencia; no se publican mediciones en A100, H100 ni RTX 4090.
- Viabilidad en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: ComfyUI v0.50.0 con ComfyUI-piFlow en el commit d36494a y backend de atencion Spark; los presets usan Euler, Spark con 20 % de retencion, shifts de video/audio de 12/3 y escalas de paso final de 1/3 y 1/2.
- Ficheros necesarios en `models`: difusion int8 de Singularity V3, codificador de texto `qwen3vl_32b_minimax_h3_int8_convrot`, VAE de video int8, VAE de audio FP32, adaptador PI-4 int8 y el LoRA de voz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (CAM++ cosine) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RLD H3 Singularity Voice LoRA (step 200) | LoRA sobre MiniMax-H3 Singularity V3 + PI-4 | 322.082.472 bytes, rank 64 | No disponible | 0,6498 / 0,7704 | minimax-h3-community-license | Hugging Face, 0 descargas, 0 likes |
| Singularity V3 sin LoRA | Modelo base de difusion | No disponible | No disponible | 0,1909 / 0,6943 | No disponible | Hugging Face (DataifyResearch/Minimax-h3_Singularity_V3) |
| MiniMax-H3 oficial | Modelo base oficial | No disponible | No disponible | 0,6652 / 0,7671 | minimax-h3-community-license | Hugging Face (Comfy-Org/MiniMax-H3) |
| Adaptador PI-4 | Adaptador de destilacion | No disponible | No disponible | No disponible | No disponible | Hugging Face (Lakonik/pi-H3) |

## Limitaciones y advertencias

- El adaptador no funciona por si solo: requiere el modelo base Singularity V3, el codificador de texto, los dos VAE y el adaptador PI-4, ademas de ComfyUI v0.50.0, ComfyUI-piFlow en un commit concreto y un backend de atencion Spark funcional.
- El orden de carga de nodos es critico: `Load LakonLab Adapter` debe ir inmediatamente antes de `LoraLoaderModelOnly`; un orden incorrecto hace que PI-4 sobrescriba parches y no se alcancen los 108 objetivos de voz.
- Limitacion de idioma: solo se declara chino (zh); no hay soporte documentado para otros idiomas.
- Las cifras de VRAM (56,97 y 57,40 GB) proceden de una unica GPU B200 y de una escena concreta; el propio autor advierte que no son un requisito minimo ni una medida de latencia incremental.
- Riesgo de alucinacion y artefactos visuales o de audio propios de la difusion de video: no se documenta una evaluacion calidad-perceptual (FVD, MOS) en la informacion disponible.
- Los datos de entrenamiento incluyen 30 clips sintetizados con edge-tts y las etiquetas de locutor no garantizan 36 identidades humanas independientes; puede haber sesgo hacia las caracteristicas de esas voces sinteticas.
- Uso comercial sujeto a la MiniMax-H3 Community License; deben revisarse sus terminos y la cadena de licencias del modelo base, del adaptador PI-4 y de los VAE.
- La evaluacion se realizo con una unica semilla (`20261231`) y tres grabaciones de referencia; la variabilidad entre escenas y semillas no esta cuantificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RLDResearch/rld-h3-singularity-voice-lora
- Descarga directa del fichero LoRA: https://huggingface.co/RLDResearch/rld-h3-singularity-voice-lora/resolve/main/rld-h3-singularity-voice-lora-r64-s200.safetensors
- Repositorio GitHub: https://github.com/sdpwh7-ux/rld-h3-singularity-voice-lora
- Modelo base Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- MiniMax-H3 oficial: https://huggingface.co/Comfy-Org/MiniMax-H3
- Adaptador PI-4: https://huggingface.co/Lakonik/pi-H3
- Licencia: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI v0.50.0: https://github.com/Comfy-Org/ComfyUI/tree/v0.50.0
- ComfyUI-piFlow: https://github.com/Lakonik/ComfyUI-piFlow/tree/d36494a309254a44c175b558abc7cd0719e78082
- CAM++ (metrica de locutor): https://huggingface.co/funasr/campplus
- Sitio del autor: https://rldgo.com
