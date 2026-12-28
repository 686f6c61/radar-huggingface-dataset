# xThr45hx/RealisticVision6-Hyper4-Tensor_G6

## Resumen

RealisticVision6-Hyper4-Tensor_G6 es un paquete de compilacion para NPU del modelo de difusion Realistic Vision V6.0 B1 (un fine-tune fotorrealista de Stable Diffusion 1.5) al que se le ha fusionado la LoRA Hyper-SD de 4 pasos y el VAE sd-vae-ft-mse. Lo publica el usuario xThr45hx en Hugging Face y esta orientado especificamente a la NPU del SoC Google Tensor G6, presente en la familia Pixel 11, con el objetivo de ejecutar generacion texto-a-imagen en el propio dispositivo (on-device) sin depender de la nube.

El modelo resuelve el problema de la inferencia de difusion en hardware movil de recursos limitados: la combinacion de Hyper-SD reduce el muestreo a 4 pasos sin CFG y los programas se compilan para la NPU, alcanzando segun el autor entre 4,5 y 5 segundos por imagen de 512x512 en un Pixel 11 Pro XL (642 ms por pasada de UNet, ~1,2 s de VAE y 42 ms de CLIP). Es relevante ahora porque demuestra un flujo completo de despliegue de difusion en NPU de telefono con pesos INT8 y verificacion numerica frente a PyTorch, aunque requiere permisos de root para cargar el text encoder.

