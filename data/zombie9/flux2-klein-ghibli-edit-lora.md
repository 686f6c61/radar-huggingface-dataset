# zombie9/flux2-klein-ghibli-edit-lora

## Resumen

`zombie9/flux2-klein-ghibli-edit-lora` es un adaptador LoRA de edicion de imagen (image-to-image) para el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, desarrollado por el usuario zombie9. Su funcion es convertir una fotografia de entrada en una ilustracion con estetica de animacion japonesa estilo Studio Ghibli, manteniendo la composicion original de la imagen fuente. El adaptador se entreno con musubi-tuner sobre 400 pares de imagenes (foto de control y su version estilizada como objetivo).

El repositorio publica el checkpoint del paso 1600 (cuarto epoch) en tres precisiones: float32 (92,4 MB), fp16 (46,2 MB) y fp8 e4m3fn (23,1 MB), ademas de un script de inferencia independiente de ComfyUI (`infer.py`) y los ficheros de configuracion de entrenamiento. Es relevante porque demuestra que un LoRA de bajo rango (0,2 GB de repositorio) puede aplicar una transferencia de estilo muy marcada sobre un modelo de difusion de 4B de parametros, ejecutable en GPUs de consumo con 8 GB de VRAM.

La ficha se centra en el adaptador, no en el modelo base, por lo que muchos parametros del modelo subyacente figuran como no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.2 [klein] base 4B; el adaptador se aplica a los bloques DiT del modelo base |
| Parametros totales | No disponible para el adaptador (peso float32 de 92,4 MB); el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje; el texto lo codifica Qwen3-4B) |
| Tipos de cuantizacion | float32 (92,4 MB), float16 (46,2 MB) y float8_e4m3fn (23,1 MB); el modelo base admite fp8 escalado y fp8 en el text encoder |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `diffusion-single-file`) |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Relacion con el modelo base | adapter |
| Pipeline | image-to-image |
| Tamano del repositorio | 0,2 GB |
| Rank / alpha del LoRA | No disponible (la model card indica que los metadatos son identicos en las tres versiones, pero no publica los valores) |
| Resolucion de entrenamiento | Aproximadamente 768 px en el lado largo |
| Pasos de entrenamiento publicados | 1600 (cuarto epoch) |
| Dataset de entrenamiento | 400 pares de imagenes (foto de control y version Ghibli objetivo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango entrenado con musubi-tuner sobre el modelo de difusion FLUX.2 [klein] base 4B, un transformer de difusion (DiT) que opera en pipeline image-to-image. La edicion se condiciona mediante una imagen de control (la foto de entrada) y una instruccion textual codificada por el text encoder Qwen3-4B, mientras que el VAE de FLUX.2 (`ae.safetensors`) gestiona la codificacion y decodificacion latente.

El entrenamiento empleo 400 pares de imagenes: la fotografia original como imagen de control y su version en estilo Ghibli como objetivo. El autor publica el checkpoint del paso 1600, describiendolo como el de color mas saturado y estilo Ghibli mas marcado, con baja tendencia a introducir personas en escenas de paisaje. El repositorio incluye los scripts de cacheo y entrenamiento en la carpeta `training/`, asi como `quantize_lora.py`, que genera las versiones fp16 y fp8 a partir de los pesos originales. En las versiones cuantizadas solo se convierten los tensores `lora_down` y `lora_up`; los escalares `.alpha` de cada modulo permanecen en float32.

Un detalle tecnico relevante es el comportamiento del modo batch de musubi-tuner (`--from_file`), que aplica el LoRA dos veces: las imagenes de ejemplo corresponden a una intensidad efectiva de 2.0. El autor verifico que la diferencia entre aplicar el LoRA una o dos veces es de aproximadamente 1/255 de diferencia media de pixel, apenas perceptible, con un color ligeramente mas saturado en el caso de doble aplicacion.

## Capacidades

- Edicion de imagen image-to-image: transforma fotografias en ilustraciones de estilo Studio Ghibli manteniendo la composicion original.
- Transferencia de estilo con control de estructura: la imagen de entrada actua como control, por lo que se preservan encuadre, perspectiva y disposicion de elementos.
- Prompt de edicion en ingles con palabra de activacion `ghibli style`; el modelo base declara soporte para en y zh.
- Control de escena mediante prompts predefinidos: `--scene landscape` y `--scene people`, ademas de la opcion `--no_people` para reducir la aparicion de figuras en paisajes.
- Soporte de prompt negativo (el modelo base klein no esta destilado y usa CFG, por lo que admite negative prompt).
- Control de intensidad del adaptador (`--strength`) y de la escala de guia (`--guidance`, por defecto 4.0).
- Preservacion automatica del ratio de aspecto de la imagen de entrada, con lados ajustados a multiplos de 16, y rotacion automatica segun la orientacion EXIF.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de difusion, no un modelo de lenguaje.

## Casos de uso

- Conversion de fotografia personal a estilo Ghibli: un usuario procesa un album de fotos con `infer.py` pasando una carpeta completa; el script carga el modelo una sola vez y genera una salida `_ghibli.png` por imagen, lo que hace viable el procesado por lotes en una GPU de 8 GB.
- Ilustracion de fondos para proyectos creativos: a partir de fotografias de paisajes reales se obtienen fondos de estilo anime con la composicion original intacta, utiles para videojuegos, cortos o presentaciones; la opcion `--no_people` evita figuras no deseadas en escenas vacias.
- Prototipado de direccion de arte: estudios y equipos de diseno pueden evaluar rapidamente como quedaria un concepto fotografico en estetica Ghibli antes de encargar ilustracion manual, usando `--strength` para graduar la intensidad del estilo.
- Generacion de avatares y retratos estilizados: con `--scene people` y el prompt de personas, el adaptador conserva pose y composicion del retrato mientras aplica la estetica de ilustracion.
- Integracion en pipelines de edicion por lotes: al no depender de ComfyUI, `infer.py` y el script `flux_2_generate_image.py` de musubi-tuner se pueden invocar desde scripts o colas de trabajo para procesar volumenes de imagenes con parametros fijos (semilla, pasos, CFG).
- Experimentacion en investigacion sobre transferencia de estilo: el repositorio incluye dataset, scripts de cacheo y entrenamiento, lo que permite reproducir el entrenamiento o adaptar la receta a otros estilos con musubi-tuner.
- Despliegue en equipos modestos: con las versiones fp16 o fp8 del LoRA y fp8 en el DiT, el pipeline completo cabe en GPUs de consumo de 8 GB, lo que facilita pruebas locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un adaptador de difusion de imagen. El autor si publica una comparativa de fidelidad numerica entre las versiones cuantizadas y los pesos originales, medida como PSNR sobre tres imagenes con semilla 42, 768 px de lado largo, 40 pasos y CFG 4.0:

| Comparacion | landscape_001 | landscape_150 | people_050 |
|---|---|---|---|
| fp16 frente a original (PSNR) | 35,1 dB | 46,8 dB | 38,7 dB |
| fp8 frente a original (PSNR) | 27,3 dB | 34,5 dB | 32,3 dB |

El autor indica que la version fp16 es visualmente casi indistinguible del original float32. La version fp8 muestra una fidelidad menor y la model card advierte de que el soporte de fp8 en la version actual de musubi-tuner presenta limitaciones (el texto disponible se interrumpe en ese punto).

Datos de rendimiento de inferencia publicados: en una RTX 4060 Ti de 8 GB, con 768 px de lado largo, 40 pasos e inferencia fp8, el pico de VRAM es de aproximadamente 6-7 GB y la velocidad de muestreo de 3-4 segundos por paso; incluyendo la carga de modelos, cada imagen tarda unos minutos, aunque en modo lote el modelo se carga una sola vez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB de pico en el escenario medido por el autor (768 px de lado largo, 40 pasos, DiT en fp8). Si falta memoria, la opcion `--blocks_to_swap` (por ejemplo 8-12) descarga bloques del DiT a memoria del sistema.
- GPU recomendadas: el autor valida el pipeline en una RTX 4060 Ti de 8 GB. No se publican mediciones en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: si, con 8 GB de VRAM usando fp8 en el DiT y el text encoder. Las versiones fp16 y fp8 del LoRA reducen el peso del adaptador a 46,2 MB y 23,1 MB respectivamente, aunque el cuello de botella es el modelo base de 4B.
- Opciones de despliegue: musubi-tuner (script `flux_2_generate_image.py` en modo monomagen o batch con `--from_file`), el script incluido `infer.py` que lo envuelve, y carga del LoRA en ComfyUI u otras herramientas compatibles con adaptadores FLUX.2 (el autor indica que en esos casos el LoRA se aplica una sola vez y recomienda intensidad aproximada de 2.0 para reproducir los ejemplos).
- Dependencias del modelo base: `FLUX.2-klein-base-4B` (pesos DiT), `Qwen3-4B` (text encoder) y `flux2_vae/ae.safetensors` (VAE).
- Latencia y throughput: 3-4 segundos por paso de muestreo en RTX 4060 Ti 8 GB; con 40 pasos, el muestreo ronda los 2-3 minutos por imagen, mas el tiempo de carga inicial de modelos.
- Modos de atencion y precision del base: `--attn_mode sdpa`, `--fp8_scaled` y `--fp8_text_encoder` aparecen en el comando de ejemplo del autor.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores LoRA de estilo Ghibli para FLUX.2 [klein] en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio adaptador y a su modelo base.

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flux2-klein-ghibli-edit-lora (float32) | Adaptador LoRA de 92,4 MB sobre base 4B | Entrenado a ~768 px de lado largo | Referencia (PSNR base) | apache-2.0 | Hugging Face, repo de 0,2 GB |
| flux2-klein-ghibli-edit-lora (fp16) | Adaptador de 46,2 MB | Igual | 35,1-46,8 dB PSNR frente a original | apache-2.0 | Incluido en el mismo repo |
| flux2-klein-ghibli-edit-lora (fp8 e4m3fn) | Adaptador de 23,1 MB | Igual | 27,3-34,5 dB PSNR frente a original | apache-2.0 | Incluido en el mismo repo |
| FLUX.2-klein-base-4B (modelo base, sin LoRA) | 4B | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (black-forest-labs) |

## Limitaciones y advertencias

- Es un adaptador de un unico estilo: solo aplica la estetica Ghibli para la que fue entrenado; no es un modelo de edicion generalista.
- Entrenado con solo 400 pares de imagenes y en el paso 1600 de un cuarto epoch: el autor no documenta evaluaciones sistematicas de robustez, sesgos ni generalizacion fuera de la distribucion del dataset.
- Tendencia a introducir figuras humanas en paisajes: el propio autor recomienda `--no_people` o `--scene landscape` para escenas sin personas, lo que indica que el problema existe y no esta eliminado.
- La version fp8 muestra una fidelidad notablemente menor que fp16 (27,3-34,5 dB frente a 35,1-46,8 dB de PSNR) y el autor advierte de limitaciones del soporte fp8 en la version actual de musubi-tuner; para maxima calidad conviene fp16 o float32.
- Ambiguedad de intensidad del LoRA: en modo batch de musubi-tuner (`--from_file`, usado por `infer.py`) el adaptador se aplica dos veces; en otras herramientas se aplica una, por lo que los resultados no son directamente comparables sin ajustar `--lora_multiplier` a ~2.0.
- Idiomas declarados en y zh; los prompts de ejemplo y la palabra de activacion (`ghibli style`) estan en ingles, y no hay evidencia de soporte de prompts en castellano.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede alterar detalles finos de la imagen de entrada (texturas, objetos pequenos, rostros) aunque preserve la composicion global; no hay metricas publicadas de fidelidad estructural.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base `black-forest-labs/FLUX.2-klein-base-4B` y del text encoder `Qwen3-4B`, cuyos terminos no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de calidad.
- La model card esta parcialmente truncada en la seccion de cuantizacion (el texto sobre fp8 y musubi-tuner queda cortado), por lo que pueden faltar advertencias adicionales del autor.
- Requiere montar manualmente el entorno (musubi-tuner, pesos del DiT, Qwen3-4B y VAE); no es un unico fichero autocontenido a pesar de la etiqueta `diffusion-single-file`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zombie9/flux2-klein-ghibli-edit-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Text encoder Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- VAE de FLUX.2: https://huggingface.co/ai-toolkit/flux2_vae
- musubi-tuner (repositorio de entrenamiento e inferencia): https://github.com/kohya-ss/musubi-tuner
