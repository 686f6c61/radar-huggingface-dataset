# Yazel7/unlimited-ocr-2-tr-lora

## Resumen
`Yazel7/unlimited-ocr-2-tr-lora` es un adaptador LoRA (PEFT) para el modelo multimodal `baidu/Unlimited-OCR-2`, especializado en reconocimiento de texto manuscrito y apuntes de clase en turco. Lo publica el usuario Yazel7 y resuelve un problema concreto: la transcripcion fiable de paginas de cuaderno escritas a mano en turco, un dominio poco cubierto por los modelos OCR generalistas. El adaptador se entrena con rango 16 y alpha 32 sobre las capas de atencion y MLP del modelo base durante 2 epocas, con unas 4300 paginas de entrenamiento divididas en recortes de 640 pixeles (`crop_mode=True`).

El modelo base es un sistema image-text-to-text de Baidu orientado a OCR, y el adaptador anade capacidad especifica para escritura manuscrita turca con una mejora reportada de +1,3 puntos porcentuales en la prueba principal (85,1 %) y +1,6 en escritores no vistos durante el entrenamiento (91,0 %) respecto a la version anterior del adaptador. El repositorio ocupa unos 0,1 GB y se distribuye en formato safetensors bajo la libreria PEFT, por lo que requiere cargar primero el modelo base y despues aplicar el adaptador. Es relevante ahora porque demuestra un patron de bajo coste (LoRA sobre un OCR multimodal grande) para adaptar OCR a idiomas y dominios especificos sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal image-text-to-text `baidu/Unlimited-OCR-2` |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el base no se detalla) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se carga en bfloat16 o float16) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |
| Rango LoRA / alpha | r=16, alpha=32 |
| Capas adaptadas | atencion + MLP |
| Epocas de entrenamiento | 2 |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las capas de atencion y MLP del modelo base `baidu/Unlimited-OCR-2`, que es un modelo multimodal de tipo image-text-to-text orientado a OCR. El entrenamiento se realizo durante 2 epocas sobre aproximadamente 4300 paginas de apuntes manuscritos en turco, procesadas con `crop_mode=True` y divididas en recortes de 640 pixeles. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un adaptador OCR, el entrenamiento es supervisado sobre pares imagen-texto.

Un detalle tecnico relevante es el etiquetado: segun la model card, las etiquetas de entrenamiento se generaron con Claude Haiku y se corrigieron comparando con las imagenes mediante Claude Opus, por lo que el dataset puede contener errores residuales. El autor documenta tambien un mecanismo de inferencia con `crop_mode=True` y `eval_mode=True`, `max_new_tokens=3000`, `no_repeat_ngram_size=30` y `ngram_window=90`, junto con funciones de post-procesado (`dongu_kes`) que detectan y cortan bucles de repeticion o conteos automaticos del modelo, y un fallback al modelo base sin adaptador cuando la salida del LoRA se detecta como atascada o demasiado corta.

## Capacidades
- Reconocimiento OCR de texto manuscrito en turco sobre paginas de apuntes y cuadernos.
- Transcripcion de texto impreso y manuscrito mixto en el mismo documento.
- Salida con marcas estructurales de bloque y pagina (`<PAGE>`, `<BLOCK>`, `<FORK>`) que el autor limpia mediante expresiones regulares.
- Manejo de formulas, aunque con mayor tasa de error que en texto plano.
- Procesamiento de imagenes con `PIL.Image` en RGB mediante la API `infer` del modelo base.
- Inferencia con `crop_mode=True` para paginas de alta resolucion divididas en recortes.
- Fallback automatico al modelo base cuando el adaptador entra en bucle.
- No se documenta soporte de tool calling, agentes, vision general (mas alla de OCR) ni audio.
- Capacidad multilingue: solo turco segun la etiqueta de idioma; no se documentan otros idiomas.

