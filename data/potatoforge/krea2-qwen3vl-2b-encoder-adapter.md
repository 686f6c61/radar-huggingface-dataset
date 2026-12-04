# PotatoForge/krea2-qwen3vl-2b-encoder-adapter

## Resumen

Krea 2 Smaller Encoder Adapter es un adaptador de proyeccion de caracteristicas desarrollado por PotatoForge que permite sustituir el codificador de texto Qwen3-VL-4B original de Krea 2 por el modelo mas pequeno Qwen3-VL-2B. No es un modelo generativo autonomo ni un LoRA: es un artefacto de ~126 MB que transforma las representaciones internas del encoder de 2B al espacio de condicionamiento que espera el modelo de difusion Krea 2 Turbo. Requiere por tanto Krea 2, el encoder Qwen3-VL-2B en version text-only y el nodo de ComfyUI correspondiente para funcionar.

El problema que aborda es el coste de almacenamiento y VRAM del pipeline de Krea 2: el encoder de 4B ocupa 4,86 GB en INT8 ConvRot (4,05 GB en version text-only), mientras que la combinacion de encoder 2B text-only mas este adaptador reduce la huella a 1,87 GB, menos de la mitad. La relevancia practica esta en entornos consumer con VRAM limitada o en flujos ComfyUI donde cargar un encoder de 4B desplaza otros componentes.

