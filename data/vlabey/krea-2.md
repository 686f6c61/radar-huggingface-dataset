# Vlabey/Krea-2

## Resumen

Krea 2 es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por Krea, distribuido en dos variantes: Krea-2-Raw, orientada a maxima calidad y personalizacion, y Krea-2-Turbo, optimizada para inferencia rapida con menos pasos de muestreo. El repositorio Vlabey/Krea-2 es un reempaquetado no oficial de los pesos en archivos unicos (diffusion-single-file) preparados para su uso directo en ComfyUI, con cuantizaciones bf16, fp8, int8, mxfp8 y nvfp4.

El modelo emplea un text encoder basado en Qwen3-VL de 4B parametros y un VAE tomado de Qwen-Image, lo que sugiere una arquitectura de difusion moderna con condicionamiento textual de ultima generacion. Su relevancia actual radica en que ofrece una alternativa abierta en el ecosistema ComfyUI con un conjunto amplio de LoRAs de estilo oficiales (darkbrush, dotmatrix, retroanime, softwatercolor, etc.) y flujos de trabajo listos para usar.

El tamano total del repositorio es de 164,3 GB, lo que refleja la inclusion de multiples variantes de pesos y LoRAs. La licencia es la Krea 2 Community License, por lo que su uso comercial esta sujeto a los terminos de dicho documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (single-file para ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8, fp8_scaled, int8_convrot, mxfp8, nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (archivos unicos de difusion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo de difusion (tipo de backbone, numero de parametros, mecanismo de atencion o si emplea rectified flow, DDPM o similar). La model card del reempaquetado no incluye datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

Los unicos datos tecnicos verificables son los componentes auxiliares que acompanan al modelo: un text encoder Qwen3-VL de 4B parametros (disponible en bf16 y fp8_scaled) y un VAE identificado como qwen_image_vae. La existencia de variantes Raw y Turbo sugiere que Turbo ha sido destilada o ajustada para reducir el numero de pasos de muestreo, pero no se especifica el metodo exacto de destilacion.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Variante Turbo optimizada para inferencia con menos pasos.
- Variante Raw orientada a calidad maxima y personalizacion.
- Soporte de LoRAs de estilo con trigger words especificas: darkbrush, dotmatrix, kidsdrawing, neondrip, rainywindow, retroanime, softwatercolor, sunsetblur y vintagetarot.
- Workflow de referencia de estilo por imagen (image style reference) con la variante int8.
- Integracion nativa con ComfyUI mediante archivos single-file.
- Cuantizaciones multiples para adaptarse a distintos niveles de VRAM.
- No se documentan capacidades de vision, audio, tool calling ni agentes (es un modelo puramente de generacion de imagen).

## Casos de uso

- Generacion de ilustraciones para redes sociales y contenido editorial: con la variante Turbo y cuantizacion fp8 se pueden producir imagenes en pocos pasos, adecuado para flujos de produccion donde prima la velocidad.
- Creacion de estilos artisticos consistentes: los LoRAs oficiales con trigger words permiten aplicar estilos como acuarela art deco o anime retro de forma reproducible en una serie de imagenes.
- Prototipado de conceptos visuales en diseno de producto: la variante Raw en bf16 ofrece maxima fidelidad para iterar sobre ideas antes de pasar a render final.
- Referencia de estilo a partir de una imagen existente: el workflow int8 de image style reference permite transferir la estetica de una imagen de referencia a nuevas generaciones.
- Generacion de assets para videojuegos o animacion: los LoRAs de estilos concretos (dotmatrix, kidsdrawing, neondrip) facilitan la produccion de sprites y fondos con coherencia estetica.
- Despliegue en entornos con VRAM limitada: las cuantizaciones int8_convrot, mxfp8 y nvfp4 permiten ejecutar el modelo en GPUs de consumo, algo inviable con los pesos bf16 completos.
- Automatizacion de pipelines creativos en ComfyUI: los archivos single-file y los workflows oficiales simplifican la integracion en cadenas de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 164,3 GB, pero incluye multiples variantes y LoRAs; el peso de una sola variante en bf16 no se detalla.
- GPU recomendadas: no disponible. La presencia de cuantizaciones nvfp4 y mxfp8 sugiere soporte para GPUs Blackwell y arquitecturas recientes con formatos de punto flotante de baja precision.
- Compatibilidad con GPU de consumo: probable con las variantes int8_convrot, fp8_scaled y nvfp4, pero no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI (soporte nativo mediante archivos single-file en las carpetas diffusion_models, loras, text_encoders y vae). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparativa cuantitativa fiable con modelos como FLUX, SDXL o Qwen-Image. La informacion disponible solo permite senalar que Krea 2 comparte componentes con el ecosistema Qwen-Image (VAE qwen_image_vae) y emplea Qwen3-VL 4B como text encoder, lo que lo situa en la misma familia tecnologica que otros modelos de difusion recientes con condicionamiento textual basado en LLM. No se han encontrado datos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: Vlabey/Krea-2 es un reempaquetado de terceros, no el repositorio original de Krea; conviene verificar la integridad de los pesos frente a krea/Krea-2-Raw y krea/Krea-2-Turbo.
- Licencia restrictiva: la krea-2-community-license puede imponer condiciones al uso comercial; es necesario revisar el PDF enlazado antes de desplegar en produccion.
- Sin datos de entrenamiento publicados: no se conoce la composicion del dataset ni los posibles sesgos heredados.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente en prompts complejos o con muchos objetos.
- Idiomas soportados no documentados: el comportamiento con prompts en castellano no esta verificado.
- Sin benchmarks publicados: no es posible comparar su calidad objetivamente con alternativas.
- Tamano del repositorio muy elevado (164,3 GB): requiere espacio en disco considerable y descarga larga.
- Las cuantizaciones de baja precision (int8, nvfp4) pueden degradar la calidad respecto a bf16; no se documenta el impacto.
- No se especifican requisitos minimos de VRAM ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vlabey/Krea-2
- Modelo base Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- LoRA darkbrush: https://huggingface.co/krea/Krea-2-LoRA-darkbrush
- LoRA dotmatrix: https://huggingface.co/krea/Krea-2-LoRA-dotmatrix
- LoRA kidsdrawing: https://huggingface.co/krea/Krea-2-LoRA-kidsdrawing
- LoRA neondrip: https://huggingface.co/krea/Krea-2-LoRA-neondrip
- LoRA rainywindow: https://huggingface.co/krea/Krea-2-LoRA-rainywindow
- LoRA retroanime: https://huggingface.co/krea/Krea-2-LoRA-retroanime
- LoRA softwatercolor: https://huggingface.co/krea/Krea-2-LoRA-softwatercolor
- LoRA sunsetblur: https://huggingface.co/krea/Krea-2-LoRA-sunsetblur
- LoRA vintagetarot: https://huggingface.co/krea/Krea-2-LoRA-vintagetarot
- Style reference LoRA: https://huggingface.co/ostris/krea2_turbo_style_reference
- Workflow text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_t2i.json
- Workflow image style reference: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_int8_image_style_reference.json
- Workflow int8 text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_t2i_int8.json
