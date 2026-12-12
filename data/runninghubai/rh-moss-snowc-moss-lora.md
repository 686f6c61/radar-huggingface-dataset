# RunningHubAI/rh-moss-snowc-moss-lora

## Resumen

`rh-moss-snowc-moss-lora` es un adaptador LoRA para generación de imágenes, no un modelo de lenguaje. Lo publica la cuenta RunningHubAI en representación del autor "十二雪" y está entrenado sobre el modelo base `openmoss/MOSS-Image-SFT` (referenciado en la model card como "moss-image"). El adaptador aplica un estilo visual concreto —alta saturación, colores neón, motivos de recreativa y pixel art, y composiciones de chicas anime— sobre el modelo de difusión subyacente.

El entrenamiento se realizó en la plataforma RunningHub con un conjunto muy reducido de 40 imágenes, rango LoRA 16 y 8000 pasos; la versión publicada corresponde al checkpoint `c1-st8000`. El único fichero de pesos es un safetensors de 74 MiB, lo que confirma que se trata exclusivamente del delta LoRA y no de un modelo completo.

Su relevancia es limitada y muy específica: sirve para quien quiera reproducir un estilo visual concreto dentro de ComfyUI o RunningHub usando MOSS-Image-SFT como base. No aporta capacidades de razonamiento, código ni texto; cualquier evaluación debe hacerse en términos de fidelidad estilística, no de benchmarks de NLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión de imágenes (base: MOSS-Image-SFT) |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base no se detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (los prompts dependen del modelo base) |
| Licencia | Apache-2.0 según el repositorio de origen en ModelScope; la model card de Hugging Face remite a la licencia del proyecto original |
| Formato de pesos | safetensors (`moss-snowC_c1-st8000.safetensors`, 74 MiB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 entrenado sobre `openmoss/MOSS-Image-SFT`, un modelo de difusión para generación de imágenes. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de UNet, DiT u otra), el número de parámetros ni la longitud de los prompts que admite.

Los datos de entrenamiento consisten en 40 imágenes, con 8000 pasos de entrenamiento y guardado en el checkpoint `c1-st8000`. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un LoRA de estilo. La model card indica explícitamente que no se ha definido palabra de activación (trigger word), por lo que el estilo se induce mediante la descripción textual del prompt. Las previsualizaciones de entrenamiento publicadas en ModelScope muestran alta saturación, elementos de recreativa y pixel art, y composiciones de personajes anime; la imagen de portada procede de esas previsualizaciones y no de una prueba real en RunningHub.

## Capacidades

- Generación de imágenes con un estilo visual concreto (neón, alta saturación, estética arcade/pixel, personajes anime) al aplicarse sobre MOSS-Image-SFT.
- Modulación de estilo mediante prompt textual, sin palabra de activación dedicada.
- Integración en flujos de ComfyUI como nodo LoRA sobre el modelo base.
- Ejecución en la plataforma RunningHub y a través de su API.
- No ofrece generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multimodales de audio o vídeo.
- El multilingüismo de los prompts queda supeditado al tokenizador de texto del modelo base, no documentado aquí.

## Casos de uso

- Ilustración de estilo anime neón: aplicar el LoRA sobre MOSS-Image-SFT en ComfyUI para generar personajes con paleta saturada y motivos de recreativa, útil en portadas de contenido musical o de videojuegos indie.
- Prototipado de arte conceptual para videojuegos arcade: generar variaciones rápidas de personajes y escenarios con estética pixel/neón antes de encargar arte final.
- Creación de assets para redes sociales: producir imágenes con una identidad visual coherente y llamativa para publicaciones periódicas.
- Exploración de estilos en pipelines de difusión: usar el adaptador como capa de estilo combinable con otros LoRA (si el flujo de ComfyUI lo permite) para estudiar mezclas de estética.
- Pruebas de integración con la API de RunningHub: validar flujos automatizados de generación de imágenes con un LoRA de bajo peso (74 MiB) antes de escalar a adaptadores mayores.
- Docencia y demostraciones sobre LoRA: ilustrar cómo un conjunto de 40 imágenes y 8000 pasos produce un sesgo estilístico detectable, útil en talleres de fine-tuning de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un LoRA de estilo para generación de imágenes, no aplican métricas tipo MMLU, HumanEval o GSM8K, y no se han facilitado evaluaciones de fidelidad estilística, FID ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende íntegramente del modelo base MOSS-Image-SFT, cuyos requisitos no se documentan en la información disponible; el LoRA añade solo 74 MiB de pesos.
- GPU recomendadas: no disponible para el modelo base; en la práctica, los modelos de difusión de imagen suelen requerir GPUs con al menos 8-16 GB de VRAM, pero este dato no está confirmado para MOSS-Image-SFT.
- ¿Cabe en GPU de consumo? No confirmado; el adaptador en sí es trivial en tamaño, pero el modelo base condiciona el requisito.
- Opciones de despliegue: ComfyUI (soporte nativo de LoRA), plataforma RunningHub y su API. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño del adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-moss-snowc-moss-lora | LoRA de estilo (imagen) | MOSS-Image-SFT | 74 MiB | Apache-2.0 (según origen) | Hugging Face, RunningHub |
| LoRA de estilo para SDXL (genéricos) | LoRA de estilo (imagen) | Stable Diffusion XL | ~50-200 MiB típico | Variable (a menudo CreativeML o similar) | Hugging Face, Civitai |
| LoRA de estilo para FLUX.1 | LoRA de estilo (imagen) | FLUX.1 dev/schnell | ~100-300 MiB típico | Variable, condicionada por la base | Hugging Face |

No se dispone de datos cuantitativos para comparar rendimiento estilístico con estas alternativas; la comparación se limita a tipo de artefacto, base y licencia.

## Limitaciones y advertencias

- Entrenado con solo 40 imágenes: riesgo alto de sobreajuste y de reproducir motivos o composiciones de las imágenes de entrenamiento.
- Sin palabra de activación: el control del estilo depende del prompt, lo que puede producir activaciones inconsistentes o contaminación de estilo no deseada.
- La imagen de portada proviene de las previsualizaciones de entrenamiento, no de pruebas reales en RunningHub; el resultado práctico puede diferir.
- La licencia se declara Apache-2.0 en el repositorio de ModelScope, pero la model card de Hugging Face remite a la licencia del proyecto original; conviene verificar antes de uso comercial.
- No se documentan sesgos, idiomas de prompt ni restricciones de contenido; al ser un LoRA de personajes anime, pueden aparecer sesgos estéticos y de representación.
- Riesgo de alucinación visual (artefactos, anatomía incorrecta) heredado del modelo base, no evaluado aquí.
- Dependencia total del modelo base MOSS-Image-SFT: sin él, el adaptador no es utilizable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-moss-snowc-moss-lora
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/2124171337966116866
- Página del autor: https://www.runninghub.cn/user-center/2011770127833632769
- Origen en ModelScope: shijingyuan0186/moss-snowC (referenciado en la model card)
- Modelo base: openmoss/MOSS-Image-SFT (referenciado en la model card)
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación de la API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación de la API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
