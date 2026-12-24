# Tiyatrotist/kaan-orta

## Resumen

Kaan-orta v0.4 es un modelo de lenguaje en turco de 537 millones de parametros entrenado desde cero por el autor Tiyatrotist, dentro de la familia de modelos Kaan. Es una version candidata (de prueba) que no llego a desplegarse en la aplicacion de chat de Kaan ni ha pasado una evaluacion exhaustiva, por lo que su estado es experimental.

El modelo sigue la misma arquitectura que Kaan-kucuk (tipo GPT con RoPE, SwiGLU y RMSNorm), aunque utiliza un tokenizer distinto: un Unigram de SentencePiece de 48 000 piezas especifico para turco. Se distribuye con cuantizacion dinamica int8 mixta y su unico proposito declarado es la inferencia; el repositorio ocupa unos 2,0 GB.

Su relevancia es limitada y acotada al contexto de investigacion: se trata de un intento de modelo turco de escala media-alta dentro del rango de cientos de millones de parametros, con licencia no estandar y con avisos explicitos del autor sobre fiabilidad factual, razonamiento y aritmetica. El proyecto figura como congelado, sin nuevas versiones planificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 537 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico mixto (bloques 10, 12, 13 y 22 en fp32; embeddings y capa de salida en fp32) |
| Idiomas soportados | Turco (tr) |
| Licencia | Otra: mit-kod-ve-veri-notu (codigo MIT; uso de pesos condicionado a la nota de datos) |
| Formato de pesos | PyTorch (`model.pt`), solo inferencia, sin optimizador |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo de tipo GPT con las mismas piezas que Kaan-kucuk: atencion con RoPE, capas feed-forward SwiGLU y normalizacion RMSNorm. El tokenizer es un Unigram de SentencePiece entrenado para turco con un vocabulario de 48 000 piezas, distinto del de Kaan-kucuk. El modelo ha recibido un ajuste fino de chat denominado SFT-3. Existe una rama candidata v0.5 (`v0.5-aday/`) con la misma arquitectura y tokenizer, pero con el ajuste fino de chat SFT-9, que anade 2 909 dialogos adicionales orientados y elimina ejemplos de "no lo se" (bilmeme).

