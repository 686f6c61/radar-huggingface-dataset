# simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF

## Resumen

Kandinsky-ImageSR-2.0-Flash-GGUF es un repositorio de cuantizaciones del transformer de **Kandinsky-ImageSR-2.0-Flash** (kandinskylab), un modelo de superresolucion y restauracion de imagenes en un solo paso. Lo publica el usuario simota1987 el 22 de diciembre de 2026 y no entrena pesos nuevos: empaqueta el modelo base en formatos optimizados para inferencia en dispositivo (moviles con NPU Hexagon y port de stable-diffusion.cpp).

El transformer tiene 2.030.654.528 parametros en el archivo original (BF16) y la cuantizacion Q4_0 reduce el archivo a 1,16 GB, lo que permite ejecutar restauracion 2x y 4x en telefonos de gama alta. La relevancia practica esta en que mantiene una fidelidad PSNR muy alta (43,7 dB a 2x y 38,9 dB a 4x frente al pipeline BF16 original) con un 43 % menos de peso que el transformer BF16.

El uso previsto es image-to-image: restaurar imagenes degradadas, ampliarlas con reconstruccion de detalles o integrarse en pipelines de ComfyUI. El modelo base declara licencia MIT y este repositorio la mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (restauracion/superresolucion en un paso); VAE FLUX.1 separado (no incluido) |
| Parametros totales | 2.030.654.528 (transformer, metadatos Hub); VAE aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | Q4_0 (GGUF, 1,16 GB) y W4A8 ConvRot (int4 pesos x uint8 activaciones, 1,08 GB) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | GGUF (`ksr_flash_q4_0.gguf`) y safetensors (`ksr_flash_w4a8_convrot.safetensors`) |

Detalle de cuantizacion (datos de la model card):

| Variante | Tamano | Precisicion | Notas |
|---|---|---|---|
| `ksr_flash_q4_0.gguf` | 1,16 GB | Q4_0 | Tablas de timestep, `bridge_bias` y normas en F32; proyeccion de salida final en F16; resto Q4_0 |
| `ksr_flash_w4a8_convrot.safetensors` | 1,08 GB | W4A8 ConvRot | 188 proyecciones de bloques visuales rotadas en grupos de 256 entradas por R4^4/16, int4 por fila con escala F32; resto en BF16 |

## Arquitectura y entrenamiento

El repositorio solo redistribuye pesos; no aporta informacion sobre la arquitectura interna ni el entrenamiento del modelo base. Los datos disponibles indican que es un transformer de difusion que ejecuta restauracion o superresolucion **en un solo paso** (one-step), con VAE de FLUX.1 (usar `vae/diffusion_pytorch_model.safetensors` del repositorio upstream) y un parametro de control llamado `creativity` (los resultados PSNR se miden con `creativity 4`).

En cuanto a las innovaciones del autor del repositorio, la variante W4A8 ConvRot aplica una rotacion hadamard-like R4 cuatro veces seguidas por grupo de 256 entradas (`R4 = [[1,1,1,-1],[1,1,-1,1],[1,-1,1,1],[-1,1,1,1]]`) antes de cuantizar a int4, alineandose con la rotacion que aplica el kernel ConvRot de stable-diffusion.cpp sobre las activaciones en la unidad HMX de los NPU Hexagon. El layout sigue el formato `convrot_w4a4` de ComfyUI con metadatos de cuantizacion en la cabecera del safetensors.

La conversion Q4_0 se realizo con `sd-cli -M convert` usando reglas de tipo por tensor (`_table$=f32, bridge_bias$=f32, _norm.weight$=f32, out_layer.out_layer.=f16`), preservando en F32 las tablas y sesgos sensibles a precision.

## Capacidades

- Superresolucion de imagenes 2x (512 -> 1024) y 4x (512 -> 2048) en un solo paso de difusion.
- Restauracion de imagenes degradadas (image-to-image) con reconstruccion de detalle.
- Inferencia en dispositivo, orientada a NPU de moviles (Snapdragon 8 Gen 3 / SM8650) y a stable-diffusion.cpp.
- Cuantizacion W4A8 ConvRot compatible con el layout `convrot_w4a4` de ComfyUI.
- Integracion con ComfyUI mediante stable-diffusion.cpp.
- No es un modelo multimodal ni de texto: no genera texto, codigo, vision general ni tool calling.

## Casos de uso

- **Restauracion de fotos antiguas o danadas en movil**: el modelo opera en un solo paso de difusion y la cuantizacion Q4_0 cabe en 1,16 GB, lo que permite ejecutar la restauracion 2x localmente en un Snapdragon 8 Gen 3 en tiempo de decenas de segundos.
- **Mejora de miniaturas y assets en aplicaciones moviles**: ampliacion 2x de imagenes de 512 px a 1024 px con 43,7 dB de PSNR frente al pipeline BF16, util para vistas previas generadas o descargadas en baja resolucion.
- **Pipelines de ingesta de imagenes en servidores con GPU consumidora**: rodar el GGUF Q4_0 en `llama.cpp`/`stable-diffusion.cpp` o ComfyUI reduce el uso de VRAM frente al BF16 (2,03 mil millones de parametros) en un 43 % de peso.
- **Superresolucion 4x para impresion o visualizacion en pantallas de alta densidad**: escala 512 -> 2048 con 38,9 dB de PSNR; util para preparar imagenes para paneles 4K en un proceso por lotes.
- **Optimizacion para NPU Hexagon en ComfyUI**: la variante W4A8 ConvRot reduce el tiempo de 44 s a 35 s en la superresolucion 4x sobre SM8650, un 17-20 % mas rapido que Q4_0, haciendo viable la restauracion interactiva en dispositivo.
- **Generacion condicionada en pipelines ComfyUI de edicion de imagen**: el modelo puede integrarse como nodo image-to-image en cadenas de generacion (el VAE FLUX.1 se reutiliza del pipeline estándar), por ejemplo como paso de limpieza antes de un upscaler o de un modelo de edicion.
- **Demos y prototipos con presupuesto de VRAM reducido**: investigacion con modelos de difusion en un unico archivo Q4_0 frente al safetensors BF16, manteniendo fidelidad medida (40,8 dB a 1024x1024 con W4A8 y 41,4 dB con Q4_0).

