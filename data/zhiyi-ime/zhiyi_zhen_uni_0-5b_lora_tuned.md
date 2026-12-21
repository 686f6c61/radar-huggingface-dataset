# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

`zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned` es un modelo de generacion de texto de 0,5B de parametros (base Qwen2.5-0.5B) afinado por Zhiyi IME para conversion de entrada de texto sin cambio de modo ("modeless typing") en chino y chino-ingles. Dado un esquema de entrada (pinyin simplificado, pinyin tradicional, Zhuyin en teclado Dachen o Jyutping), el texto ya escrito antes del cursor y las teclas pulsadas segmentadas, el modelo produce chino simplificado o tradicional con las palabras en ingles intercaladas, mayusculas restauradas y puntuacion de ancho completo.

El modelo resuelve un problema concreto de los metodos de entrada (IME): evitar que el usuario cambie entre modo chino y modo ingles. Acepta pinyin completo, silabas finales incompletas, iniciales sueltas, errores tipograficos, pinyin difuso (z/zh, n/l) y palabras en ingles mal escritas o a medio escribir. Incluye ademas una cabeza draft estilo EAGLE-3 (`draft_head/`, 63M parametros) para decodificacion especulativa con la misma salida que la decodificacion greedy en menos pasadas del modelo de 0,5B.

Es un modelo experimental: el autor indica que el IME Zhiyi todavia no lo integra. Su relevancia actual es como prueba de concepto de un IME neuronal pequeno, desplegable en local, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen/Qwen2.5-0.5B |
| Parametros totales | 630M (según model card; el recuento de parametros del repo es no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; entrenado con los ultimos 1-64 caracteres de contexto y hasta 128 teclas segmentadas |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; la cabeza draft en fp32) |
| Idiomas soportados | zh (simplificado y tradicional), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `draft_head/draft_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-0.5B con la adaptacion LoRA fusionada en los pesos (el nombre del repo indica `lora_tuned`). La arquitectura es un transformer decoder-only de tipo Qwen2, sin cambios estructurales respecto al modelo base. La innovacion principal esta en la salida: el fine-tune se entreno con una matriz de salida propia sobre los 49.152 ids de token que cubren el 99,67 % de los tokens de salida del entrenamiento (mas `<|endoftext|>`). Para mantener la carga directa con `transformers`, las 49.152 filas entrenadas se colocan en sus ids originales y el resto se rellena con las filas del modelo base, con `tie_word_embeddings: false` (unos 260 MiB adicionales en el fichero). Los otros 102.784 ids aparecen en `generation_config.json` como `suppress_tokens` y deben enmascararse si se calculan logits manualmente, porque sus logits no estan entrenados.

El formato de entrada es `<|file_sep|><tag><|fim_suffix|><context><|fim_prefix|><keys><|fim_middle|>`, donde `tag` especifica el guion de salida y el esquema de entrada (`简体拼音`, `繁體拼音`, `繁體注音`, `繁體粵拼`), `context` es el texto previo al cursor y `keys` son las teclas segmentadas. El modelo termina la salida con `<|endoftext|>` y se recomienda decodificacion greedy. La cabeza draft (`draft_head/`, 63M parametros, fp32, 49.152 filas de salida) implementa decodificacion especulativa estilo EAGLE-3 con `draft_head.py`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto en chino simplificado y tradicional a partir de pinyin, Zhuyin (teclado Dachen en ASCII, con o sin teclas de tono) y Jyutping (sin tonos).
- Escritura sin cambio de modo: palabras y frases completas en ingles dentro de un flujo chino, con restauracion de mayusculas (`ming tian de meeting` → `明天的 meeting`).
- Manejo de entradas imperfectas: pinyin completo, silabas finales incompletas, iniciales sueltas, pinyin con apostrofo, errores tipograficos, pinyin difuso (z/zh, n/l) y palabras en ingles mal escritas o a medio escribir.
- Puntuacion de ancho completo generada a partir de teclas de puntuacion.
- Contexto previo al cursor para desambiguar la eleccion de caracteres.
- Decodificacion especulativa mediante cabeza draft EAGLE-3 con la misma salida que greedy.
- No hay soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Teclado de escritorio o movil sin cambio de modo: el modelo recibe las teclas segmentadas y el contexto previo y devuelve el texto chino con las palabras en ingles intercaladas, eliminando la pulsacion de cambio de modo en cada palabra extranjera.
- Entrada de chino tradicional en Taiwan con Zhuyin: integracion en un IME que envie las teclas del teclado Dachen en ASCII y reciba chino tradicional con tonos opcionales.
- Entrada de cantonés escrito con Jyutping: un IME para usuarios de cantonés que escriben silabas Jyutping sin tonos y obtienen chino tradicional o cantonés escrito.
- Correccion de pinyin difuso y errores tipograficos: el modelo tolera confusiones z/zh y n/l y palabras en ingles a medio escribir, util en IME para usuarios con escritura rapida o imprecisa.
- Desambiguacion por contexto: con los ultimos 1-64 caracteres antes del cursor, el modelo elige caracteres coherentes con la frase en curso, por ejemplo en frases con homofonos frecuentes.
- Despliegue local en equipos modestos: al ser un modelo de 0,5B en bf16, puede ejecutarse en CPU o en GPU consumer para un IME de baja latencia sin depender de la nube.
- Aceleracion con decodificacion especulativa: la cabeza draft permite reducir el numero de pasadas del modelo de 0,5B manteniendo la salida greedy, relevante para IME en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos en bf16 de un modelo de 0,5B con matriz de salida no atada ocupan alrededor de 1,3 GB (630M parametros en bf16); el repo completo ocupa 2,7 GB, incluyendo la cabeza draft en fp32 (63M parametros).
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPU consumer (por ejemplo, RTX 3060, RTX 4060 o RTX 4090) y probablemente en CPU para uso interactivo de IME.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles (segun tags del repo); no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible. La cabeza draft esta pensada para reducir pasadas del modelo de 0,5B en decodificacion greedy.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen/Qwen2.5-0.5B (misma arquitectura, 0,5B, licencia Apache 2.0), pero no hay benchmarks que permitan comparar su calidad en tareas de IME frente a otras soluciones.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que el IME Zhiyi todavia no lo utiliza.
- La matriz de salida solo esta entrenada en 49.152 de los 151.936 ids; los 102.784 restantes deben enmascararse con `suppress_tokens` si se calculan logits manualmente, o la salida sera incoherente.
- Se recomienda decodificacion greedy; no hay informacion sobre el comportamiento con muestreo.
- Los esquemas Zhuyin y Jyutping requieren segmentacion manual (unidad por espacio); el motor del IME no segmenta esos esquemas todavia.
- La longitud de contexto no esta definida como ventana formal; el entrenamiento uso los ultimos 1-64 caracteres de contexto y hasta 128 teclas, por lo que entradas mas largas quedan fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de conversion de entrada, la salida esta acotada a las teclas, pero no hay datos de fidelidad.
- Cobertura linguistica limitada a zh (simplificado y tradicional) y en; no hay soporte documentado para otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B y el codigo asociado deben cumplir sus propias condiciones.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado en tags: arxiv:2503.01840
