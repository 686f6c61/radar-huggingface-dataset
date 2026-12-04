# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi pumpkin-E88M es un modelo de clasificación de texto y predicción de siguiente palabra disenado especificamente para motores de entrada (IME, input method editor) multilingues. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Resuelve tres tareas dentro de un unico grafo ONNX: seleccion de candidatos (word choice), composicion de texto largo a partir de silabas tecleadas y prediccion de siguientes palabras en contexto. Es relevante porque cubre seis idiomas (chino simplificado y tradicional, ingles, japones, coreano, vietnamita y cantonés) con un modelo compacto que cabe en 131 MB en su variante w8.

Arquitectura derivada de mmBERT-small: 16 capas de encoder ModernBERT con anchura 384, un tokenizador de 100.000 filas (subconjunto del vocabulario Gemma de 256.000) y una tabla de memoria de n-gramas compartida de 2.000.003 filas x 64 almacenada como product quantization (32 MB). Incorpora ademas un decodificador de siguiente palabra de 4 capas. El autor denomina E88M a los aproximadamente 88 millones de parametros efectivos que se ejecutan, mas 128 millones de valores de tabla que solo se consultan, sumando unos 216 millones en total.

El modelo sustituye a ML-pumpkin-1103 en el mismo repositorio y se construye con la misma receta que su hermano menor Flash-E73M, duplicando profundidad de encoder y longitud de contexto. Esta pensado para integrarse en el motor Zhiyi IME, aunque el autor indica que la version preview no lo utiliza todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con product quantization + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 120.315.196 (safetensors); ~88 M efectivos en ejecucion + 128 M valores de tabla = ~216 M en total |
| Parametros activos | No es MoE; los ~88 M efectivos se ejecutan integramente |
| Longitud de contexto | 256 tokens para word choice; 282 tokens para composicion (incluye prefijo) |
| Tipos de cuantizacion | Q8_0 en carga (matrices F16 en safetensors); tabla como PQ16 (codes + codebooks); ONNX int8 disponible |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), tokenizer.json, unified_vocab.json, next_rows.json |

## Arquitectura y entrenamiento

