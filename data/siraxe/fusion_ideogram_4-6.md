# siraxe/FUSION_ideogram_4.6

## Resumen

FUSION_ideogram_4.6 es un adaptador de tipo LoRA (training-adapter) publicado por el usuario siraxe sobre el modelo base ideogram-ai/Ideogram-4.6-dev, orientado a la edición y fusión de imágenes en flujos de trabajo con ComfyUI. Su propósito es integrar de forma coherente un objeto en una escena existente, corrigiendo perspectiva, iluminación y sombras sin provocar desplazamientos de píxel o color en la imagen de partida.

El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo. La model card indica que se utilice con una intensidad (strength) entre 0,7 y 1,4, y el propio autor reconoce que el resultado no alcanza a su experimento H3_Image_experiments, aunque destaca como ventaja la ausencia de deriva de color y píxel.

Se trata de un recurso muy especializado y de nicho: no es un modelo de lenguaje ni un modelo multimodal de propósito general, sino un adaptador de edición de imagen en inglés, sin licencia declarada en la ficha de Hugging Face y con cero descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (training-adapter) sobre el modelo base ideogram-ai/Ideogram-4.6-dev; la arquitectura del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; al ser un adaptador, no se especifica el número de parámetros entrenables) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card menciona una conversión a Comfy de un LoRA DMD2 de 2 pasos (Ideogram-4.6-dev-DMD2-2steps) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible explícitamente; compatible con ComfyUI y con el ecosistema de adaptadores LoRA |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre el modelo de difusión ideogram-ai/Ideogram-4.6-dev. La model card no documenta la arquitectura interna del modelo base (tipo de backbone, mecanismo de atención, resolución nativa ni número de parámetros), por lo que no es posible detallar la arquitectura más allá de su naturaleza de adaptador de bajo rango.

Tampoco se especifican el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste por preferencias. La única información técnica relevante es que el adaptador está pensado para operar con intensidades de 0,7 a 1,4 y que existe una variante o prueba de conversión a Comfy basada en el LoRA DMD2 de 2 pasos publicado por linoyts (Ideogram-4.6-dev-DMD2-2steps), lo que sugiere compatibilidad con muestreo acelerado de dos pasos.

## Capacidades

- Edición de imágenes por instrucción en lenguaje natural: fusión de un objeto en una escena existente ("blend the object into the image seamlessly").
- Corrección de perspectiva del objeto insertado.
- Ajuste de iluminación: luz de contorno (rimlight), luz frontal, luz trasera, sombras oscuras.
- Adición de elementos de escena: agua, salpicaduras, niebla, luna.
- Preservación de la imagen original sin desplazamiento de píxel ni de color, según el autor.
- Integración en ComfyUI mediante flujos de nodos y adaptadores LoRA.
- Compatibilidad con muestreo acelerado de 2 pasos (DMD2) tras conversión a Comfy.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Composición publicitaria: insertar un producto en una fotografía de estilo de vida y ajustar perspectiva e iluminación para que la integración resulte creíble, aprovechando la ausencia de deriva de color que destaca el autor.
- Retoque fotográfico de escenarios: añadir niebla, agua o salpicaduras a una imagen existente mediante instrucciones textuales, útil para variaciones rápidas de una misma escena.
- Prototipado de conceptos visuales: generar variantes de una escena con luz frontal, trasera o de contorno para explorar direcciones de arte antes de un render final.
- Flujos de trabajo en ComfyUI: encadenar el adaptador con nodos de upscaling, control de profundidad o segmentación para pipelines de edición por lotes.
- Creación de contenido para redes y webs: producir variaciones de una imagen base con objetos añadidos y sombras coherentes sin rehacer la escena completa.
- Pruebas de investigación sobre adaptadores LoRA de edición: el repositorio sirve como referencia para estudiar la conversión de LoRA DMD2 de 2 pasos a Comfy y comparar la estabilidad de color frente a otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Ideogram-4.6-dev, cuyos requisitos no se detallan en la información proporcionada. El adaptador en sí ocupa 0,3 GB.
- GPU recomendadas: no disponible; al tratarse de un modelo de difusión de imagen, se requiere una GPU con VRAM suficiente para el modelo base, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: ComfyUI (mencionado explícitamente en los tags y en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión.
- Latencia y throughput: no disponibles; la referencia a un LoRA DMD2 de 2 pasos sugiere la posibilidad de muestreo acelerado, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FUSION_ideogram_4.6 (siraxe) | LoRA sobre Ideogram-4.6-dev | No disponible (repo de 0,3 GB) | No disponible | No disponible | Hugging Face, 0 descargas, 59 likes |
| H3_Image_experiments (siraxe) | Adaptador de edición de imagen | No disponible | No disponible | No disponible | Hugging Face; el autor lo considera superior a FUSION |
| Ideogram-4.6-dev-DMD2-2steps (linoyts) | LoRA DMD2 de 2 pasos sobre Ideogram-4.6-dev | No disponible | No disponible | No disponible | Hugging Face; usado como base para la conversión a Comfy |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que el resultado no es tan bueno como su experimento H3_Image_experiments.
- La licencia no está declarada en la ficha de Hugging Face, por lo que el uso comercial queda sin garantía legal hasta que el autor la especifique.
- Solo se declara soporte de inglés; las instrucciones en otros idiomas no están verificadas.
- Al ser un adaptador LoRA, su comportamiento depende del modelo base Ideogram-4.6-dev y de la versión concreta de este; cambios en el base pueden degradar los resultados.
- La intensidad recomendada (0,7-1,4) es un rango amplio; fuera de él no se documenta el comportamiento.
- Riesgo de alucinación visual: como todo modelo de difusión, puede introducir artefactos o elementos no solicitados al fusionar objetos, aunque el autor afirma que no hay deriva de color ni de píxel.
- No hay información sobre sesgos, resolución nativa, ni sobre el dataset de entrenamiento.
- El repositorio tiene cero descargas registradas, lo que limita la validación comunitaria del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/siraxe/FUSION_ideogram_4.6
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Experimento comparativo del autor: https://huggingface.co/siraxe/H3_Image_experiments
- LoRA DMD2 de 2 pasos: https://huggingface.co/linoyts/Ideogram-4.6-dev-DMD2-2steps
