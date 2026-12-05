# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Zhen Feather 35M es un modelo compacto de clasificación de texto disenado especificamente como motor de un metodo de entrada (IME) para chino, ingles y cantonés. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Su funcion no es generar texto libre, sino puntuar candidatos de conversion, componer silabas pinyin/zhuyin/jyutping en caracteres y predecir las siguientes palabras tras confirmar una entrada. Es relevante porque demuestra que un transformer pequeno (8 capas, anchura 256) combinado con una tabla de memoria n-grama hasheada puede superar a modelos mayores en tareas de IME con latencias de milisegundos en CPU.

El modelo parte de `jhu-clsp/mmBERT-small` como base y se ha adaptado con una cabeza compartida para tres tareas: eleccion de palabra, composicion y prediccion de siguiente palabra. Segun la model card, el recuento de parametros efectivos es de aproximadamente 28 M (la red que se ejecuta) mas una tabla n-grama de 64 M valores que solo se consulta, sumando unos 92 M en total. El fichero safetensors declara 35.340.844 parametros.

Se publica en formato ONNX (un unico fichero de 39,8 MB que incluye las tres tareas y la tabla) y en safetensors con pesos ya cuantizados en 4 bits (Q4_0) y F16/Q8_0. La ventana de contexto es de 128 tokens para eleccion de palabra y prediccion, y 160 para composicion. Esta pensado para ejecutarse en CPU dentro de un IME de escritorio, no en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (8 capas ModernBERT de anchura 256) + decodificador de 4 capas + tabla n-grama hasheada compartida |
| Parametros totales | 35.340.844 (safetensors); ~91,6 M contando red (27,6 M) y tabla n-grama (64,0 M) |
| Parametros activos | ~28 M efectivos (red) + consultas dispersas a tabla de 64 M valores |
| Longitud de contexto | 128 tokens (eleccion y siguiente palabra); 160 tokens (composicion) |
| Tipos de cuantizacion | Q4_0 (tabla de tokens, tabla de unidades, decodificador), F16 (encoder, cabeza, read-out de composicion, proyecciones de tabla), Q8_0 al cargar, PQ16 para la tabla n-grama, ONNX con MatMulNBits/GatherBlockQuantized (8-bit y 4-bit) |
| Idiomas soportados | Chino (simplificado y tradicional), ingles, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 21 + `com.microsoft`), JSON auxiliares |

## Arquitectura y entrenamiento

La red consta de 8 capas encoder tipo ModernBERT con anchura 256, un vocabulario de 32.000 tokens (tokenizador Unigram) y una cabeza compartida entre las tareas de eleccion de palabra y composicion. Sobre esa base se anade un decodificador de 4 capas para la prediccion de siguientes palabras y una tabla n-grama hasheada de 1.000.003 filas x 64 valores, almacenada como codigos PQ16 (16 MB), que las tres tareas consultan. La configuracion incluye `encoder.layer_types`, `prefix_mask`, `shared_head`, `compact`, `char_count` y ajustes de secuencia (`choice_context_tokens` 128, `max_context_tokens` 160, `context_prefix`).

El modelo se deriva de `jhu-clsp/mmBERT-small` mediante adaptacion supervisada a las tareas de IME. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la tabla n-grama compartida con cuantizacion por producto, que aporta memoria de secuencias sin coste computacional significativo (solo se consultan unas pocas filas por posicion). El decodificador puede leer texto a ambos lados del cursor (`prefix_mask`), lo que permite rellenar huecos en mitad del texto. Se incluye un paso forward de referencia en Rust (candle 0.11) y vectores de prueba con salidas fp32 para validar implementaciones.

## Capacidades

- Eleccion de palabra: puntua candidatos en chino simplificado e ingles, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composicion: convierte pinyin, zhuyin o jyutping largos escritos como frase en caracteres, un caracter por silaba mecanografiada (`char_logits`), usando la misma cabeza que la eleccion de palabra.
- Prediccion de siguientes palabras: un decodificador de 4 capas propone las palabras siguientes tras confirmar una palabra, en chino o ingles segun el modo, incluye caracteres sueltos, completa palabras chinas ya empezadas y rellena huecos en mitad del texto leyendo lo que hay tras el cursor.
- Clasificacion de texto (pipeline `text-classification`) orientada a puntuacion de candidatos.
- Soporte multilingue: chino simplificado, chino tradicional, ingles y cantonés.
- No dispone de generacion libre de texto, tool calling, agentes, vision ni audio; su ambito es el IME.
- Memoria n-grama compartida entre las tres tareas, con consultas dispersas.

## Casos de uso

