# SarthakRawool/MiniMax-H3-Image-MLX-8bit-LowMem

## Resumen

MiniMax-H3-Image-MLX-8bit-LowMem es una conversión de formato de los pesos oficiales de MiniMax-H3-Image, un modelo de generación de imágenes texto-a-imagen de aproximadamente 20.000 millones de parámetros desarrollado por MiniMax. El trabajo lo publica el usuario SarthakRawool y está orientado a Apple Silicon mediante la librería MLX, con el objetivo declarado de ejecutar el modelo en un Mac de 16 GB de memoria unificada transmitiendo el transformador desde el SSD en lugar de mantenerlo residente.

No se trata de un modelo nuevo ni de un ajuste fino: es una recuantización y reempaquetado de los pesos oficiales. El transformador (DiT de 50 bloques con dimensión oculta 5376) se mapea a MLX 8 bits con grupo 32 desde el GGUF Q8_0 publicado para ComfyUI, y el codificador de texto Qwen3-VL-32B se recorta a las 50 capas que lee H3 y se cuantiza a 4 bits (con `v_proj` y `down_proj` en 8 bits). El repositorio incluye además el VAE, la torre de visión y el codificador del VAE para imágenes de referencia.

Su relevancia es práctica: demuestra que un modelo de difusión de 20B puede inferirse en hardware de consumo Apple con un pico de memoria de unos 3,25 GB, a costa de latencia (62 s para 512x640 en un MacBook Pro M5 de 16 GB). La licencia comunitaria de MiniMax impone restricciones territoriales y comerciales relevantes que deben revisarse antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 bloques, hidden 5376, más codificador de texto Qwen3-VL-32B (capas 0-49) y VAE ViT |
| Parametros totales | ~20B (modelo base MiniMax-H3-Image); el repo ocupa 45,9 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit grupo 32 (transformer), MLX 4-bit grupo 32 con `v_proj`/`down_proj` en 8-bit (text encoder), BF16 (embeddings, vision tower), float16 (VAE encoder/decoder) |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizador Qwen) |
| Licencia | minimax-h3-image-community-license-agreement (licencia "other" con restricciones territoriales y comerciales) |
| Formato de pesos | safetensors con índice (`model.safetensors.index.json` por carpeta), librería MLX |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión latente con un transformador de difusión (DiT) como denoiser, un codificador de texto Qwen3-VL-32B que aporta las condiciones del prompt y un VAE ViT que decodifica el latente a imagen. El DiT tiene 50 bloques con dimensión oculta 5376; el codificador de texto se usa solo hasta la capa 50 (se lee la salida sin normalizar de esa capa). Para edición con imágenes de referencia se añade la torre de visión de Qwen3-VL-32B (27 bloques, merger y 3 mergers DeepStack) y el codificador del VAE, siguiendo la receta de `MiniMaxH3ImageModularPipeline` de diffusers: etiqueta `Picture i:` y bloque de visión por imagen en el prompt, con los latentes VAE de cada imagen en la secuencia del transformador fijados en t = 0,999.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación disponible. La conversión sí documenta el proceso de cuantización: el DiT se mapea exactamente desde Q8_0 redondeando solo las escalas a bfloat16, manteniendo en BF16 las matrices que la release original deja a 16 bits; el codificador de texto se mapea desde Q4_K con `v_proj` y `down_proj` desde Q6_K. La inferencia usa seis pasos sin guidance y semillas compatibles con `sd-cli --rng cpu`.

## Capacidades

- Generación de imágenes texto-a-imagen con prompts en lenguaje natural.
- Edición y condicionamiento por imágenes de referencia (hasta tres, con etiquetas `Picture 1` a `Picture 3` en el prompt).
- Codificación de texto mediante Qwen3-VL-32B, lo que aporta comprensión de prompts complejos y multilingües (idiomas concretos no documentados).
- Ejecución en Apple Silicon con MLX, con dos modos de memoria: DiT completo en memoria (~25 GB) o transmisión de bloques desde SSD de dos en dos (~3 GB).
- Resultados deterministas entre pasos de memoria: la model card afirma que todas las configuraciones producen la misma imagen bit a bit.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; es un modelo exclusivamente de imagen.

## Casos de uso