## Benchmarks y rendimiento

Metricas publicadas por el autor del repositorio (PSNR frente al pipeline BF16 de Python con `creativity 4`):

| Prueba | Con Q4_0 | Con W4A8 ConvRot | Notas |
|---|---|---|---|
| Superresolucion 2x (512 -> 1024) | 43,7 dB | no disponible | medida con el archivo Q4_0 |
| Superresolucion 4x (512 -> 2048) | 38,9 dB | no disponible | medida con el archivo Q4_0 |
| 1024x1024 (x1) en Snapdragon 8 Gen 3 | 41,4 dB | 40,8 dB | frente a BF16 upstream |
| 2048x2048 desde 1024x1024 (tiempo en SM8650) | 44 s | 35 s | W4A8 un 17-20 % mas rapido |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K; no aplica a un modelo de imagen. No consta comparativa contra modelos de superresolucion de la misma categoria en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: Q4_0 1,16 GB (transformer) + VAE FLUX.1 en BF16 (unos 0,33 GB) + activaciones; para 1024-2048 de resolucion se recomienda tener al menos 4-6 GB de VRAM libre. No disponible una cifra exacta de pico de memoria.
- **GPU recomendadas**: no disponibles en la informacion. Por tamano, el modelo cabe en GPUs consumidoras como RTX 3060 (12 GB), RTX 4070/4090, y en entornos de servidor como A100/H100 con lazada muy holgada.
- **GPU consumidora**: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090. En RTX 3050/3060 de 8 GB deberia caber el GGUF con margen, pero no hay confirmacion en la informacion disponible.
- **Despliegue**: stable-diffusion.cpp (`sd-cli`) y ComfyUI (variante `convrot_w4a4`); el GGUF tambien es utilizable por cargadores compatibles de GGUF para modelos de difusion. No hay instrucciones para vLLM, TGI ni Ollama (no aplican a difusion).
- **Latencia y throughput**: en Snapdragon 8 Gen 3 (SM8650), 2048x2048 desde 1024x1024 en 44 s con Q4_0 y 35 s con W4A8 (17-20 % mas rapido). El throughput y la latencia en GPU de escritorio no estan disponibles.
- **Formato de VAE**: el VAE no esta incluido en el repositorio; hay que descargar `vae/diffusion_pytorch_model.safetensors` del modelo base.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. A modo de contextualizacion:

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| kandinskylab/Kandinsky-ImageSR-2.0-Flash (BF16) | 2.030.654.528 | safetensors (BF16) | MIT | Hugging Face, upstream |
| simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF (Q4_0) | 2.030.654.528 | GGUF Q4_0 (1,16 GB) | MIT | Hugging Face, este repo |
| simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF (W4A8 ConvRot) | 2.030.654.528 | safetensors W4A8 (1,08 GB) | MIT | Hugging Face, este repo |

Otros modelos de superresolucion comparables (Real-ESRGAN, SwinIR, etc.) no se mencionan en la informacion disponible, de modo que no se pueden dar números comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene contexto, idiomas ni tool calling, y no debe evaluarse con benchmarks de texto.
- El repositorio solo empaqueta pesos; cualquier mejora de calidad, sesgos o alucinacion de detalles depende del modelo base upstream.
- La variante W4A8 ConvRot no es el release oficial W4A8 de upstream; es una conversion independiente orientada al kernel ConvRot de stable-diffusion.cpp en Hexagon HMX. Su layout no necesariamente coincide con el runtime PyTorch de kandinskylab.
- La Q4_0 mantiene tablas, `bridge_bias` y normas en F32 y la proyeccion final en F16; la cuantizacion del resto puede introducir perdida de detalle fino en imagenes ruidosas o de alto contraste, no medida en la informacion disponible.
- El VAE FLUX.1 no esta incluido en este repositorio; hay que descargarlo del modelo base.
- Licencia MIT: permite uso comercial, redistribucion y modificacion con atribucion a Kandinsky team (el autor declara que todo el credito va al equipo Kandinsky). Se recomienda conservar el archivo `LICENSE` del repositorio.
- Solo 452 descargas y 0 likes en el momento de la ficha; el repositorio es muy reciente (creado el 22 de diciembre de 2026) y tiene poca validacion de tercera parte.
- Credito y trazabilidad: la cuantizacion Q4_0 se genero con `sd-cli` (`--type q4_0`); la W4A8 con `convert_ksr.py` incluido en el repo.

## Enlaces

- Hugging Face del repositorio cuantizado: https://huggingface.co/simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Repositorio upstream para VAE: `vae/diffusion_pytorch_model.safetensors` (en el repo base)
- Herramienta de conversion: stable-diffusion.cpp (`sd-cli -M convert`) y `convert_ksr.py` incluido en el repositorio
- No hay papers, blogs, demos ni repositorios adicionales en la informacion disponible