## Casos de uso
- Digitalizacion de apuntes universitarios en turco: el adaptador convierte fotografias de cuadernos en texto plano utilizable para buscar, copiar o indexar, con un 85,1 % de similitud de caracteres en la prueba principal.
- Archivado de manuscritos historicos o personales en turco: al mantener un 91,0 % de similitud en escritores no vistos, es adecuado para digitalizar colecciones con caligrafias heterogeneas.
- Generacion de material de estudio a partir de fotos de clase: el texto extraido puede alimentar resumenes o fichas, aunque las formulas requieren revision manual.
- Pipeline de OCR por lotes en un servidor con GPU: el modelo se puede ejecutar con `transformers==4.57.1` y `peft`, y el codigo de ejemplo del autor incluye deteccion de bucles y fallback al modelo base para evitar salidas corruptas.
- Prototipado en Google Colab: el autor proporciona un script completo para Colab con CUDA y `bfloat16`, lo que permite evaluar el adaptador sin infraestructura propia.
- Investigacion sobre adaptacion LoRA de OCR: sirve como referencia reproducible de un LoRA de rango 16 sobre un OCR multimodal con ~4300 paginas y metricas de similitud de caracteres.
- Transcripcion de notas de clase para estudiantes con dificultades de lectura: la salida limpia puede pasarse a un TTS o a un corrector ortografico en turco.

## Benchmarks y rendimiento
Los unicos resultados publicados son de similitud de caracteres (difflib) sobre paginas de test no usadas en entrenamiento, normalizando diferencias de LaTeX y texto plano:

| Version (lectura con corte de bucles) | Test principal (277 paginas) | Escritores nuevos (121 paginas) | Total (398 paginas) |
|---|---|---|---|
| Version anterior | 83,8 % | 89,4 % | 85,5 % |
| Esta version | 85,1 % | 91,0 % | 86,9 % |

El autor indica que la precision es mayor en paginas de texto plano con fotografia limpia y menor en paginas con muchas formulas o tablas y en fotografias mal tomadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa ~0,1 GB y el modelo base se carga en `bfloat16` o `float16`, por lo que la VRAM depende del tamano del base `baidu/Unlimited-OCR-2`, no detallado.
- GPU recomendadas: no disponible; el autor usa una GPU CUDA en Colab, sin especificar modelo.
- Cabe en GPU consumer: no disponible; el codigo usa `.cuda()` y `torch.cuda.is_bf16_supported()`, sin indicar si cabe en una RTX consumer.
- Opciones de despliegue: `transformers` (version 4.57.1) + `peft` + `accelerate`, con `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias del ejemplo: `transformers==4.57.1`, `peft`, `accelerate`, `einops`, `addict`, `easydict`, `Pillow`, `safetensors`.
- Parametros de inferencia sugeridos: `crop_mode=True`, `eval_mode=True`, `max_new_tokens=3000`, `no_repeat_ngram_size=30`, `ngram_window=90`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Yazel7/unlimited-ocr-2-tr-lora` | LoRA sobre OCR multimodal | no disponible (~0,1 GB el adaptador) | no disponible | 85,1 % / 91,0 % / 86,9 % similitud de caracteres | no disponible | Hugging Face, PEFT |
| `baidu/Unlimited-OCR-2` | OCR multimodal base | no disponible | no disponible | no disponible | no disponible | Hugging Face, transformers |
| Otros OCR multilingues (p. ej. TrOCR, PaddleOCR) | OCR especializado | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria; los unicos datos comparativos son las dos versiones del propio adaptador.

## Limitaciones y advertencias
- Sesgos conocidos: el adaptador solo cubre turco y apuntes manuscritos; no se documenta comportamiento en otros idiomas ni en escritura impresa de otros dominios.
- Riesgo de alucinacion: el autor advierte que el modelo puede atascarse en paginas densas, entrar en conteos automaticos o repetir la misma linea; el codigo de ejemplo mitiga esto con `dongu_kes` y fallback al modelo base.
- Limitaciones de contexto o idioma: solo turco (`tr`); no se documenta longitud de contexto.
- Restricciones de licencia: la licencia no esta disponible ni para el adaptador ni para el modelo base, lo que impide confirmar si el uso comercial esta permitido.
- Calidad de las etiquetas: el dataset de entrenamiento se genero con Claude Haiku y se corrigio con Claude Opus, por lo que puede contener errores que se reflejen en el adaptador.
- Formulas y tablas: la precision cae en paginas con muchas formulas o tablas y en fotografias mal tomadas.
- Requisitos de ejecucion: el codigo de ejemplo depende de `trust_remote_code=True` y de versiones concretas de `transformers` (4.57.1), lo que puede romper con actualizaciones.
- Uso en produccion: no hay benchmarks estandar ni datos de latencia, y el fallback al modelo base duplica el coste de inferencia cuando se activa.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/Yazel7/unlimited-ocr-2-tr-lora
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Repositorio PEFT: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