El repositorio tiene 2,1 GB, 33 descargas y una licencia CreativeML Open RAIL-M sujeta a las restricciones de uso del Anexo A. El checkpoint se etiqueta como orientado a contenido adulto (not-for-all-adult-audiences) y su uso principal declarado es la generacion fotorealista de retratos y escenas a 512x512 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + VAE + text encoder CLIP típicos de Stable Diffusion 1.5, con LoRA Hyper-SD fusionada; artefactos compilados para NPU (Tensor G6) |
| Parametros totales | no disponible (repo de 2,1 GB; base SD 1.5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen; el texto de prompt se procesa con el text encoder CLIP) |
| Tipos de cuantizacion | CLIP con pesos INT8 (weight-only); UNet y VAE compilados para NPU; no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-m (con restricciones de uso del Anexo A); Hyper-SD: licencia ByteDance para modelos basados en SD; sd-vae-ft-mse: MIT |
| Formato de pesos | paquetes compilados propietarios para NPU organizados en `clip/`, `unet/`, `vae/`, `taesd/` mas `vocab.json` y `merges.txt` (no son safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de SG161222/Realistic_Vision_V6.0_B1_noVAE, un fine-tune de SD 1.5 orientado a fotorrealismo, al que se le fusiona la LoRA Hyper-SD de ByteDance para muestreo en pocos pasos (4 pasos, DDIM con el sampler indicado como `ddim 4 1.0`), y se usa el VAE stabilityai/sd-vae-ft-mse. La pipeline declarada es text-to-image y la resolucion de referencia es 512x512. No se documenta informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO.

La novedad tecnica de este repositorio es el despliegue: los pesos se exportan y compilan a programas para la NPU del Tensor G6. Segun el autor, las exportaciones igualaban a PyTorch con un coseno de 1.000000 en UNet y VAE antes de compilar, mientras que el text encoder es una compilacion propia INT8 weight-only (coseno en CPU frente a fp32 de 0,99955) porque el checkpoint original no comparte el text encoder de SD 1.5. Se incluye ademas TAESD (`taesd/`) para decodificacion rapida, que reduce el tiempo total en aproximadamente 1 segundo por imagen.

## Capacidades

- Generacion de imagen fotorrealista texto-a-imagen a 512x512 con muestreo de 4 pasos sin CFG.
- Decodificacion rapida opcional mediante TAESD.
- Inferencia on-device en la NPU del Google Tensor G6 (familia Pixel 11), con el binario `sd_gen` del repositorio `pixel-tensor-npu`.
- Text encoder propio con cuantizacion INT8 para el prompt.
- Mecanismo de seguridad: el paquete incluye el marcador `unet/adult_capable` y `sd_gen` rechaza prompts que mencionen a menores, ademas de todo contenido sexual con menores.
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion privada de imagenes en el telefono: el modelo permite producir imagenes fotorrealistas sin enviar los prompts a servidores externos, ya que la inferencia se ejecuta en la NPU del Pixel 11 en unos 4,5-5 segundos.
- Aplicaciones de edicion o creacion de contenido sin conexion: util en escenarios sin cobertura o con restricciones de privacidad, porque todo el calculo (UNet, VAE, CLIP) reside en el dispositivo.
- Retratos y avatares estilizados: la base Realistic Vision V6.0 B1 esta afinada para realismo fotografico, adecuada para generar retratos de perfil o ilustraciones realistas a 512x512.
- Experimentacion con difusion en hardware heterogeneo: permite a desarrolladores validar el flujo de compilacion a NPU y comparar latencias entre UNet, VAE y CLIP en el Tensor G6.
- Pruebas de prototipado de pipelines de imagen en movil: con `sd_gen` y los pesos en el mismo directorio, sirve para medir tiempos de carga inicial, de cada pasada de UNet y del decodificador TAESD.
- Casos que requieran latencia baja por paso: la combinacion Hyper-SD a 4 pasos reduce el numero de pasadas de UNet frente al muestreo clasico de SD 1.5, util para previsualizaciones rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de latencia en un Pixel 11 Pro XL:

| Medicion | Valor |
|---|---|
| Pasada de UNet | 642 ms |
| Decodificacion VAE | ~1,2 s |
| Text encoder CLIP | 42 ms |
| Tiempo total por imagen | ~4,5-5 s (incluida la primera carga) |
| Ahorro con TAESD | ~1 s por imagen |
| Coseno export vs PyTorch (UNet, VAE) | 1.000000 |
| Coseno CPU INT8 CLIP vs fp32 | 0,99955 |

## Requisitos de hardware

- Hardware objetivo: NPU del SoC Google Tensor G6, presente en la familia Pixel 11 (mediciones realizadas en Pixel 11 Pro XL). No se documenta ejecucion en GPU NVIDIA, AMD ni en CPU.
- VRAM o memoria: no se especifica requisito de memoria, aunque el repo pesa 2,1 GB y en el comando de ejemplo se usan variables `G6_WL_MEM=6` y `G6_WL_TPU=6`.
- Requiere permisos de root de momento: el autor indica que sin root el cargador se detiene en el text encoder (probado el 27 de diciembre de 2026).
- Despliegue: binario propio `sd_gen` del proyecto https://github.com/xThr45hx-npu/pixel-tensor-npu (aplicacion `apps/imggen`), invocado con `--models . --unet unet --vae vae --clip clip`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Modelos comparables en el mismo dispositivo: el autor recomienda SD15-Hyper4-Tensor_G6 para uso solo para todos los publicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RealisticVision6-Hyper4-Tensor_G6 (este) | no disponible (base SD 1.5, repo de 2,1 GB) | no aplica | creativeml-openrail-m | Hugging Face, orientado a Tensor G6 NPU |
| SD15-Hyper4-Tensor_G6 | no disponible | no aplica | no disponible en la informacion | Hugging Face, mismo autor, recomendado para SFW |
| SG161222/Realistic_Vision_V6.0_B1_noVAE | no disponible | no aplica | no disponible en la informacion | Hugging Face, checkpoint base sin compilacion NPU |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con estas alternativas; la diferenciacion principal es el formato compilado para NPU y la fusion de Hyper-SD a 4 pasos.

## Limitaciones y advertencias

- Contenido adulto: el propio autor advierte que el checkpoint es adult-leaning y que un prompt neutro de retrato de mujer produjo desnudez parcial en 2 de 2 semillas en sus pruebas. Esta marcado como `adult_capable` y no es apto para entornos infantiles ni para produccion sin filtros.
- Licencia CreativeML Open RAIL-M con restricciones de uso del Anexo A: obliga a aplicar las restricciones de uso, y la distribucion debe mantener los avisos de licencia de Hyper-SD (ByteDance) y MIT de sd-vae-ft-mse. No es una licencia permisiva sin condiciones.
- Requiere root en el dispositivo: la carga del text encoder no funciona sin permisos elevados en la version documentada.
- Portabilidad limitada: los pesos estan compilados para la NPU del Tensor G6 (Pixel 11); no son utilizables directamente en GPUs de escritorio ni en otros SoC sin recompilacion.
- No se documentan idiomas soportados, sesgos conocidos ni evaluaciones de fidelidad o alucinacion (en difusion, artefactos y prompts ignorados).
- Con cuantizacion INT8 en el text encoder, el coseno frente a fp32 es 0,99955, lo que puede introducir ligeras variaciones en la interpretacion de prompts.
- El repo tiene solo 33 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/RealisticVision6-Hyper4-Tensor_G6
- Checkpoint base: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- LoRA Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Version SFW recomendada: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Herramienta de ejecucion: https://github.com/xThr45hx-npu/pixel-tensor-npu (aplicacion `apps/imggen`, comando `sd_gen`)
- Licencia: archivos `LICENSE` y `LICENSE-Hyper-SD.md` incluidos en el repositorio
