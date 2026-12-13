# skx618/FastVideo-FastH3-8-Step-V2-NVFP4

## Resumen

FastVideo-FastH3-8-Step-V2-NVFP4 es un checkpoint de despliegue cuantizado del modelo de generación de vídeo (con audio sincronizado) FastVideo/FastH3-8-Step-V2, publicado por el usuario skx618. Se trata de una derivación de inferencia que aplica cuantización NVFP4 (W4A4) calibrada con NVIDIA Model Optimizer sobre el denoiser y el decodificador del VAE de vídeo, manteniendo en BF16/FP32 el codificador de texto, las rutas de atención del denoiser, las convoluciones, las normalizaciones y el decodificador de audio. El objetivo es reducir el coste de memoria y cómputo del modelo original sin reentrenar, para su despliegue en infraestructura con GPUs Blackwell.

El modelo genera vídeo y audio sincronizados en ocho pasadas del transformer (eight-step), con contrato de ejecución VSA-H3: shift del scheduler de vídeo de 10 y esparsidad VSA de 0,8. El checkpoint está empaquetado en el formato unificado de Hugging Face de Model Optimizer y se sirve con la librería UniServe, que detecta automáticamente la configuración de cuantización.

Es relevante porque demuestra una ruta práctica de cuantización NVFP4 de extremo a extremo para un modelo de vídeo de gran tamaño (repositorio de 188,1 GB), con calibración sobre 1.000 prompts y trayectorias completas de denoising, y con mediciones de deriva publicadas por el autor. No obstante, esas mediciones no constituyen una validación de calidad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (denoiser H3) con VAE de video y decodificador de audio; cuantizacion NVFP4 W4A4 en proyecciones seleccionadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, W4A4) con escalas de bloque K16 FP8 E4M3, escalas de tensor FP32 y escalas de activacion estaticas; resto en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (license: other) |
| Formato de pesos | safetensors (layout unificado de NVIDIA Model Optimizer); libreria uniserve |

## Arquitectura y entrenamiento

El modelo base es un generador texto-a-vídeo con audio sincronizado basado en un denoiser transformer de 50 bloques MLP con gate (fused gate/up y down), atención con 56 cabezas y un VAE de vídeo cuyo decodificador contiene 36 bloques transformer. La generación se realiza en ocho pasadas del transformer, con scheduler de vídeo con shift 10 y esparsidad VSA de 0,8. Este checkpoint no reentrena el modelo: aplica cuantización post-entrenamiento con NVIDIA Model Optimizer (commit `6a4b3f147e14a6fec690fedbced8df402344085d`) sobre las proyecciones fused gate/up y down de los 50 MLP del denoiser y sobre las proyecciones qkv, atención-output, fused gate/up y down de los 36 bloques del decodificador del VAE de vídeo.

La calibración se realizó con 1.000 prompts, trayectorias completas de ocho forwards de denoising y decodificación VAE en la distribución de despliegue. Se usan valores E2M1, escalas de bloque K16 FP8 E4M3, escalas de tensor FP32 y escalas de activación derivadas de la calibración. Permanecen en BF16/FP32 la atención del denoiser, el codificador de texto, el token refiner, la modulación, las normalizaciones, las fronteras de latentes y condicionamiento, las convoluciones, las rutas residuales/afines y el decodificador de audio. El despliegue no requiere Model Optimizer y rechaza presets de precisión en tiempo de ejecución o anulaciones de componentes que entren en conflicto con los pesos calibrados.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 1344×768, 24 fps y duración de 5 segundos en las muestras de validación.
- Generación de audio sincronizado con el vídeo (text-to-audio-video) en una sola pasada de generación.
- Generación en ocho pasos del transformer (eight-step), lo que reduce el coste de inferencia frente a muestreos de muchos pasos.
- Ejecución con esparsidad VSA de 0,8, conservando el contrato de ejecución del modelo fuente.
- Cuantización NVFP4 calibrada para despliegue en GPUs NVIDIA Blackwell (contrato de ejecución de cuatro B200).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo de 5 segundos a 1344×768 y 24 fps con audio sincronizado, adecuado para prototipos de anuncios y piezas de redes sociales sin pipeline separado de audio.
- Previsualización de guiones y storyboards: convertir descripciones textuales en clips con sonido para validar ritmo y puesta en escena antes de producir.
- Creación de contenido para vídeo musical o doblaje: la generación conjunta de audio y vídeo permite alinear voz o ambiente con la imagen en una sola inferencia.
- Generación de material de formación y demos técnicas: clips cortos con audio para documentación de producto o tutoriales internos.
- Investigación en generación audiovisual: el checkpoint cuantizado permite estudiar el efecto de NVFP4 sobre la calidad de vídeo y audio con un coste de memoria menor que el modelo BF16.
- Pruebas de despliegue en infraestructura Blackwell: sirve como referencia para validar pipelines UniServe con cuantización ModelOpt en entornos de cuatro B200.
- Prototipado de efectos y transiciones: la ventana de 5 segundos y 24 fps facilita iteraciones rápidas sobre planos cortos con audio.

