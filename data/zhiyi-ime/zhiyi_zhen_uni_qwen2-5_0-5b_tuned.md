# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

Zhiyi Zhen Uni Qwen2.5 0.5B Tuned es un ajuste fino del modelo Qwen2.5-0.5B de Alibaba, desarrollado por Zhiyi IME, orientado a la entrada de texto sin modos en chino simplificado e ingles. El modelo recibe una secuencia de teclas segmentadas (pinyin completo, pinyin con silaba final incompleta, iniciales, pinyin con apostrofo o mezcla de pinyin e ingles) junto con el contexto previo al cursor, y genera el texto correspondiente con caracteres chinos, palabras inglesas preservadas y puntuacion de ancho completo.

El modelo resuelve un problema concreto de los metodos de entrada (IME): eliminar la necesidad de cambiar entre modos chino e ingles, permitiendo escribir pinyin e ingles en un solo flujo de teclas. Esta disenado para integrarse en motores de IME y acepta errores tipograficos, pinyin difuso (z/zh, n/l) y palabras inglesas mal escritas o a medio teclear. El autor lo describe como experimental: el IME Zhiyi aun no lo utiliza en produccion.

Con 494 millones de parametros en bf16, el modelo es lo bastante pequeno para ejecutarse en CPU y GPU de consumo. Incluye una cabeza de borrador (draft head) de 48 millones de parametros en fp32 que implementa decodificacion especulativa estilo EAGLE-3, reduciendo el numero de pasadas del modelo en aproximadamente 2,8 veces manteniendo el mismo texto que la decodificacion greedy. El repositorio ocupa 1,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado sobre Qwen2.5-0.5B |
| Parametros totales | 494M (modelo); 48M adicionales en la draft head |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las filas de entrenamiento tenian hasta 128 teclas; el contexto previo se entreno con los ultimos 1-64 caracteres) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; la draft head en fp32) |
| Idiomas soportados | Chino simplificado (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, draft_head/draft_head.safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-0.5B, un transformer decoder-only con tokenizer Qwen2.5 sin modificar (vocabulario de 32.768 tokens). El ajuste esta fusionado en los pesos publicados. La entrada sigue el formato `<context><|fim_prefix|><keys><|fim_middle|>` y el modelo genera texto terminado en `<|endoftext|>`; se recomienda decodificacion greedy. El contexto corresponde al texto ya presente antes del cursor (entrenado con los ultimos 1-64 caracteres, a veces vacio) y las claves son las teclas tecleadas segmentadas: silabas de pinyin, iniciales y palabras inglesas separadas por espacios simples, con cada signo de puntuacion en su propia posicion.

El entrenamiento se realizo sobre ventanas de texto web, publicaciones de foro y chat, con las teclas derivadas del texto. El conjunto de evaluacion son 8.000 filas reservadas (2 % de los documentos, separadas por documento). No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion tecnica destacable es la draft head estilo EAGLE-3: una capa decodificadora que fusiona las salidas de las capas 2, 12 y 21, lee el embedding del token y adivina los siguientes tokens con sus propias filas de salida sobre los 32.768 tokens mas frecuentes en las salidas (99,1 % de las ocurrencias). El modelo verifica todas las conjeturas en una pasada y conserva las que coinciden con su eleccion greedy, mas su siguiente token.

## Capacidades

- Generacion de texto a partir de teclas de pinyin segmentadas: pinyin completo, pinyin con la ultima silaba sin terminar, pinyin con apostrofo, solo iniciales y pinyin mezclado con iniciales.
- Entrada sin modos: palabras y frases inglesas completas dentro del mismo flujo de teclas (por ejemplo, `ming tian de meeting` produce "明天的 meeting").
- Tolerancia a errores tipograficos, pinyin difuso (z/zh, n/l) y palabras inglesas mal escritas o a medio teclear.
- Restauracion de mayusculas en palabras inglesas y generacion de puntuacion de ancho completo.
- Condicionamiento por contexto: utiliza el texto previo al cursor para desambiguar la salida.
- Decodificacion especulativa con draft head: mismo texto que greedy con aproximadamente 2,8 veces menos pasadas del modelo.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Metodos de entrada de escritorio y moviles: el modelo se integra como motor de conversion pinyin-a-texto en un IME, sustituyendo o complementando la conversion tradicional y eliminando el cambio de modo chino/ingles.
- Escritura bilingue en entornos tecnicos: permite teclear frases como `wo zheng zai check PR de status` y obtener "我正在 check PR 的 status" sin interrumpir el flujo, adecuado para desarrolladores que alternan chino e ingles.
- Entrada por iniciales en pantallas pequenas: con solo iniciales (`zhe ge wen ti wo men xia zhou zai tao lun`) el modelo reconstruye la frase, util para teclados compactos o entrada rapida.
- Correccion de pinyin difuso: usuarios que confunden z/zh o n/l obtienen la conversion correcta, reduciendo la friccion en la escritura diaria.
- Desambiguacion asistida por contexto: al recibir el texto previo al cursor, el modelo elige la interpretacion coherente con la frase en curso, util en edicion y correccion de documentos.
- Despliegue en CPU: con 494M parametros y draft head, puede ejecutarse en equipos sin GPU (medido en CPU fp32 con 8 hilos: 2,40 veces menos pasadas y 1,57 veces mas rapido), lo que permite IME locales sin conexion.
- Investigacion en decodificacion especulativa: la draft head EAGLE-3 publicada sirve como referencia reproducible para experimentos de aceleracion de inferencia en modelos pequenos.

## Benchmarks y rendimiento

Precision sobre 8.000 filas reservadas (salida completa exactamente igual a la referencia y tasa de error de caracteres, CER):

| Filas | n | Exacto | CER |
|---|---:|---:|---:|
| Todas | 8.000 | 49,1 % | 12,7 % |
| Solo chino | 5.771 | 50,3 % | 14,6 % |
| Chino con ingles | 1.883 | 41,3 % | 13,2 % |
| Ingles y otro texto | 346 | 71,1 % | 2,4 % |
| Pinyin completo | 3.202 | 60,8 % | 6,1 % |
| Pinyin completo segmentado con espacios | 799 | 62,2 % | 5,6 % |
| Ultima silaba sin terminar | 987 | 57,2 % | 7,0 % |
| Pinyin con apostrofo | 429 | 63,6 % | 5,2 % |
| Pinyin mezclado con iniciales | 1.744 | 28,0 % | 21,2 % |
| Solo iniciales | 821 | 17,1 % | 38,9 % |
| Con error tipografico | 636 | 27,8 % | 18,8 % |
| Pinyin difuso | 198 | 41,9 % | 15,4 % |

Rendimiento de la draft head (tokens escritos por pasada del modelo, sobre las salidas del modelo en las 8.000 filas reservadas; 12,1 tokens por fila):

| Conjeturas por pasada | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Tokens por pasada | 1,88 | 2,59 | 3,17 | 3,65 |

Medido con draft_head.py (PyTorch, batch 1, 300 / 100 filas reservadas):

| Configuracion | Texto igual a greedy | Pasadas del modelo | Tiempo |
|---|---:|---:|---:|
| RTX 5070 Ti, fp32, 4 conjeturas | 100 % | 2,78 veces menos | 2,42 veces mas rapido |
| RTX 5070 Ti, bf16, 4 conjeturas | 98,3 % (el redondeo bf16 difiere entre pasadas de 1 y 5 tokens) | 2,75 veces menos | 2,37 veces mas rapido |
| CPU, fp32, 8 hilos, 3 conjeturas | 100 % | 2,40 veces menos | 1,57 veces mas rapido |

El autor indica explicitamente que estos resultados no deben compararse con los de otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo en bf16 ocupa aproximadamente 1 GB de pesos (494M parametros); la draft head en fp32 anade unos 0,2 GB. Con overhead de activaciones y cache, la inferencia cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el autor midio en una RTX 5070 Ti. Para lotes mayores, A100 o H100 no son necesarias por el tamano del modelo.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien funciona en CPU.
- Despliegue: transformers (referencia), text-generation-inference (etiqueta endpoints_compatible), llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio). La draft head requiere PyTorch y draft_head.py para la decodificacion especulativa.
- Latencia y throughput: en RTX 5070 Ti con fp32 y 4 conjeturas, 2,42 veces mas rapido que greedy; en CPU fp32 con 8 hilos y 3 conjeturas, 1,57 veces mas rapido. No se publican valores absolutos de latencia o tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos de conversion pinyin-a-texto en la informacion proporcionada. El autor prohibe explicitamente comparar con otros modelos. Como referencia estructural, el modelo base es Qwen2.5-0.5B (Apache 2.0, 494M parametros, contexto de 32.768 tokens segun la documentacion de Qwen), pero no se han publicado metricas comparativas entre ambos en esta tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Zhiyi Zhen Uni Qwen2.5 0.5B Tuned | 494M (+48M draft head) | No disponible | Pinyin/ingles a texto chino | Apache 2.0 |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens (segun Qwen) | Generacion de texto general | Apache 2.0 |
| Otros modelos de IME | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: el IME Zhiyi no lo utiliza todavia en produccion, segun la model card.
- Precision limitada en entradas ambiguas: solo iniciales alcanza 17,1 % de coincidencia exacta y 38,9 % de CER; pinyin mezclado con iniciales, 28,0 % exacto y 21,2 % CER; entradas con errores tipograficos, 27,8 % exacto.
- El conjunto de evaluacion no es publico; las cifras no son verificables de forma independiente.
- El autor prohibe comparar el rendimiento con otros modelos; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con texto web, foros y chat, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado; el modelo genera texto condicionado por teclas y contexto, por lo que puede producir caracteres no correspondientes a la entrada en casos ambiguos.
- Idiomas: solo chino simplificado e ingles; no se documenta soporte de chino tradicional ni de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene sus propios terminos que deben respetarse.
- La decodificacion especulativa en bf16 no reproduce exactamente el texto greedy (98,3 % de coincidencia); para paridad total debe usarse fp32.
- La draft head solo cubre los 32.768 tokens mas frecuentes en las salidas (99,1 %), por lo que los tokens fuera de ese conjunto dependen de la verificacion del modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
