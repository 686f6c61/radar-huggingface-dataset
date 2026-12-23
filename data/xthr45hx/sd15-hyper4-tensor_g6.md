# xThr45hx/SD15-Hyper4-Tensor_G6

## Resumen

SD15-Hyper4-Tensor_G6 es un paquete de programas NPU compilados para el acelerador Tensor G6 de Google (presente en Pixel 11, 11 Pro, 11 Pro XL y Fold), que ejecuta generación de imagen texto-a-imagen combinando Stable Diffusion 1.5 con la LoRA Hyper-SD de 4 pasos ya fusionada. Lo publica el usuario xThr45hx y no contiene pesos en formato habitual (safetensors o GGUF), sino binarios compilados con el compilador AOT de Tensor (SDK beta 2.3) que se cargan mediante el runtime DarwinnApi2 a través de `libnpu_g6`, sin LiteRT en tiempo de ejecución.

El interés del artefacto es la inferencia totalmente en dispositivo: 512×512, 4 pasos, sin CFG, con el UNet completo ejecutándose en la NPU en 638 ms por pasada y una imagen final en torno a 3,8 s con decodificador VAE completo (unos 2,7 s con TAESD) en un Pixel 11 Pro XL. El autor documenta una optimización relevante: eliminar la máscara de atención fp32 todo ceros que el export de litert-torch inyectaba en las auto-atenciones de 64×64 y trocear las consultas en bloques de 512, lo que redujo el bloque transformer de 340 a 90 ms y el UNet de 2217 a 638 ms por pasada.

Es un artefacto de nicho, con 27 descargas y sin likes, orientado a desarrolladores que quieran ejecutar difusión estable local en hardware Pixel 11 con el repositorio `pixel-tensor-npu`. No es un modelo entrenado desde cero: es un derivado compilado y modificado de SD 1.5 y Hyper-SD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (Stable Diffusion 1.5) con LoRA Hyper-SD de 4 pasos fusionada; text encoder CLIP y decodificador VAE/TAESD. Compilado a programas NPU para Tensor G6 |
| Parametros totales | no disponible (repo de 2,1 GB en binarios compilados, no en pesos estándar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; el prompt se tokeniza con CLIP BPE) |
| Tipos de cuantizacion | no disponible (los artefactos son programas compilados `program.dgc0`, no pesos cuantizables por el usuario) |
| Idiomas soportados | no disponibles (prompts en inglés vía tokenizador CLIP BPE) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M, con restricciones de uso del anexo A); Hyper-SD bajo licencia de ByteDance para modelos basados en SD |
| Formato de pesos | binarios NPU compilados: `program.dgc0` + `io.txt` para UNet, `desc.bin` + `p*.bin` + `io.txt` para CLIP, directorios `vae/` y `taesd/`; más `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 1.5, un UNet de difusión latente con text encoder CLIP y VAE, al que se le ha fusionado la LoRA Hyper-SD15-4steps de ByteDance, que destila el muestreo a 4 pasos sin classifier-free guidance. El pipeline de construcción descrito por el autor es: diffusers SD 1.5 + LoRA Hyper-SD15-4steps fusionada, export con litert-torch (con la atención parcheada), compilación AOT con el compilador de Google Tensor (SDK beta 2.3) y salida a `program.dgc0`. Los programas de text encoder y VAE siguen la build NPU de LiteRT de `timmyboy26/stable-diffusion-v1-5-LiteRT-NPU`.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO: el autor no entrena el modelo, solo lo compila y optimiza. La innovación técnica destacable es el parcheo de atención: el export original de litert-torch alimentaba una máscara de atención fp32 todo ceros a cada auto-atención de 64×64 (matrices de scores de [8, 4096, 4096] que no caben en chip); exportar sin máscara y con consultas troceadas en bloques de 512 redujo el coste de un bloque transformer de 340 a 90 ms. El sampler configurado es `ddim 4 1.0`.

## Capacidades

- Generación de imagen texto-a-imagen a 512×512 en 4 pasos, sin CFG.
- Inferencia completamente en dispositivo (on-device) sobre la NPU del Tensor G6, sin llamadas a servidor.
- Decodificación rápida de previsualización mediante TAESD (27 ms por decodificación) además del VAE completo.
- Tokenización en C dentro de `sd_gen` usando `vocab.json` y `merges.txt` de CLIP BPE.
- Generación por lotes de semillas en un mismo proceso (`--count N`).
- Filtro integrado: `sd_gen` rechaza prompts que sexualicen a menores.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni otras modalidades: es exclusivamente texto-a-imagen.

## Casos de uso

- Generación de imágenes privadas en el móvil: el modelo ejecuta todo el pipeline en la NPU del Pixel 11 sin salida de datos a la nube, lo que encaja en aplicaciones de creatividad personal donde la privacidad del prompt y de la imagen es requisito.
- Previsualización rápida en interfaces de edición: con el decodificador TAESD la imagen se obtiene en torno a 2,7 s, adecuado para iterar prompts y semillas antes de lanzar la decodificación VAE completa.
- Prototipado de apps de imagen para Pixel 11: el repositorio `pixel-tensor-npu` (`apps/imggen`) y `sd_gen` permiten integrar generación local en una app Android mediante `libnpu_g6` y el runtime DarwinnApi2, sin depender de LiteRT en ejecución.
- Demos offline y entornos sin conectividad: al no requerir red ni servicio externo, sirve para exhibiciones, ferias o dispositivos en modo avión donde se quiera mostrar generación de imagen en tiempo real.
- Evaluación de rendimiento de la NPU Tensor G6: el paquete expone tiempos medidos por etapa (UNet 638 ms, CLIP 46 ms, VAE ~1,15 s) y permite reproducir benchmarks de latencia y comparar con la variante para Tensor G4 (Pixel 9).
- Generación por lotes de semillas para selección de resultados: `--count N` produce N imágenes en un solo proceso, útil para explorar variaciones de un mismo prompt con coste de carga amortizado (0,4-0,6 s de carga inicial).

## Benchmarks y rendimiento

Datos medidos por el autor en un Pixel 11 Pro XL:

| Metrica | Valor |
|---|---|
| Pasada UNet (4 pasos en NPU) | 638 ms |
| Decodificador VAE completo (NPU) | ~1,15 s |
| Text encoder CLIP (NPU) | 46 ms |
| Imagen completa con VAE | ~3,8 s (cargando, frío; +0,4-0,6 s de carga en la primera) |
| Imagen con decodificador TAESD | ~2,7 s |
| Pasada UNet desenchufado y caliente (TPU a 64 °C) | 949 ms |
| Similitud coseno del latente por paso frente a referencia fp32 diffusers CPU | 0,99994 / 0,99928 / 0,99786 / 0,99480 |
| PSNR de imagen frente a referencia fp32 | 29,8 dB |

No se han publicado resultados de benchmarks estándar (MMLU, FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: NPU Google Tensor G6 (Pixel 11, 11 Pro, 11 Pro XL, Fold). No hay soporte documentado para otras GPU o NPU.
- Para Pixel 9 (Tensor G4) el autor remite a la variante SD15-Hyper4-Tensor_G4.
- No cabe en GPU de consumo convencional: los artefactos son programas compilados para la NPU, no pesos portables.
- Repo de 2,1 GB, que debe residir en el dispositivo o ser accesible desde él.
- Despliegue: compilar `sd_gen` desde `https://github.com/xThr45hx-npu/pixel-tensor-npu` (`apps/imggen`) y ejecutarlo como root con las variables `G6_MPS=6 G6_WL_TPU=6 G6_WL_MEM=6` y `LD_LIBRARY_PATH=/vendor/lib64:/system/lib64`.
- No hay soporte de vLLM, llama.cpp, Ollama ni TGI: el runtime es DarwinnApi2 directo vía `libnpu_g6`.
- Latencia y throughput: ~3,8 s por imagen con VAE completo y ~2,7 s con TAESD en Pixel 11 Pro XL; 949 ms por pasada UNet en condiciones de carga térmica alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD15-Hyper4-Tensor_G6 (este) | no disponible (2,1 GB compilados) | no aplica | ~3,8 s/imagen en Pixel 11 Pro XL, 4 pasos, 512×512 | CreativeML Open RAIL-M + licencia Hyper-SD | Hugging Face, 27 descargas |
| SD15-Hyper4-Tensor_G4 | no disponible | no aplica | no disponible en la información proporcionada | CreativeML Open RAIL-M (según repo del autor) | Hugging Face, para Pixel 9 |
| ByteDance/Hyper-SD (modelo base) | no disponible | no aplica | no disponible en la información proporcionada | Licencia ByteDance para modelos SD | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M en UNet (dato de conocimiento general, no en la información proporcionada) | no aplica | no disponible en la información proporcionada | CreativeML Open RAIL-M | Hugging Face |

