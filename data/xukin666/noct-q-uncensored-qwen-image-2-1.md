# xukin666/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen

Noct-Q-Uncensored-Qwen-Image-2.1 es un ajuste (merge) del modelo de difusion texto-a-imagen Qwen/Qwen-Image-2.1, publicado por el usuario xukin666 (tambien presente en Civitai como "Noct Q"). Su proposito es eliminar las restricciones de contenido del modelo base para generar imagenes fotorrealistas de desnudos y escenas explicitas sin necesidad de aplicar LoRA adicionales. Se distribuye como un unico archivo safetensors en int8 con cuantizacion convrot, pensado para ComfyUI 0.37 o superior.

El modelo resuelve un problema concreto de la comunidad de generacion de imagenes: los modelos base suelen bloquear o degradar la generacion de contenido adulto, obligando a encadenar LoRA externos. Aqui el ajuste esta integrado en los pesos del transformer. La version V4, segun el autor, reproduce escenas explicitas con pareja tres veces mas a menudo que la V3. El repo ocupa 14,5 GB y el archivo principal pesa 7,3 GB, lo que permite ejecutarlo en GPU de consumo de 8 a 12 GB.

Es relevante ahora porque Qwen-Image-2.1 es un modelo reciente con buena capacidad de renderizado de texto y de edicion de imagen, y este derivado traslada esas capacidades al nicho sin censura. No obstante, la licencia Qwen Research restringe el uso a fines no comerciales, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion deriveado de Qwen/Qwen-Image-2.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (convrot); el autor menciona tambien variantes int4, fp8, bf16 y fp16 en Civitai |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement, solo uso no comercial) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen-Image-2.1 a partir de la informacion proporcionada: no se especifica si es un transformer de difusion de tipo DiT, el numero de parametros, ni la longitud de contexto o resolucion maxima de entrenamiento. Se trata de un modelo de texto a imagen (pipeline text-to-image) y el repo se etiqueta como diffusion-single-file.

El ajuste de Noct-Q es un merge de pesos: la model card indica "base_model_relation: merge" y que se han modificado los pesos del transformer respecto a Qwen/Qwen-Image-2.1 (ver NOTICE). El autor no documenta el conjunto de datos de entrenamiento ni si hubo etapas de fine-tuning con RLHF, DPO u otras tecnicas. Tampoco se detalla la innovacion de la cuantizacion "convrot" int8, salvo que el archivo resultante ocupa 7,3 GB y se recomienda para GPU de 8 a 12 GB.

## Capacidades

- Generacion de imagenes fotorrealistas de texto a imagen, incluyendo desnudos en cuerpo completo con luz natural, flash y escenas nocturnas.
- Generacion de escenas explicitas con pareja; el autor afirma que la V4 las reproduce tres veces mas a menudo que la V3.
- Renderizado de texto legible en carteles y etiquetas.
- Estilo anime e ilustracion pintada.
- Edicion de imagen con los mismos archivos, mediante la plantilla de edicion Qwen Image 2.1 de ComfyUI.
- Interpretacion de prompts en prosa (frases completas tipo pie de foto) en lugar de listas de etiquetas.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion).
- Capacidades multilingues: no disponible.

## Casos de uso

