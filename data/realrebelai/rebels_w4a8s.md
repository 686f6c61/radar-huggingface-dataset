# realrebelai/Rebels_w4a8s

## Resumen

Rebels W4A8 Collection es una colección de conversiones cuantizadas de modelos de difusión y vídeo para ComfyUI, publicada por el usuario realrebelai. No se trata de un modelo único entrenado desde cero, sino de un conjunto de pesos derivados de modelos existentes (Flux2-Klein, Z-Image-Turbo, Krea-2-Turbo, Wan-Animate, Qwen-Image, MiniMax-H3, entre otros) reconvertidos al formato W4A8: pesos de 4 bits con cómputo en int8. El objetivo es reducir el peso en disco y la VRAM necesaria para inferencia sin recurrir a nodos personalizados, aprovechando la ruta nativa `asym_w4a8_int8` de ComfyUI.

La propuesta técnica se apoya en tres piezas: una rotación Hadamard ConvRot que aplana los valores atípicos, un codebook Lloyd-Max de 16 niveles ajustado a la distribución real de cada tensor y escalas fp8 por grupo de 16 pesos. El resultado declarado es de aproximadamente 0,56 bytes por parámetro con cómputo int8 de extremo a extremo, frente al enfoque GGUF que descomprime a fp16 antes de cada matmul. La colección incluye modelos de imagen de 3,9 B a 20 B parámetros y modelos de vídeo de hasta 33,1 B.

Es relevante ahora porque permite ejecutar modelos de difusión recientes en GPUs de consumo: el autor indica que Flux2-Klein-4B cabe en tarjetas de 6 GB y que el conjunto completo se carga con el nodo estándar Load Diffusion Model. El repositorio ocupa 277,4 GB y acumula 66 descargas y 97 likes en el momento de la consulta. La licencia es "other", con la indicación de que las licencias base de cada modelo de origen se mantienen y deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (text-to-image y vídeo) convertidos a W4A8; arquitecturas base no detalladas en la información disponible |
| Parametros totales | Variable por modelo: 3,9 B (Flux2-Klein-4B) hasta 33,1 B (MiniMax-H3-REF2VA) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos int4, cómputo int8); capas sensibles en F16/F32; capas con dimensión de entrada no divisible por 256 en `int8_tensorwise`; `adaln_proj` de MiniMax-H3 en int8 |
| Idiomas soportados | No disponible (modelos text-to-image; el idioma depende del codificador de texto de cada modelo base) |
| Licencia | other (`see-individual-model-repos`); las licencias base se heredan por modelo (Flux2-Klein-4B Apache-2.0, Flux2-Klein-9B Flux License) |
| Formato de pesos | safetensors con layout `comfy_quant` (weight int4, weight_s_rel fp8, weight_s_channel, weight_codebook de 16 niveles) |

## Arquitectura y entrenamiento

Cada archivo es una conversión de cuantización, no un entrenamiento. La información disponible no detalla el proceso de entrenamiento de los modelos base ni el número de tokens o la composición de sus datasets. Lo que sí se describe es el esquema de compresión: cada capa Linear cuantizada almacena cinco tensores (códigos int4 empaquetados dos por byte, escala fp8 relativa por grupo de 16, escala por canal de salida, codebook de 16 niveles Lloyd-Max y la configuración de layout `comfy_quant` que lee el cargador). La conversión es libre de calibración: no se usa dataset de activaciones, por lo que el proceso no sesga el modelo hacia un tipo de prompt.

Las innovaciones declaradas son la rotación Hadamard ConvRot para reducir valores atípicos antes de cuantizar, el codebook no uniforme ajustado a la distribución real de cada tensor y las escalas fp8 por grupo. Además, las capas sensibles (embeddings de timestep, proyecciones de condicionamiento, proyecciones de patch, capas de salida final y tablas rotatorias) se mantienen en alta precisión, y se verifica tras la conversión que realmente quedan en F16/F32. El error relativo L2 medido se declara en torno al 7 % para los tensores cuantizados y en torno al 1 % para las capas en `int8_tensorwise`. El formato procede del trabajo `AsymW4A8Int8Layout` de Kijai en comfy-kitchen.

