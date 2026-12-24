# simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo

## Resumen

INT4 ConvRot (W4A8) es una cuantizacion no oficial del transformer de difusion de Qwen-Image-2.1-Turbo, un modelo texto-a-imagen desarrollado por el equipo Qwen. La publica el usuario simota1987 en Hugging Face y su proposito no es entrenar ni mejorar el modelo original, sino redistribuir sus pesos en un formato int4 optimizado para la NPU Hexagon de los Snapdragon de gama alta, de modo que genere imagenes en telefono movil mediante stable-diffusion.cpp.

La aportacion tecnica principal es el esquema ConvRot: los pesos de las proyecciones de bloque (atencion y MLP de imagen) y del tensor de modulacion se rotan por filas en grupos de 256 elementos y se almacenan como int4 con una escala por fila, mientras que las activaciones se manejan en 8 bits durante la inferencia. El resto de tensores permanece en BF16 o F32. El resultado es un unico fichero safetensors de unos 3,7 GB, frente a los formatos BF16 del modelo original o las alternativas GGUF.

En terminos practicos, el autor reporta tiempos de generacion en un Snapdragon 8 Gen 3 de 70 a 126 segundos para una generacion completa a 8 pasos con CFG 1, frente a los 116 y 165 segundos de una cuantizacion Q4_0 GGUF, es decir, aproximadamente un 25-40 % mas rapido. Es relevante para desarrolladores que quieren ejecutar modelos texto-a-imagen generativos localmente en Android sin GPU dedicada, aunque con costes de calidad visibles en texto pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (transformador de difusion, base Qwen-Image-2.1-Turbo); cuantizacion W4A8 con rotacion ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el contexto es el del codificador de texto Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | int4 con una escala por fila para proyecciones de bloque y modulation.1; activaciones en 8 bits; resto de tensores en BF16 o F32 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (uso no comercial) |
| Formato de pesos | safetensors (fichero `qwen_image_2.1_turbo_w4a8_convrot.safetensors`, 3.666.531.464 bytes) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado ni afinado por el autor: es una conversion de pesos. Parte del fichero Q8_0 GGUF de molbal/Qwen-Image-2.1-Turbo-GGUF y aplica la herramienta propia `convert_convrot.py` (argumentos `qwen21 ... --adaln`). Sobre el transformer de difusion de Qwen-Image-2.1-Turbo, las proyecciones `attn.to_q`, `attn.to_k`, `attn.to_v`, `attn.to_out.0` y `img_mlp.gate_up` / `img_mlp.out`, junto con `modulation.1`, se rotan por filas en grupos de 256 elementos y se guardan como int4 con signo con una escala por fila de salida (disposicion `convrot_w4a4` de ComfyUI). En tiempo de ejecucion las activaciones circulan en 8 bits. Todos los demas tensores permanecen sin cuantizar en BF16 o F32.

La innovacion tecnica es la rotacion previa a la cuantizacion, que reparte de forma mas uniforme los valores atipicos por los grupos de 256 antes de reducirlos a 4 bits, permitiendo que el backend ConvRot de la NPU Hexagon aplique el producto matricial en hardware. El modelo base subyacente es un transformer de difusion con modulacion adaLN, propio de la familia Qwen-Image; no se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni fases de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image), heredadas del modelo base Qwen-Image-2.1-Turbo.
- Generacion en 8 pasos de difusion con CFG 1, pensada para inferencia rapida en dispositivo.
- Ejecucion local en telefono movil via stable-diffusion.cpp con el backend Hexagon (NPU Snapdragon).
- Compatibilidad con la aplicacion Android Local Dream, que la ofrece como descarga opcional.
- Edicion o control fino mediante prompts: no disponible (no se documenta en la model card).
- Tool calling, agentes, razonamiento multi-paso o modo think: no disponible; es un modelo generativo de imagenes, no de lenguaje.
- Capacidades multilingues: no disponibles en la documentacion.

## Casos de uso

- Generacion de imagenes offline en telefono Android: integrar el fichero en Local Dream o en una app basada en stable-diffusion.cpp y usar el backend Hexagon para producir ilustraciones sin conexion ni servidores, con tiempos medidos de 70 s a 768x768 y 126 s a 1024x1024 en un Snapdragon 8 Gen 3.
- Visores de galeria o aplicaciones de fondos de pantalla: el tamano de 3,7 GB y los 8 pasos de difusion permiten un flujo de "mayormente bajo demanda" en movil, donde el coste energetico y de memoria es el cuello de botella, y el formato int4 reduce a la vez el ancho de banda de memoria.
- Pruebas de concepto de imagen local sin GPU: investigadores o desarrolladores que quieran evaluar modelos de difusion en hardware movil pueden usar este formato junto con Qwen3-VL-8B-Instruct como codificador de texto y el VAE de Qwen-Image-2.1 para reproducir el pipeline completo.
- Integracion en ComfyUI con intencion de portabilidad: la disposicion `convrot_w4a4` permite cargar los tensores cuantizados en flujos de ComfyUI y comparar calidad frente a Q8_0 o BF16 en un mismo prompt y semilla.
- Generacion de bocetos y conceptos visuales donde el texto en la imagen no sea critico: avatares, fondos, patrones, ilustraciones estilizadas o iconos sin rotulacion, ambito en el que la degradacion de texto pequeno reportada no penaliza.
- Benchmarking de cuantizacion en movil: comparar throughput y calidad de ConvRot W4A8 frente a Q4_0 GGUF con los datos del autor (70 s frente a 116 s a 768x768) para elegir el formato mas adecuado en una app.
- Demostraciones academicas de cuantizacion de difusion en NPU: el repositorio incluye el script de conversion `convert_convrot.py`, util como base reproducible para estudiar rotacion de pesos y cuantizacion de 4 bits en transformers de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP, MMLU, HumanEval, etc.) en la informacion disponible. El autor unicamente reporta tiempos de ejecucion en un telefono Snapdragon 8 Gen 3 con 8 pasos y generacion completa:

