# ParavisseOfPervasive/Daworng-Image-1.0-MiniDiT-70M-FlowMatch

## Resumen

Daworng-Image-1.0-MiniDiT-70M-FlowMatch es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por ParavisseOfPervasive y entrenado desde cero. Emplea una arquitectura Mini-DiT (diffusion transformer compacto) de 70,93 millones de parametros con mecanismos 2D RoPE, QK-Norm, AdaLN-Zero y cross-attention, y se entrena mediante Latent Flow Matching con Classifier-Free Guidance, muestreo temporal logit-normal y EMA.

El modelo genera imagenes de 256x256 pixeles en espacio latente (4x32x32 con patch_size=2) y utiliza dos componentes congelados: el codificador de texto google/siglip-base-patch16-224 (context_dim=768, longitud maxima 64 tokens) y el VAE stabilityai/sd-vae-ft-mse. Su relevancia radica en ser un proyecto from-scratch de codigo y pesos abiertos bajo licencia Apache 2.0, con checkpoint publicado en el step 16.088, lo que lo hace util como referencia educativa y como base ligera para experimentacion en generacion de imagenes con presupuesto computacional reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mini-DiT (diffusion transformer) con 2D RoPE, QK-Norm, AdaLN-Zero y cross-attention |
| Parametros totales | 70,93 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max_length del codificador textual SigLIP) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 y checkpoint completo) |
| Idiomas soportados | no disponible (recomendado usar prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); el repo incluye tambien exportacion ONNX segun tags |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de tipo Mini-DiT con 70,93 M de parametros. Incorpora 2D RoPE para codificacion posicional espacial, QK-Norm para estabilizar la atencion, AdaLN-Zero para inyectar condicionamiento y cross-attention hacia las representaciones del codificador textual SigLIP. La generacion opera en espacio latente de 4x32x32 con patch_size=2, produciendo imagenes de 256x256 pixeles tras decodificar con el VAE sd-vae-ft-mse.

El entrenamiento se realiza desde cero con Latent Flow Matching, Classifier-Free Guidance (CFG), muestreo temporal logit-normal y EMA. El codificador de texto (SigLIP base patch16-224) y el VAE estan congelados. El checkpoint publicado corresponde al step 16.088. La model card recomienda prompts en ingles detallados (mas de 8 palabras) con sampler heun y cfg_scale=3.5. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en ingles (256x256).
- Condicionamiento textual via SigLIP con hasta 64 tokens de contexto.
- Soporte de Classifier-Free Guidance ajustable (cfg_scale recomendado de 3,5).
- Muestreo con scheduler heun (recomendado por el autor).
- Pesos EMA en fp16 listos para inferencia y checkpoint completo para reanudar entrenamiento.
- Exportacion ONNX mencionada en los tags del repositorio.
- No dispone de tool calling, capacidades de agente, vision de entrada ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de text-to-image en entornos con GPU de gama media: con 70,93 M de parametros y resolucion 256x256, el modelo cabe en GPUs consumer y permite iterar sobre prompts y configuraciones de CFG sin gran coste computacional.
- Investigacion educativa sobre flow matching: al estar entrenado desde cero y publicar el checkpoint completo (latest.pt), sirve para estudiar el efecto de EMA, logit-normal time sampling y CFG en un transformer de difusion pequeno.
- Generacion de miniaturas y placeholders: util para producir imagenes de baja resolucion en pipelines de prototipado web o generacion de assets temporales.
- Fine-tuning y experimentos de destilacion: su tamano reducido lo convierte en una base manejable para probar tecnicas de aceleracion (destilacion, schedulers, cuantizacion) antes de escalar a modelos mayores.
- Benchmark de infraestructura de inferencia: al incluir exportacion ONNX y pesos fp16, permite medir latencias y throughput en distintos runtimes (PyTorch, ONNX Runtime) con un modelo de referencia ligero.
- Generacion condicionada con SigLIP: aprovecha el codificador SigLIP congelado para experimentar con prompts largos (hasta 64 tokens) y comparar su comportamiento frente a CLIP en tareas text-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos del transformer en fp16 (70,93 M de parametros); hay que sumar el VAE sd-vae-ft-mse y el codificador SigLIP base, con lo que el total practico se situa en torno a 2-3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter (A100, H100) aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, incluidas GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: PyTorch (libreria declarada), ONNX Runtime (tag onnx en el repo); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto textual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daworng-Image-1.0-MiniDiT-70M-FlowMatch | 70,93 M | 256x256 | 64 tokens (SigLIP) | Apache 2.0 | Hugging Face (repo publico) |
| SD-Turbo / SD 1.5 (referencia) | ~860 M (UNet) | 512x512 | 77 tokens (CLIP) | CreativeML OpenRAIL-M | Hugging Face |
| PixArt-Alpha (referencia DiT) | ~600 M | 512-1024 | 120 tokens (T5) | OpenRAIL++ | Hugging Face |

Nota: los datos de los modelos de referencia se incluyen a modo orientativo; no se dispone de comparativas de rendimiento publicadas para este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion limitada a 256x256, insuficiente para la mayoria de aplicaciones de produccion que requieren 512 o 1024 px.
- Entrenado desde cero con un presupuesto pequeno (70,93 M de parametros, step 16.088); la calidad esperada es inferior a la de modelos de difusion de mayor escala.
- La model card recomienda prompts en ingles de mas de 8 palabras; el rendimiento con otros idiomas no esta documentado.
- Riesgo de alucinacion visual y artefactos propios de un modelo de difusion pequeno y poco entrenado.
- No se documentan sesgos especificos ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos de representacion.
- Licencia Apache 2.0 permite uso comercial, pero al depender de SigLIP (Apache 2.0) y sd-vae-ft-mse (CreativeML OpenRAIL-M) conviene revisar las condiciones del VAE para usos comerciales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.
- No hay benchmarks publicados que permitan validar la calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ParavisseOfPervasive/Daworng-Image-1.0-MiniDiT-70M-FlowMatch
- Codificador textual: https://huggingface.co/google/siglip-base-patch16-224
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
