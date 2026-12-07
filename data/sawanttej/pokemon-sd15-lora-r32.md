# SawantTej/pokemon-sd15-lora-r32

## Resumen

pokemon-sd15-lora-r32 es un adaptador LoRA de rango 32 para Stable Diffusion 1.5, entrenado por SawantTej para generar ilustraciones de estilo Pokemon a partir de texto. Se trata de un trabajo academico (DATA 266 Lab 2) que compara dos configuraciones de LoRA, rango 8 y rango 32, sobre el mismo conjunto de datos y numero de pasos; esta es la variante seleccionada como final por obtener el KID mas bajo frente al conjunto de test.

El modelo no es un generador autonomo, sino un complemento que se carga sobre los pesos de stable-diffusion-v1-5/stable-diffusion-v1-5 mediante la libreria diffusers. El entrenamiento se realizo sobre 747 imagenes de 512x512 procedentes del dataset reach-vb/pokemon-blip-captions, con un total de 6.377.472 parametros entrenables en las capas de atencion del UNet.

Su relevancia es limitada y de ambito educativo: demuestra el flujo completo de fine-tuning con LoRA en una sola RTX 4090 en poco mas de 16 minutos y con un pico de 3,75 GB de VRAM. No obstante, la licencia del dataset de origen (cc-by-nc-sa-4.0) y los derechos de autor sobre los personajes restringen su uso a investigacion y educacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | 6.377.472 parametros entrenables (adaptador); pesos base de SD 1.5 aparte |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; prompts de longitud variable sin limite documentado) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; no se documentan variantes GGUF o int8) |
| Idiomas soportados | no disponible (los prompts del entrenamiento estan en ingles, via captions BLIP) |
| Licencia | creativeml-openrail-m (adaptador); datos de entrenamiento cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors de diffusers (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 sobre las capas de atencion del UNet de Stable Diffusion 1.5. El entrenamiento uso el script train_text_to_image_lora.py de diffusers con precision mixta fp16, learning rate 0,0001 con schedule coseno, 3000 pasos, batch size 4 (aproximadamente 16,1 epocas) y semilla 266. Se ejecuto en una unica RTX 4090 con un pico de memoria de 3,75 GB y un tiempo total de 16,1 minutos.

Los datos proceden de reach-vb/pokemon-blip-captions: 833 imagenes que, tras eliminar duplicados, quedan en 830, divididas 90/10 con semilla 266 (747 para entrenamiento y 83 para evaluacion). Las imagenes son de 512x512 y las descripciones fueron generadas automaticamente por BLIP, lo que introduce ruido en la supervision. No se documenta el uso de RLHF ni DPO, algo esperable en un fine-tuning de difusion de este tipo.

## Capacidades

- Generacion de imagenes text-to-image de estilo Pokemon sobre la base de SD 1.5.
- Especializacion en personajes cartoon sobre fondo blanco, el patron dominante del conjunto de entrenamiento.
- Control de estilo mediante prompts en ingles (los captions de entrenamiento estan en ese idioma).
- Integracion con el pipeline StableDiffusionPipeline de diffusers mediante load_lora_weights.
- Composicion con otros adaptadores LoRA o con la propia base, al ser un adaptador ligero.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia sobre fine-tuning de difusion: el modelo sirve como ejemplo reproducible de entrenamiento LoRA con diffusers en una sola GPU consumer, dado su bajo coste (16 minutos, 3,75 GB de pico).
- Experimentacion academica con rangos LoRA: permite comparar rango 8 frente a rango 32 sobre el mismo dataset y presupuesto de pasos, con metricas KID y CLIP ya calculadas.
- Generacion de arte conceptual no comercial: util para prototipar criaturas cartoon en entornos de investigacion o aulas, siempre que se respete la restriccion no comercial.
- Pruebas de pipelines de evaluacion de imagen: sus resultados de KID, CLIP score y LPIPS frente a la base permiten validar herramientas de metricas generativas.
- Estudio de sesgos de estilo en datasets pequenos: la uniformidad del conjunto (personajes sobre fondo blanco) hace visible como el estilo se transfiere a prompts no relacionados.
- Benchmark de infraestructura de inferencia: al ser un adaptador pequeno, sirve para medir latencia y throughput de diffusers en distintas GPUs con pasos y guidance fijos (30 pasos, guidance 7,5 en la evaluacion del autor).

## Benchmarks y rendimiento

Evaluacion del autor con 20 prompts y 2 semillas, 30 pasos de inferencia y guidance 7,5:

| Metrica | pokemon-sd15-lora-r32 | Stable Diffusion 1.5 (base) |
|---|---|---|
| KID frente a 83 imagenes de test (20 generaciones in-domain) | 0,0356 | 0,0947 |
| CLIP score (todos los prompts) | 32,13 | 32,82 |
| LPIPS de diversidad entre dos semillas | 0,755 | 0,830 |
| Preferencia humana en estilo (3 evaluadores) | 0,75 | referencia |
| Preferencia humana en ajuste al prompt (3 evaluadores) | 0,56 | referencia |

El KID se calcula sobre solo 20 imagenes generadas, por lo que las diferencias pequenas no son significativas segun el propio autor.

## Requisitos de hardware

- VRAM de entrenamiento observada: 3,75 GB de pico en una RTX 4090 con fp16 y batch size 4.
- VRAM de inferencia: no documentada de forma explicita; al cargar SD 1.5 en fp16 se situa en el rango tipico de 4-8 GB, sin cifra oficial del autor.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento); cualquier GPU consumer con al menos 8 GB deberia poder ejecutar la inferencia en fp16.
- Cabe en GPU consumer: si, segun el entrenamiento documentado en una unica RTX 4090.
- Opciones de despliegue: diffusers con StableDiffusionPipeline y load_lora_weights; no se documentan variantes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en este formato).
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (16,1 minutos).

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pokemon-sd15-lora-r32 | 6.377.472 (rango 32) | SD 1.5 | 512x512 | creativeml-openrail-m + datos cc-by-nc-sa-4.0 | Hugging Face, 66 descargas |
| pokemon-sd15-lora-r8 (misma autoria, no publicado en esta ficha) | no disponible (rango 8) | SD 1.5 | 512x512 | idem | no disponible |
| Stable Diffusion 1.5 (base) | no aplica | — | 512x512 | creativeml-openrail-m | ampliamente disponible |

