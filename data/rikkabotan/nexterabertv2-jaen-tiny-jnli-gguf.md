# RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli-gguf

## Resumen
NexteraBERTv2-JaEn-tiny-jnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli, un encoder BERT v2 afinado para clasificacion de secuencias (pipeline text-classification), entrenado sobre pares de frases en japones e ingles siguiendo la tarea JNLI. El autor, RikkaBotan, es un investigador independiente japones que publica modelos y su propio runtime en C++ (NexteraBERTv2.cpp) para ejecutar esta arquitectura sin PyTorch.

El paquete ofrece seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) en cuantizaciones que van de F32 (204,6 MiB) a Q4_K_M (43,1 MiB). La relevancia practica es que permite ejecutar un clasificador japones-ingles en CPU con un kernel int8 y con perdida de precision muy baja frente al modelo fp32 original (acuerdo del 99,6-100 % y coseno 0,9984-1,0000). No es un modelo generativo ni conversacional: sirve para tareas de inferencia de clasificacion de pares de frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT v2 (nexterabert_v2) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (contenedor ggml); pesos originales en safetensors/PyTorch segun el modelo base (no confirmado) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de la familia NexteraBERTv2 en variante "tiny", afinado con el dataset JNLI para clasificacion de relaciones entre pares de frases (por ejemplo, inferencia o neutralidad). Aunque la model card no detalla el numero de capas, dimensiones ocultas ni el corpus de preentrenamiento, si especifica que los ficheros GGUF incluyen pesos, hiperparametros, tokenizador y la cabeza de clasificacion, y que solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, convoluciones, sesgos y tensores pequenos permanecen en float32.

El proceso de cuantizacion se realizo con NexteraBERTv2.cpp siguiendo la regla de llama.cpp para filas y bloques K-type (multiples de 256 pesos). La validacion frente al original fp32 se hizo desantizando cada fichero y evaluandolo en el mismo modelo PyTorch: sobre 500 ejemplos de validacion, la correspondencia fue del 100,00 % en F32, F16, Q8_0 y Q6_K, y del 99,40-99,60 % con coseno >= 0,9984 en Q5_K_M y Q4_K_M. No consta informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones adicionales del modelo base.

## Capacidades
- Clasificacion de secuencias (sequence classification) sobre pares de frases en japones e ingles: decisiones de tipo JNLI (implicacion, neutralidad, contradiccion, segun la etiqueta usada por el modelo base).
- Inferencia de entradas individuales o por pares: la API `logits("first sentence", "second sentence")` devuelve los logits del par y admite una sola frase (omitiendo la segunda).
- Ejecucion en CPU sin dependencias de PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o binding Python) o mediante el script `python/nexterabert_v2_gguf.py` para carga en PyTorch desantizada.
- Kernel int8 compartido por todas las cuantizaciones, lo que mantiene la misma velocidad independientemente del tipo elegido.
- No ofrece generacion de texto, razonamiento generativo, tool calling, vision ni modo de razonamiento: es exclusivamente un encoder de clasificacion.

## Casos de uso
- Filtrado de pares de preguntas y respuestas en FAQ japones-ingles: el modelo clasifica si una pregunta candidata implica o contradice una entrada de la base de conocimiento, permitiendo enrutar consultas sin invocar un LLM generativo.
- Deteccion de duplicados en foros y soporte: clasificar pares de tickets para identificar duplicados por similitud o equivalencia semantica en entornos mixtos ja/en.
- Moderacion y verificacion de coherencia en contenidos bilingues: comprobar si una respuesta contradice una afirmacion previa en articulos o comentarios.
- Clasificacion de datos de entrenamiento para modelos generativos: etiquetar pares (premisa, hipotesis) para construir datasets de NLI o RAG con runtime ligero en CPU.
- Enrutado de consultas en sistemas de busqueda interna: descartar combinaciones irrelevantes antes de pasar a la fase de recuperacion vectorial, reduciendo coste y latencia.
- Clasificacion en entornos sin GPU y de bajo consumo: despliegue de un clasificador ja/en en servidores modestos o portatiles con ficheros de 43-59 MiB y el binario C++.
- Validacion de datasets o pruebas de conversiones: usar la tabla de precision frente a fp32 como referencia para comprobar el efecto de la cuantizacion en pipelines propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aplican a un encoder de clasificacion y no figuran en la model card). La unica metrica publicada es la concordancia de cada fichero cuantizado con el modelo fp32:

