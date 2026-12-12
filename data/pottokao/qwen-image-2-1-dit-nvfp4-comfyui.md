# pottokao/Qwen-Image-2.1-DiT-NVFP4-ComfyUI

## Resumen

Qwen-Image-2.1-DiT-NVFP4-ComfyUI es una cuantización comunitaria del transformer de difusión (DiT) del modelo de generación de imágenes Qwen-Image-2.1, desarrollado originalmente por Alibaba Qwen. La publica el usuario pottokao en Hugging Face y su objetivo es reducir el peso del modelo de 13,25 GB en bf16 a entre 3,91 GB y 4,67 GB mediante cuantización NVFP4 de 4 bits con protección selectiva en 8 bits, para que pueda ejecutarse en GPUs de consumo dentro de ComfyUI.

El modelo base es un text-to-image de la familia Qwen-Image, del que esta ficha solo puede documentar lo que aparece en la model card del derivado: 32 bloques de transformer, cada uno con seis capas cuantizables (192 en total), y 73 tensores que se mantienen en bf16 en todas las variantes. No se dispone de datos sobre el número total de parámetros, la longitud de contexto textual ni la composición del dataset de entrenamiento original.

Su relevancia es práctica: Comfy-Org distribuye versiones bf16 e int8_convrot del modelo, pero no existe una build oficial en NVFP4, de modo que estas tres variantes (T1, T2 y T3) son la única opción pública en ese formato. La contrapartida es una licencia de investigación de Qwen que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con 32 bloques; cada bloque incluye `attn.to_q/k/v/out.0`, `img_mlp.gate_up` e `img_mlp.out` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 de 4 bits (grupo 16) y MXFP8 de 8 bits (grupo 32), con 73 tensores en bf16; tres variantes: T1 (todo 4 bits), T2 (bloques 0, 1, 30 y 31 en 8 bits) y T3 (bloques 0-3 y 28-31 en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (no comercial; uso comercial requiere licencia aparte de Qwen) |
| Formato de pesos | safetensors en layout de checkpoint cuantizado nativo de ComfyUI (`comfy_quant` + `_quantization_metadata`); no carga en diffusers |

Tamaños de los ficheros publicados:

| Fichero | Tamano | Porcentaje del bf16 original (13,25 GB) |
|---|---:|---:|
| `qwen_image_2.1_nvfp4.safetensors` (T1) | 3,91 GB | 29,5 % |
| `qwen_image_2.1_nvfp4_T2.safetensors` | 4,29 GB | 32,4 % |
| `qwen_image_2.1_nvfp4_T3.safetensors` | 4,67 GB | 35,2 % |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para texto a imagen. La model card del derivado detalla la estructura del bloque: 32 bloques, cada uno con seis capas cuantizables (`attn.to_q`, `attn.to_k`, `attn.to_v`, `attn.to_out.0`, `img_mlp.gate_up` e `img_mlp.out`), lo que suma 192 capas. Sobre ellas se aplica cuantización NVFP4 con grupo de 16 en la variante T1 y cuantización MXFP8 con grupo de 32 en los bloques de cabeza y cola de las variantes T2 y T3. Los 73 tensores restantes se conservan en bf16 en las tres variantes, de forma idéntica.

No hay información en la documentación disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de atención del modelo original. Tampoco se documenta el proceso de calibración empleado para obtener las escalas de cuantización, más allá de la mención a que el formato es el layout nativo de ComfyUI. El autor probó las tres variantes con la misma semilla, prompt y codificador de texto, y obtuvo una diferencia media por píxel de 3-4 sobre 255, sin beneficio visible del mayor tamaño en esa prueba aislada.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image) mediante el DiT cuantizado.
- Ejecución dentro de ComfyUI con builds que incluyan soporte `QwenImage21` (fusionado después del 14 de septiembre de 2026).
- Tres niveles de fidelidad de cuantización intercambiables (T1, T2, T3) según la tolerancia a artefactos y la VRAM disponible.
- Integración con el nodo comunitario ComfyUI-QwenImage-PhotoStyles, que aplica un rewriter de prompt (PE-T2I) para generar imágenes fotorrealistas desde prompts cortos.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo de difusión, no un LLM.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Prototipado rápido en GPU de consumo: con 3,91 GB en T1, el DiT cabe junto al codificador de texto y el VAE en tarjetas de 8-12 GB, lo que permite iterar sobre prompts sin depender de un servicio en la nube.
- Generación fotorrealista con estilos predefinidos: el nodo ComfyUI-QwenImage-PhotoStyles envuelve el modelo y aplica un rewriter de prompt más un estilo fotográfico, de modo que un prompt corto produce una imagen final; los ejemplos de la model card (retrato documental, still de cine, escena de fantasía) ilustran el flujo.
- Flujos de trabajo por lotes en ComfyUI: al ser checkpoints nativos de ComfyUI, se pueden encadenar con nodos de upscaling, controlnet o postprocesado en grafos reutilizables para generar variaciones masivas de un mismo concepto.
- Investigación sobre cuantización de modelos de difusión: las tres variantes permiten medir el impacto de mantener bloques de cabeza y cola en 8 bits frente a 4 bits, con una diferencia de tamaño de 0,4-0,8 GB entre niveles.
- Evaluación de artefactos en materiales duros, caras y texto pequeño: el autor señala estos dominios como los primeros donde aparecería la diferencia entre T1 y T3, por lo que sirven como banco de pruebas para decidir qué variante usar en producción.
- Creación de assets para previsualización y moodboards en estudios pequeños: el coste de inferencia en una sola GPU y la licencia no comercial encajan con uso interno de exploración visual, no con entrega comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa de la model card es la comparación interna entre variantes: diferencia media por píxel de 3-4 sobre 255 con la misma semilla, prompt y codificador de texto, en una sola prueba.