El encoder es un ModernBERT de 16 capas y anchura 384, destilado de un modelo de 22 capas de la misma familia (se conservan las capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y reentrenado para word choice y composicion con contextos de hasta 256 tokens. El tokenizador es el de mmBERT (vocabulario Gemma de 256.000 entradas), sin modificar, con un `vocab_remap` que mapea sus ids a las 100.000 filas del vocabulario efectivo. La tabla de n-gramas es compartida: el encoder suma las filas de bigramas y trigramas de cada token y las filas de cada silaba tecleada a su entrada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional.

El decodificador de 4 capas se entrena junto con el resto del modelo sobre las filas de siguiente palabra, mid-text y caracteres unicos que uso Flash 1130. La innovacion principal es la separacion entre parametros efectivos (los que se ejecutan en cada paso) y valores de tabla consultados (pocas filas por posicion, casi sin computo), lo que permite un modelo de 88 M con acceso a una memoria de 128 M valores con coste minimo. El modelo se distribuye con `config.json` que declara `encoder.layer_types`, `prefix_mask`, `shared_head`, `next_word_decoder`, ajustes de secuencia y la configuracion de cuantizacion Q8_0.

## Capacidades

- Word choice: asigna una puntuacion a cada candidato en chino simplificado, ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie y Quick), japones, coreano y vietnamita.
- Composicion: convierte entrada larga escrita como frase, un caracter por silaba tecleada (`char_logits`), en chino simplificado, tradicional y japones.
- Prediccion de siguientes palabras en los seis idiomas, incluyendo completado de palabra con los primeros caracteres tecleados.
- Prediccion mid-text: con el cursor dentro del texto, lee tambien el texto posterior al cursor (por ejemplo `你的作业｜了吗`).
- Prediccion de caracteres unicos cuando se solicita (`就`, `要`, `的` en chino simplificado, tradicional y japones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: seis idiomas con mascaras por idioma (`allow_*`, `first_*`, `cont_*`) en `next_rows.json`.
- Capacidad especial: decodificacion con memoria de n-gramas consultada por hash y product quantization.

## Casos de uso

- Motor de entrada pinyin en chino simplificado: el modelo puntua candidatos de palabra y compone frases largas a partir de silabas tecleadas, con contexto de 256 tokens que permite desambiguar homofonos en funcion de la frase en curso.
- Teclado Zhuyin y Cangjie en chino tradicional: la seleccion de candidatos y la composicion cubren las variantes tradicionales con las mismas cabeceras, de modo que un unico ONNX sirve a varios esquemas de entrada.
- Entrada Jyutping y Quick para cantonés: la puntuacion de candidatos en yue (90,7% en el conjunto de Jyutping) permite construir teclados cantoneses sin un modelo dedicado.
- IME japones: composicion de frases y prediccion de siguiente palabra en japones (86,4% en prediccion, 93,0% en el conjunto de frase completa).
- Teclados vietnamitas: el vocabulario de 100.000 filas incluye palabras capitalizadas que la version anterior perdia (`Việt`, `Hà`, `Nguyễn`), lo que mejora el completado por primeras letras (75,6%).
- Prediccion mid-text en apps de mensajeria: al colocar el cursor en medio de un mensaje, el modelo lee el texto posterior y sugiere la palabra que encaja, util para edicion y correccion en movil.
- Sugerencia de caracteres unicos tras confirmar una palabra: imita el comportamiento de los teclados de movil ofreciendo particulas y caracteres frecuentes (`的`, `了`, `就`).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando con ML-pumpkin-1103 y con Flash-E73M (porcentajes de acierto):

| Conjunto | pumpkin-E88M | 1103 | Flash 1130 |
|---|---|---|---|
| Word choice neutral v2 | 94,90% | 93,53% | no disponible |
| Word choice neutral v3 | 94,22% | 93,84% | no disponible |
| Word choice neutral v4 | 92,03% | 90,89% | no disponible |
| Word choice neutral v5 | 76,48% | 72,47% | +3,0 pts frente a Flash |
| Chino simplificado (palabras) | 89,1% | 88,5% | no disponible |
| Entrada larga | 85,6% | 85,1% | no disponible |
| Pinyin tradicional | 87,8% | 86,4% | no disponible |
| Quick 3 | 81,9% | 79,5% | no disponible |
| Prediccion japonesa | 86,4% | 85,5% | no disponible |
| Vietnamita primeras letras | 75,6% | 73,4% | no disponible |
| Composicion (4 conjuntos) | +0,7 a +2,9 pts | referencia | +1,9 a +4,3 pts |
| Ingles (completado) | 85,6% | 87,1% | 29,5% (frente a 31,8%) |
| Chino simplificado web largo | 90,7% | 91,0% | no disponible |
| Jyutping | 90,7% | 91,0% | no disponible |
| Japones frase completa | 93,0% | 93,3% | no disponible |
| Siguiente palabra chino simplificado | 14,9% | no disponible | 14,3% |
| Siguiente palabra japones | 15,2% | no disponible | 14,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas internas del proyecto Zhiyi IME.

## Requisitos de hardware

- VRAM estimada: el fichero w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla; la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo esta pensado para ejecucion en CPU y en dispositivos moviles.
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU y en telefonos.
- Opciones de despliegue: ONNX Runtime (formato nativo `onnx/int8/`), con referencia de forward pass en Rust con candle 0.11 (`candle_ref/`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de este tamano.
- Latencia y throughput: el autor indica que tarda aproximadamente 1,8 veces el tiempo por tecla de Flash 1130; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zhiyi pumpkin-E88M | ~88 M efectivos + 128 M tabla (~216 M) | 256 / 282 tokens | Apache 2.0 | IME multilingue, word choice + composicion + siguiente palabra |
| Zhiyi Flash-E73M | ~73 M efectivos | no disponible | Apache 2.0 | IME multilingue, hermano menor con la misma receta |
| Zhiyi ML-pumpkin-1103 | 12 capas, contexto 128 | 128 tokens | Apache 2.0 | Version anterior, sin decodificador de siguiente palabra |
| jhu-clsp/mmBERT-small | modelo base | no disponible | no disponible | Encoder multilingue generico, sin cabeceras de IME |

No se dispone de comparativas con otros IME neuronales de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es especifico de IME: no es un modelo generativo general ni sirve para chat, codigo o razonamiento.
- El autor reporta retrocesos frente a 1103 en completado de ingles (85,6% frente a 87,1%), texto web chino largo (90,7% frente a 91,0%), Jyutping (90,7% frente a 91,0%) y frase completa japonesa (93,0% frente a 93,3%).
- El completado de ingles es notablemente inferior al de Flash (29,5% frente a 31,8% en el conjunto citado).
- La version preview no es la que usa Zhiyi IME en produccion; puede haber cambios de comportamiento entre versiones.
- El contexto esta limitado a 256 tokens (282 con prefijo en composicion), insuficiente para documentos largos.
- El rendimiento es un 1,8x mas lento por tecla que Flash 1130, lo que puede ser relevante en dispositivos de gama baja.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo discriminativo de puntuacion, el riesgo de alucinacion se limita a candidatos mal puntuados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del modelo base (mmBERT-small) y del tokenizador Gemma subyacente antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash-E73M: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