La comparativa con modelos de difusión de propósito general no es directa: este paquete no es un checkpoint portable, sino una compilación específica para una NPU concreta, por lo que su utilidad está atada al hardware Tensor G6.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en NPU Tensor G6 (Pixel 11 y variantes); no es ejecutable en GPU, CPU ni en Tensor G4 sin la variante específica.
- Los archivos son derivados compilados y modificados de los pesos originales; no se pueden reutilizar como checkpoint estándar ni convertir a safetensors o GGUF.
- Licencia CreativeML Open RAIL-M con restricciones de uso del anexo A, que se aplican tanto a los programas como a las imágenes generadas; además aplica la licencia de ByteDance para modelos basados en SD por la LoRA Hyper-SD. Revisar ambas antes de uso comercial.
- Resolución fija de 512×512 y 4 pasos sin CFG: no hay control de guidance ni de resolución variable en la configuración descrita.
- Riesgo de alucinación visual y sesgos propios de SD 1.5: el modelo base tiene sesgos conocidos de representación y puede producir anatomías o textos defectuosos; no se documentan mitigaciones específicas.
- Idiomas: no hay información sobre soporte multilingüe; el tokenizador es CLIP BPE, orientado a inglés.
- Requiere ejecución como root y variables de entorno específicas (`G6_MPS`, `G6_WL_TPU`, `G6_WL_MEM`), lo que limita su integración en apps Android normales sin privilegios.
- Rendimiento sensible a la temperatura: la pasada UNet sube de 638 ms a 949 ms con el TPU a 64 °C.
- Repositorio con muy poca tracción (27 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- El filtro de prompts que sexualicen a menores está implementado en `sd_gen`, pero no se documentan otras salvaguardas de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Variante para Pixel 9 (Tensor G4): https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G4
- Repositorio de código: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
- Build LiteRT NPU de referencia: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
