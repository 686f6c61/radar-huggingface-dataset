# prcr98/suvereign-ru-anime-dit-0.4b

## Resumen

Sovereign Russian Anime Portrait Generator (0.4B) es un modelo de generación de imágenes texto-a-imagen desarrollado por el usuario prcr98, orientado específicamente a la creación de retratos de estilo anime a partir de prompts en ruso. El modelo se presenta como "plenamente soberano", es decir, entrenado desde cero sin reutilizar pesos preentrenados de otros modelos, lo que incluye tokenizador, autoencoder, codificador de texto y generador de difusión. Genera imágenes a resolución fija de 512×512 píxeles.

La arquitectura sigue el paradigma Sana-DiT: un transformer de difusión con 0,4 mil millones de parámetros, 22 capas, dimensión 1024, patch size de 1 y atención con RoPE 2D, entrenado mediante Rectified Flow con el optimizador Muon. Se complementa con un autoencoder DC-AE personalizado de aproximadamente 28 millones de parámetros y un codificador de texto transformer de 8 capas y unos 35 millones de parámetros, calentado mediante SigLIP.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo de pipeline completo entrenado desde cero para un idioma concreto (ruso), sin dependencia de CLIP/T5 multilingües; por otro, incluye exportación a ONNX en FP16 para inferencia en navegador mediante WebGPU, lo que facilita el despliegue sin servidor. La licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sana-DiT (transformer de difusión) con Rectified Flow; autoencoder DC-AE; codificador de texto transformer de 8 capas |
| Parámetros totales | 0,4B en el generador; ~28M en el DC-AE; ~35M en el codificador de texto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizador con vocabulario de 4096 tokens; longitud máxima no especificada) |
| Tipos de cuantización | FP16 (exportación ONNX); no se documentan otras |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (FP16) |

## Arquitectura y entrenamiento

El stack se compone de cuatro piezas entrenadas de forma independiente y encadenadas. El tokenizador es un SentencePiece Unigram con vocabulario de 4096 tokens, normalización nfkc_cf y token especial de dropout para CFG. El autoencoder es un DC-AE personalizado con factor de compresión f=16 y 32 canales latentes, regularizado con EQ-VAE y Focal Frequency Loss. El codificador de texto es un transformer de 8 capas con d=512, RoPE 1D, SwiGLU y RMSNorm, inicializado mediante calentamiento con SigLIP. El generador es un Sana-DiT de 0,4B parámetros, 22 capas, d=1024, patch_size=1, RoPE 2D, QK-Norm y adaLN-Zero.

El entrenamiento del generador emplea Rectified Flow con el optimizador Muon. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card indica explícitamente que no se usaron pesos preentrenados en ninguna de las etapas. Se exportan grafos ONNX en FP16 para ejecución con ONNX Runtime Web sobre WebGPU.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución fija de 512×512 píxeles.
- Especialización en retratos de estilo anime.
- Comprensión de prompts exclusivamente en ruso.
- Control de generación mediante guidance scale (CFG), número de pasos de muestreo y timestep shift.
- Inferencia en navegador mediante ONNX Runtime Web y WebGPU, con pesos en FP16.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe más allá del ruso.

## Casos de uso

- Generación de avatares anime para comunidades rusohablantes: el modelo acepta prompts en ruso y produce retratos de 512×512, adecuado para foros, chats y perfiles donde el idioma de entrada es ruso.
- Prototipado de personajes para novelas visuales o juegos indie: con CFG 4.5 y 35 pasos se obtienen variaciones consistentes de un mismo personaje a partir de descripciones textuales en ruso.
- Demos web sin backend: la exportación ONNX FP16 con WebGPU permite ejecutar la inferencia directamente en el navegador del usuario, útil para portfolios o demostraciones interactivas sin coste de servidor GPU.
- Ilustración de contenido para blogs y redes en ruso: generación rápida de imágenes de cabecera o ilustraciones de estilo anime a partir de descripciones en ruso, con licencia Apache 2.0 que permite uso comercial.
- Investigación en modelos de difusión entrenados desde cero: el stack completo (tokenizador, DC-AE, text encoder y DiT) sirve como referencia reproducible para estudiar pipelines soberanos por idioma.
- Fine-tuning sobre estilos concretos: al estar liberado en Apache 2.0 y con pesos PyTorch, puede servir de base para ajuste fino en un estilo de anime específico o para ampliar el vocabulario ruso del tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,8-1,2 GB para los pesos del generador (0,4B) más el autoencoder y el codificador de texto; en la práctica, entre 2 y 3 GB incluyendo activaciones a 512×512.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta ONNX (por ejemplo, integradas recientes o dedicadas de gama media); para la ruta PyTorch, GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas vía WebGPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) para navegador; PyTorch para servidor o escritorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto/idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign RU Anime DiT 0.4B | 0,4B (generador) | 512×512 | Ruso | Apache 2.0 | Hugging Face, ONNX |
| Sana (original) | 0,6B / 1,6B / 4,8B | hasta 4096×4096 | Inglés principalmente | Permisiva (según variante) | Hugging Face |
| Stable Diffusion 1.5 | ~0,86B (UNet) | 512×512 | Inglés | CreativeML OpenRAIL-M | Hugging Face |
| PixArt-α | ~0,6B | 1024×1024 | Inglés | Permisiva | Hugging Face |

La comparativa se limita a parámetros, resolución, idioma y licencia; no hay datos de benchmarks publicados para este modelo que permitan comparar calidad. Frente a Sana y PixArt-α, la diferencia principal es la especialización monolingüe en ruso y el entrenamiento desde cero. Frente a Stable Diffusion 1.5, la licencia Apache 2.0 es más permisiva para uso comercial.

## Limitaciones y advertencias

- Modelo monolingüe: solo acepta prompts en ruso; los prompts en otros idiomas probablemente produzcan resultados degradados o aleatorios.
- Resolución fija de 512×512; no se documenta soporte para otras resoluciones o relaciones de aspecto.
- Especializado en retratos anime; el rendimiento en otros dominios (fotografía realista, paisajes, texto en imagen) no está documentado y probablemente sea limitado.
- Riesgo de sesgos: al entrenarse desde cero, los sesgos del dataset de entrenamiento (no especificado) pueden reflejarse en la diversidad de rostros, estilos y representaciones.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir anatomía incorrecta, artefactos en manos y ojos, o elementos incoherentes con el prompt.
- Sin datos de benchmarks ni de evaluación de calidad; el rendimiento real no está validado de forma independiente.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento activo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la procedencia del dataset de entrenamiento ni sobre posibles reclamaciones de terceros.
- No se documentan limitaciones de longitud de prompt más allá del vocabulario de 4096 tokens del tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/prcr98/suvereign-ru-anime-dit-0.4b
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