| Fichero | Acuerdo con fp32 (%) | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| F32 | 100,00 | 1,0000 | 204,6 MiB |
| F16 | 100,00 | 1,0000 | 105,6 MiB |
| Q8_0 | 100,00 | 1,0000 | 59,2 MiB |
| Q6_K | 100,00 | 1,0000 | 59,2 MiB |
| Q5_K_M | 99,40 | 0,9984 | 45,8 MiB |
| Q4_K_M | 99,60 | 0,9995 | 43,1 MiB |

## Requisitos de hardware
- VRAM: no disponible para GPU; el runtime oficial es de CPU. En PyTorch con los pesos desantizados el modelo cabe en cualquier GPU consumer moderna, sin datos de VRAM exactos publicados.
- GPU recomendadas: no applicable segun el autor; disenado para CPU con kernel int8. Con el script de carga en PyTorch podria ejecutarse en cualquier GPU, pero no hay cifras de rendimiento GPU.
- Cabe en GPU consumer? No es el caso de uso principal; en CPU los ficheros de 43-59 MiB son compatibles con cualquier maquina.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding Python `nexterabertv2_cpp`), carga en PyTorch con `python/nexterabert_v2_gguf.py`. No carga en llama.cpp (`llama-server` ni `llama-embedding` no reconocen esta arquitectura).
- Latencia y throughput: en la model card se indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia (2,0-3,5 veces con lote de 8), medido en Core Ultra 7 265K con 18 hilos. El grafico de referencia corresponde a encoders en ingles extratiny/small/base, no a esta variante tiny-ja/en concreta.

## Comparativa con modelos similares
No se dispone de datos de comparacion con otros modelos ja/en de clasificacion en la informacion proporcionada. A modo de referencia estructural, el unico comparable documentado aqui es el propio modelo base:

| Modelo | Cuantizacion | Fichero | Licencia | Runtime |
|---|---:|---|---|---|
| NexteraBERTv2-JaEn-tiny-jnli (base) | fp32 | no disponible | CC BY-SA 4.0 | PyTorch |
| NexteraBERTv2-JaEn-tiny-jnli-gguf Q8_0 | 8 bits | 59,2 MiB | CC BY-SA 4.0 | NexteraBERTv2.cpp / PyTorch |
| NexteraBERTv2-JaEn-tiny-jnli-gguf Q4_K_M | 4 bits | 43,1 MiB | CC BY-SA 4.0 | NexteraBERTv2.cpp / PyTorch |

## Limitaciones y advertencias
- Los ficheros no son compatibles con llama.cpp ni con `llama-server`/`llama-embedding`; solo funcionan con el runtime NexteraBERTv2.cpp o cargandolos en PyTorch. Planificar la dependencia del proyecto C++ en produccion.
- El rendimiento publicado se refiere a encoders de otro tamano en ingles; no hay cifras especificas de latencia para esta variante tiny-ja/en.
- Alcance linguistico limitado a japones e ingles; sin datos sobre otros idiomas.
- Es un clasificador de secuencias, no un generador: no sirve para preguntas abiertas ni para tareas sin una cabeza de clasificacion.
- Licencia CC BY-SA 4.0: exige atribucion y share-alike (distribuir derivados bajo la misma licencia); revisar implicaciones si se integra en un producto propietario.
- No hay informacion sobre sesgos, calidad del dataset JNLI ni errores del modelo base; validar en el dominio concreto antes de desplegar.
- El acuerdo del 99,4 % con fp32 en Q5_K_M y 99,6 % en Q4_K_M implica que no toda prediccion coincide con el modelo de referencia; en aplicaciones sensibles usar F32/F16/Q8_0 si se prioriza fidelidad.
- El repositorio ocupa 0,5 GB; verificar espacio y version de Hugging Face para descargas.

## Enlaces
- Modelo GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de rendimiento: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
- Logo: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