## Benchmarks y rendimiento

El autor publica métricas de validación comparando cinco muestras generadas desde este checkpoint con cinco muestras de referencia de misma semilla y mismo prompt (5 segundos, 1344×768, 24 fps, audio/vídeo sincronizado):

| Metrica | Valor medio (5 pares) |
|---|---|
| PSNR RGB | 11,92 dB |
| SSIM | 0,3647 |
| LPIPS (AlexNet) | 0,5184 |
| Coseno log-mel de audio | 0,9346 |

Estas métricas describen deriva de trayectoria y viabilidad de generación, no una aceptación de calidad sobre datos independientes; el autor no reclama equivalencia perceptual. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 188,1 GB y el autor indica un contrato de ejecución de cuatro GPUs B200.
- GPU recomendadas: NVIDIA B200 (contrato de cuatro unidades); el número de GPUs debe dividir las 56 cabezas de atención de H3.
- Compatibilidad con GPU de consumo: no disponible; la cuantización NVFP4 y el tamaño del checkpoint apuntan a GPUs de centro de datos Blackwell.
- Opciones de despliegue: UniServe (`uniserve serve skx618/FastVideo-FastH3-8-Step-V2-NVFP4 --served-model-name MiniMax-H3 --dtype bfloat16`); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles; solo se indica que la generación usa ocho forwards del transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastVideo-FastH3-8-Step-V2-NVFP4 (este) | no disponible | no disponible | NVFP4 W4A4 calibrada | MiniMax H3 Community | Hugging Face (UniServe) |
| FastVideo/FastVideo-FastH3-8-Step-V2 (base) | no disponible | no disponible | BF16/FP32 | MiniMax H3 Community | Hugging Face |
| Otros modelos text-to-video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de validación se calcularon sobre prompts del conjunto de calibración, por lo que no constituyen una evaluación de calidad sobre datos retenidos; el autor no reclama equivalencia perceptual con el modelo base.
- La deriva medida es apreciable (PSNR 11,92 dB, SSIM 0,3647, LPIPS 0,5184), lo que puede implicar diferencias visibles respecto al modelo BF16.
- La licencia MiniMax H3 Community impone condiciones de uso; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El checkpoint rechaza presets de precisión en tiempo de ejecución y anulaciones de componentes; no admite configuraciones que contradigan sus pesos y escalas calibrados.
- Requiere un número de GPUs que divida las 56 cabezas de atención y está orientado a cuatro B200; no se documenta viabilidad en GPUs de consumo.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de generación audiovisual, el riesgo principal es la generación de contenido no fiel al prompt.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/skx618/FastVideo-FastH3-8-Step-V2-NVFP4
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/skx618/FastVideo-FastH3-8-Step-V2-NVFP4/blob/main/LICENSE
- NVIDIA Model Optimizer (referenciado en la model card; commit `6a4b3f147e14a6fec690fedbced8df402344085d`): no disponible como enlace en la información proporcionada.
- UniServe (librería de despliegue): no disponible como enlace en la información proporcionada.
