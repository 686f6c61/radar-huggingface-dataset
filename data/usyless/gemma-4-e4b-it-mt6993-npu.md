# usyless/gemma-4-E4B-it-mt6993-npu

## Resumen

`usyless/gemma-4-E4B-it-mt6993-npu` es un build precompilado no oficial de `google/gemma-4-E4B-it` dirigido especificamente a la NPU del SoC MediaTek MT6993 (Dimensity 9500), con runtime LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3. Lo publica el usuario `usyless` y esta pensado para ejecucion en dispositivo (on-device) en Android, en concreto probado en un Oppo Find X9 Pro con ColorOS 17.

El modelo base es multimodal (texto, vision y audio) y aqui se distribuye cuantizado de forma heterogenea: el text tower corre en NPU con a16w4, el vision tower en NPU con a8w8 y los componentes de audio y embeddings en CPU con INT8/INT4 o FP32/FP16. La longitud de contexto declarada es de 3072 tokens y el repositorio ocupa 6,3 GB.

Es relevante porque demuestra un pipeline reproducible (via notebook en Google Colab) para llevar Gemma 4 E4B a una NPU movil concreta parcheando el pipeline de vision para que sea seguro en FP16. El propio autor advierte de que no es un modelo recomendado para uso general y de que puede emitir tokens de razonamiento aunque este desactivado el modo think, lo que incrementa la latencia y el consumo de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (text tower, vision tower y audio tower), derivada de google/gemma-4-E4B-it; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible (el sufijo E4B de Gemma 4 apunta a la familia de 4B, pero la model card no lo confirma) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens |
| Tipos de cuantizacion | Text tower (NPU): a16w4; token embedder principal (CPU): INT8; per-layer embedder (CPU): INT4; vision tower (NPU): a8w8; audio tower (CPU): FP32/FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Build LiteRT-LM (libreria `litert-lm`); formato de pesos concreto no disponible |

## Arquitectura y entrenamiento

Se trata de una derivacion cuantizada del modelo `google/gemma-4-E4B-it`, orientada a ejecucion con el runtime LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3 sobre la NPU del MediaTek MT6993. Segun la model card, el text tower se ejecuta en la NPU con cuantizacion a16w4, el vision tower en la NPU con a8w8, el audio tower en CPU en FP32/FP16 y los embedders en CPU (INT8 el principal, INT4 los per-layer).

El proceso de compilacion se realizo mediante un notebook publicado en GitHub (repositorio `usyless/usysnap`, ruta `scripts/colab/gemma4_e4b_mt6993_npu.ipynb`). Durante la conversion se patchó el pipeline de vision para garantizar que fuese seguro en FP16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que todo ello corresponde al modelo base y no se documenta en esta model card.

## Capacidades

- Generacion de texto, con soporte de modo de razonamiento (`thinking`) desactivable (aunque el autor advierte de que puede seguir emitiendo tokens de pensamiento).
- Capacidades multimodales de entrada: texto, vision y audio (pipeline declarado como any-to-any).
- Procesamiento de imagenes con el vision tower en la NPU.
- Procesamiento de audio con el audio tower en la CPU.
- Ejecucion on-device en Android sobre NPU MediaTek MT6993, lo que reduce la latencia frente a la ejecucion en CPU.
- Integracion en la aplicacion usysnap, construida sobre litert-lm.
- No se documenta explicitamente soporte de tool calling, function calling ni de agentes; no disponible.

## Casos de uso

- Asistentes on-device en moviles Android: el build esta compilado para la NPU del MT6993 (Dimensity 9500) y una ventana de 3072 tokens, adecuada para interacciones cortas de asistente personal sin salir del dispositivo.
- OCR y descripcion de imagenes en el telefono: la entrada de vision se ejecuta en la NPU con cuantizacion a8w8, lo que permite procesar fotos o capturas del usuario localmente.
- Transcripcion y analisis de audio local: el audio tower en CPU en FP32/FP16 posibilita tareas de comprension de audio sin recursar a servicios en la nube, aunque con mayor coste en CPU.
- Prototipado de pipeline de razonamiento multimodal de baja latencia: como ejemplo reproducible de conversion y ejecucion de Gemma 4 sobre NPU MediaTek.
- Benchmark de cuantizacion heterogenea: permite medir el impacto de a16w4 en el text tower, a8w8 en vision y las cuantizaciones INT8/INT4 en embedders frente a versiones en CPU o GPU.
- Integracion en aplicaciones Android personalizadas: el build esta empaquetado en formato LiteRT-LM y consumido por usysnap, sirve de referencia para construir aplicaciones Android con LLM multimodal sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: MediaTek MT6993 (Dimensity 9500) con NPU compatible con Neuropilot SDK v9.0.3.
- Dispositivo de prueba declarado: Oppo Find X9 Pro con ColorOS 17.
- Tamaño del repositorio: 6,3 GB. La huella efectiva en ejecucion depende del runtime LiteRT-LM y del reparto de tensores entre NPU (text tower, vision tower) y CPU (audio tower y embedders), y no se detalla en la model card.
- No es un build orientado a GPU de escritorio (A100, H100, RTX 4090) ni a servidores; no se documentan requisitos de VRAM.
- Opciones de despliegue: LiteRT-LM v2.5.0 sobre la NPU MT6993, consumido por la aplicacion usysnap. No se indican soportes de llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor advierte de que puede tardar mas de lo esperado en una consulta si emite tokens de pensamiento aunque este desactivado el modo think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| usyless/gemma-4-E4B-it-mt6993-npu | No disponible (base E4B) | 3072 | NPU MediaTek MT6993 | Apache 2.0 | Hugging Face, 206 descargas |
| google/gemma-4-E4B-it | No disponible | No disponible | Generico (modelo base) | No disponible en la informacion | Hugging Face (modelo base) |
| Otros builds on-device de Gemma 4 | No disponibles | No disponibles | No disponible | No disponible | No disponible |

El unico comparable claro referenciado en la informacion disponible es `google/gemma-4-E4B-it`, del que este modelo es una conversion cuantizada para NPU MT6993. No se dispone de datos para construir una comparativa cuantitativa frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El autor indica explicitamente: "You probably shouldn't use this model"; es un build experimental y no recomendado para produccion sin validacion previa.
- Riesgo de emision de tokens de pensamiento incluso con thinking desactivado, lo que puede provocar respuestas mas largas y latencias mayores de lo esperado.
- Ventana de contexto reducida (3072 tokens), limitada respecto a la de otros modelos de la misma familia.
- Cuantizacion agresiva (a16w4 en text tower, a8w8 en vision, INT4/INT8 en embedders) que puede degradar precision y aumentar el riesgo de alucinacion.
- Restriccion de hardware: solo esta compilado para la NPU MediaTek MT6993, con LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3; no funciona sobre otra NPU o GPU sin recompilar.
- Build no oficial: no proviene de Google ni de MediaTek; el soporte y el mantenimiento dependen del autor.
- Idiomas soportados no documentados; conviene validar el idioma objetivo antes de usarlo en produccion.
- No se documentan politicas de seguridad, filtros ni evaluaciones de sesgos.
- La licencia es Apache 2.0, pero al derivar de un modelo base de Google conviene revisar tambien los terminos del modelo base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usyless/gemma-4-E4B-it-mt6993-npu
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio usysnap: https://github.com/usyless/usysnap
- Notebook de compilacion: https://github.com/usyless/usysnap/blob/main/scripts/colab/gemma4_e4b_mt6993_npu.ipynb
