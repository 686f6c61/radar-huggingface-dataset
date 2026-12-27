# StuartRiffle/MOSS-Image-Flashbang

## Resumen

MOSS-Image-Flashbang es un empaquetado de pesos de inferencia de MOSS-Image-SFT (modelo text-to-image de OpenMOSS) preparado por StuartRiffle para el motor local Flashbang, un servidor de modelos compatible con la API de OpenAI orientado a GPU NVIDIA. No es un checkpoint nuevo ni un fine-tune: redistribuye los tensores del transformer en GGUF tal cual, junto al text encoder y al VAE, dentro de un único ZIP sin comprimir que solo el motor Flashbang puede cargar.

El paquete incluye el transformer en cuantización Q4 (derivada de la UD-Q4_K_XL de Unsloth) y Q8 (Q8_0 de Unsloth), el text encoder Qwen3.5-9B (también en GGUF, cuantizado por Unsloth) y el autoencoder de imágenes VAE de FLUX.2 (Black Forest Labs). Además distribuye una LoRA de destilación para generar en 4 pasos sin guidance, en lugar de 28 pasos con guidance.

Es relevante porque muestra el patrón emergente de distribución de modelos de difusión en motores locales con API compatible con OpenAI, y porque permite ejecutar un pipeline text-to-image completo (text encoder + transformer + VAE) en hardware de consumo, con un repo de 25,7 GB. Sin embargo, el paquete no tiene descargas ni likes en el momento de la ficha, y su uso está restringido al motor Flashbang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image) con text encoder Qwen3.5-9B y VAE de FLUX.2 |
| Parametros totales | No disponible (pesos en formato GGUF cuantizado; repo de 25,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (UD-Q4_K_XL) y Q8 (Q8_0) para el transformer; GGUF para el text encoder Qwen3.5-9B |
| Idiomas soportados | No disponibles (el modelo base no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en ZIP (formato propietario del motor Flashbang); LoRA en safetensors (rank 8, bf16, 36 MB) |

## Arquitectura y entrenamiento

El componente central es el transformer de difusion de MOSS-Image-SFT, desarrollado por OpenMOSS (Universidad de Fudan, Shanghai Innovation Institute y MOSI Intelligence). El pipeline combina ese transformer con un text encoder Qwen3.5-9B para la condicion textual y el VAE de FLUX.2 para decodificar latentes a imagen. La cuantizacion a GGUF del transformer y del text encoder la realizo Unsloth AI; StuartRiffle solo reempaqueta los bytes GGUF sin recompresion ni modificacion.

Sobre el entrenamiento del modelo base MOSS-Image-SFT no se dispone de datos en la informacion proporcionada (tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si se documenta es el esquema de destilacion: la LoRA `moss_image_sft_4step_v2.0_rank8.safetensors`, derivada de MOSS-Image-SFT-4-steps v2.0 de akhaliq (Apache 2.0), recortada a rango 8 mediante `tool/lora_cut.py` de Flashbang, conservando las 8 direcciones mas fuertes de actualizacion de cada matriz (de 1,19 GB a 36 MB). El autor afirma que las imagenes resultantes tienen una nitidez comparable a la LoRA original y una menor divergencia respecto a ella que la que presenta Q8 frente a Q4. Esta LoRA se aplica por defecto: 4 pasos por imagen sin guidance frente a 28 pasos con guidance.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image), en dos niveles de cuantizacion: Q4 para menor huella y Q8 para mayor fidelidad.
- Generacion acelerada en 4 pasos sin guidance mediante la LoRA de destilacion incluida en el repo.
- Servido local con API compatible con OpenAI a traves del motor Flashbang, lo que permite sustituir llamadas a servicios remotos por un endpoint local.
- Vista residual experimental: como el text encoder es Qwen3.5-9B, Flashbang puede superponer el estado interno de ese modelo mientras responde en lugar de usar el prompt; para otros modelos se ofrecen mapas lineales bf16 (`residual-view-<modelo>-moss.bin`) que proyectan su estado sobre el espacio del 9B.
- Aplicacion de LoRA en safetensors con segmentacion en rango 8, activable y desactivable en la aplicacion.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion local de ilustraciones y concept art: el pipeline completo se ejecuta en GPU local con el modo de 4 pasos sin guidance, lo que reduce el coste por imagen frente a los 28 pasos con guidance del checkpoint base.
- Prototipado de pipelines text-to-image con API OpenAI-compatible: al servirse como endpoint compatible con OpenAI, equipos que ya llaman a una API de imagenes pueden cambiar la URL a un servidor local y mantener el codigo de cliente sin cambios.
- Integracion en herramientas creativas de escritorio: la aplicacion Flashbang descarga el paquete y gestiona el text encoder, el transformer y el VAE como un unico artefacto, lo que simplifica la distribucion a usuarios sin experiencia en difusion.
- Experimentacion con destilacion few-step: la LoRA de 4 pasos, recortada a rango 8 y 36 MB, permite estudiar el compromiso entre numero de pasos, nitidez y deriva respecto al modelo teacher sin tocar los pesos base.
- Evaluacion comparativa Q4 frente a Q8: al publicarse ambos paquetes en el mismo repositorio, se puede medir la degradacion de calidad de Q4 frente a Q8 con el mismo encoder, VAE y LoRA.
- Investigacion sobre interpretabilidad en text encoders: la vista residual usa el Qwen3.5-9B del pipeline para visualizar el estado interno del modelo mientras genera texto, sin proyeccion adicional.
- Despliegue en maquinas aisladas o con requisitos de privacidad: el paquete descargado una vez funciona sin conexion con un servidor local compatible con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA: los paquetes estan preparados exclusivamente para Flashbang, un servidor para GPU NVIDIA; no hay ruta de ejecucion en CPU, Apple Silicon ni ROCm documentada.
- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 25,7 GB e incluye extracciones Q4 y Q8; el peso real en memoria depende de que nivel de cuantizacion se cargue, por lo que el consumo real no se puede calcular sin los pesos del transformer, el text encoder Qwen3.5-9B y el VAE.
- GPU recomendadas: no disponibles. Por el volumen del paquete, tarjetas consumer de gran VRAM (como RTX 4090 o RTX 5090) son el objetivo natural de la version Q4, pero la informacion no confirma hardware ni VRAM minima.
- Si cabe en GPU consumer: no confirmado; el autor no publica requisitos de memoria.
- Opciones de despliegue: unicamente el motor Flashbang en su version posterior a 0.14.1 (en Windows, mediante el instalador de su pagina de releases), seleccionando el modelo en la pestana Diffusion (Model en versiones anteriores). La aplicacion descarga el paquete y la LoRA. Otras herramientas (llama.cpp, vLLM, Ollama, TGI, ComfyUI) no pueden cargar estos archivos: no son GGUF estandar ni safetensors del pipeline completo.
- Latencia y throughput: no disponible; el autor solo indica que el modo destilado genera en 4 pasos sin guidance en lugar de 28 pasos con guidance, sin cifras de segundos ni imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS-Image-Flashbang (este) | Text-to-image empaquetado para Flashbang | No disponible (repo 25,7 GB) | No disponible | Sin benchmarks publicados | Apache 2.0 (derivado) | Repo HF, solo motor Flashbang |
| OpenMOSS-Team/MOSS-Image-SFT | Text-to-image base | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | Oficial de OpenMOSS |
| unsloth/MOSS-Image-SFT-GGUF | Text-to-image en GGUF | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | HF, GGUF estandar |
| akhaliq/MOSS-Image-SFT-4-steps | LoRA de destilacion few-step | LoRA rango original, 1,19 GB | No aplica | No publicado | Apache 2.0 | HF, safetensors |

## Limitaciones y advertencias

- Solo compatible con Flashbang (version posterior a 0.14.1): no se puede cargar en llama.cpp, Ollama, vLLM, ComfyUI ni bufers GGUF genericos. Esto bloquea el despliegue en infraestructura ajena al proyecto.
- No es un modelo oficial de OpenMOSS; el repositorio lo publica y mantiene StuartRiffle. Los pesos son redistribucion de MOSS-Image-SFT.
- Requiere GPU NVIDIA. No hay soporte documentado de CPU, Apple Silicon ni ROCm.
- El estado del repositorio hoy: 0 descargas y 0 likes; sin validacion externa de la calidad de las imagenes ni de la estabilidad del empaquetado.
- La LoRA de destilacion se impone por defecto y sustituye a la generacion de 28 pasos con guidance; las imagenes no seran identicas a las del modelo completo.
- La vue residual y los mapas lineales bf16 se marcan como experimentales, con precision y fidelidad no evaluadas.
- Riesgos de sesgo y de alucinacion: no documentados en la informacion disponible; como todo modelo de difusion entrenado con datos de internet, se espera sesgo en la representacion de personas.
- Idiomas soportados: no disponibles, lo que impide asegurar calidad con prompts en castellano u otros idiomas distintos del ingles.
- Licencia Apache 2.0 en el paquete y en los componentes (Qwen3.5-9B, VAE de FLUX.2, LoRA), pero al haber tres licencias de terceros conviene revisar la compatibilidad si se compone con un producto derivado.
- Riesgo de deriva con las cuantizaciones Q4: no hay evaluaciones publicadas de degradacion visual respecto al checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/StuartRiffle/MOSS-Image-Flashbang
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF
- LoRA de 4 pasos de akhaliq: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
