# toxicdog/MiniMax-H3-Image-INT4-ConvRot

## Resumen

MiniMax-H3-Image INT4 ConvRot es una cuantizacion de 4 bits del transformer de difusion MiniMax-H3-Image, publicada por el usuario toxicdog. No se trata de un modelo original, sino de una conversion de los pesos BF16 de MiniMax-H3-Image (33B parametros, pruned) a un formato INT4 W4A4 con rotacion Hadamard, pensada para reducir el peso del fichero de aproximadamente 60 GB en BF16 a 11,35 GB y permitir su ejecucion en hardware mas modesto, incluidos equipos Apple Silicon.

El objetivo declarado por el autor es probar el modelo en su aplicacion de macOS Radiant Canvas, que usa un motor de inferencia propio en C++/MLX sin Python ni PyTorch, y verificar la inferencia rapida en macOS. El fichero usa el formato nativo `convrot_w4a4` de ComfyUI, por lo que tambien puede cargarse en ComfyUI con una build reciente que soporte MiniMax-H3-Image y ConvRot W4A4.

Es relevante porque demuestra la viabilidad de cuantizar un DiT de 33B a 4 bits manteniendo un error de reconstruccion de pesos controlado (coseno 0,977-0,987), aunque el propio autor lo etiqueta como conversion de prueba y advierte de que hay que validar la calidad de salida. La licencia heredada excluye explicitamente la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) pruned, cuantizado INT4 ConvRot (W4A4) |
| Parametros totales | 33B (modelo pruned de origen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A4 (pesos y activaciones a 4 bits), grupo de cuantizacion 64 en activaciones, grupo 256 en pesos |
| Idiomas soportados | no disponible (modelo text-to-image, prompts en lenguaje natural) |
| Licencia | MiniMax-H3-Image Community License Agreement (territorio aplicable excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (`convrot_w4a4` nativo de ComfyUI), fichero unico de 11,35 GB |
| Pasos de inferencia | 6 pasos, sin CFG (CFG 1), modelo destilado |
| Capas cuantizadas | 200: `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1`, `mlp.fc2` en los 50 bloques |
| Error de reconstruccion | coseno 0,977-0,987, error relativo 16-22 % frente a BF16 |
| SHA-256 | `a6d2af06e657434fd515d7fad2a39b04bfec36ceeb65668457096c80f333b9fe` |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer (DiT) de 33B parametros en su version pruned, con 50 bloques que contienen atencion (qkv_proj, out_proj) y MLP (fc1, fc2). La conversion de toxicdog no reentrena ni modifica la arquitectura: toma los 578 tensores del fichero BF16 de Comfy-Org, rota las proyecciones lineales con una transformada de Hadamard regular de grupo 256 y las cuantiza a INT4 con signo (±7) usando una escala FP32 por fila de salida, empaquetando dos codigos por byte. Las activaciones se rotan y cuantizan en tiempo de ejecucion con grupo 64. El resto de tensores (embeddings, AdaLN, normas, tabla de timesteps y cabezas de salida) se mantienen en BF16/FP16/FP32.

El modelo original es un modelo destilado a 6 pasos sin classifier-free guidance (CFG 1). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO, ya que la model card del autor de la conversion no lo detalla y la model card original incluida queda truncada. La innovacion tecnica destacable de esta ficha es el esquema ConvRot W4A4, que combina rotacion ortogonal para reducir outliers con cuantizacion de pesos y activaciones a 4 bits, integrado nativamente en ComfyUI.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts en lenguaje natural.
- Edicion de imagenes (image-editing), segun los tags del repositorio.
- Inferencia en 6 pasos sin CFG gracias a la destilacion del modelo base.
- Carga en ComfyUI mediante el loader estandar de modelos de difusion, con soporte nativo de ConvRot W4A4.
- Ejecucion en macOS sobre Apple Silicon mediante el motor C++/MLX de Radiant Canvas, sin Python, PyTorch ni ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni audio.
- Soporte multilingue de prompts: no disponible.

## Casos de uso

- Generacion de imagenes local en Apple Silicon: el fichero de 11,35 GB y el motor C++/MLX de Radiant Canvas permiten ejecutar el DiT en un Mac sin depender de Python ni de la nube, lo que encaja en flujos de trabajo de escritorio con requisitos de privacidad.
- Prototipado rapido en ComfyUI: al usar el formato nativo `convrot_w4a4`, se puede cargar con el loader estandar y encadenar con los text encoders y VAE de Comfy-Org/MiniMax-H3-Image para iterar sobre prompts y estilos.
- Edicion de imagenes en pipelines creativos: los tags de image-editing sugieren uso en flujos de retoque o variacion de imagenes existentes, util para estudios de diseno que necesitan generar variantes sin salir del equipo local.
- Evaluacion de cuantizacion: sirve como referencia para medir la perdida de calidad de un DiT de 33B al pasar de BF16 a INT4 W4A4, comparando salidas con el modelo original en los mismos prompts.
- Despliegue en estaciones de trabajo con VRAM limitada: al reducir el peso a 11,35 GB, el modelo puede caber en GPUs de consumo alto o en memoria unificada de Mac, ampliando el acceso frente al BF16.
- Investigacion sobre rotacion Hadamard en difusion: el esquema ConvRot con grupo 256 en pesos y 64 en activaciones es un caso practico para estudiar el impacto de la rotacion en la calidad de generacion.
- Integracion en aplicaciones de escritorio: el ejemplo de Radiant Canvas muestra como embeber el modelo en una app nativa de macOS con motor propio, sin depender del ecosistema Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de reconstruccion de pesos frente a BF16 (coseno 0,977-0,987 y error relativo 16-22 % en capas muestreadas), no metricas de calidad de imagen como FID, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 11,35 GB; se necesita ademas memoria para activaciones, text encoder y VAE, por lo que se recomienda un minimo practico de 16-24 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponibles de forma explicita; el autor lo prueba en Apple Silicon con memoria unificada. En el ecosistema NVIDIA, una RTX 4090 (24 GB) o superior (A100, H100) seria el rango coherente por tamano, aunque no se confirma.
- Cabe en consumer GPU: probablemente en RTX 4090 y GPUs con 24 GB o mas, sujeto a la memoria adicional de text encoder y VAE; no confirmado por el autor.
- Opciones de despliegue: ComfyUI (build reciente con soporte MiniMax-H3-Image y ConvRot W4A4) y el motor C++/MLX de Radiant Canvas en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un DiT de difusion en este formato.
- Latencia y throughput: no disponibles. El autor solo indica que busca inferencia rapida en macOS, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image INT4 ConvRot (este) | 33B (pruned) | no disponible | safetensors ConvRot W4A4, 11,35 GB | MiniMax-H3-Image Community License (excluye UE, UK, Corea del Sur, EE. UU.) | Hugging Face, 0 descargas |
| MiniMax-H3-Image BF16 (original) | 33B (pruned) | no disponible | safetensors BF16 | MiniMax-H3-Image Community License | Hugging Face (MiniMaxAI) |
| MiniMax-H3-Image INT8 ConvRot (Comfy-Org) | 33B (pruned) | no disponible | safetensors ConvRot INT8 | MiniMax-H3-Image Community License | Hugging Face (Comfy-Org) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion de prueba: el propio autor advierte de que es un test y recomienda validar la calidad de salida con prompts y flujos propios antes de confiar en ella.
- Perdida de precision: el error relativo de reconstruccion de pesos es del 16-22 % frente a BF16, lo que puede degradar detalles finos, texto en imagen o composiciones complejas.
- Licencia restrictiva: la licencia heredada excluye explicitamente la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos de su territorio aplicable, lo que impide su uso comercial en esas regiones.
- Dependencia de ComfyUI reciente: requiere una build con soporte nativo de MiniMax-H3-Image y ConvRot W4A4; versiones antiguas no cargaran el fichero.
- Fichero incompleto por si solo: no incluye text encoder ni VAE; hay que descargarlos por separado desde Comfy-Org/MiniMax-H3-Image.
- Sin datos de sesgos ni alucinacion: no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados no disponibles: no se especifica el rendimiento multilingue de los prompts.
- Sin benchmarks de calidad de imagen: no hay FID, CLIP score ni comparaciones objetivas con el modelo original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/toxicdog/MiniMax-H3-Image-INT4-ConvRot
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio Comfy-Org con text encoders y VAE: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Web de MiniMax: https://www.minimax.io
- API de MiniMax: https://platform.minimax.io
- Hailuo AI: https://hailuoai.video
- Radiant Canvas en la Mac App Store: https://apps.apple.com/us/app/radiant-canvas-ai-image-gen/id6802973075
- Discord de MiniMax: https://discord.com/invite/dbMxutw7tP