## Capacidades

- Generación de imágenes text-to-image en los modelos de la familia de imagen (Flux2-Klein-4B, Flux2-Klein-9B, Z-Image-Turbo, Krea-2-Turbo, Qwen-Image-2512).
- Generación de vídeo en los modelos de vídeo (SCAIL-2-14B, Wan-Animate-2-TURBO, MiniMax-H3-REF2VA).
- Reference-to-video con audio en MiniMax-H3-REF2VA.
- Animación por imagen de referencia en Wan-Animate-2-TURBO, con la restricción de que la imagen de referencia debe coincidir con la pose inicial del vídeo de conducción.
- Inferencia en pocos pasos en los modelos destilados o turbo: Z-Image-Turbo con 8 pasos y CFG 1.0, Krea-2-Turbo con CFG 1.0.
- Carga con el nodo estándar Load Diffusion Model de ComfyUI, sin nodos personalizados.
- Ejecución con núcleos nativos de ComfyUI sobre la ruta `asym_w4a8_int8`, con tensor cores int8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo de texto; son modelos generativos de imagen y vídeo.

## Casos de uso

- Generación de imágenes en GPUs de 6 GB: Flux2-Klein-4B-w4a8 ocupa 2,46 GB y, según el autor, cabe en tarjetas de 6 GB, lo que permite iterar localmente en equipos de gama de entrada sin renunciar al nodo estándar de ComfyUI.
- Prototipado rápido de pipelines de imagen: Z-Image-Turbo-w4a8 (3,67 GB, 8 pasos, CFG 1.0) reduce el coste por iteración en flujos de diseño donde se prueban decenas de prompts y variaciones de semilla.
- Producción de imágenes de mayor calidad en una sola GPU de consumo: Flux2-Klein-9B-w4a8 (5,62 GB) y Krea-2-Turbo-w4a8 (7,23 GB) permiten trabajar con modelos de 9 B y 12,8 B en tarjetas de 12-16 GB.
- Generación de vídeo a partir de una imagen de referencia: Wan-Animate-2-TURBO-w4a8 (9,59 GB, 16,4 B parámetros) sirve para animar retratos o personajes, siempre que la imagen de referencia coincida con la pose inicial del vídeo de conducción.
- Vídeo con audio y referencia: MiniMax-H3-REF2VA-w4a8 (24,5 GB, 33,1 B) está pensado para escenarios de referencia-a-vídeo con pista de audio, en equipos con VRAM alta o con offload.
- Despliegue en infraestructura con VRAM limitada: al mantener el cómputo en int8 y no requerir descompresión a fp16, la colección reduce el pico de memoria frente a GGUF Q4_K_M en la misma máquina, lo que facilita servir varios modelos en un solo nodo.
- Evaluación comparativa de cuantizaciones: el formato permite medir la degradación real (declarada en torno al 7 % relL2) frente al modelo base y decidir qué capas conviene mantener en alta precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas internas de la conversión: error relativo L2 de aproximadamente el 7 % en tensores cuantizados y de aproximadamente el 1 % en capas `int8_tensorwise`, junto con el tamaño en disco por modelo (de 2,46 GB a 24,5 GB) y el dato de aproximadamente 0,56 bytes por parámetro.

## Requisitos de hardware