- Motor de IME de escritorio: integrado en Zhiyi IME desde la version 1.7.3, gestiona eleccion de palabra, composicion y siguiente palabra en CPU con latencias de pocos milisegundos.
- Composicion de pinyin largo: convierte frases enteras de pinyin en caracteres chinos (58,7% en simplificado segun la model card), adecuado para usuarios que escriben frases completas sin seleccionar candidatos.
- Entrada en chino tradicional: soporta pinyin, zhuyin, jyutping, cangjie y Quick con una precision media del 90,0% en ocho conjuntos de prueba.
- Prediccion de siguiente palabra: tras confirmar una palabra, propone las siguientes con un tiempo de unos 12,6 ms por prediccion, util para acelerar la escritura en movil o escritorio.
- Relleno de huecos en mitad del texto: con el cursor dentro de una frase, lee el texto posterior y completa la palabra que falta, util para edicion y correccion.
- Entrada bilingue chino-ingles: cambia de modo y propone palabras en el idioma correspondiente, adecuado para usuarios que alternan idiomas.
- Investigacion en IME de bajo coste: el paquete incluye forward de referencia en Rust, vectores de prueba y tokenizadores, lo que facilita reimplementaciones y experimentos.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo end-to-end en CPU de Zhiyi IME, entradas rapidas desactivadas), comparados con zhen-feather-preview-1121:

| Metrica | Feather (nuevo) | 1121 (anterior) |
|---|---|---|
| Chino simplificado (end-to-end) | 88,2% | 87,4% |
| Entrada larga | 75,3% | 72,4% |
| Ingles | 89,4% | 89,0% |
| Siguiente palabra, pagina de 10 (chino) | 28,8% | 28,0% |
| Siguiente palabra, primera (chino) | 12,9% | 14,0% |
| Eleccion de palabra v2 / v3 / v4 / v5 (PyTorch) | 93,61 / 93,99 / 92,22 / 72,36% | 93,07 / 93,57 / 91,93 / 70,67% |
| Eleccion de palabra v5 con 1-16 caracteres de contexto | 72,8% | 70,5% |
| Eleccion de palabra en chino tradicional (media de 8 conjuntos) | 90,0% | 89,0% |
| Composicion pinyin simplificado como frases | 58,7% | 53,0% |
| Composicion tradicional pinyin / zhuyin / jyutping | 41,5 / 71,9 / 37,2% | 35,4 / 65,9 / 33,3% |
| Siguiente palabra, primer acierto (chino) | 14,6 | 15,1 |
| Siguiente palabra, caracteres sueltos | 29,6 | 32,3 |
| Siguiente palabra, ingles en mitad de texto | 36,3 | 41,4 |
| Tiempo por prediccion de siguiente palabra | 12,6 ms | 38,6 ms |
| Tiempo por tecla en eleccion de palabra | 4,2 ms | 1,9 ms |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU como caso principal: el fichero ONNX de 39,8 MB y el safetensors de 44,3 MB caben en cualquier equipo moderno; el modelo esta disenado para ejecutarse sin GPU.
- VRAM estimada: no aplica en el flujo previsto (CPU); en GPU, el modelo completo en 4 bits ocupa del orden de decenas de MB, pero no se documentan requisitos de VRAM.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU.
- Cabe en GPU consumer: si, por tamano, aunque no es el escenario de despliegue documentado.
- Opciones de despliegue: ONNX Runtime (con `MatMulNBits` y `GatherBlockQuantized`), forward de referencia en Rust con candle 0.11; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,2 ms por tecla en eleccion de palabra y 12,6 ms por prediccion de siguiente palabra en CPU segun la model card; el throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Zhen Feather 35M | 35,3 M (safetensors); ~92 M con tabla | 128-160 tokens | IME: eleccion, composicion, siguiente palabra | Apache 2.0 | Hugging Face, ONNX + safetensors |
| zhen-feather-preview-1121 | no disponible | no disponible | IME | Apache 2.0 | Historial del repo y release en GitHub |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Clasificacion/embedding multilingue | no disponible | Hugging Face (modelo base) |

No se dispone de datos de otros modelos de IME comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: no es un modelo de proposito general; no genera texto libre, no soporta tool calling ni agentes.
- Precision limitada en algunas tareas: composicion de pinyin tradicional (41,5%) y jyutping (37,2%) son bajas; la prediccion de siguiente palabra en ingles en mitad de texto cae respecto a 1121 (36,3 frente a 41,4).
- Latencia en eleccion de palabra mayor que la version anterior (4,2 ms frente a 1,9 ms por tecla), aunque la prediccion es 3-4 veces mas rapida.
- Riesgo de alucinacion en la prediccion de siguientes palabras y en la composicion, inherente a la tarea.
- Sesgos: no documentados en la model card; no disponibles.
- Dependencia de ONNX Runtime con operadores `com.microsoft` (`MatMulNBits`, `GatherBlockQuantized`), lo que limita la portabilidad a otros runtimes.
- La model card advierte de que habra una nueva version "feather" proximamente, por lo que la API y los ficheros pueden cambiar.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `jhu-clsp/mmBERT-small`.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
