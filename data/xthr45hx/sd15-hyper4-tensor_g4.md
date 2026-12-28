# xThr45hx/SD15-Hyper4-Tensor_G4

## Resumen

SD15-Hyper4-Tensor_G4 es un paquete de programas NPU compilados que ejecutan Stable Diffusion 1.5 con la LoRA Hyper-SD de 4 pasos fusionada sobre el NPU del Google Tensor G4, el SoC de la familia Pixel 9 (Pixel 9, 9 Pro, 9 Pro XL, 9 Pro Fold y 9a). Lo publica el usuario xThr45hx y no contiene pesos en formato estandar (safetensors o GGUF), sino artefactos `.dgc0` listos para cargar en el NPU mediante la libreria `libnpu_g4` y la herramienta `sd_gen_g4` del repositorio pixel-tensor-npu.

El modelo resuelve la generacion de imagenes texto-a-imagen completamente en el dispositivo (on-device), a 512×512, en 4 pasos y sin CFG, en aproximadamente 4,9 segundos por imagen sobre un Pixel 9 Pro XL (mas 1-3 segundos de carga). La inferencia no requiere root: sin privilegios, `libnpu_g4` canaliza las llamadas a traves del servicio NPU de Google con SELinux en modo enforcing. El repositorio ocupa 3,9 GB e incluye codificador CLIP, UNet y decodificador TAESD, pero no el VAE completo, que todavia no compila para el Tensor G4.

Su relevancia es practica: demuestra que un modelo de difusion de la familia SD 1.5 puede ejecutarse integramente en el NPU de un telefono de consumo con latencias de segundos, lo que habilita generacion de imagenes local sin conexion y sin enviar prompts a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 1.5) + CLIP text encoder + decodificador TAESD; Hyper-SD LoRA de 4 pasos fusionada |
| Parametros totales | No disponible (pesos en fp16 derivados de SD 1.5; el repo ocupa 3,9 GB con dos variantes de UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (atencion de 77 claves; en el G4 se rellenan a 80 y se enmascara el padding) |
| Tipos de cuantizacion | No disponible (artefactos NPU compilados; no se publican pesos GGUF ni safetensors) |
| Idiomas soportados | No disponible (prompts en texto, sin lista oficial de idiomas) |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso, Attachment A) + licencia ByteDance para Hyper-SD sobre modelos SD; TAESD: MIT |
| Formato de pesos | Programas NPU compilados `.dgc0` (formato Tensor G4), tokenizador `vocab.json`/`merges.txt`, `tokemb.bin`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El paquete reutiliza los grafos fp16 de LiteRT publicados en `timmyboy26/stable-diffusion-v1-5-LiteRT-NPU`, a los que se fusiona la LoRA Hyper-SD15-4steps para permitir muestreo en 4 pasos con `ddim 4 1.0`. Los componentes son: CLIP text encoder (NPU), UNet con la LoRA integrada y decodificador TAESD (MIT) en lugar del VAE completo. El repositorio incluye dos variantes de UNet: `unet/`, dividida en 22 programas enlazados (`p00.dgc0` a `p21.dgc0`), y `unet_one/`, un unico programa mas sencillo de integrar pero mas lento.

