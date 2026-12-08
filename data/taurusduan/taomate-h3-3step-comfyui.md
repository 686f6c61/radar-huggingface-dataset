# taurusduan/TaoMate-H3-3step-ComfyUI

## Resumen

TaoMate-H3-3step-ComfyUI es una conversión del adaptador LoRA oficial TaoMate-H3 (checkpoint step-3000 con EMA) para el modelo base MiniMax H3 en su variante FL2VA. Lo publica el usuario taurusduan, pero el LoRA original lo desarrolla el equipo TaoLive AIGC de Alibaba. El adaptador destila el modelo base para generar vídeo en solo 3 pasos de muestreo, lo que reduce drásticamente el coste de inferencia frente a los pipelines de difusión habituales de decenas de pasos.

El problema que resuelve es de formato y de eficiencia: los pesos originales se publicaron en PEFT/Diffusers con un nombrado de claves no estándar que ComfyUI no cargaba correctamente. Esta conversión remapea todas las claves a la estructura DiT de ComfyUI, incrusta los tensores escalares alpha por módulo y convierte los pesos de FP32 a bfloat16, pasando de unos 2,48 GB a 1,24 GB. El resultado son 208 parches que se enganchan sin avisos de claves ausentes.

El modelo es un adaptador, no un modelo autónomo: requiere MiniMax H3 (FL2VA) como base para funcionar. Soporta generación de vídeo texto-a-vídeo e imagen-a-vídeo con audio sincronizado, y está pensado para el ecosistema ComfyUI (LoraLoader, LoraLoaderModelOnly, nodos Pixaroma H3 y ComfyUI-H3). El repositorio ocupa 1,2 GB y se distribuye bajo la licencia comunitaria de MiniMax H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre DiT de MiniMax H3 (FL2VA) |
| Parametros totales | no disponible (adaptador LoRA con r=128, alpha=128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (BF16); el original en FP32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 y alpha 128 aplicado sobre el transformer de difusión (DiT) de MiniMax H3 en su variante FL2VA, que combina generación de vídeo con audio sincronizado. El checkpoint corresponde al step-3000 con EMA del LoRA oficial TaoMate-H3, destilado específicamente para generar en 3 pasos de muestreo. No se dispone de información sobre el dataset de destilación, el número de tokens de vídeo ni la composición de los datos de entrenamiento.

La conversión técnica aplica cinco transformaciones: elimina el prefijo PEFT `base_model.model.`, reformatea los pesos down/up de `.lora_a`/`.lora_b` a `.lora_A.weight`/`.lora_B.weight`, antepone `diffusion_model.` a los bloques transformer y token refiners, incrusta tensores alpha individuales (alpha = 128,0) por módulo para el escalado automático en ComfyUI y convierte los pesos de FP32 a BF16. El resultado son 208 parches compatibles con el cargador de LoRA estándar de ComfyUI.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) usando MiniMax H3 FL2VA como base.
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de audio sincronizado junto con el vídeo (audio-video).
- Muestreo destilado en 3 pasos con CFG = 1,0, sampler Euler y scheduler simple o linear FlowMatch.
- Integración nativa en ComfyUI mediante LoraLoader, LoraLoaderModelOnly, nodos Pixaroma H3 y ComfyUI-H3.
- Carga dinámica de VRAM del modelo base con los 208 parches LoRA adjuntos sin avisos de claves ausentes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Prototipado rápido de vídeo en ComfyUI: al requerir solo 3 pasos y CFG 1,0, permite iterar sobre prompts de texto-a-vídeo con un coste de muestreo muy inferior al de un pipeline estándar, útil para explorar ideas antes de una generación final de mayor calidad.
- Generación de clips con audio sincronizado: la variante FL2VA del modelo base produce audio junto al vídeo, lo que sirve para crear borradores de escenas con voz o ambiente sin postproducción de audio separada.
- Animación de imágenes fijas: el modo image-to-video permite dar movimiento a ilustraciones, fotos de producto o conceptos de personaje manteniendo la composición de la imagen de entrada.
- Previsualización en pipelines de producción audiovisual: el LoRA destilado encaja como paso de previsualización barato dentro de un flujo que luego renderice con el modelo base completo a más pasos.
- Creación de contenido para redes y demos: la combinación de texto-a-vídeo con audio en pocos pasos facilita generar clips cortos de demostración para presentaciones o material promocional.
- Investigación sobre destilación de modelos de difusión: el adaptador sirve como referencia práctica de cómo un LoRA de 3 pasos se integra sobre un DiT y de las conversiones de formato necesarias para portar pesos PEFT a ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,24 GB en BF16 (frente a 2,48 GB del original en FP32), pero requiere cargar el modelo base MiniMax H3 FL2VA completo para inferir; el requisito real de VRAM lo determina el modelo base, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; al tratarse de un modelo de vídeo con audio, se espera que requiera GPUs de gama alta con suficiente VRAM para el modelo base.
- No se confirma que quepa en GPU de consumo; la información no especifica requisitos mínimos.
- Despliegue mediante ComfyUI (LoraLoader o LoraLoaderModelOnly, nodos Pixaroma H3, ComfyUI-H3) con carga dinámica de VRAM.
- Descarga por CLI con huggingface-cli colocando el safetensors en `ComfyUI/models/loras/`.
- Latencia y throughput: no disponibles; el muestreo en 3 pasos reduce el número de evaluaciones del DiT frente a pipelines de decenas de pasos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaoMate-H3-3step-ComfyUI | LoRA destilado sobre MiniMax H3 FL2VA | 3 | safetensors BF16 (ComfyUI) | minimax-h3-community | Hugging Face (taurusduan) |
| TaoMate-H3 (original) | LoRA destilado sobre MiniMax H3 FL2VA | 3 | PEFT/Diffusers FP32 | minimax-h3-community | Hugging Face (TaoLiveAIGC) |
| MiniMax H3 (FL2VA) | Modelo base DiT de vídeo con audio | no disponible | no disponible | minimax-h3-community | Hugging Face (MiniMaxAI) |

La diferencia principal frente al LoRA original es el formato: esta versión está adaptada a ComfyUI y ocupa la mitad de disco, mientras que el original requiere conversión manual para cargarse en ese entorno. Frente al modelo base, el LoRA no añade capacidades nuevas, sino que reduce el número de pasos de muestreo. No se dispone de datos de benchmarks para comparar calidad entre las tres opciones.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el modelo base MiniMax H3 FL2VA no genera nada.
- El CFG debe ser exactamente 1,0; usar CFG mayor que 1,0 con un ODE destilado degrada la generación.
- El muestreo está fijado a 3 pasos; no está pensado para otros regímenes de pasos.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo existe riesgo de contenido sesgado o inapropiado según el prompt.
- Riesgo de alucinación visual y de artefactos propios de la generación de vídeo, especialmente con audio sincronizado.
- Idiomas soportados no disponibles; no se confirma calidad multilingüe en prompts.
- Licencia minimax-h3-community: es necesario revisar los términos del acuerdo comunitario de MiniMax H3 antes de cualquier uso comercial, ya que la licencia se etiqueta como "other".
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay validación comunitaria de la conversión.
- El comando de descarga de la model card apunta a `CZMartin22/TaoMate-H3-3step-ComfyUI`, distinto del ID del repositorio (`taurusduan/TaoMate-H3-3step-ComfyUI`), lo que puede causar confusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taurusduan/TaoMate-H3-3step-ComfyUI
- LoRA original TaoMate-H3: https://huggingface.co/TaoLiveAIGC/TaoMate-H3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3