No se dispone de datos publicados de otros adaptadores Pokemon comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeno y muy uniforme (personajes sobre fondo blanco); el estilo puede filtrarse a prompts no relacionados, aunque el autor no lo observo en 5 prompts fuera de dominio.
- Los prompts con varios objetos, conteos o colores suelen fallar.
- Las descripciones de entrenamiento fueron generadas por BLIP y muchas no coinciden con las imagenes, lo que degrada la fidelidad prompt-imagen.
- El KID se calcula sobre solo 20 imagenes generadas; las diferencias pequenas no son estadisticamente significativas.
- El safety checker marco 9 de 120 imagenes, todas ellas falsos positivos segun la revision del autor (criaturas cartoon inofensivas).
- Restriccion de licencia: los personajes Pokemon estan protegidos por derechos de autor y el dataset es cc-by-nc-sa-4.0, por lo que el modelo y sus salidas son solo para investigacion y educacion no comercial.
- La licencia CreativeML OpenRAIL-M de la base se aplica tambien al adaptador e impone restricciones de uso adicionales.
- No hay informacion sobre sesgos demograficos ni sobre rendimiento multilingue; los prompts de entrenamiento estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/SawantTej/pokemon-sd15-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Script de entrenamiento (diffusers): https://github.com/huggingface/diffusers/blob/main/examples/text_to_image/train_text_to_image_lora.py
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
