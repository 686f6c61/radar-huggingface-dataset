# S3ckn11g0r/CROWN-MOSS-Image-Douyin-Babe-OOTD

## Resumen

CROWN-MOSS-Image-Douyin-Babe-OOTD es un LoRA de estilo y estética fotorrealista para el modelo de generación de imágenes MOSS-Image-SFT, desarrollado por el creador independiente NineCrowns (S3ckn11g0r). El adaptador se ha entrenado para reproducir el aspecto de retratos y fotografías de moda OOTD (outfit of the day) propios de influencers de belleza de Douyin: rostro de perfil esteasiático, piel de porcelana cálida con microtextura, ojos con brillo natural y labios hidratados.

El LoRA se entrenó a resolución nativa de 1024×1536 sobre un conjunto de 355 imágenes de alta resolución deduplicadas mediante dHash perceptual y limpiadas manualmente, divididas en dos subconjuntos (primeros planos de rostro y planos medios/tres cuartos de cuerpo completo). El entrenamiento se realizó en un clúster de 8×NVIDIA B200 con Rank 64 y Alpha 64, y los pesos se distribuyen en formato safetensors con claves de proyección Q/K/V separadas para ser compatibles directamente con los cargadores de LoRA de ComfyUI.

Su relevancia actual es acotada: se trata de un adaptador de nicho, sin descargas ni valoraciones en el momento de la ficha, orientado a creadores que ya trabajan con la familia MOSS-Image y buscan un estilo fotográfico muy concreto de inspiración Douyin. No es un modelo base ni una herramienta generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image-SFT, con claves proj.{q,k,v} separadas |
| Parametros totales | 283,59 MB en pesos (adaptador); el modelo base no se detalla |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto-a-imagen) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se recomienda en bf16 |
| Idiomas soportados | no disponibles (prompts en inglés y chino en la documentación) |
| Licencia | bespoke-lora-license (licencia personalizada, enlace a perfil de Civitai) |
| Formato de pesos | safetensors (CROWN_MOSS_Image_Douyin_Babe_Edgy_OOTD_V1_r64.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 64 aplicado sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT, un modelo de texto-a-imagen. Según la model card, los pesos emplean claves de proyección Q, K y V separadas (formato nativo de ComfyUI para MOSS-Image), lo que permite cargarlo directamente en los nodos de LoRA de ComfyUI sin conversión previa.

El entrenamiento se realizó a resolución nativa 1024×1536 en un clúster de 8×NVIDIA B200. El conjunto de datos consta de 355 imágenes de alta resolución sin marca de agua, deduplicadas con hash perceptual dHash y revisadas manualmente, organizadas en dos subconjuntos: retratos de primer plano de rostro (trigger `crown_babe_face`) y planos medios o de tres cuartos con conjuntos completos (trigger `crown_babe_ootd`). No se especifican el número de pasos, la tasa de aprendizaje ni la composición exacta del dataset más allá de esa descripción.

## Capacidades

- Generación de retratos fotorrealistas de inspiración Douyin: rostro de perfil esteasiático, piel de porcelana cálida con microtextura, ojos con catchlights y labios con brillo natural.
- Generación de fotografías de moda OOTD en plano medio y tres cuartos, manteniendo coherencia facial y de tono de piel con los primeros planos.
- Renderizado de manos con cinco dedos y texturas de tejido (punto, seda, terciopelo) según la model card.
- Fondos con profundidad de campo nítida en los planos de cuerpo completo.
- Control mediante tres palabras de activación: `crown_douyin_babe` (general), `crown_babe_face` (primeros planos) y `crown_babe_ootd` (planos de cuerpo).
- Compatibilidad nativa con ComfyUI mediante claves Q/K/V separadas.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes, visión ni audio: es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Creación de retratos de perfil para marcas de cosmética o cuidado de la piel: el LoRA reproduce de forma consistente textura de piel, brillo labial y ojos, lo que permite generar variaciones de una misma estética facial para campañas.
- Generación de lookbooks OOTD para comercio electrónico de moda: con los triggers `crown_babe_ootd` se obtienen planos de tres cuartos con prendas y texturas de tejido detalladas, útiles para catálogos o publicaciones en redes.
- Producción de contenido para redes sociales en estilo Douyin: el adaptador está entrenado específicamente sobre ese lenguaje visual, por lo que reduce el número de iteraciones necesarias para alcanzar el aspecto deseado.
- Ilustración de moodboards de moda: combinando `crown_babe_face` y `crown_babe_ootd` se pueden generar paneles coherentes de una misma modelo ficticia en distintos encuadres.
- Prototipado rápido de conceptos de campaña: al cargarse como LoRA sobre MOSS-Image-SFT en ComfyUI, se puede alternar su peso (0,85–0,95 recomendado) para mezclar el estilo con otras estéticas.
- Generación de avatares y personajes consistentes para proyectos creativos: los dos subconjuntos permiten mantener una misma identidad facial entre planos cerrados y abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 283,59 MB en disco, por lo que el requisito real de VRAM viene determinado por el modelo base MOSS-Image-SFT, no por el adaptador.
- La model card recomienda cargar el modelo base en bf16 (`moss_image_sft_bf16.safetensors`), junto con el codificador de texto `qwen3.5_9b_bf16.safetensors` y el VAE `flux2-vae.safetensors`; no se indica la VRAM mínima necesaria para esa combinación.
- El entrenamiento se realizó en 8×NVIDIA B200, pero no se especifican requisitos de inferencia para GPUs concretas (A100, H100, RTX 4090, etc.).
- No se indica si el modelo base cabe en GPU de consumo; el tamaño del adaptador por sí solo no es indicativo.
- Despliegue: la model card menciona ComfyUI como entorno principal y ofrece flujos en la nube a través de RunningHub (versiones .ai y .cn).
- Latencia y throughput: no disponibles. Los parámetros de inferencia recomendados son 1024×1536, 28–30 pasos, shift 5.0 y CFG 3.5, con peso de LoRA entre 0,85 y 0,95.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CROWN-MOSS-Image-Douyin-Babe-OOTD | LoRA sobre MOSS-Image-SFT | 283,59 MB (adaptador) | no aplica | bespoke-lora-license | Hugging Face, RunningHub, Civitai |
| Otros LoRA de estilo para MOSS-Image | LoRA | no disponible | no aplica | variable | no disponible |
| LoRA de retrato fotorrealista para SDXL/Flux | LoRA | no disponible | no aplica | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la categoría y al formato.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está entrenado sobre un conjunto muy específico de retratos de influencers de Douyin, por lo que reproduce un canon estético concreto (rostro V-line, piel clara) y puede generar resultados poco diversos fuera de ese estilo.
- Riesgo de alucinación: como todo modelo de texto-a-imagen, puede producir anatomía incorrecta (manos, dedos) o artefactos en fondos y tejidos, aunque la model card afirma que se han cuidado las manos de cinco dedos.
- Limitaciones de idioma: no se especifican idiomas soportados; la documentación usa prompts en inglés y chino, y no hay garantía de buen rendimiento con prompts en castellano.
- Restricciones de licencia: la licencia es una "bespoke-lora-license" personalizada con enlace al perfil de Civitai del autor; no se detallan los términos de uso comercial, por lo que deben consultarse antes de utilizarlo en producción.
- Caveats para producción: el adaptador depende del modelo base MOSS-Image-SFT y de sus componentes (codificador de texto Qwen 3.5 9B y VAE de Flux 2); no es autónomo. Además, el repositorio no registra descargas ni valoraciones, lo que reduce la evidencia de validación por la comunidad.
- La model card incluye enlaces promocionales a servicios de terceros (RunningHub, h3xron.xyz) que no forman parte del modelo y deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/S3ckn11g0r/CROWN-MOSS-Image-Douyin-Babe-OOTD
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Civitai: https://civitai.com/models/3045476
- Perfil del autor en Civitai: https://civitai.com/user/NineCrowns
- RunningHub Global (modelo): https://www.runninghub.ai/model/public/2120440527274643458
- RunningHub Global (workflow ComfyUI): https://www.runninghub.ai/workflow/2120530105173188610
- RunningHub Global (webapp): https://www.runninghub.ai/ai-detail/2120530166250643457
- RunningHub China (modelo): https://www.runninghub.cn/model/public/2120453362570326018
- RunningHub China (workflow): https://www.runninghub.cn/workflow/2120527751521325058
- RunningHub China (webapp): https://www.runninghub.cn/ai-detail/2120527839501045762
- Enlace promocional de terceros citado en la model card: https://h3xron.xyz