Tecnicamente el adaptador es una regresion ridge estandarizada y ponderada por token, ajustada por capa del 4B que Krea 2 lee, con ambos encoders congelados y sin entrenamiento del modelo de difusion. Es un proyecto experimental de comunidad, sin vinculo con Krea ni con el equipo de Qwen, y el propio autor advierte que no garantiza calidad equivalente al encoder original de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyeccion de caracteristicas (regresion ridge por capa) sobre encoder Qwen3-VL-2B |
| Parametros totales | No disponible (peso del adaptador ~126 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; prompts evaluados por debajo de 640 tokens |
| Tipos de cuantizacion | El encoder asociado se distribuye en INT8 ConvRot text-only; el adaptador en safetensors sin cuantizar |
| Idiomas soportados | No disponible como lista formal; el corpus de ajuste incluye ingles y chino |
| Licencia | No disponible |
| Formato de pesos | safetensors (`krea_qwen3vl_2b_to_4b_adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador no es una red generativa sino un conjunto de proyecciones lineales aprendidas (una regresion ridge estandarizada y ponderada por token por cada capa del encoder de 4B que Krea 2 consume). Se aplica sobre las activaciones del Qwen3-VL-2B text-only y las mapea al espacio del Qwen3-VL-4B, de modo que el modelo de difusion Krea 2 Turbo recibe un condicionamiento compatible con el que espera. Tanto el encoder de 2B como el de 4B permanecen congelados durante el ajuste y el modelo de difusion no se entrena en ningun momento.

El corpus de ajuste consta de 6.007 prompts: captions en ingles, listas de tags, captions en chino y reescrituras en JSON, estructuradas y de tipo layout. La particion es de 4.160 prompts de entrenamiento (2.246 SFW y 1.914 adulto/NSFW), 926 de validacion y 921 de test. La evaluacion de fidelidad se realizo sobre 836 prompts de test retenidos (descontando casi duplicados del entrenamiento), midiendo las caracteristicas despues de los modulos `txtfusion` y `txtmlp` de Krea 2 frente al 4B en INT8 y solo sobre tokens de prompt.

## Capacidades

- Proyeccion de caracteristicas del encoder Qwen3-VL-2B text-only al espacio de condicionamiento del Qwen3-VL-4B usado por Krea 2.
- Reduccion de la huella de almacenamiento del pipeline de Krea 2 de 4,86 GB a 1,87 GB en configuracion INT8 ConvRot text-only.
- Integracion nativa en ComfyUI mediante nodo personalizado (Load CLIP con type `krea2`, nodo adaptador, CLIP Text Encode y KSampler).
- Compatibilidad con prompts de texto en ingles y chino, incluyendo captions, tags y reescrituras estructuradas en JSON.
- No soporta LoRAs de text encoder disenados para el encoder de 4B.
- No procesa imagenes: la variante del encoder utilizada es text-only, pese a que Qwen3-VL sea multimodal.
- No incluye tool calling, function calling ni razonamiento agente; su funcion es exclusivamente de condicionamiento para difusion.

## Casos de uso

- Despliegue de Krea 2 en GPUs consumer con VRAM ajustada: sustituir el encoder de 4B por el 2B mas adaptador libera aproximadamente 2,2 GB de almacenamiento y reduce la memoria residente del encoder, permitiendo cargar el modelo de difusion junto a otros nodos en ComfyUI.
- Flujos ComfyUI en portatiles o equipos de 8-12 GB de VRAM: la combinacion text-only 2B mas adaptador (1,87 GB) hace viable ejecutar Krea 2 Turbo INT8 ConvRot con 8 pasos y CFG 1, la configuracion de referencia del autor.
- Prototipado rapido de prompts en ingles y chino: el adaptador fue ajustado con captions y tags en ambos idiomas, por lo que sirve para iterar sobre descripciones y listas de etiquetas en esas lenguas.
- Investigacion sobre sustitucion de encoders en modelos de difusion: el adaptador y el repositorio de GitHub permiten reproducir el experimento de proyeccion de caracteristicas entre encoders de distinto tamano, util como base para estudiar tecnicas similares.
- Evaluacion comparativa de calidad encoder 4B frente a 2B proyectado: el autor publica pares de imagenes con el mismo prompt, semilla y ajustes, lo que permite medir de forma cualitativa la perdida de fidelidad antes de adoptar el adaptador en produccion.
- Reduccion de coste en pipelines por lotes de generacion de imagenes: al disminuir el peso del encoder, se reduce el tiempo de carga y el uso de disco en entornos con muchos modelos instalados, a costa de aceptar diferencias en detalles con prompts complejos.

## Benchmarks y rendimiento

| Metrica (836 prompts de test retenidos) | Valor |
|---|---|
| Distancia L2 relativa frente al 4B INT8 (menor es mejor) | 0,364 |
| Similitud coseno frente al 4B INT8 (mayor es mejor) | 0,931 |

Estas metricas miden la fidelidad de las caracteristicas proyectadas respecto al encoder de 4B, no la calidad de imagen. No se han publicado resultados de benchmarks de generacion (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ahorro respecto al encoder de 4B es de aproximadamente 2,2 GB en almacenamiento (de 4,05 GB text-only a 1,87 GB con encoder 2B mas adaptador).
- GPU recomendadas: no especificadas por el autor. La configuracion de referencia (Krea 2 Turbo INT8 ConvRot, 696 x 1048, 8 pasos, Euler/simple, CFG 1) sugiere GPUs consumer de gama media-alta, pero no se confirma.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del encoder, aunque no se aportan cifras de VRAM total del pipeline.
- Opciones de despliegue: ComfyUI con el nodo `krea2-smaller-encoder` (Load CLIP con type `krea2`, nodo adaptador, CLIP Text Encode, KSampler). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Funcion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Smaller Encoder Adapter (este) | Proyeccion 2B a 4B para Krea 2 | ~126 MB (adaptador) | No disponible | No disponible | Hugging Face y GitHub |
| Qwen3-VL-4B (encoder original de Krea 2) | Encoder de texto de referencia | 4,86 GB INT8 ConvRot (4,05 GB text-only) | No disponible | Segun Qwen | Hugging Face |
| Qwen3-VL-2B text-only INT8 ConvRot | Encoder de texto reducido | 1,87 GB con adaptador | No disponible | Segun Qwen | Hugging Face |
| ComfyUI-ClipProj (nicolab28) | Proyeccion de encoders en ComfyUI (inspiracion) | No disponible | No disponible | No disponible | GitHub |

No se dispone de datos de rendimiento comparativo de generacion entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El texto renderizado en imagen es el punto mas debil, especialmente la señaletica en chino.
- Los detalles pueden diferir respecto al encoder de 4B en prompts complejos.
- Solo admite prompts de texto; no soporta LoRAs de text encoder creados para el encoder de 4B.
- Se incluyeron prompts adulto/NSFW en el ajuste y en la evaluacion de caracteristicas, pero la calidad visual en ese dominio no se ha evaluado.
- No se han evaluado prompts de mas de 640 tokens, CFG altos ni otras cuantizaciones distintas de INT8 ConvRot.
- La calidad equivalente al encoder de 4B no esta garantizada; el proyecto es experimental y de comunidad.
- Licencia no disponible: conviene revisar las licencias de Krea 2, Qwen3-VL y ComfyUI-ClipProj por separado antes de un uso comercial.
- El desarrollo se describe como asistido por IA ("vibe coded-ish"), con revision humana de pasos y resultados, lo que implica un nivel de validacion menor que un proyecto con proceso formal.
- Las metricas L2 y coseno miden fidelidad de caracteristicas, no calidad de imagen; no deben interpretarse como garantia de resultados visuales.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/krea2-qwen3vl-2b-encoder-adapter
- GitHub del proyecto: https://github.com/bakapotatolord/krea2-smaller-encoder
- Release del adaptador: https://github.com/bakapotatolord/krea2-smaller-encoder/releases/tag/adapter-4160-train
- Encoder 2B text-only INT8 ConvRot: https://huggingface.co/PotatoForge/qwen3-vl-2b-int8-convrot
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- ComfyUI-ClipProj (inspiracion): https://github.com/nicolab28/ComfyUI-ClipProj