- Ilustracion editorial y de producto: generar imagenes fotorrealistas de figuras humanas en luz natural o flash para catalogos y moodboards, usando prompts en prosa que describen encuadre, persona, accion y luz.
- Creacion de arte adulto independiente: produccion de escenas explicitas sin necesidad de LoRA adicionales, aprovechando que el ajuste esta integrado en los pesos del transformer.
- Edicion y retoque de imagenes existentes: reutilizar los mismos archivos en la plantilla de edicion Qwen Image 2.1 de ComfyUI para modificar composiciones ya generadas.
- Generacion de ilustracion pintada y estilo anime: el modelo cubre ilustracion y anime ademas del fotorrealismo, util para proyectos de arte digital.
- Prototipado de escenas con texto visible: su capacidad de renderizar carteles y etiquetas legibles permite generar mockups de carteleria o ambientaciones con rotulos.
- Exploracion automatica de variantes con ComfyUI: el workflow incluido (NoctQ_V4_workflow.json) fija 25 pasos, euler, simple y cfg 3; con cfg 1 la generacion es aproximadamente el doble de rapida, lo que permite iterar sobre prompts rapidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 a 12 GB con el archivo int8 (7,3 GB de pesos). Para variantes int4, fp8, bf16 y fp16 los requisitos no estan detallados en la informacion disponible.
- GPU recomendadas: el autor no lista modelos concretos; indica la franja de 8 a 12 GB, que cubre GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4070 Ti y RTX 4080, entre otras.
- Cabe en GPU de consumo: si, en tarjetas de 8 a 12 GB con la cuantizacion int8.
- Opciones de despliegue: ComfyUI 0.37 o superior, con nodos core unicamente y el workflow NoctQ_V4_workflow.json; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM, no aplican aqui).
- Codificadores y VAE necesarios: text encoder qwen3vl_8b_int8_convrot.safetensors (en models/text_encoders) y VAE qwen_image_2.1_vae_bf16.safetensors (en models/vae); el modelo va en models/diffusion_models.
- Latencia y throughput: no disponible; solo se indica que cfg 1 es aproximadamente el doble de rapido que cfg 3.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Noct-Q-Uncensored-Qwen-Image-2.1 | Difusion texto-a-imagen, merge de Qwen Imagen 2.1 | no disponible | no disponible | qwen-research (no comercial) | Hugging Face y Civitai | Sin censura, int8 para 8-12 GB |
| Qwen/Qwen-Image-2.1 | Difusion texto-a-imagen (modelo base) | no disponible | no disponible | Qwen Research (segun licencia declarada) | Hugging Face | Modelo base sin ajuste de contenido adulto |
| Noct Q en Civitai (misma familia) | Difusion texto-a-imagen | no disponible | no disponible | qwen-research | Civitai | Incluye variantes int4, fp8, bf16 y fp16 |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados |

## Limitaciones y advertencias

- Contenido adulto y NSFW: el modelo esta etiquetado como "not-for-all-audiences" y genera desnudos y escenas explicitas; no debe usarse en entornos sin control de acceso ni con menores.
- Licencia restrictiva: la Qwen Research License Agreement limita el uso a fines no comerciales; cualquier uso comercial requiere permiso de Hangzhou Tongyi Laboratory Technology Co., Ltd.
- Riesgo de alucinacion y artefactos: como modelo de difusion, puede producir anatomia incorrecta, texto ilegible en algunos casos o incoherencias en escenas complejas; no se documenta tasa de fallos.
- Sesgos: no hay informacion sobre sesgos demograficos o de representacion en la informacion disponible.
- Prompt en prosa obligatorio: el autor advierte que Qwen Image 2.1 "lee prosa, no listas de etiquetas"; los prompts por tags pueden degradar el resultado.
- Edad de los sujetos: la model card recomienda describir adultos de forma explicita ("a woman in her twenties") en los prompts; es responsabilidad del usuario garantizar que no se representen menores.
- Versionado poco claro: existe una V3 y una V4 en el repo y en Civitai; el archivo base_int8 es la V3 y el int8_convrot es la V4, lo que puede confundir.
- Requiere ComfyUI 0.37 o superior y los nodos core; versiones anteriores no son compatibles.
- Cero descargas y cero likes en el repo de Hugging Face: el modelo es muy reciente (creado y actualizado el 2026-12-27) y no tiene validacion de la comunidad en esa plataforma; las resenas estan en Civitai.

## Enlaces

- Hugging Face: https://huggingface.co/xukin666/Noct-Q-Uncensored-Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Galeria, prompts y variantes en Civitai: https://civitai.com/models/2958896
- Text encoder (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Licencia: https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
