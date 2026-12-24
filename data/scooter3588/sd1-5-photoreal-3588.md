# scooter3588/sd1.5-photoreal-3588

## Resumen

`scooter3588/sd1.5-photoreal-3588` es una conversión a formato RKNN del modelo de difusión Stable Diffusion 1.5 en su variante fotorrealista `Umranz/SD1.5-Uncensored-Photoreal`, publicada por el usuario scooter3588. No es un modelo entrenado desde cero, sino un artefacto de despliegue: los pesos originales de SD1.5 se han convertido para ejecutarse sobre la NPU integrada en el SoC RockChip RK3588, muy habitual en placas single-board como Orange Pi 5, Radxa Rock 5 o Firefly ITX-3588J.

El objetivo es permitir la generación de imágenes por difusión (texto a imagen) en hardware embebido sin GPU dedicada, aprovechando la NPU de 6 TOPS del RK3588. El repositorio ocupa 2,2 GB y se distribuye bajo licencia CreativeML OpenRAIL-M, la misma del modelo base. Es relevante para desarrolladores que quieran ejecutar SD1.5 localmente en dispositivos de bajo consumo y con inferencia acelerada por NPU en lugar de CPU.

La información pública disponible es escasa: la model card indica que la conversión se ha realizado con scripts propios del autor (repositorio `cloudkucooland/scooter`) y que el modelo se ha probado únicamente con la herramienta CLI/TUI `scooter`, sin verificación en otros pipelines. El autor afirma que la calidad de las imágenes generadas es comparable a la de otros modelos SD1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (Stable Diffusion 1.5) con autoencoder VAE y codificador de texto CLIP; conversión a RKNN para NPU RK3588 |
| Parametros totales | no disponible (el modelo base SD1.5 ronda los 860M en el U-Net; no se detalla en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el codificador CLIP de SD1.5 admite hasta 77 tokens de prompt) |
| Tipos de cuantizacion | no disponible (formato RKNN; el autor no detalla precisión ni cuantización) |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-m |
| Formato de pesos | RKNN (RockChip Neural Network) |
| Tamano del repositorio | 2,2 GB |
| Modelo base | Umranz/SD1.5-Uncensored-Photoreal |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Stable Diffusion 1.5: un U-Net de difusión latente que opera sobre representaciones comprimidas por un VAE, condicionado por embeddings de texto de CLIP. El modelo base `Umranz/SD1.5-Uncensored-Photoreal` es un fine-tune fotorrealista y sin filtrado de contenido de SD1.5. La información disponible no detalla el dataset ni el procedimiento de entrenamiento del fine-tune.

La aportación de este repositorio es exclusivamente la conversión a RKNN mediante los scripts disponibles en `github.com/cloudkucooland/scooter`, orientada a la NPU del RK3588. No se documentan técnicas adicionales como decodificación especulativa, entrenamiento con RLHF o DPO, ni detalles sobre la cuantización aplicada durante la conversión.

## Capacidades

- Generación de imágenes a partir de texto (texto a imagen) en estilo fotorrealista.
- Ejecución acelerada por NPU en el SoC RockChip RK3588 (6 TOPS).
- Integración con la herramienta CLI/TUI `scooter` del mismo autor.
- No se documentan capacidades de edición de imagen, inpainting, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; los prompts de CLIP funcionan mejor en inglés.

## Casos de uso

- Generación de imágenes en placas RK3588: despliegue local de SD1.5 en dispositivos como Orange Pi 5 o Radxa Rock 5, sin GPU dedicada, usando la NPU para la inferencia.
- Prototipado de aplicaciones de imagen embebida: kioscos, paneles informativos o dispositivos de IoT que generen ilustraciones bajo demanda.
- Generación de arte conceptual en local: el carácter fotorrealista del modelo base lo hace adecuado para borradores visuales sin depender de servicios en la nube.
- Automatización de contenido visual en entornos de privacidad estricta: al ejecutarse en hardware local, las prompts no salen del dispositivo.
- Aprendizaje y experimentación con RKNN: el repositorio sirve como ejemplo práctico de conversión de modelos de difusión a NPU, junto con los scripts del autor.
- Integración en pipelines CLI: mediante la herramienta `scooter` se puede automatizar la generación por lotes desde scripts en el propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que la calidad de salida es comparable a la de otros modelos SD1.5, pero no aporta métricas objetivas (FID, CLIP score ni tiempos de inferencia).

## Requisitos de hardware

- Hardware objetivo: SoC RockChip RK3588 con NPU de 6 TOPS (Orange Pi 5, Radxa Rock 5B, Firefly ITX-3588J, entre otros).
- VRAM dedicada: no aplica; el modelo se ejecuta sobre la NPU y la memoria compartida del SoC (los RK3588 suelen equipar 8-32 GB de RAM).
- GPU de escritorio: no es el objetivo del artefacto; los pesos en formato RKNN no son directamente utilizables en CUDA o ROCm.
- Despliegue: la única herramienta verificada es el CLI/TUI `scooter` del autor; otros pipelines (ComfyUI, diffusers, vLLM) no han sido probados y, en principio, no cargan ficheros RKNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / hardware | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| sd1.5-photoreal-3588 | RKNN / NPU RK3588 | SD1.5 convertido | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| Umranz/SD1.5-Uncensored-Photoreal | Safetensors / GPU | SD1.5 fine-tune | no disponible | Hugging Face |
| Stable Diffusion 1.5 (runwayml) | Safetensors / GPU | SD1.5 | CreativeML OpenRAIL-M | Hugging Face |
| SD 1.5 en formato ONNX | ONNX / CPU-GPU | SD1.5 | CreativeML OpenRAIL-M | Múltiples repositorios |

No hay datos de rendimiento comparativos publicados para el formato RKNN frente a las versiones en safetensors.

## Limitaciones y advertencias

- Modelo derivado de una variante "uncensored": la salida puede incluir contenido sensible o NSFW; deben aplicarse filtros propios si se despliega en producción.
- Riesgo de alucinación visual inherente a los modelos de difusión: anatomía incorrecta, texto ilegible y artefactos en las imágenes generadas.
- El autor solo lo ha probado con la herramienta `scooter`; la compatibilidad con otros pipelines RKNN no está verificada.
- El formato RKNN lo vincula al ecosistema RockChip; no es portable a GPU de escritorio sin reconversión.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibición de usos ilegales, dañinos o de vigilancia, entre otros) y exige compartir la licencia con derivados.
- Prompts efectivos limitados a 77 tokens de CLIP, como en SD1.5.
- Repositorio sin descargas ni validación comunitaria: la calidad y estabilidad no han sido contrastadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/scooter3588/sd1.5-photoreal-3588
- Modelo base: https://huggingface.co/Umranz/SD1.5-Uncensored-Photoreal
- Scripts de conversión y herramienta scooter: https://github.com/cloudkucooland/scooter
