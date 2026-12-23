# Skmma/my-qwen-image

## Resumen

`Skmma/my-qwen-image` es una variante cuantizada a 4 bits en formato FP4 del modelo de generación de imágenes Qwen-Image de Alibaba Qwen, publicada por el usuario Skmma (cuantización atribuida a AlekseyCalvin). El objetivo es reducir el coste de memoria del componente DiT (Diffusion Transformer) para que pueda ejecutarse en hardware de consumo, manteniendo las capacidades de generación texto-a-imagen e imagen-a-imagen del modelo original. La cuantización se realizó con el toolkit Bits&Bytes a partir de los pesos BF16 del modelo base publicado en agosto de 2025.

Además de la cuantización del DiT, el repositorio sustituye el codificador de condicionamiento original por un finetune "abliterated" (sin censura) de Qwen2.5-VL 7B Instruct, el codificador de prompts, instrucciones e imágenes de entrada de Qwen-Image. El resultado es un pipeline de difusión que combina un DiT FP4 ligero con un codificador visión-lenguaje de 7B parámetros descensurado.

El modelo se distribuye en formato Diffusers con pesos safetensors, licencia Apache 2.0, y soporta inglés y chino. El repositorio ocupa 27,4 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) cuantizado a FP4, con codificador de condicionamiento Qwen2.5-VL 7B Instruct (variante abliterated) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere tamaño a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 (4-bit) en el DiT; el codificador Qwen2.5-VL 7B se distribuye en su formato de instruct |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Diffusers, pipeline `QwenImagePipeline`) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer (DiT) que genera imágenes a partir de ruido, condicionado por representaciones textuales y visuales producidas por un codificador Qwen2.5-VL 7B Instruct. La cuantización a FP4 se aplicó exclusivamente al DiT mediante el toolkit Bits&Bytes, partiendo de los pesos BF16 del modelo base Qwen-Image liberados el 8 de abril de 2025, sin mezclas ni modificaciones adicionales en ese componente. Para la inferencia es necesario instalar `bitsandbytes`.

El codificador de condicionamiento es un finetune "abliterated" de Qwen2.5-VL 7B Instruct, concretamente el modelo `Qwen2.5-VL-7B-Abliterated-Caption-it` de Prithiv Sakthi (prithivMLmods), que elimina los mecanismos de rechazo del modelo original. Este codificador procesa prompts, instrucciones, imágenes de entrada y controles, y actúa además como un VLM independiente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con soporte de prompts en inglés y chino.
- Edición de imágenes imagen-a-imagen (image-to-image) y edición guiada por instrucciones o controles.
- Generación con relaciones de aspecto configurables (1:1, 16:9, 9:16, 4:3, 3:4) y resoluciones que van de 928 a 1664 píxeles por lado.
- Renderizado de texto dentro de la imagen, incluyendo texto en chino y símbolos matemáticos, según los ejemplos de la model card.
- Control mediante prompt negativo y escala de guiado (`true_cfg_scale`).
- El codificador Qwen2.5-VL 7B abliterated puede usarse como VLM independiente para tareas de visión-lenguaje, aunque no es el propósito principal del repositorio.
- No se indica soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Generación de ilustraciones y material gráfico para marketing: el pipeline permite producir imágenes en múltiples relaciones de aspecto con prompts detallados y control de estilo mediante prompt negativo, útil para prototipado rápido de creatividades.
- Edición de imágenes existentes: la modalidad image-to-image permite modificar fotografías o diseños aportando una imagen de entrada y una instrucción textual, adecuada para retoque conceptual o variaciones de producto.
- Creación de carteles y banners con texto integrado: los ejemplos de la model card muestran renderizado de texto en inglés y chino dentro de la escena, lo que sirve para carteles, menús o señalética.
- Prototipado de interfaces y conceptos visuales en estudios de diseño: la cuantización FP4 reduce el requisito de VRAM, permitiendo iterar en estaciones de trabajo con GPU de consumo.
- Generación de assets para videojuegos o narrativa visual: las relaciones de aspecto predefinidas cubren formatos habituales de pantalla y móvil, lo que facilita la producción de fondos y sprites conceptuales.
- Experimentación académica con modelos de difusión cuantizados: el repositorio sirve como referencia para estudiar el impacto de FP4 en la calidad de generación y para comparar con el modelo base BF16.
- Investigación sobre modelos descensurados: al emplear un codificador abliterated, es útil para estudiar cómo afecta la eliminación de rechazos a la fidelidad del condicionamiento en prompts sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 27,4 GB, aunque el tamaño en disco no equivale directamente a la VRAM necesaria en inferencia. La cuantización FP4 del DiT reduce el requisito respecto al modelo base BF16, pero el codificador Qwen2.5-VL 7B añade carga adicional.
- GPU recomendadas: no se especifican. Por el diseño (cuantización FP4 para hardware de consumo) se orienta a GPU consumer de gama alta, aunque no hay datos confirmados.
- Cabe en GPU consumer: el objetivo declarado de la cuantización es hacer el modelo accesible a hardware de consumo de gama baja, pero no se indica qué modelos concretos lo soportan.
- Opciones de despliegue: Diffusers 0.35.0.dev0+ y Transformers, con `bitsandbytes` instalado obligatoriamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de este tipo.
- Latencia y throughput: no disponibles. El ejemplo usa 50 pasos de inferencia y `true_cfg_scale=4.0`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Skmma/my-qwen-image | DiT FP4 + codificador Qwen2.5-VL 7B abliterated | FP4 (4-bit) | en, zh | Apache 2.0 | Variante cuantizada y descensurada de Qwen-Image |
| Qwen/Qwen-Image | DiT BF16 + codificador Qwen2.5-VL 7B | BF16 | en, zh | Apache 2.0 | Modelo base original, mayor requisito de memoria |
| AlekseyCalvin/QwenImage_fp4_diffusers | DiT FP4 | FP4 (4-bit) | en, zh | Apache 2.0 | Cuantización FP4 sin el codificador abliterated, referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el pipeline de ejemplo presenta problemas y que se actualizará cuando se confirme una alternativa fiable; el código de ejemplo puede no funcionar tal cual.
- El codificador abliterated elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que el Qwen-Image original rechazaría; esto implica riesgos legales y de contenido en producción.
- El modelo solo soporta inglés y chino; no hay evidencia de buen rendimiento en castellano.
- La cuantización FP4 puede degradar la fidelidad de generación respecto al modelo base BF16; no se han publicado métricas que cuantifiquen esa pérdida.
- La model card incluye un aviso sobre un falso positivo de ClamAV (`Pickle.Malware.SysAccess.sys.STACK_GLOBAL.UNOFFICIAL`) al analizar shards safetensors; el autor afirma que no hay checkpoints pickle, pero conviene verificar los pesos antes de usarlos en entornos sensibles.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el componente abliterated puede arrastrar restricciones propias de su modelo de origen que no se detallan.
- No hay información sobre sesgos, tasas de alucinación visual ni límites de longitud de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Skmma/my-qwen-image
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image
- Informe técnico de Qwen-Image: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog de Qwen-Image: https://qwenlm.github.io/blog/qwen-image/
- Qwen Chat: https://chat.qwen.ai/
- Codificador abliterated: https://huggingface.co/prithivMLmods/Qwen2.5-VL-7B-Abliterated-Caption-it/tree/main
- Perfil del autor del codificador: https://huggingface.co/prithivMLmods
- Repositorio GitHub del autor del codificador: https://github.com/prithivsakthiur
- Cuantización FP4 referenciada: https://huggingface.co/AlekseyCalvin/QwenImage_fp4_diffusers