- VRAM estimada: proporcional al tamaño del archivo más el overhead del pipeline (codificador de texto, VAE y activaciones). Los tamaños publicados van de 2,46 GB (Flux2-Klein-4B) a 24,5 GB (MiniMax-H3-REF2VA).
- Flux2-Klein-4B-w4a8: ejecutable en GPUs de 6 GB según el autor.
- Z-Image-Turbo-w4a8 (3,67 GB) y Flux2-Klein-9B-w4a8 (5,62 GB): aptos para GPUs de consumo de 8-12 GB.
- Krea-2-Turbo-w4a8 (7,23 GB) y Wan-Animate-2-TURBO-w4a8 (9,59 GB): requieren 12-16 GB o estrategias de offload.
- Qwen-Image-2512-w4a8 (14,5 GB) y MiniMax-H3-REF2VA-w4a8 (24,5 GB): orientados a GPUs de 24 GB o superiores (RTX 3090/4090, A100, H100) o a ejecución con offload a RAM.
- GPUs recomendadas: RTX 3060 12 GB y superiores para los modelos pequeños; RTX 4090, A100 y H100 para los modelos de vídeo de mayor tamaño.
- Opciones de despliegue: ComfyUI con el nodo estándar Load Diffusion Model; no requiere el nodo ComfyUI-GGUF ni nodos personalizados. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Formato | Cómputo | Cargador | Licencia |
|---|---|---|---|---|---|---|
| Rebels W4A8 (Flux2-Klein-9B) | 9,1 B | 5,62 GB | W4A8 safetensors | int8 GEMM | Nodo estándar ComfyUI | Flux License (heredada) |
| GGUF Q4_K_M equivalente | 9,1 B | ~0,60 B/parámetro | GGUF | dequant a fp16 + GEMM fp16 | Nodo ComfyUI-GGUF | La del modelo base |
| Modelo base en fp16 | 9,1 B | ~18 GB | safetensors | fp16 | Nodo estándar ComfyUI | La del modelo base |

La comparación se limita a formato y huella de memoria, porque no hay benchmarks publicados que permitan contrastar calidad de generación frente a GGUF o frente al modelo base. El dato diferencial declarado es que W4A8 mantiene el cómputo en int8 de extremo a extremo, mientras que GGUF descomprime a fp16 en cada forward pass.

## Limitaciones y advertencias

- La licencia es "other" con la referencia `see-individual-model-repos`: cada modelo hereda la licencia de su base (Apache-2.0 en Flux2-Klein-4B, Flux License en Flux2-Klein-9B) y debe verificarse antes de cualquier uso comercial.
- Varios modelos están marcados explícitamente como "NEEDS WORK" por el autor: SCAIL-2-14B-w4a8 (sin tamaño de archivo indicado) y Qwen-Image-2512-w4a8 (receta de pasos y CFG normal, no la Flash).
- Wan-Animate-2-TURBO-w4a8 exige que la imagen de referencia coincida con la pose inicial del vídeo de conducción; no hacerlo degrada el resultado.
- MiniMax-H3-REF2VA-w4a8 mezcla formatos: `adaln_proj` queda en int8 porque sus filas de 2688 no pueden usar el kernel w4a8; es una solución de compromiso, no una cuantización homogénea.
- La cuantización introduce un error relativo L2 de aproximadamente el 7 % en los tensores cuantizados; no se han publicado evaluaciones de calidad perceptual ni comparativas con el modelo base.
- Las capas sensibles se preservan en F16/F32, pero el autor advierte que los cuantizadores no las mantienen automáticamente y que la verificación es manual por archivo.
- El repositorio ocupa 277,4 GB, lo que implica requisitos de almacenamiento considerables para descargar la colección completa.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe de los codificadores de texto.
- Riesgo de alucinación visual y artefactos propio de los modelos de difusión, no cuantificado en la información disponible.
- El formato depende de la ruta `asym_w4a8_int8` de ComfyUI; versiones antiguas del programa pueden no cargar los archivos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/realrebelai/Rebels_w4a8s
- Perfil del autor en Hugging Face: https://huggingface.co/realrebelai
- GitHub del autor: https://github.com/RealRebelAI
- Canal de YouTube: https://www.youtube.com/@RealRebelAI
- Perfil en Civitai: https://civitai.com/user/RealRebelAI
- Perfil en X: https://x.com/realrebelai
