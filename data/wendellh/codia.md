# WendellH/CoDiA

## Resumen

CoDiA es un sistema multimodal de generacion de anuncios publicitarios que produce de forma conjunta un titulo de anuncio y una imagen publicitaria a partir de la imagen de un producto, su descripcion y un conjunto de puntos de venta. Lo desarrolla el equipo JD-GenX (repositorio en GitHub) y su primera autoria en Hugging Face figura como WendellH. El trabajo se presenta como articulo de AAAI 2027 bajo el titulo "When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation".

El modelo resuelve un problema concreto de la publicidad digital: coordinar el texto del anuncio con el texto visual incrustado en la imagen generada, de modo que ambos refuercen puntos de venta complementarios y no redundantes. Para ello combina un planificador autorregresivo basado en Qwen2.5-VL con un renderizador de difusion basado en Z-Image, unidos mediante un proyector MLP y una etapa de auto-coordinacion (SEC) que revisa el plan antes de sintetizar la imagen.

Es relevante porque propone un esquema cooperativo diffusion-autorregresivo con alineacion por preferencias (MGRPO) a nivel de par imagen-titulo, evaluado mediante un modelo de recompensa de CTR. El repositorio ocupa 96,7 GB y la descarga de generacion publicada suma 71,56 GB en 40 archivos de modelo y configuracion. La informacion disponible no detalla el numero de parametros de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cooperativa diffusion-autorregresiva: planificador autorregresivo Qwen2.5-VL + proyector MLP + renderizador de difusion Z-Image Transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el checkpoint de Z-Image ya incluye pesos LoRA entrenados) |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (7 shards para el AR planner en `univa/`, `denoise_projector.bin`, checkpoint fusionado `z_image_merged_lora_3/`) |

## Arquitectura y entrenamiento

CoDiA sigue un esquema de tres etapas. Primero, un planificador semantico autorregresivo (AR planner, basado en Qwen2.5-VL) genera conjuntamente el titulo del anuncio y un conjunto de senales visuales previas (visual priors) formadas por un prompt de fondo y el texto visual elegido de entre el pool de puntos de venta. Segundo, el mismo planificador actua como evaluador en la etapa de Self-Evaluation Coordination (SEC), revisando consistencia contextual, redundancia informativa y consistencia semantica, y pudiendo revisar el plan antes de la sintesis. Tercero, un proyector MLP traslada los estados ocultos del planificador al espacio de condicionamiento del renderizador de difusion (Z-Image), que utiliza el plan, la imagen del producto y el texto visual seleccionado para sintetizar la imagen publicitaria emparejada.

Para la alineacion por preferencias durante el entrenamiento se introduce Multimodal Group Relative Policy Optimization (MGRPO). Un modelo de recompensa de CTR (click-through rate) ordena pares completos imagen-titulo para un mismo producto, y tanto el AR planner como el DM renderer aprenden de esta retroalimentacion a nivel de par. El checkpoint de Z-Image ya incorpora los pesos LoRA entrenados, por lo que no es necesario cargar un adaptador aparte. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO convencionales.

## Capacidades

- Generacion conjunta de titulo de anuncio e imagen publicitaria a partir de imagen de producto, descripcion y pool de puntos de venta.
- Planificacion semantica autorregresiva basada en Qwen2.5-VL.
- Autoevaluacion y revision del plan (SEC) antes de la sintesis de imagen.
- Generacion de imagen a partir de texto e imagen (image-to-image) mediante difusion.
- Renderizado de texto visual incrustado en la imagen generada, seleccionado para complementar el titulo.
- Ranking de pares imagen-titulo mediante modelo de recompensa de CTR (componente de entrenamiento y evaluacion).
- Capacidad multimodal image-text-to-text a traves del planificador.
- Idioma principal: chino (zh). No se documenta soporte multilingue adicional.
- Tool calling, agentes multi-paso y modo thinking: no disponibles.

## Casos de uso

