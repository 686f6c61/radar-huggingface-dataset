# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi ml-flash-next-1130 es un modelo de clasificación de texto y predicción de siguiente palabra disenado especificamente para motores de entrada (IME, *input method editors*) multilingues. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Su funcion no es la generacion libre de texto, sino resolver tres tareas concretas dentro de un teclado predictivo: seleccionar la palabra correcta entre candidatos (word choice), componer frases a partir de silabas tecleadas (composition) y predecir la siguiente palabra o caracter (next words) en chino simplificado y tradicional, ingles, japones, coreano, vietnamita y cantonés (yue).

Arquitectura derivada de mmBERT-small (jhu-clsp/mmBERT-small): 8 capas ModernBERT de anchura 384, un tokenizador con vocabulario reducido a 100.000 filas y una memoria compartida de n-gramas con hash (2.000.003 filas x 64, almacenada como product quantization de 16 bits, 32 MB) mas un decodificador de siguiente palabra de 4 capas. Los parametros reales en safetensors son 104.973.628 (unos 105M), muy por debajo del "0.2B" que sugiere el nombre del repositorio.

Es relevante porque aborda un nicho poco cubierto por los LLM generalistas: la prediccion de texto de bajisima latencia en el contexto de un teclado, con soporte nativo de varios sistemas de entrada CJK (pinyin, zhuyin, jyutping, cangjie, quick) y capacidad de leer contexto a ambos lados del cursor. La version 1130 sustituye a la preview-1114 con mejoras medibles en word choice, composicion y prediccion de siguiente palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (8 capas, anchura 384) + memoria de n-gramas con hash (PQ16) + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (~105M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Q8_0 (int8) para matrices; tabla de n-gramas en PQ16; variante slim con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 8 capas y anchura 384 (herencia de mmBERT-small, con el tokenizador Gemma de 256.000 tokens remapeado a 100.000 filas) con una tabla de memoria de n-gramas compartida de 2.000.003 filas x 64 dimensiones almacenada como product quantization de 16 bits (32 MB). El encoder suma a su entrada las filas de bigramas y trigramas de cada token y de cada silaba tecleada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todo desde la misma tabla. El decodificador de 4 capas produce las predicciones de siguiente palabra.

El entrenamiento parte de la version 1114 y anade datos de contexto largo (contextos recortados de hasta 256 tokens de texto) para siguiente palabra, mid-text y caracteres sueltos en los seis idiomas, ademas de filas de word choice y composicion de la version 1103 con nuevos ejemplos de contexto largo. El vocabulario se redujo de 126.963 a 100.000 filas por frecuencia sobre el texto de entrenamiento de los seis idiomas mas todas las palabras de diccionario y tokens especiales, lo que rebajo la tasa de tokens `<unk>` en vietnamita del 3,3% a menos del 0,3%. El modelo lee 128 tokens de contexto. No se detalla en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Word choice: asigna una puntuacion a cada candidato de palabra en chino simplificado, ingles, chino tradicional (pinyin, zhuyin, jyutping, cangjie, quick), japones, coreano y vietnamita.
- Composicion: convierte una entrada larga escrita como frase, un caracter por silaba tecleada (`char_logits`), en chino simplificado, tradicional y japones.
- Prediccion de siguiente palabra en los seis idiomas tras confirmar una palabra, incluyendo completar una palabra cuyos primeros caracteres ya estan escritos.
- Prediccion mid-text: con el cursor dentro del texto, lee tambien el texto posterior al cursor (ejemplo de la model card: `你的作业｜了吗`).
- Prediccion de caracteres sueltos bajo peticion (en chino simplificado, tradicional y japones), como ofrecen los teclados de movil.
- Soporte multilingue nativo de seis idiomas en las tres tareas.
- No es un modelo generativo de texto libre ni soporta tool calling, agentes o vision; su ambito es la prediccion de texto para IME.

## Casos de uso

- Teclados predictivos en movil y escritorio: el modelo puntua candidatos y predice la siguiente palabra con 128 tokens de contexto, adecuado para integrarse en un IME con latencia baja gracias a su tamano (~105M).
- Entrada pinyin y zhuyin en chino: seleccion de la palabra correcta entre candidatos homofonos y composicion de frases largas a partir de silabas tecleadas.
- Entrada jyutping y cangjie para cantonés: word choice especifico para estos sistemas de entrada, con soporte de chino tradicional.
- Teclados japoneses y coreanos: prediccion de siguiente palabra y composicion en japones, y prediccion de siguiente palabra en coreano.
- Entrada vietnamita: el vocabulario reducido rebaja los tokens desconocidos por debajo del 0,3%, lo que mejora la seleccion de palabras con mayusculas y diacriticos (`Việt`, `Hà`, `Nguyễn`).
- Prediccion mid-text en editores: al colocar el cursor en medio de una frase, el modelo lee el texto posterior para sugerir la palabra o caracter que encaja, util en correccion y edicion.
- Autocompletado de caracteres sueltos: sugerir caracteres como `就`, `要` o `的` tras confirmar una palabra, replicando el comportamiento de los teclados de movil.

## Benchmarks y rendimiento

Los datos de la model card comparan la version 1130 con la 1114 (PyTorch, tabla PQ16) en conjuntos de word choice, composicion y siguiente palabra. No son benchmarks estandar de la industria (MMLU, HumanEval, GSM8K), sino metricas internas de exactitud del proyecto.

| Tarea / conjunto | 1130 | 1114 |
|---|---|---|
| Word choice neutral v2 | 93,78% | 93,46% |
| Word choice neutral v3 | 93,67% | 93,58% |
| Word choice neutral v4 | 91,70% | 90,78% |
| Word choice neutral v5 | 73,43% | 72,32% |
| Chino simplificado, entrada larga | 84,5% | 83,0% |
| Ingles, tres conjuntos de word choice | 89,3% | 89,9% |
| Ingles, texto web | 87,1% | 87,3% |
| Ingles, completion | 85,8% | 86,1% |
| Zhuyin (bopomofo_tw) | 91,5% | 92,0% |
| Siguiente palabra chino simplificado (palabra del texto primero) | 14,3% | 12,5% |
| Siguiente palabra japones | 14,0% | 10,9% |
| Siguiente palabra vietnamita | 19,3% | 14,1% |
| Mid-text chino simplificado | 20,2% | 3,5% |
| Caracteres sueltos chino simplificado | 30,4% | 2,8% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX int8 ocupa 115 MB y el slim 91 MB; la inferencia cabe holgadamente en cualquier GPU consumer, con requisitos de VRAM en el orden de cientos de MB incluyendo buffers de activacion.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada reciente cubren de sobra el modelo.
- Cabe en GPU consumer: si, en todas las generaciones recientes; tambien es viable en CPU dado su tamano.
- Opciones de despliegue: ONNX Runtime (via `onnx/int8/laya.one.next.w8.onnx` o `onnx/slim/laya.one.next.slim.onnx`), referencia en Rust con candle 0.11 (`candle_ref/`), y el ejemplo en Python (`example.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card indica que el coste por fila es el de la version 1114 mas las consultas a la tabla y dos proyecciones pequenas, sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi ml-flash-next-1130 | ~105M | 128 tokens | IME: word choice, composicion, siguiente palabra | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| Zhiyi ml-flash-next-preview-1114 | no disponible | 128 tokens | IME: word choice, composicion, siguiente palabra | Apache 2.0 | Historial del repo y release en GitHub |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | Encoder multilingue general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de IME de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: no es un modelo generativo ni conversacional; no soporta tool calling, agentes, vision ni audio.
- Contexto limitado a 128 tokens, insuficiente para documentos largos.
- La version 1130 empeora ligeramente frente a 1114 en algunos conjuntos: word choice en ingles (hasta 0,6 puntos), zhuyin (0,5 puntos), quick 3, el conjunto de frase completa en japones y coreano, y las posiciones chinas cuyo siguiente elemento es una palabra de dos o mas caracteres (12,2% frente a 14,2%).
- El tamano de los ficheros aumenta respecto a 1114 (115 MB frente a 94 MB en int8; 91 MB frente a 64 MB en slim), con 32 MB correspondientes a la tabla de n-gramas.
- Es una version preview: la model card indica que Zhiyi IME no la usa todavia en produccion.
- Riesgo de alucinacion en el sentido de predicciones incorrectas de palabra o caracter; no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mmBERT-small.
- El modelo se distribuye como grafo ONNX y referencia en Rust; la integracion requiere implementar el pipeline de tokenizacion y las tablas auxiliares (`next_rows.json`, `unified_vocab.json`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la version 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
