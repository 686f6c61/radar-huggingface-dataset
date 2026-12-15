# zuosong/Hunyuan3D-2

## Resumen

Hunyuan3D 2.0 es un sistema de síntesis 3D a gran escala desarrollado por Tencent que genera activos 3D texturizados de alta resolución a partir de una imagen de condicionamiento. El sistema se compone de dos modelos fundamentales: Hunyuan3D-DiT, un transformer de difusión basado en flujo para la generación de geometría (malla sin textura), y Hunyuan3D-Paint, un modelo de síntesis de texturas que produce mapas de textura de alta resolución para mallas generadas o creadas manualmente. Adicionalmente incluye Hunyuan3D-Delight, orientado a la eliminación de iluminación horneada en texturas.

La relevancia de este lanzamiento (enero de 2025) radica en que desacopla la generación de forma y textura en una pipeline de dos etapas, lo que aporta flexibilidad para texturizar mallas arbitrarias y supera a los principales modelos open source y closed source en métricas como CMMD, FID_CLIP, FID y CLIP-score. El repo ocupa 58,4 GB e incluye pesos en formato safetensors compatibles con la librería `hunyuan3d-2` y con `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Hunyuan3D-DiT (flow-based diffusion transformer) para forma + Hunyuan3D-Paint para textura; Hunyuan3D-Delight para eliminacion de iluminacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas de idioma de la model card) |
| Licencia | tencent-hunyuan-community (license: other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 58,4 GB |
| Pipeline | image-to-3d (tambien etiquetado text-to-3d) |
| Libreria | hunyuan3d-2 |

## Arquitectura y entrenamiento

Hunyuan3D 2.0 emplea una pipeline de generacion en dos etapas. La primera, Hunyuan3D-DiT, es un transformer de difusion basado en flujo (flow-based diffusion transformer) a gran escala que genera una malla geometrica alineada con la imagen de condicion. La segunda, Hunyuan3D-Paint, aprovecha priors geometricos y de difusion para sintetizar mapas de textura de alta resolucion y colorido sobre mallas generadas o hechas a mano. Este desacoplamiento entre forma y textura simplifica el problema de generacion y permite retexturizar activos existentes.

El sistema se complementa con Hunyuan3D-Delight, un modelo especifico para eliminar la iluminacion horneada de las texturas, y con Hunyuan3D-Studio, una plataforma de produccion que facilita la manipulacion y animacion de mallas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los detalles tecnicos completos se remiten al informe tecnico enlazado (Tencent_Hunyuan3D_2_0.pdf) y al paper arXiv 2501.12202.

## Capacidades

- Generacion de mallas 3D a partir de una imagen de condicion (image-to-3d).
- Generacion de texturas de alta resolucion para mallas generadas o creadas manualmente.
- Eliminacion de iluminacion horneada en texturas (Hunyuan3D-Delight).
- Etiquetado tambien como text-to-3d en los tags del repositorio.
- Manipulacion y animacion de mallas mediante Hunyuan3D-Studio.
- Soporte multilingue limitado a las etiquetas en y zh.
- No es un modelo de lenguaje: no dispone de tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos: a partir de un concept art o una imagen de referencia, Hunyuan3D-DiT genera la malla y Hunyuan3D-Paint la texturiza, reduciendo el tiempo de produccion de assets individuales.
- Reconstruccion de objetos para comercio electronico: generar modelos 3D texturizados de productos a partir de fotografias para vistas interactivas en tiendas online.
- Retexturizado de mallas existentes: usar Hunyuan3D-Paint sobre mallas hechas a mano para obtener mapas de textura de alta resolucion sin remodelar la geometria.
- Limpieza de texturas para pipelines de render: aplicar Hunyuan3D-Delight para eliminar iluminacion horneada antes de reiluminar en un motor de renderizado PBR.
- Generacion de assets para impresion 3D: producir mallas geometricas alineadas con una imagen de referencia para prototipado fisico.
- Creacion de contenido para realidad aumentada y virtual: generar modelos 3D ligeros y texturizados para experiencias AR/VR a partir de imagenes de producto o personajes.
- Animacion de mallas en produccion: emplear Hunyuan3D-Studio para manipular y animar los activos generados en flujos de trabajo de animacion.

## Benchmarks y rendimiento

La model card proporciona una comparativa frente a modelos open source y closed source de generacion 3D. Los nombres de los baselines aparecen anonimizados como "Top Open-source Model1", "Top Close-source Model1/2/3".

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top Open-source Model1 | 3,591 | 54,639 | 289,287 | 0,787 |
| Top Close-source Model1 | 3,600 | 55,866 | 305,922 | 0,779 |
| Top Close-source Model2 | 3,368 | 49,744 | 294,628 | 0,806 |
| Top Close-source Model3 | 3,218 | 51,574 | 295,691 | 0,799 |
| Hunyuan3D 2.0 | 3,193 | 49,165 | 282,429 | 0,809 |

Hunyuan3D 2.0 obtiene el mejor resultado en las cuatro metricas reportadas. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, desglosados por submodelo DiT o Paint).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 58,4 GB e incluye los tres submodelos (DiT, Paint y Delight), por lo que la huella en disco es considerable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card describe la instalacion via `pip install -r requirements.txt`, compilacion de `custom_rasterizer` y `differentiable_renderer` (con `compile_mesh_painter.sh` o `setup.py install` en Windows), y el uso mediante una Gradio App. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de generacion 3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card compara Hunyuan3D 2.0 con cuatro baselines anonimizados (un open source y tres closed source) en las metricas CMMD, FID_CLIP, FID y CLIP-score, con los resultados mostrados en la seccion de benchmarks. No se identifican por nombre los modelos comparables, por lo que no es posible ofrecer una comparativa nominal con alternativas concretas.

| Aspecto | Hunyuan3D 2.0 | Baselines (anonimizados) |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no aplica | no aplica |
| CMMD (↓) | 3,193 | 3,218 - 3,600 |
| FID_CLIP (↓) | 49,165 | 49,744 - 55,866 |
| FID (↓) | 282,429 | 289,287 - 305,922 |
| CLIP-score (↑) | 0,809 | 0,779 - 0,806 |
| Licencia | tencent-hunyuan-community | no disponible |
| Disponibilidad | Hugging Face (tencent/Hunyuan3D-2) | no disponible |

## Limitaciones y advertencias

- La licencia es `tencent-hunyuan-community` (license: other), con restricciones especificas que deben revisarse en el LICENSE.txt antes de cualquier uso comercial.
- La model card incluye la etiqueta `extra_gated_eu_disallowed: true`, lo que indica restricciones de acceso para usuarios de la Union Europea.
- Al ser un modelo de generacion 3D, no dispone de las capacidades de un LLM (razonamiento textual, tool calling, agentes); no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de alucinacion geometrica: como modelo generativo, puede producir geometrias o texturas que no se correspondan fielmente con la imagen de condicion, especialmente en condiciones ambiguas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: las etiquetas de idioma son en y zh; no se detalla el soporte para prompts en otros idiomas.
- El repositorio corresponde a un mirror de usuario (`zuosong/Hunyuan3D-2`) con 0 descargas y 0 likes; el repositorio oficial es `tencent/Hunyuan3D-2`.
- La instalacion requiere compilar componentes nativos (`custom_rasterizer`, `differentiable_renderer`), lo que anade complejidad al despliegue en produccion.

## Enlaces

- Repositorio Hugging Face (mirror): https://huggingface.co/zuosong/Hunyuan3D-2
- Repositorio Hugging Face oficial: https://huggingface.co/tencent/Hunyuan3D-2
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
- Paper (arXiv 2501.12202): https://huggingface.co/papers/2501.12202
- Paper (arXiv 2411.02293): https://arxiv.org/abs/2411.02293
- Repositorio GitHub: https://github.com/Tencent/Hunyuan3D-2
- Informe tecnico (PDF): https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- Pagina del producto: https://3d.hunyuan.tencent.com
- Pagina de modelos 3D: https://3d-models.hunyuan.tencent.com/
- Discord: https://discord.gg/GuaWYwzKbX
