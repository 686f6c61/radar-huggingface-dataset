# WLuLi/AlphaAnything

## Resumen

AlphaAnything es una coleccion de adaptadores preentrenados que extienden generadores de imagen RGB preexistentes (FLUX.2 Klein y Qwen-Image) para producir imagenes con canal alfa, es decir, salida RGBA con transparencia real. Lo desarrolla el autor independiente WLuLi y se publica como un conjunto de checkpoints tipo LoRA sobre el transformer mas una rama decodificadora de alfa independiente. El modelo resuelve el problema de generar recortes con transparencia limpia sin recurrir a postprocesado de segmentacion, manteniendo la calidad del generador base.

El repositorio incluye cuatro checkpoints: dos para FLUX.2 Klein 9B (texto a RGBA e imagen a RGBA) y dos para Qwen-Image-2512 y Qwen-Image-Edit-2511 (texto a RGBA e imagen a RGBA). Cada directorio contiene un LoRA de transformer (`pytorch_lora_weights.safetensors`) y un decodificador de alfa (`alpha_decoder.safetensors`) que deben cargarse conjuntamente mediante el repositorio oficial de codigo; cargar solo el LoRA en Diffusers produce RGB sin alfa.

La relevancia actual reside en que la generacion de capas transparentes es una necesidad creciente en pipelines de diseno grafico, composicion por capas y edicion de imagen, y estos adaptadores la habilitan sobre bases de 9B y Qwen-Image sin reentrenar el generador completo. El tamano del repositorio es de 2,8 GB y la licencia es mixta: no comercial para los adaptadores FLUX y Apache-2.0 para los de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (FLUX.2 Klein 9B / Qwen-Image) mas rama decodificadora de alfa |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base FLUX.2 Klein es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta: FLUX Non-Commercial para adaptadores FLUX; Apache-2.0 para adaptadores Qwen |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, `alpha_decoder.safetensors`) |

## Arquitectura y entrenamiento

AlphaAnything no es un modelo generativo completo, sino un conjunto de adaptadores que se acoplan a generadores de difusion preentrenados. Cada checkpoint combina un LoRA aplicado al transformer del modelo base con una rama decodificadora de alfa separada que produce el canal de transparencia a partir de las representaciones internas. Los adaptadores FLUX.2 Klein se entrenaron sobre `FLUX.2-klein-base-9B` y pueden cargarse tambien sobre la variante destilada de 4 pasos `FLUX.2-klein-9B` para inferencia rapida.

La revision `main` incluye adaptadores imagen-a-RGBA reentrenados con pares sinteticos de extraccion de fondo (aproximadamente el 5% de los pares de entrenamiento, construidos componiendo superposiciones de `PrismLayersPro` sobre fondos limpios generados por un modelo texto-a-imagen), lo que permite extraer tanto la capa de fondo como el primer plano. Los checkpoints originales del paper, entrenados solo sobre el split publicado de `WLuLi/AlphaAnything_Data`, se conservan bajo la etiqueta `paper`. No se detalla en la informacion disponible el numero total de tokens o pares de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion texto a RGBA: produce imagenes con canal alfa real a partir de una descripcion textual.
- Conversion imagen a RGBA: extrae primer plano y, en la revision actual, tambien capa de fondo limpia.
- Composicion con transparencia: salida directamente usable en pipelines de capas sin segmentacion posterior.
- Inferencia rapida en 4 pasos sobre la variante destilada de FLUX.2 Klein 9B.
- Compatibilidad con dos familias de base (FLUX.2 Klein y Qwen-Image), con licencias distintas.
- Soporte de control de semilla para reproducibilidad.
- No se documentan capacidades de tool calling, agentes ni multilingues, por tratarse de un modelo de imagen.

## Casos de uso

- Diseno grafico por capas: generar elementos con transparencia (cristales, humo, pelo, ramas) listos para componer en Photoshop o Figma sin recorte manual.
- Creacion de assets para videojuegos: producir sprites y elementos de interfaz con alfa limpio usando el checkpoint Qwen bajo Apache-2.0 para uso comercial.
- Extraccion de fondos en catalogo de producto: el adaptador imagen-a-RGBA separa primer plano y fondo, util para normalizar fotografia de e-commerce.
- Composicion publicitaria: generar sujetos aislados sobre transparencia para montarlos despues sobre plantillas de marca.
- Previsualizacion rapida en produccion: la variante de 4 pasos de FLUX.2 Klein permite iterar bocetos con alfa en segundos.
- Automatizacion de pipelines de edicion: integrar el adaptador Qwen-Image-Edit para retocar una imagen existente y devolver el resultado con canal alfa.
- Generacion de overlays para edicion de video: crear capas con transparencia para composicion en postproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al operar sobre bases de 9B (FLUX.2 Klein) se requiere VRAM comparable a la del modelo base, tipicamente por encima de 16-24 GB en precision completa.
- GPU recomendadas: A100 o H100 para lotes y resoluciones altas; RTX 4090 viable para inferencia individual del base de 9B.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y GPUs con 24 GB o mas, sujeto a la cuantizacion del modelo base (no confirmado en la informacion).
- Despliegue: repositorio oficial `WLuLi/AlphaAnything` sobre Diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son motores de texto).
- Latencia y throughput: no disponibles; la variante destilada de 4 pasos reduce los pasos de difusion de forma sustancial frente al base.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Salida alfa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaAnything (FLUX.2 Klein) | LoRA + decodificador alfa | FLUX.2 Klein 9B | Si | No comercial | Hugging Face |
| AlphaAnything (Qwen-Image) | LoRA + decodificador alfa | Qwen-Image-2512 / Edit-2511 | Si | Apache-2.0 | Hugging Face |
| FLUX.2 Klein base | Generador de difusion | - | No | No comercial | Hugging Face |
| Qwen-Image-2512 | Generador de difusion | - | No | Apache-2.0 | Hugging Face |

La ventaja diferencial frente a los modelos base es la salida RGBA nativa; frente a soluciones de segmentacion posterior, evita el paso separado de recorte. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores FLUX.2 Klein estan sujetos a licencia no comercial; el uso comercial requiere los adaptadores Qwen (Apache-2.0) y verificar los terminos del modelo base correspondiente.
- Cargar solo el LoRA en Diffusers no decodifica el canal alfa; es obligatorio usar el repositorio oficial con el decodificador.
- Los checkpoints de la revision `main` difieren de los del paper; para reproducibilidad hay que usar la etiqueta `paper`.
- Riesgo de artefactos en bordes y halos en el canal alfa, no cuantificado en la informacion disponible.
- No se documentan sesgos, cobertura idiomatica ni limitaciones de resolucion.
- El modelo base se carga por separado y sus terminos de acceso y licencia aplican de forma independiente.
- No apto para tareas de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/WLuLi/AlphaAnything
- Paper: https://arxiv.org/abs/2610.32413
- Proyecto: https://wluli.github.io/AlphaAnything/
- Codigo: https://github.com/WLuLi/AlphaAnything
- Dataset: https://huggingface.co/datasets/WLuLi/AlphaAnything_Data
- Base FLUX.2 Klein Base 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Base FLUX.2 Klein 9B (4-step): https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Base Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Licencia FLUX Non-Commercial: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B/blob/main/LICENSE.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
