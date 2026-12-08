# Shourabhji500/Qwen-Image-2.1-Turbo-Quantized

## Resumen

Qwen-Image-2.1-Turbo-Quantized es un paquete de cuantizaciones del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, publicado por el usuario Shourabhji500 (bajo el identificador abenzerps en la model card). No se trata de un modelo entrenado desde cero, sino de una redistribucion de pesos cuantizados del modelo base de Qwen, orientada a reducir los requisitos de VRAM y facilitar el despliegue en entornos de consumo y en ComfyUI. El modelo base es una arquitectura de generacion visual de aproximadamente 7.115 millones de parametros (7B) que sigue la estela de la familia Qwen-Image.

La relevancia de esta publicacion radica en la variedad de formatos ofrecidos: GGUF en cinco niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors en FP8, INT8 ConvRot y NVFP4, y variantes MLX de 4, 6 y 8 bits para Apple Silicon. Esto permite ejecutar un modelo de difusion de 7B en GPUs de gama media e incluso en equipos con memoria unificada, manteniendo un esquema de generacion "turbo" de solo 8 pasos de denoising con CFG 1.

La generacion a 1024 x 1024 tarda, segun la model card, entre 10 y 20 segundos en GPU tras el calentamiento, dependiendo del hardware. El paquete incluye tambien los componentes auxiliares necesarios (text encoder Qwen3-VL de 8B y VAE) empaquetados para ComfyUI. La licencia es qwen-research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (text-to-image), base Qwen-Image-2.1-Turbo |
| Parametros totales | 7.115.124.736 (aproximadamente 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors FP8, INT8 ConvRot, NVFP4, MLX 4/6/8-bit |
| Idiomas soportados | No disponible (el text encoder es Qwen3-VL 8B, multilingue por herencia, pero no se especifica) |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | safetensors y GGUF; variantes MLX en safetensors |
| Tamano del repositorio | 91.4 GB (incluye todos los formatos y componentes auxiliares) |
| Pasos de denoising | 8 (esquema turbo), CFG = 1 |
| Resolucion de referencia | 1024 x 1024 |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1-Turbo es un modelo de difusion para generacion de imagenes condicionada por texto, con aproximadamente 7B de parametros en el modulo de difusion. La variante "Turbo" reduce el numero de pasos de denoising a 8 con CFG 1, lo que acelera drasticamente la inferencia frente a los esquemas clasicos de 20-50 pasos. El pipeline utiliza un text encoder Qwen3-VL de 8B (empaquetado en BF16, 17.53 GB, o INT8 ConvRot, 9.35 GB) y un VAE especifico (qwen_image_2.1_vae_bf16, 0.68 GB), ambos distribuidos junto al modelo de difusion para su uso en ComfyUI.

Esta publicacion concreta no entrena el modelo: aplica tecnicas de cuantizacion post-entrenamiento. Se ofrecen pesos GGUF con la cadena estandar de llama.cpp/stable-diffusion.cpp, safetensors en FP8 e INT8 ConvRot (con rotacion de convoluciones para preservar calidad), NVFP4 (formato de 4 bits de NVIDIA para Blackwell) y variantes MLX optimizadas para Apple Silicon. No se disponeugne de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o preferencia, ya que la model card se centra en el empaquetado y uso de las cuantizaciones.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 1024 x 1024 con 8 pasos de denoising y CFG 1.
- Generacion "turbo": inferencia rapida (10-20 segundos por imagen en GPU tras calentamiento).
- Generacion sin filtro de seguridad integrado ni checker de contenido, segun indica la model card del autor (el modelo base soporta generacion sin censura).
- Compatibilidad con ComfyUI mediante plantilla oficial "Qwen Image 2.1 Turbo - Text to Image".
- Compatibilidad con runtimes de linea de comandos via stable-diffusion.cpp (GGUF) y con MLX/MFLUX en Apple Silicon.
- Soporte de multiples precisiones para ajustar calidad y VRAM (desde Q4_0 de 4.13 GB hasta FP8 de 7.13 GB).
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio; es exclusivamente generacion de imagenes.

## Casos de uso

- Prototipado rapido de imagenes en estaciones de trabajo con GPU de consumo: con Q4_K_M (4.42 GB) o NVFP4 (4.20 GB) se puede cargar el modelo de difusion en GPUs de 8-12 GB de VRAM junto al text encoder cuantizado, generando imagenes de 1024 x 1024 en segundos.
- Integracion en pipelines de ComfyUI para produccion de contenido visual: la plantilla oficial y los formatos safetensors INT8 ConvRot permiten montar flujos reproducibles con seed fija y comparar variantes de cuantizacion.
- Generacion de imagenes en Mac con Apple Silicon: las variantes MLX 4-bit (4.00 GB) y 6-bit (5.78 GB) permiten ejecutar el modelo en memoria unificada mediante MFLUX, sin GPU dedicada.
- Creacion de assets para videojuegos o ilustracion conceptual: el esquema turbo de 8 pasos facilita iterar rapidamente sobre prompts y variaciones manteniendo la seed para comparaciones controladas.
- Despliegue en servidores sin GPU de altas prestaciones: el formato GGUF con stable-diffusion.cpp permite servir generacion de imagenes desde CPU o GPUs modestas, a costa de mayor latencia.
- Experimentacion en investigacion sobre cuantizacion de modelos de difusion: el paquete ofrece una matriz de precisiones (Q4_0 a FP8, NVFP4, MLX) sobre un mismo modelo base, util para estudiar el impacto de la cuantizacion en la calidad visual.
- Generacion de contenido sin restricciones para entornos controlados: al no incluir filtro integrado, encaja en flujos internos donde el filtrado se gestiona aguas arriba o aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una imagen de comparacion de benchmarks del modelo base (Qwen-Image-2.1), pero no se proporcionan los valores numericos en el texto. El unico dato de rendimiento concreto es el tiempo de generacion: 1024 x 1024 en aproximadamente 10-20 segundos en GPU tras el calentamiento, con 8 pasos y CFG 1.

## Requisitos de hardware

- VRAM estimada para el modulo de difusion: 4.13 GB (Q4_0), 4.42 GB (Q4_K_M), 5.35 GB (Q5_K_M), 6.29 GB (Q6_K), 7.69 GB (Q8_0), 7.13 GB (FP8), 7.26 GB (INT8 ConvRot), 4.20 GB (NVFP4).
- Componentes adicionales: text encoder Qwen3-VL 8B en BF16 (17.53 GB) o INT8 ConvRot (9.35 GB); VAE BF16 (0.68 GB). El total en VRAM depende de la combinacion elegida; con text encoder INT8 y difusion Q4_K_M se puede operar en el entorno de 14-16 GB.
- GPUs recomendadas: no especificadas en la model card. Por tamano, una RTX 4090 (24 GB) permite cargar text encoder BF16 y difusion en FP8 con holgura; GPUs de 12-16 GB requieren text encoder cuantizado y difusion en Q4/Q5.
- NVFP4 esta pensado para GPUs NVIDIA Blackwell (por ejemplo, serie RTX 50 o B200); en arquitecturas anteriores no es utilizable.
- Cabe en GPU de consumo: si, con cuantizaciones Q4/Q5 y text encoder INT8; las variantes MLX 4-bit/6-bit estan pensadas para memoria unificada de Apple Silicon.
- Opciones de despliegue: ComfyUI (GGUF via comfyui-gguf y safetensors), stable-diffusion.cpp para linea de comandos, MLX/MFLUX en macOS.
- Latencia y throughput: 10-20 segundos por imagen de 1024 x 1024 en GPU tras calentamiento, segun la model card; no se detalla el hardware de referencia ni el throughput en batch.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (generacion text-to-image de ~7B) con parametros, contexto y rendimiento verificables. El unico punto de referencia es el propio modelo base Qwen/Qwen-Image-2.1-Turbo, del que esta publicacion es una cuantizacion: mismos parametros (7.115 millones) y misma licencia qwen-research, pero mayor tamano en disco en BF16 y mayores requisitos de VRAM que las variantes aqui ofrecidas.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos del modelo base antes de cualquier despliegue productivo.
- Ausencia de filtro de seguridad integrado: la model card indica que el modelo base genera imagenes sin censura y sin checker de contenido, lo que traslada al operador la responsabilidad de moderar entradas y salidas.
- Riesgo de sesgos: no se documentan evaluaciones de sesgo del modelo base ni de las cuantizaciones; los sesgos del dataset original pueden persistir e incluso amplificarse con cuantizaciones agresivas.
- Calidad degradada en cuantizaciones bajas: Q4_0 y Q4_K_M reducen el tamano a costa de posible perdida de detalle; la model card recomienda Q4_K_M como punto de partida y no documenta comparaciones de calidad entre niveles.
- Dependencia de componentes externos: requiere text encoder Qwen3-VL 8B y VAE especificos; una version incorrecta del text encoder o del VAE rompe la generacion.
- Repositorio de 91.4 GB: la descarga completa es pesada; conviene descargar solo los archivos necesarios.
- Modelo de comunidad: publicado por un tercero (Shourabhji500/abenzerps), sin garantias de soporte oficial de Qwen; conviene verificar la integridad de los pesos frente al modelo base.
- Sin datos de benchmarks ni evaluaciones de calidad publicadas para estas cuantizaciones concretas.
- Idioma: no se especifican idiomas soportados para los prompts; el comportamiento multilingue depende del text encoder Qwen3-VL y no esta documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shourabhji500/Qwen-Image-2.1-Turbo-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio del autor en GitHub: https://github.com/abenzerps
- Solicitud de modelos: https://abenzerps.com/request-a-model/
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Plantilla oficial de workflow: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_turbo_t2i.json
- Archivos de cuantizacion (ejemplos): https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized/blob/main/qwen-image-2.1-turbo-Q4_K_M.gguf y https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized/blob/main/qwen-image-2.1-turbo-int8_convrot.safetensors