La compilacion se hizo con el SDK x86 de Google Tensor (beta 2.3) ejecutado bajo FEX sobre el propio telefono para `unet/`, `clip/` y `taesd/`, y en Colab (33,5 GB de RAM) para `unet_one/`, exportado desde diffusers con la LoRA ya fusionada. Durante la compilacion se documentan tres adaptaciones necesarias en el compilador del Tensor G4: la atencion con 77 claves produce valores incorrectos, por lo que claves y valores se rellenan a 80 con enmascarado del padding (incidencia reportada en LiteRT #13462); la autoatencion 64×64 se ejecuta en bloques de 1.024 queries (4.096 tokens en total); y un bloque ResNet de 960 canales a 64×64 no compila, de modo que `unet/` lo ejecuta como dos mitades de 480 canales y `unet_one/` divide sus tres transposiciones grandes. Ambas variantes son matematicamente equivalentes al modelo original.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para el modelo base; la LoRA Hyper-SD proviene de ByteDance y el autor no detalla su procedimiento de entrenamiento mas alla de la fusion descrita.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512×512 en 4 pasos de difusion, sin CFG, completamente en el NPU del Tensor G4.
- Ejecucion on-device sin conexion y sin root, a traves del servicio NPU de Google con SELinux en enforcing.
- Integracion programatica mediante `sd_gen_g4` y `libnpu_g4` desde el repositorio pixel-tensor-npu (`apps/imggen/g4`).
- Salida reproducible: misma semilla y prompt generan la misma imagen que la version compilada para Tensor G6 (correlacion de pixeles 0.986).
- Filtro de seguridad integrado en `sd_gen`, que rechaza prompts que sexualizan a menores.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; es exclusivamente un pipeline de generacion de imagenes.

## Casos de uso

- Generacion de imagenes local en movilidad sin conexion: la inferencia corre en el NPU del telefono en unos 4,9 segundos por imagen, con lo que funciona en avion o zonas sin cobertura y evita enviar los prompts a un servidor.
- Aplicaciones de fotomontaje o marca personal en apps Android: un desarrollador puede embeber `libnpu_g4` y `sd_gen_g4` para generar fondos o ilustraciones 512×512 a partir de un prompt sin depender de API externas ni costes por llamada.
- Prototipado de ideas visuales sobre el dispositivo: gracias a la semilla fija y la reproducibilidad (misma imagen que el build de Tensor G6, correlacion 0.986), un equipo puede iterar sobre prompts y comparar resultados de forma determinista.
- Investigacion de inferencia de difusion en NPU: el paquete sirve como referencia de compilacion de SD 1.5 a Tensor G4, documentando soluciones a fallos del compilador (padding de atencion a 80, bloqueo ResNet de 960 canales), util para otros proyectos de portado.
- Generacion con filtro de seguridad en entornos educativos o institucionales: el rechazo integrado de prompts que sexualizan a menores permite desplegar en contextos supervisados con una garantia basica.
- Demostraciones y recreaciones artisticas deterministas: con `--seed` fijado y la comparativa entre `unet/` y `unet_one/`, se pueden generar imagenes identicas para pruebas A/B o replicaron de muestras (por ejemplo, la imagen de muestra "a red fox in a snowy forest", seed 42).
- Evaluacion comparativa entre variantes de compilacion: `unet/` (22 programas enlazados, 1.175 ms por pasada) frente a `unet_one/` (un programa, 1.470 ms) permite medir el compromiso entre facilidad de integracion y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de latencia y fidelidad numerica en Pixel 9 Pro XL (ejecucion con bateria):

| Medicion | Valor |
|---|---|
| CLIP text encoder (NPU) | 36 ms |
| UNet (NPU), 4 pasadas: `unet/`, 22 programas enlazados | 1.175 ms |
| UNet (NPU), 4 pasadas: `unet_one/`, un programa | 1.470 ms |
| Decodificador TAESD (NPU) | 54 ms |
| Imagen completa con `unet/` | ~4,9 s (+ 1-3 s de carga) |
| Imagen completa con `unet_one/` | ~6,1 s (+ 1-2 s de carga) |
| Fidelidad primera pasada UNet, NPU frente a CPU | coseno 0.99998 |
| Equivalencia `unet/` frente a `unet_one/` | coseno latente 0.99998 (paso 1), 0.998 (paso 4) |
| Equivalencia con build Tensor G6 (mismo prompt y semilla) | correlacion de pixeles 0.986 |

## Requisitos de hardware

- Hardware objetivo exclusivo: NPU del Google Tensor G4 en Pixel 9, Pixel 9 Pro, Pixel 9 Pro XL, Pixel 9 Pro Fold y Pixel 9a. Para Pixel 11 (Tensor G6) existe el paquete hermano SD15-Hyper4-Tensor_G6.
- VRAM estimada para inferencia: no aplica en el sentido de VRAM de GPU; los programas se ejecutan en el NPU del SoC. El almacenamiento necesario es de 1,8-1,9 GB por variante de UNet (solo se necesita una de las dos carpetas) y 3,9 GB para el repositorio completo.
- Solo ha sido probado en un Pixel 9 Pro XL; el autor indica que los demas modelos Pixel 9 comparten chip pero no publica pruebas en ellos.
- Opciones de despliegue: `sd_gen_g4` compilado desde `apps/imggen/g4` del repositorio pixel-tensor-npu, con `--models`, `--unet unet|unet_one`, `--vae taesd`, `--clip clip`, `-p`, `--seed` y `-o`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en formatos estandar.
- Latencia y throughput: ~4,9 s por imagen con `unet/` y ~6,1 s con `unet_one/` (mas 1-3 s de carga inicial) en Pixel 9 Pro XL; no se reporta throughput en lote ni de unico hilo.
- No cabe en ninguna GPU de consumo en el sentido convencional porque el artefacto esta compilado para el NPU Tensor G4; no hay version para RTX 4090, A100, H100 ni similares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD15-Hyper4-Tensor_G4 (este) | No disponible (derivado de SD 1.5) | 77 tokens de prompt, 512×512 | ~4,9 s por imagen en Pixel 9 Pro XL (NPU) | CreativeML Open RAIL-M + ByteDance Hyper-SD | Hugging Face, ejecucion on-device en Tensor G4 |
| SD15-Hyper4-Tensor_G6 | No disponible (derivado de SD 1.5) | No disponible | No disponible | CreativeML Open RAIL-M | Hugging Face; para Pixel 11 (Tensor G6) |
| timmyboy26/stable-diffusion-v1-5-LiteRT-NPU | No disponible | No disponible | No disponible | No disponible | Hugging Face; grafos LiteRT fp16 que sirven de base a este paquete |
| Stable Diffusion 1.5 original | ~860 M (UNet) mas VAE y CLIP | 77 tokens de prompt, 512×512 | Requiere decenas de pasos (no 4) | CreativeML Open RAIL-M | Amplia disponibilidad en safetensors y GGUF |
| Hyper-SD (ByteDance) | LoRA sobre SD 1.5 | 77 tokens de prompt | Muestreo en 4 pasos | Licencia ByteDance para modelos SD | Hugging Face (LoRA) |

## Limitaciones y advertencias

- El paquete solo funciona en el NPU del Tensor G4 (Pixel 9, 9 Pro, 9 Pro XL, 9 Pro Fold y 9a); no es portable a PC, GPU de sobremesa ni otras arquitecturas.
- Solo se ha probado en un Pixel 9 Pro XL; el comportamiento en los demas modelos Pixel 9 no esta verificado.
- No se incluye el VAE completo porque no compila para el Tensor G4; se usa TAESD, que da resultados "un poco mas suaves en el detalle fino", con perdida de nitidez frente al VAE original.
- Se documentan limitaciones del compilador del Tensor G4: la atencion con 77 claves da valores incorrectos (se padea a 80 y se enmascara) y un bloque ResNet de 960 canales a 64×64 no compila (se parte en dos mitades), lo que anade riesgo de regresiones entre versiones del SDK.
- No hay datos de sesgos, idiomas soportados, alucinacion (en el sentido de generacion de imagenes) ni sobre el dataset de entrenamiento.
- Restricciones de licencia: CreativeML Open RAIL-M incluye restricciones de uso (Attachment A) que aplican tanto a los programas como a las imagenes generadas; Hyper-SD se rige por la licencia de ByteDance para modelos SD y TAESD por MIT. Los archivos son derivados compilados y modificados de los pesos originales.
- El filtro de `sd_gen` rechaza prompts que sexualizan a menores, pero no se documentan otros filtros ni politicas de contenido.
- La carga inicial del modelo anade 1-3 segundos por sesion; en aplicaciones interactivas conviene mantener el modelo cargado en memoria.
- Requisitos de plataforma: sin root funciona a traves del servicio NPU de Google; con root se accede directamente a `libnpu_g4`. No se detallan versiones minimas de Android ni de firmware.
- No hay informacion sobre cuantizacion ni sobre opciones de reduccion de tamano; el repositorio ocupa 3,9 GB.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G4
- Paquete para Tensor G6: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Repositorio pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- LiteRT NPU (base del paquete): https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
- TAESD: https://huggingface.co/madebyollin/taesd
- Incidencia LiteRT #13462 (atencion con 77 claves en Tensor G4): https://github.com/google-ai-edge/LiteRT/issues/13462
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
