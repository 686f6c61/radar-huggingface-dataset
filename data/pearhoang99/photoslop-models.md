# pearhoang99/photoslop-models

## Resumen

PhotoSlop model distribution es un repositorio espejo de pesos base publicado por el usuario pearhoang99 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion de checkpoints cuantizados de terceros (FLUX.2 Klein 9B, FLUX.3 image klein y varios text encoders Qwen) empaquetados para ser consumidos por una aplicacion denominada PhotoSlop AI Engine. El repositorio ocupa 77,5 GB y contiene ficheros safetensors organizados en tres carpetas: `diffusion_models/`, `text_encoders/` y `vae/`.

El contenido principal son modelos de difusion para generacion de imagenes (variantes FLUX.2 y FLUX.3 en cuantizacion INT8 con rotacion de convoluciones, y una conversion mixta W4A8/W8A8 del checkpoint FLUX.2 Klein 9B), acompanados de text encoders derivados de la familia Qwen (Qwen3 8B, Qwen3.5 9B y Qwen3-VL 4B) y dos VAE (FLUX.2 y FLUX.3). El repositorio no incluye adaptadores de tarea, claves de firma, workflows ni imagenes de usuario.

La relevancia de este repositorio es limitada fuera del ecosistema PhotoSlop: no es un modelo autonomo con model card de capacidades, sino un contenedor de dependencias con licencias por fichero. Su interes tecnico esta en las conversiones cuantizadas publicadas (notablemente la mixta W4A8/W8A8 del 11 de noviembre de 2026), que reducen el peso de los checkpoints BF16 originales a formatos INT8 compatibles con el loader nativo de Comfy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para los modelos de imagen; transformers densos para los text encoders; VAE convolucionales |
| Parametros totales | no disponible de forma agregada; el checkpoint FLUX.2 Klein 9B se denomina "9B"; text encoders de 4B, 8B y 9B |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con ConvRot; mixta W4A8/W8A8 (84 proyecciones W4A8, 28 W8A8, resto BF16); BF16 en tensores no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | per-file-licenses (license: other); FLUX Non-Commercial License para el derivado FLUX.2 Klein 9B; sin licencia Apache a nivel de repositorio |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Los pesos de difusion corresponden a variantes FLUX.2 Klein y FLUX.3 image klein, arquitecturas DiT (diffusion transformer) de las que no se detallan en la model card parametros, datos de entrenamiento ni procesos de RLHF o DPO. Los text encoders son derivados de Qwen3 8B, Qwen3.5 9B y Qwen3-VL 4B, este ultimo con capacidad de vision por su naturaleza multimodal.

La innovacion tecnica documentada es la conversion mixta del checkpoint FLUX.2 Klein 9B (fichero `flux-2-klein-9b_mixed_w4a8_w8_convrot.safetensors`, 6.361.220.232 bytes): se trata de un derivado modificado del checkpoint BF16 original, no de un fichero INT8 recuantizado. Aplica W4A8 a 84 proyecciones y W8A8 a 28 proyecciones sensibles, manteniendo el resto de tensores en BF16 y sin podar bloques del transformer. El autor indica que se ha verificado con el loader nativo de Comfy y con el DiT completo con LoRA V7 y latente de referencia, pero que no se ha establecido paridad amplia de calidad de salida con el original, por lo que el INT8 sigue disponible para comparacion. Requiere el soporte empaquetado `asym_w4a8_int8/ConvRot` de Comfy nativo.

## Capacidades