- Generacion automatizada de creatividades para catalogos de e-commerce: a partir de la ficha del producto (imagen, descripcion, puntos de venta) se obtiene un par titulo-imagen listo para publicar, con texto visual incrustado coherente con el titulo.
- Testing creativo A/B en campanas de publicidad programatica: generar varias variantes de anuncio por producto y priorizar su despliegue usando el modelo de recompensa de CTR incluido en el repositorio.
- Rotacion de banners para marketplaces: el pipeline image-to-image permite adaptar la imagen del producto a nuevas piezas publicitarias sin retoque manual.
- Escalado de catalogos largos en mercados de habla china: el soporte nativo de zh cubre la generacion de titulos publicitarios en chino, que es el idioma declarado del modelo.
- Investigacion en generacion multimodal cooperativa: el esquema diffusion-autorregresivo con MGRPO sirve de base para experimentos de alineacion por preferencias a nivel de par imagen-texto.
- Prototipado en demos interactivas: existe un Space de Hugging Face para probar el flujo completo de entrada de producto y salida de par imagen-titulo sin montar la infraestructura localmente.
- Evaluacion de modelos de recompensa de CTR: el reward model publicado en el repositorio permite comparar creatividades generadas por distintos sistemas bajo una metrica comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 96,7 GB; la descarga de generacion (AR planner, proyector MLP y DM renderer) suma 71,56 GB en 40 archivos, excluyendo `reward_models/*`.
- El AR planner se distribuye en 7 shards de safetensors dentro de `univa/`, lo que indica un componente de gran tamano; no se detalla el numero de parametros.
- VRAM estimada para inferencia: no disponible. Por el tamano de los pesos, la inferencia en precision nativa no cabe en GPU de consumo (24 GB) y requiere GPU de centro de datos o cuantizacion, no documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: libreria `diffusers` (pipeline image-to-image); el repositorio de GitHub documenta puesta en marcha del entorno, descarga y verificacion de pesos con la CLI de Hugging Face y comprobacion de sumas SHA256 (`SHA256SUMS`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la documentacion disponible. Como referencia de los componentes internos, CoDiA se apoya en Qwen2.5-VL (planificador) y Z-Image (renderizador), pero no hay datos de rendimiento comparativo publicados en la informacion disponible.

| Modelo | Enfoque | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| CoDiA | Diffusion-autorregresivo cooperativo (Qwen2.5-VL + Z-Image) | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: no puede asumirse uso comercial sin consultar al autor del repositorio.
- El modelo solo declara soporte de chino (zh); la calidad en castellano u otros idiomas no esta garantizada.
- No se publican benchmarks, lo que impide verificar cuantitativamente la calidad frente a alternativas.
- La generacion de imagen por difusion puede producir texto visual con errores de transcripcion en caracteres chinos, aunque no se documenta este extremo.
- El modelo esta orientado exclusivamente a publicidad de producto; su uso fuera de ese dominio no ha sido evaluado.
- El tamano del repositorio (96,7 GB) y de la descarga de generacion (71,56 GB) exigen almacenamiento significativo y comprobacion de integridad con `SHA256SUMS` antes de ejecutar inferencia.
- Los pesos de Z-Image ya incorporan LoRA fusionados: cargar un adaptador adicional puede alterar el comportamiento esperado.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.
- El uso del modelo de recompensa de CTR como criterio de seleccion puede sesgar las creatividades hacia patrones de clickbait; no hay informacion sobre calibracion o sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/WendellH/CoDiA
- Repositorio GitHub: https://github.com/JD-GenX/CoDiA
- Articulo (PDF): https://arxiv.org/pdf/2612.44930
- Demo interactiva (Space): https://huggingface.co/spaces/WendellH/CoDiA
- Pesos: https://huggingface.co/WendellH/CoDiA/tree/main
- Entorno y puesta en marcha: https://github.com/JD-GenX/CoDiA#1-set-up-the-environment
- Descarga y verificacion de pesos: https://github.com/JD-GenX/CoDiA#download-and-verify-the-weights
- Preparacion de entradas: https://github.com/JD-GenX/CoDiA#prepare-the-product-inputs
- Inferencia: https://github.com/JD-GenX/CoDiA#4-run-inference
- Salida imagen-titulo: https://github.com/JD-GenX/CoDiA#run-inference-and-read-the-image-title-pair
- Reward model de CTR: https://github.com/JD-GenX/CoDiA#ctr-reward-model
- Resolucion de problemas: https://github.com/JD-GenX/CoDiA/blob/main/inference/merged_dm/README.md#troubleshooting
- Figura del metodo: https://github.com/JD-GenX/CoDiA/blob/main/assets/codia-method.png
