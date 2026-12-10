# nodevorg/studio-models-krea2

## Resumen

Krea 2 Studio V1 es un checkpoint de difusion texto-a-imagen derivado de Krea 2 Turbo, empaquetado por el usuario nodevorg para su uso en ComfyUI y en la plataforma studio.no.dev. Se distribuye como un unico fichero safetensors de 13,5 GB en el formato de cuantizacion int8 propio de ComfyUI (`int8_tensorwise` con convrot, tamano de grupo 256), lo que permite cargarlo con el nodo estandar `UNETLoader` (Load Diffusion Model) sin necesidad de conversiones adicionales.

El modelo no es un desarrollo original de nodevorg: es un derivado de los pesos de Krea 2 Turbo y del repositorio oficial Comfy-Org/Krea-2, y conserva la licencia Krea 2 Community License. Su interes practico es que ofrece un checkpoint listo para produccion en el ecosistema ComfyUI, con ajustes de muestreo ya probados (8 pasos, sampler `euler`, scheduler `simple`, CFG 1, resolucion 832x1248) y compatible con el text encoder `qwen3vl_4b` y el VAE oficiales.

La ficha que sigue se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face. Al tratarse de un derivado con cero descargas y una model card muy breve, buena parte de los datos tecnicos (parametros, contexto, benchmarks, idiomas) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (derivado de Krea 2 Turbo); detalles de la arquitectura base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 tensorwise con convrot, group size 256 (formato ComfyUI); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License (license_name: krea-2-community-license) |
| Formato de pesos | safetensors (fichero unico de 13,5 GB, `Krea2-Studio-V1.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Por los metadatos se sabe que es un modelo de difusion para generacion de imagenes (pipeline `text-to-image`), derivado de Krea 2 Turbo y de Comfy-Org/Krea-2, y que se distribuye como checkpoint unico en el layout int8 de ComfyUI. El text encoder asociado es `qwen3vl_4b` (tipo CLIP `krea2`), lo que sugiere una codificacion de prompt basada en un modelo de la familia Qwen3-VL de 4 mil millones de parametros; el VAE debe tomarse del repositorio oficial Comfy-Org/Krea-2.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Tampoco se detalla ninguna innovacion tecnica propia del derivado: el autor solo indica que es un checkpoint de Krea 2 Turbo reempaquetado y que el fichero `NOTICE` recoge los cambios respecto al original. La unica informacion de ajuste practico son los parametros de muestreo probados: 8 pasos, sampler `euler`, scheduler `simple`, CFG 1 y resolucion 832x1248.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Generacion fotorrealista y de escenas con figuras humanas; el autor advierte que el modelo dibuja desnudez adulta y sexo explicito cuando el prompt lo solicita.
- Control fino del contenido mediante prompt: segun la model card, a los ajustes recomendados dibuja cualquier parte del cuerpo que se nombre, por lo que en escenas vestidas conviene no mencionarlas.
- Integracion nativa con ComfyUI mediante el nodo estandar `UNETLoader`, usando el text encoder `qwen3vl_4b` y el VAE de Comfy-Org/Krea-2.
- Compatibilidad con la plataforma studio.no.dev y con "uncomfy" (segun el autor).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada o audio: no aplica (es un modelo de generacion de imagenes) o no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de imagenes en produccion con ComfyUI: el checkpoint se carga directamente con `UNETLoader` y los ajustes probados (8 pasos, `euler`, `simple`, CFG 1, 832x1248), lo que reduce el trabajo de configuracion en pipelines ya existentes.
- Prototipado rapido de conceptos visuales: al ser un modelo Turbo con 8 pasos, permite iterar sobre prompts con baja latencia por imagen en comparacion con muestreos de 30-50 pasos.
- Ilustracion editorial y contenido para adultos: el modelo esta disenado para generar desnudez y contenido sexual explicito bajo peticion, lo que lo hace adecuado para plataformas de contenido para adultos que cumplan la licencia y la politica de uso aceptable.
- Creacion de assets para videojuegos o narrativa visual: generacion de personajes y escenas en formato vertical 832x1248, util para retratos y composiciones de cuerpo completo.
- Integracion en flujos de trabajo de estudio.no.dev: el autor empaqueta el modelo especificamente para esa plataforma, de modo que sirve como pieza lista para desplegar en ese entorno.
- Experimentacion con cuantizacion int8 en difusion: el fichero permite evaluar el layout `int8_tensorwise` de ComfyUI frente a los pesos originales en fp16/bf16 del modelo base.
- Base para fine-tunes posteriores: al ser un derivado redistribuible bajo la licencia comunitaria, puede servir como punto de partida para ajustes propios, siempre que se respeten los terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El fichero pesa 13,5 GB en int8, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos del UNet, mas la memoria del text encoder `qwen3vl_4b` y del VAE.
- GPU recomendadas: no disponibles en la informacion. Por el tamano del checkpoint, tarjetas con 24 GB o mas (RTX 4090, A100, H100) son el escenario natural; no se confirma compatibilidad con GPUs de menor VRAM.
- Compatibilidad con GPU de consumo: probable en RTX 4090 (24 GB) por el tamano del fichero, pero no confirmado por el autor.
- Opciones de despliegue: ComfyUI (nodo `UNETLoader` / Load Diffusion Model) y la plataforma studio.no.dev; compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica (no es un modelo de lenguaje) o no disponible.
- Latencia y throughput: no disponibles; el autor solo indica que se probo con 8 pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Studio V1 (este) | no disponible | no disponible | sin benchmarks publicados | Krea 2 Community License | Hugging Face (nodevorg/studio-models-krea2) |
| Krea 2 Turbo (base) | no disponible | no disponible | no disponible en esta ficha | Krea 2 Community License (presumible) | Hugging Face (krea/Krea-2-Turbo) |
| Comfy-Org/Krea-2 (base) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Comfy-Org/Krea-2) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido para adultos: el modelo genera desnudez y sexo explicito cuando el prompt lo pide; el tag `not-for-all-audiences` lo confirma. No es apto para entornos sin filtrado de contenido.
- Riesgo de contenido no deseado en escenas vestidas: el autor advierte que a los ajustes recomendados dibuja cualquier parte del cuerpo que se nombre en el prompt, lo que exige prompts cuidadosos.
- Licencia restrictiva: la Krea 2 Community License incluye un umbral de ingresos para uso comercial (seccion 2.3) y una obligacion de filtrado de contenido para quien despliegue el modelo (seccion 4.2). Es imprescindible revisar el PDF de la licencia y la politica de uso aceptable de Krea antes de usarlo en produccion.
- No es un producto oficial: el repositorio no esta respaldado por Krea; el autor lo declara explicitamente.
- Sesgos conocidos: no documentados en la informacion disponible, aunque los modelos de difusion de este tipo suelen heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion visual: no cuantificado; como todo modelo generativo, puede producir anatomia incorrecta o artefactos, especialmente con prompts ambiguos.
- Idiomas y contexto: no disponibles; se desconoce el soporte multilingue de los prompts.
- Madurez del artefacto: cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- Restricciones de despliegue: requiere el text encoder `qwen3vl_4b` y el VAE del repositorio oficial Comfy-Org/Krea-2; no funciona como fichero aislado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nodevorg/studio-models-krea2
- Licencia (PDF): https://huggingface.co/nodevorg/studio-models-krea2/blob/main/LICENSE.pdf
- Aviso de cambios (NOTICE): https://huggingface.co/nodevorg/studio-models-krea2/blob/main/NOTICE
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base Comfy-Org/Krea-2: https://huggingface.co/Comfy-Org/Krea-2
- Politica de uso aceptable de Krea 2: https://www.krea.ai/krea-2-use-policy
- Plataforma del autor: https://studio.no.dev