- Generacion de imagenes mediante modelos de difusion FLUX.2 y FLUX.3 en variantes INT8 y mixta W4A8/W8A8.
- Codificacion de prompts de texto mediante text encoders Qwen3 8B y Qwen3.5 9B, incluido un "prompt upsampler" W4A8.
- Codificacion multimodal texto-imagen mediante Qwen3-VL 4B en INT8.
- Decodificacion latente a imagen mediante VAE FLUX.2 y FLUX.3.
- Integracion con el loader nativo de Comfy y con el ecosistema PhotoSlop AI Engine.
- Soporte de LoRA y latentes de referencia en el DiT (verificado con LoRA V7).
- Tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en local con ComfyUI: los ficheros de `diffusion_models/` y `vae/` se colocan en las carpetas correspondientes y se cargan con el loader nativo, permitiendo ejecutar FLUX.2 o FLUX.3 sin dependencia de servicios en la nube.
- Evaluacion de cuantizaciones: comparar la salida del checkpoint INT8 (`flux-2-klein-9b_int8_convrot.safetensors`) con la conversion mixta W4A8/W8A8 para medir la perdida de calidad y el ahorro de memoria en un mismo pipeline.
- Despliegue dentro de PhotoSlop AI Engine: los pesos estan empaquetados para las rutas `diffusion_models/`, `text_encoders/` y `vae/` que espera la aplicacion, de modo que basta descargarlos y pulsar Refresh sin token de Hugging Face.
- Upsampling de prompts: el text encoder `qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors` puede emplearse para reescribir y enriquecer prompts de usuario antes de pasarlos al modelo de difusion.
- Descripcion o comprension de imagenes de referencia: el encoder Qwen3-VL 4B permite procesar imagenes de entrada junto con texto en flujos que requieran condicionamiento visual.
- Reproduccion de pipelines con LoRA: el DiT verificado con LoRA V7 y latente de referencia permite experimentar con adaptadores sobre la base cuantizada.
- Auditoria de licencias en produccion: el repositorio separa licencias por fichero y expone NOTICE.md, lo que facilita revisar que pesos pueden usarse comercialmente y cuales quedan bajo FLUX Non-Commercial License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que la paridad de calidad de salida de la conversion mixta W4A8/W8A8 "no esta establecida" y que el INT8 se mantiene para comparacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, el checkpoint FLUX.2 Klein 9B mixto ocupa 6,36 GB en disco y el INT8 9,44 GB; el text encoder Qwen3 8B ronda los 6,06 GB y el Qwen3.5 9B los 6,72 GB. La VRAM necesaria en inferencia supera el tamano del fichero por los buffers de activacion y el VAE.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; los tamanos de fichero sugieren que las variantes cuantizadas podrian caber en GPUs con 16-24 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: loader nativo de Comfy (con soporte `asym_w4a8_int8/ConvRot` para la conversion mixta) y PhotoSlop AI Engine. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhotoSlop model distribution (este repo) | FLUX.2 Klein 9B, FLUX.3 image klein, Qwen 4B/8B/9B | no disponible | INT8 ConvRot, mixta W4A8/W8A8, BF16 | per-file-licenses (FLUX Non-Commercial en el derivado) | Hugging Face, 77,5 GB, 0 descargas |
| FLUX.2 Klein 9B original (BF16) | 9B | no disponible | BF16 | FLUX Non-Commercial License | checkpoint upstream referenciado, no enlazado en la ficha |
| FLUX.3 image klein | no disponible | no disponible | INT8 ConvRot | no disponible | incluido en este repo |
| Qwen3 8B / Qwen3.5 9B (upstream) | 8B / 9B | no disponible | BF16 y otras | no disponible en esta ficha | upstream no enlazado |

La comparacion con alternativas de la misma categoria no puede completarse con los datos proporcionados: no se enlazan los repositorios upstream ni se ofrecen metricas comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: es un espejo de pesos de terceros empaquetados para una aplicacion concreta; no debe evaluarse como un modelo con capacidades propias.
- Licencia restrictiva y fragmentada: licencias por fichero, sin licencia Apache a nivel de repositorio; el derivado FLUX.2 Klein 9B queda bajo FLUX Non-Commercial License, lo que impide uso comercial de esos pesos sin autorizacion adicional.
- La disponibilidad publica de los pesos no otorga derechos comerciales, segun advierte explicitamente el autor.
- Paridad de calidad no establecida: el autor reconoce que la conversion mixta W4A8/W8A8 no ha demostrado paridad amplia con el BF16 original; puede producir artefactos o degradacion no cuantificada.
- Dependencia de soporte especifico: la conversion mixta requiere el soporte `asym_w4a8_int8/ConvRot` del loader nativo de Comfy; otros runners pueden no cargarla.
- Sin datos de sesgos, alucinacion o cobertura idiomatica: la model card no documenta evaluaciones de sesgo, seguridad ni multilinguesimo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad, validacion externa ni mantenimiento.
- Ausencia de pipeline declarado, idiomas y benchmarks: no es posible verificar rendimiento ni calidad frente a alternativas.
- Riesgo de integridad: el repositorio incluye hashes SHA-256 por fichero, pero no se documenta verificacion independiente por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pearhoang99/photoslop-models
- Aviso de licencias (NOTICE.md): https://huggingface.co/pearhoang99/photoslop-models/blob/main/NOTICE.md
- Licencia FLUX Non-Commercial (referenciada en la model card): licenses/FLUX-Non-Commercial-License.txt dentro del repositorio
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