Los datos de preentrenamiento provienen de texto web y enciclopedico en turco: Wikipedia y Wikcionario (CC BY-SA) y FineWeb-2 (ODC-By). El autor indica que no ha verificado por separado las proporciones de TDK y Belleten (TTK) en la mezcla de datos de esta version, aunque esos fuentes estaban presentes en el preentrenamiento de Kaan-kucuk. El modelo se distribuye comprimido con `torch.ao.quantization.quantize_dynamic`, dejando los bloques 10, 12, 13 y 22 junto con los embeddings y la capa de salida en fp32. La perdida medida frente a fp32 es un diferencial de aproximadamente 1,5 %. En la v0.5 candidata, con bloques fp32 10, 11, 12, 13, 15 y 22, el diferencial de perdida sube a +2,9 %. No se dispone de datos sobre el numero de tokens de entrenamiento, si hubo RLHF o DPO, ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en turco, tarea principal del modelo (`pipeline: text-generation`).
- Conversacion multi-turno mediante el ajuste fino SFT-3 (y SFT-9 en la rama v0.5).
- Razonamiento y matematicas: el propio autor senala que el modelo es debil en estas areas.
- Codigo y tool calling / function calling: no documentado en la informacion disponible.
- Agentes y razonamiento multi-paso: no documentado; las limitaciones declaradas sugieren que no es fiable para esta tarea.
- Multilingue: solo turco.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de aplicaciones de chat en turco: el modelo puede generar respuestas conversacionales mediante el ajuste SFT-3, aunque el autor advierte que no se ha probado de extremo a extremo en el paquete de codigo abierto.
- Investigacion sobre modelos turcos desde cero: sirve como referencia reproducible para comparar arquitecturas GPT con tokenizer turco dedicado en el rango de 500 millones de parametros.
- Experimentos de cuantizacion: el repositorio permite estudiar el impacto de una cuantizacion int8 mixta selectiva (bloques concretos en fp32) frente a fp32 en terminos de perdida y velocidad.
- Generacion de texto auxiliar en entornos de bajo presupuesto: su velocidad medida en CPU (~9,8 tokens/s) y su tamano permiten ejecucion en maquinas sin GPU dedicada.
- Evaluacion de tokenizacion Unigram para turco: al usar un tokenizer distinto al de Kaan-kucuk, permite comparar el efecto del tokenizador en tareas de generacion.
- Fines academicos y de docencia: como modelo pequeno entrenado con corpus abiertos (Wikipedia, Wikcionario, FineWeb-2) puede usarse en ejercicios sobre preentrenamiento, SFT y cuantizacion.
- Rama candidata v0.5 para evaluar el efecto de datos de dialogo orientados: el cambio de SFT-3 a SFT-9 con 2 909 dialogos extra ofrece un punto de comparacion controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de rendimiento es el medido por el autor: aproximadamente 9,8 tokens/s en CPU, con un diferencial de perdida de ~1,5 % frente a fp32 en la v0.4 y de +2,9 % en la v0.5 candidata.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,0 GB y el modelo tiene 537 millones de parametros; con la cuantizacion int8 mixta del repositorio, la huella de pesos es coherente con ese tamano de descarga. Los embeddings y la capa de salida, ademas de varios bloques, permanecen en fp32, lo que incrementa el uso frente a una cuantizacion int8 uniforme.
- GPU recomendadas: no disponibles. El modelo esta pensado para ejecucion en CPU segun la unica medicion publicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay datos oficiales por modelo concreto.
- Opciones de despliegue: el autor proporciona su propio codigo en https://github.com/Tiyatrotist/kaan-lm con `baslat.py` y un cargador que reconoce la marca `"nicemleme": "karma_int8"`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es `model.pt` de PyTorch, no GGUF.
- Latencia y throughput: ~9,8 tokens/s en CPU (dato del autor). No hay mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kaan-orta v0.4 | 537 M | No disponible | Turco | other (mit-kod-ve-veri-notu) | Version candidata; cuantizacion int8; familia Kaan |
| Kaan-kucuk | No disponible | No disponible | Turco | No disponible | Modelo de la misma familia, recomendado por el autor si el v0.4 falla |
| Alternativas de tamano similar en turco | No disponible | No disponible | No disponible | No disponible | No se han encontrado en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor declara que el modelo es "olgusal olarak guvenilmezdir" (poco fiable en hechos) y debil en razonamiento y calculo.
- Riesgo alto de alucinacion: se recomienda verificar cualquier informacion importante con una fuente externa.
- La cuantizacion int8 introduce una perdida de calidad pequena pero medible (~1,5 % en v0.4, +2,9 % en v0.5 candidata).
- Solo soporta turco; no hay capacidades multilingues documentadas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso que dependan de ventanas largas.
- El autor no ha probado esta version de extremo a extremo dentro del paquete de codigo abierto; si falla el cargador de la cuantizacion, recomienda usar Kaan-kucuk.
- Licencia no estandar (`mit-kod-ve-veri-notu`): el codigo es MIT, pero el autor pide asesoramiento legal antes de usar los pesos con fines comerciales. No esta claro el alcance exacto de la restriccion.
- Proyecto congelado: no se planifican nuevas versiones ni correcciones.
- La rama v0.5 candidata no ha sido probada de extremo a extremo y presenta un mayor diferencial de perdida frente a fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiyatrotist/kaan-orta
- Codigo de inferencia: https://github.com/Tiyatrotist/kaan-lm
- Datos de entrenamiento y evaluacion: https://huggingface.co/datasets/Tiyatrotist/kaan-veri
- Detalles de la rama v0.5 candidata: `v0.5-aday/MODEL_KARTI.md` dentro del repositorio del modelo
