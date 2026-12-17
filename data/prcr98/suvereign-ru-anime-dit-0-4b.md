# prcr98/suvereign-ru-anime-dit-0.4b

## Resumen

Sovereign Russian Anime Portrait Generator (0.4B) es un modelo de generacion de imagenes texto-a-imagen desarrollado por el usuario prcr98, disenado para generar retratos de estilo anime a partir de prompts en ruso. El modelo se entrena desde cero, sin usar pesos preentrenados, lo que lo convierte en un ejercicio de investigacion reproducible sobre pipelines completos de difusion en un idioma y dominio acotados.

El stack tecnico combina un tokenizador SentencePiece Unigram de 4 096 tokens, un autoencoder DC-AE personalizado de ~28M de parametros, un encoder de texto Transformer de 8 capas (~35M de parametros) y un generador Sana-DiT de 0.4B de parametros con 22 capas, entrenado mediante Rectified Flow con el optimizador Muon. El modelo opera a resolucion fija de 512x512 y exporta grafos ONNX en FP16 para inferencia en navegador via WebGPU.

Su relevancia radica en ser una implementacion completa y autocontenida del stack Sana para un caso de uso especifico (anime ruso), con licencia Apache 2.0 y soporte de despliegue en WebGPU, lo que facilita su inspeccion y reproduccion academica. No obstante, el repositorio no registra descargas ni likes, y no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sana-DiT (Diffusion Transformer) con Rectified Flow; autoencoder DC-AE; text encoder Transformer |
| Parametros totales | ~0.4B en el generador DiT; ~35M en el text encoder; ~28M en el DC-AE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el text encoder procesa prompts de longitud variable; no se especifica maximo) |
| Tipos de cuantizacion | FP16 (grafos ONNX); no se documentan otras |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Sana-DiT: un Diffusion Transformer de 22 capas con dimension oculta d=1024, patch_size=1, 2D-RoPE, QK-Norm y adaLN-Zero, entrenado con el metodo Rectified Flow y el optimizador Muon. El text encoder es un Transformer Encoder de 8 capas con d=512, 1D-RoPE, SwiGLU y RMSNorm, inicializado/calentado mediante SigLIP. El autoencoder es un DC-AE custom (factor de compresion f=16, C=32) con regularizacion EQ-VAE y Focal Frequency Loss. El tokenizador es SentencePiece Unigram con vocabulario de 4 096 tokens, normalizacion nfkc_cf y token especial de CFG drop.

El entrenamiento se realiza integramente desde cero, sin pesos preentrenados, lo que implica que el text encoder no parte de un modelo multimodal de gran escala sino de un calentamiento via SigLIP. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion fija de 512x512.
- Interpretacion de prompts en ruso exclusivamente (idioma declarado: ru).
- Generacion de retratos de estilo anime.
- Inferencia en navegador mediante ONNX Runtime Web y WebGPU (grafos FP16).
- Control de generacion mediante CFG (guidance scale 4.5 recomendado), timestep shift 2.5 y 35 pasos de muestreo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.
- No se documenta capacidad multilingue: solo ruso.

## Casos de uso

- Generacion de avatares de anime para comunidades rusohablantes: el modelo produce retratos 512x512 a partir de prompts en ruso, adecuado para foros, chats y perfiles donde se requiera coherencia de estilo anime y no se necesite alta resolucion.
- Prototipado de personajes para proyectos indie: con 0.4B de parametros y licencia Apache 2.0, permite iterar rapidamente sobre disenos de personajes sin coste de licencia y con pesos inspeccionables.
- Demos web sin servidor: los grafos ONNX FP16 y el soporte WebGPU permiten ejecutar la generacion directamente en el navegador del usuario, util para demos interactivas o entornos con restricciones de privacidad de datos.
- Investigacion academica sobre pipelines de difusion desde cero: al documentar tokenizador, autoencoder, text encoder y DiT con hiperparametros concretos (22 capas, d=1024, Muon, Rectified Flow), sirve como referencia reproducible para estudiar entrenamiento de modelos generativos en idiomas de bajos recursos.
- Generacion de ilustraciones para contenido en ruso: adecuado para blogs, redes sociales o material editorial que requiera imagenes anime con prompts nativos en ruso, evitando traduccion intermedia.
- Experimentacion con cuantizacion y despliegue ONNX: el repositorio incluye grafos exportados en FP16, lo que facilita probar pipelines de inferencia en WebGPU y comparar con despliegues PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un DiT de 0.4B en FP16 requiere aproximadamente 0.8 GB solo para pesos del generador, mas el autoencoder (~28M) y el text encoder (~35M); el total del stack en FP16 ronda 1-2 GB, aunque no se documenta la huella real de inferencia.
- GPU recomendadas: no disponible. El soporte WebGPU sugiere compatibilidad con GPUs de navegador (integradas o dedicadas con WebGPU habilitado), pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 0.4B, pero no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) documentado; PyTorch (.pt) para inferencia local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se basa en la familia Sana (Sana-DiT), pero no se aportan metricas que permitan comparar rendimiento con alternativas como Sana, SDXL o modelos de anime especializados. Por tanto, la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse desde cero con un dataset no especificado, existe riesgo de sesgos en la representacion de rostros y estilos.
- Riesgo de alucinacion: inherente a los modelos generativos de imagen; no se documentan tasas de fallo ni evaluaciones cualitativas.
- Limitaciones de contexto o idioma: solo ruso; no se garantiza interpretacion de prompts en otros idiomas. La resolucion esta fija en 512x512 y no se documenta soporte de otras resoluciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta condiciones adicionales sobre el dataset de entrenamiento ni sobre los pesos derivados.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin benchmarks publicados ni evaluaciones independientes; no se documenta el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar robustez y calidad. El pipeline depende de ONNX Runtime Web/WebGPU para el modo navegador, con compatibilidad variable segun navegador y GPU.

## Enlaces

- Hugging Face: https://huggingface.co/prcr98/suvereign-ru-anime-dit-0.4b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
