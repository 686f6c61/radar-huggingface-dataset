# xThr45hx/RealisticVision6-Hyper4-Tensor_G6

## Resumen

RealisticVision6-Hyper4-Tensor_G6 es un paquete de programas NPU compilados para el acelerador Tensor G6 de Google (familia Pixel 11) que integra el modelo de difusion Realistic Vision V6.0 B1 (un fine-tune fotorrealista de Stable Diffusion 1.5), el LoRA Hyper-SD de 4 pasos ya fusionado en los pesos y el VAE sd-vae-ft-mse. Lo publica el usuario xThr45hx y esta pensado para ejecucion on-device: genera imagenes de 512x512 en 4 pasos sin CFG (classifier-free guidance) directamente sobre la NPU del telefono.

El interes tecnico esta en el empaquetado: no es un checkpoint generico de difusion, sino artefactos compilados (UNet, VAE y CLIP en carpetas separadas, mas un decodificador TAESD opcional) con exportaciones que, segun el autor, coinciden con PyTorch a coseno 1.000000 en UNet y VAE antes de compilar. El CLIP es una build propia con cuantizacion INT8 weight-only, con coseno 0.99955 frente a fp32 en CPU.

La relevancia practica es acotada pero clara: demuestra que un SD 1.5 fotorrealista con destilacion de pasos (Hyper-SD) cabe y corre en ~4,5-5 s por imagen en un SoC movil, lo que abre la puerta a generacion de imagen local sin nube. El checkpoint tiene sesgo adulto declarado por el propio autor y requiere el runtime `sd_gen` del repositorio pixel-tensor-npu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 1.5, fine-tune Realistic Vision V6.0 B1) con LoRA Hyper-SD 4-step fusionado; VAE sd-vae-ft-mse; text encoder CLIP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; resolucion de salida 512x512, 4 pasos, sin CFG) |
| Tipos de cuantizacion | CLIP en INT8 weight-only; UNet y VAE compilados para NPU Tensor G6 (precision interna no detallada); TAESD disponible como decodificador rapido |
| Idiomas soportados | no disponible (prompts en texto libre; el autor no declara lista de idiomas) |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso del Anexo A); Hyper-SD bajo licencia ByteDance para modelos basados en SD; sd-vae-ft-mse MIT |
| Formato de pesos | programas NPU compilados (carpetas `clip/`, `unet/`, `vae/`, `taesd/`) mas `vocab.json` y `merges.txt`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Realistic Vision V6.0 B1, un fine-tune de Stable Diffusion 1.5 orientado a fotorrealismo, combinado con el LoRA Hyper-SD de ByteDance en configuracion de 4 pasos, que se fusiona en los pesos del UNet para permitir muestreo en muy pocos pasos sin CFG. El VAE es sd-vae-ft-mse de Stability AI, y el pipeline usa un sampler DDIM de 4 pasos con escala 1.0. El autor indica que los exports coinciden con PyTorch a coseno 1.000000 en UNet y VAE antes de la compilacion, y que el text encoder es una build INT8 weight-only propia porque el CLIP de este checkpoint difiere del de SD 1.5 estandar (coseno 0.99955 frente a fp32 en CPU).

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un fine-tune de difusion, esas tecnicas no aplican del mismo modo que en LLM. La innovacion destacable es el empaquetado para NPU: compilacion de los tres componentes (UNet, VAE, CLIP) para el Tensor G6, marcador `adult_capable` en `unet/`, sampler embebido (`ddim 4 1.0`) y decodificador TAESD opcional que ahorra aproximadamente 1 s por imagen.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) a 512x512 en 4 pasos sin CFG.
- Estilo fotorrealista heredado de Realistic Vision V6.0 B1 (retratos, escenas, iluminacion natural).
- Muestreo rapido gracias a Hyper-SD 4-step fusionado, con sampler DDIM 4 pasos y escala 1.0 preconfigurados.
- Decodificacion rapida opcional con TAESD (`taesd/`) para reducir latencia.
- Ejecucion on-device en NPU Tensor G6 (Pixel 11) mediante el runtime `sd_gen`.
- Guard de prompts en `sd_gen`: rechaza prompts que mencionen a un menor y contenido sexual con menores; el checkpoint esta marcado como adult-capable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas (no es un modelo de lenguaje).
- No hay modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de avatares y retratos locales en el dispositivo: el modelo produce retratos fotorrealistas a 512x512 en ~4,5-5 s en un Pixel 11 Pro XL, sin enviar datos a la nube, lo que resulta adecuado para apps de privacidad.
- Prototipado de interfaces de generacion de imagen en Android: los programas NPU compilados permiten integrar el pipeline en `apps/imggen` del repositorio pixel-tensor-npu y medir latencia real en hardware Tensor G6.
- Creacion de fondos y material grafico para apps moviles: con 4 pasos y sin CFG el coste por imagen es bajo, util para generar variaciones rapidas de fondos o ilustraciones en local.
- Investigacion sobre destilacion de pasos en difusion: el paquete sirve para validar Hyper-SD 4-step en un SoC movil y comparar fidelidad (coseno 1.000000 en UNet/VAE) frente a PyTorch.
- Evaluacion de cuantizacion INT8 del text encoder: el CLIP propio con coseno 0.99955 frente a fp32 permite estudiar el impacto de la cuantizacion en la fidelidad de prompts.
- Demostraciones de inferencia offline: al no requerir red, es util en escenarios sin conectividad o con requisitos de soberania de datos.
- Benchmarking de decodificadores VAE: la inclusion de TAESD permite comparar calidad y latencia frente al VAE ft-mse completo (~1,2 s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de exportacion y latencia:

| Metrica | Valor |
|---|---|
| Coseno UNet export vs PyTorch | 1.000000 |
| Coseno VAE export vs PyTorch | 1.000000 |
| Coseno CLIP INT8 vs fp32 (CPU) | 0.99955 |
| UNet por pasada (Pixel 11 Pro XL) | 642 ms |
| VAE | ~1,2 s |
| CLIP | 42 ms |
| Tiempo por imagen (incl. primera carga) | ~4,5-5 s |
| Ahorro con TAESD | ~1 s |

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G6 (familia Pixel 11); los artefactos son programas compilados especificos para esa NPU, no ejecutables en GPU de escritorio.
- VRAM estimada para inferencia: no disponible; el modelo ocupa 2,1 GB en el repositorio y se ejecuta en memoria del SoC, no en VRAM dedicada.
- GPU recomendadas: no aplica; no hay pesos en safetensors ni GGUF para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no, en el sentido de que el formato compilado no es portable a GPU de consumo; para usar Realistic Vision V6.0 B1 en GPU habria que partir de los checkpoints originales.
- Opciones de despliegue: runtime `sd_gen` del repositorio https://github.com/xThr45hx-npu/pixel-tensor-npu (app `apps/imggen`), con variables de entorno `G6_MPS=6 G6_WL_TPU=6 G6_WL_MEM=6` y `LD_LIBRARY_PATH=/vendor/lib64:/system/lib64`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: ~4,5-5 s por imagen a 512x512 en Pixel 11 Pro XL, con UNet a 642 ms/pasada, VAE ~1,2 s y CLIP 42 ms; TAESD reduce ~1 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RealisticVision6-Hyper4-Tensor_G6 | SD 1.5 fine-tune + Hyper-SD 4-step, NPU Tensor G6 | no disponible | 512x512, 4 pasos, sin CFG | ~4,5-5 s/imagen en Pixel 11 Pro XL | CreativeML Open RAIL-M + ByteDance (Hyper-SD) + MIT (VAE) | Hugging Face, 0 descargas, 0 likes |
| SD15-Hyper4-Tensor_G6 (mismo autor) | SD 1.5 + Hyper-SD 4-step, NPU Tensor G6 | no disponible | 512x512, 4 pasos | similar, orientado a SFW | CreativeML Open RAIL-M | Hugging Face |
| SG161222/Realistic_Vision_V6.0_B1_noVAE | SD 1.5 fine-tune fotorrealista | no disponible | 512x512, sampler estandar | no disponible | CreativeML Open RAIL-M | Hugging Face (modelo base) |
| ByteDance/Hyper-SD | LoRA de destilacion de pasos para SD | no disponible | 1-8 pasos segun configuracion | no disponible | Licencia ByteDance para modelos SD | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgo adulto declarado: el autor advierte que un prompt neutro como "portrait photo of a woman" produjo desnudez parcial en 2 de 2 semillas durante sus pruebas; el checkpoint esta marcado como `adult_capable` y la etiqueta `not-for-all-adultiences` aparece en los tags.
- Restricciones de licencia: CreativeML Open RAIL-M incluye restricciones de uso del Anexo A; Hyper-SD tiene licencia ByteDance para modelos basados en SD; el VAE es MIT. Los archivos son derivados compilados y modificados de los pesos originales, lo que puede afectar a la redistribucion.
- Portabilidad nula: los programas NPU compilados solo funcionan en Tensor G6 (Pixel 11); no se pueden cargar en GPU de escritorio ni en otros SoC sin recompilar.
- Dependencia de un runtime externo: requiere `sd_gen` del repositorio pixel-tensor-npu y variables de entorno especificas; sin ese runtime los archivos no son utilizables.
- Riesgo de alucinacion visual y artefactos propios de SD 1.5 a 512x512 con 4 pasos y sin CFG: menor adherencia al prompt y posible perdida de detalle frente a muestreo con CFG.
- El text encoder es una build INT8 propia distinta del CLIP estandar de SD 1.5, con coseno 0.99955 frente a fp32; puede introducir pequenas desviaciones en la interpretacion de prompts.
- Idiomas soportados no declarados: no hay garantia de calidad con prompts en castellano u otros idiomas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria del paquete.
- Uso comercial: permitido bajo CreativeML Open RAIL-M con las restricciones del Anexo A, pero el contenido adulto generado puede incumplir politicas de plataformas y legislaciones locales.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/RealisticVision6-Hyper4-Tensor_G6
- Repositorio del runtime NPU: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Modelo base Realistic Vision V6.0 B1: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- Modelo base Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
- VAE sd-vae-ft-mse: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Version SFW del mismo autor: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