- Generación de ilustraciones en local en un Mac de 16 GB: el modo de transmisión de bloques permite crear imágenes 512x640 en 62 s con 3,25 GB de pico, adecuado para prototipado y uso personal sin GPU dedicada.
- Edición de imágenes con referencias: la inclusión de la torre de visión y el codificador del VAE permite pasar hasta tres imágenes de referencia; en un M5 de 16 GB, una referencia de 1024x1024 con salida 1024x1024 tarda 116 s con 4,3 GB.
- Integración en la aplicación Shuttrr: el repositorio está construido específicamente para esa app (`shutter/families/h3image/`), que gestiona la descarga, la aceptación de licencia y los pasos de memoria.
- Evaluación de modelos de difusión de gran tamaño en hardware de consumo: útil para investigadores que quieran medir latencia, memoria y calidad de un DiT de 20B en Apple Silicon sin infraestructura de datacenter.
- Prototipado de pipelines texto-a-imagen con prompts largos y estructurados: el codificador Qwen3-VL-32B procesa prompts detallados capa a capa, lo que facilita experimentar con descripciones complejas.
- Generación reproducible en entornos de investigación: al ser determinista entre configuraciones de memoria y compatible con semillas de `sd-cli`, sirve para comparativas controladas de cuantización.
- No es adecuado para servicios alojados a terceros sin autorización expresa de MiniMax, ni para uso comercial por encima de 1 millón de USD de ingresos anualizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta mediciones de rendimiento de inferencia:

| Escenario | Hardware | Tiempo | Memoria (motor + app) |
|---|---|---|---|
| 512x640, DiT transmitido 2 bloques | MacBook Pro M5 16 GB (GPU 10 núcleos) | 62 s | 3,25 GB, sin crecimiento de swap |
| 1024x1024 (estimación) | MacBook Pro M5 16 GB | 45-60 s | no disponible |
| 1024x1024 con 1 referencia 1024x1024 | MacBook Pro M5 16 GB | 116 s | 4,3 GB |
| DiT completo en memoria | Mac con 48 GB o más | no disponible | ~26 GB |

## Requisitos de hardware

- VRAM/memoria unificada: ~3 GB en el modo de transmisión de bloques (DiT de dos en dos) y ~25-26 GB con el DiT completo residente.
- Hardware objetivo: Apple Silicon con MLX; probado en MacBook Pro M5 de 16 GB (GPU de 10 núcleos).
- Cabe en GPU de consumo Apple desde 16 GB de memoria unificada; para el modo completo se recomiendan 48 GB o más.
- No hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI; la única vía de despliegue descrita es Shuttrr sobre MLX.
- Latencia y throughput: 62 s por imagen 512x640 en el modo de mínima memoria; 45-60 s estimados para 1024x1024; 116 s con una imagen de referencia.
- Almacenamiento: el repositorio ocupa 45,9 GB, por lo que la transmisión desde SSD requiere espacio libre y una unidad rápida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Image-MLX-8bit-LowMem | ~20B (DiT + Qwen3-VL-32B recortado) | no disponible | Comunitaria MiniMax (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face, MLX |
| MiniMax-H3-Image (oficial) | ~20B | no disponible | Comunitaria MiniMax | Pesos oficiales de MiniMax |
| Versión GGUF para ComfyUI (fuente del DiT) | ~20B | no disponible | Comunitaria MiniMax | GGUF Q8_0 |
| minimax-h3-mlx (implementación de referencia) | ~20B | no disponible | Apache-2.0 (código) | GitHub |

## Limitaciones y advertencias

- Restricción territorial: la licencia excluye la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América; si el usuario está en uno de esos territorios debe contactar con MiniMax para obtener licencia.
- Restricción comercial: uso comercial permitido solo por debajo de 1 millón de USD de ingresos anualizados (incluidos afiliados); por encima, o para ofrecer un servicio alojado a terceros, se requiere autorización previa por escrito.
- Obligación de atribución en interfaz: cualquier producto o servicio comercial que lo use debe mostrar de forma prominente "MiniMax-H3-Image".
- Prohibición de entrenar otros modelos: las salidas no pueden usarse para mejorar ningún otro modelo de IA.
- Política de uso aceptable (Anexo A): exige divulgar claramente el contenido generado por IA en público y prohíbe la suplantación sin consentimiento, el uso militar y las decisiones automatizadas de alto riesgo.
- Redistribución: si se redistribuyen los archivos hay que incluir `LICENSE` y `NOTICE`, marcar los cambios propios y mantener los mismos términos.
- Riesgo de alucinación visual y sesgos: no hay documentación sobre sesgos del modelo base ni sobre fidelidad de prompts; al ser una recuantización, puede haber degradación de calidad frente a los pesos originales en BF16.
- Limitaciones de memoria: el modo de baja memoria depende de la velocidad del SSD y de la latencia de transmisión; el modo completo exige 48 GB o más.
- Es una conversión no oficial: el autor no es MiniMax; la model card indica que los archivos fueron modificados (convertidos y recuantizados), lo que debe tenerse en cuenta en producción.
- No hay información sobre idiomas soportados ni sobre longitud de contexto del codificador de texto.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/MiniMax-H3-Image-MLX-8bit-LowMem
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- MLX: https://github.com/ml-explore/mlx
- Shuttrr: https://github.com/sarthakrawool/shuttrr
- minimax-h3-mlx (implementación de referencia): https://github.com/mrbizarro/minimax-h3-mlx
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Licencia comercial de MiniMax: https://platform.minimax.io/console/license