## Requisitos de hardware

- VRAM estimada para el DiT: aproximadamente 4 GB para T1, 4,3 GB para T2 y 4,7 GB para T3, a los que hay que sumar el codificador de texto y el VAE del pipeline completo.
- GPU recomendadas: no especificadas en la documentación. Por tamaño de pesos, cualquier GPU con al menos 8 GB de VRAM debería poder alojar el DiT en T1; para el pipeline completo conviene partir de 12 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; no hay confirmación oficial del autor para modelos concretos.
- Opciones de despliegue: exclusivamente ComfyUI con soporte `QwenImage21` (posterior al 14 de septiembre de 2026). No es compatible con diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen-Image-2.1-DiT-NVFP4-ComfyUI (T1) | Cuantizacion NVFP4 del DiT de Qwen-Image-2.1 | 3,91 GB | safetensors ComfyUI | Qwen Research (no comercial) | Hugging Face, comunidad |
| Qwen-Image-2.1 DiT bf16 (oficial) | Modelo original en precision completa | 13,25 GB | safetensors diffusers | Qwen Research | Hugging Face, oficial |
| Qwen-Image-2.1 int8_convrot (Comfy-Org) | Cuantizacion int8 oficial para ComfyUI | no disponible | safetensors ComfyUI | Qwen Research | Hugging Face, Comfy-Org |
| Qwen-Image-2.1 bf16 (Comfy-Org) | Version bf16 empaquetada para ComfyUI | no disponible | safetensors ComfyUI | Qwen Research | Hugging Face, Comfy-Org |

La comparación se limita a variantes del mismo modelo base porque la documentación disponible no incluye datos de rendimiento frente a otros generadores texto-imagen.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial según las secciones 1.i y 2.a; el uso comercial exige una licencia separada de Qwen (contacto en model-business@notice.qwencloud.com, sección 2.b).
- Formato cerrado a ComfyUI: los ficheros no cargan en diffusers; para ese ecosistema hay que usar la release oficial bf16.
- Dependencia de una build reciente de ComfyUI con soporte `QwenImage21`, fusionado después del 14 de septiembre de 2026; versiones anteriores no cargarán el checkpoint.
- Riesgo de artefactos en caras, texto pequeño y texturas densas, especialmente en la variante T1; el autor recomienda T2 o T3 para esos dominios, aunque la evidencia aportada es una sola prueba con una semilla.
- No es un derivado oficial ni está respaldado por Alibaba/Qwen; es una redistribución comunitaria sujeta a la sección 3.a de la licencia.
- Sin datos publicados sobre sesgos, tasas de alucinación visual, idiomas soportados ni comportamiento en dominios sensibles; cualquier despliegue en producción requiere evaluación propia.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad más allá de los ejemplos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pottokao/Qwen-Image-2.1-DiT-NVFP4-ComfyUI
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-2.1
- Nodo ComfyUI con estilos fotográficos: https://github.com/pottokao-dotcom/ComfyUI-QwenImage-PhotoStyles
- Licencia incluida en el repo: https://huggingface.co/pottokao/Qwen-Image-2.1-DiT-NVFP4-ComfyUI/blob/main/LICENSE