| Resolucion | Q4_0 GGUF | Este fichero int4 ConvRot | Mejora |
|---|---|---|---|
| 1024x1024 | 165 s | 126 s | ~24 % |
| 768x768 (media de 3 prompts) | 116 s | 70 s | ~40 % |

El autor advierte de que los tiempos dependen de la temperatura del telefono. En calidad subjetiva, no observo ruido ni imagenes rotas en 4 prompts, pero la misma semilla produce imagenes algo distintas respecto a Q4_0, y el texto pequeno es peor: un texto de cartel pequeno salio ilegible con este fichero y legible con Q4_0.

## Requisitos de hardware

- Tamano en disco del fichero cuantizado: 3,7 GB (3.666.531.464 bytes), aproximadamente un 25-30 % menos que una copia Q8_0 y sustancialmente menos que el modelo original en BF16.
- VRAM/RAM estimada: no disponible de forma explicita; con 3,7 GB de pesos mas el codificador Qwen3-VL-8B-Instruct y el VAE, se requiere un dispositivo con varios GB de memoria unificada, fuera del alcance de la mayoria de consumer GPU de gama baja.
- Hardware objetivo declarado: NPU Hexagon de telefonos Snapdragon (el autor verifico en Snapdragon 8 Gen 3).
- Compatibilidad con GPU de sobremesa: el formato esta pensado para el backend ConvRot de stable-diffusion.cpp, no para vLLM, llama.cpp, Ollama ni TGI; no se documenta soporte en CUDA.
- Opciones de despliegue: stable-diffusion.cpp con backend Hexagon; aplicacion Local Dream en Android. Uso desde ComfyUI limitado al formato de layout `convrot_w4a4`.
- Latencia medida: 70 s (768x768, media de 3 prompts) y 126 s (1024x1024) en Snapdragon 8 Gen 3, 8 pasos, CFG 1. El throughput a otras resoluciones o chips no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo | no disponible (pesos int4 de 3,7 GB) | no disponible | 126 s a 1024x1024 en Snapdragon 8 Gen 3 | Qwen Research (no comercial) | Hugging Face; NPU Hexagon / stable-diffusion.cpp |
| molbal/Qwen-Image-2.1-Turbo-GGUF (Q8_0, Q4_0) | no disponible | no disponible | 165 s (Q4_0) a 1024x1024 en Snapdragon 8 Gen 3 | derivada de Qwen Research | Hugging Face; backend GGUF |
| Qwen/Qwen-Image-2.1-Turbo (original) | no disponible | no disponible | no disponible | Qwen Research (no comercial) | Hugging Face; requiere GPU o NPU de mayor capacidad |
| Stable Diffusion 1.5 (comparacion de categoria) | 860 M (UNet) | usa CLIP 77 tokens | no disponible en movil con backend Hexagon | CreativeML OpenRAIL-M | ampliamente estandar; no disena para int4 ConvRot |

No se dispone de mas alternativas de cuantizacion W4A8 ConvRot para difusion en la informacion proporcionada. Los datos de rendimiento comparan unicamente a este fichero con la propia familia Qwen-Image y su variante Q4_0 GGUF.

## Limitaciones y advertencias

- Licencia Qwen Research License Agreement: uso estrictamente no comercial. No es valida para productos comerciales sin permiso de Qwen.
- El repositorio no es oficial y no cuenta con el respaldo del equipo Qwen; las garantias de calidad y soporte son las del autor individual.
- Degradacion del texto pequeno: el propio autor confirma que el rotulado fino en imagenes es peor que con Q4_0 hasta el punto de resultar ilegible. No es adecuado para carteles con texto, infografias ni logotipos pequenos.
- No-determinismo: la misma semilla genera imagenes distintas frente a Q4_0, lo que complica la reproducibilidad.
- Tiempos dependientes de la temperatura del dispositivo; la latencia puede degradarse con generaciones repetidas.
- Alucinacion visual: como cualquier modelo texto-a-imagen, puede generar composiciones incoherentes; no se han publicado evaluaciones de sesgo ni de calidad con FID/CLIP.
- Limitaciones de plataforma: el formato ConvRot esta pensado para la NPU Hexagon y stable-diffusion.cpp; en CUDA o en motores genericos como vLLM/llama.cpp no hay soporte documentado.
- Requiere componentes adicionales: codificador de texto Qwen3-VL-8B-Instruct con su `tokenizer.json` y el VAE de Qwen-Image-2.1, aumentando el consumo total de memoria respecto a los 3,7 GB del safetensors.
- Repositorio sin descargas ni likes en el momento de la ficha (0/0); trazabilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- GGUF de origen: https://huggingface.co/molbal/Qwen-Image-2.1-Turbo-GGUF
- Licencia (Qwen Research): https://huggingface.co/simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo/blob/main/NOTICE
- Script de conversion: https://huggingface.co/simota1987/INT4-ConvRot-for-Qwen-Image-2.1-Turbo/blob/main/convert_convrot.py
