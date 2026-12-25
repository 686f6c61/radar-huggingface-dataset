# RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-kurte-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-tiny-kurte, un modelo encoder de la familia NexteraBERTv2 desarrollada por el investigador independiente japones RikkaBotan. Se trata de un modelo afinado para clasificacion de secuencias (sequence classification) en japones e ingles, empaquetado en contenedores GGUF con cuantizacion de ggml para su ejecucion en CPU mediante el runtime C++ propio NexteraBERTv2.cpp.

Su relevancia radica en que permite ejecutar un encoder de clasificacion de texto sin PyTorch ni GPU: los archivos son autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y el runtime usa kernels int8 sobre CPU. Con tamanos que van de 204,6 MiB en F32 a 43,1 MiB en Q4_K_M, es adecuado para entornos con recursos muy limitados.

Es importante senalar que, aunque los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura y no puede cargarlos en `llama-server` ni `llama-embedding`. La ejecucion depende exclusivamente del runtime de NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (variante tiny), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; requiere runtime NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 en variante tiny, afinado para clasificacion de secuencias (pipeline `text-classification`). El repositorio distribuye unicamente los pesos cuantizados del modelo base RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte; no se documentan en la informacion disponible el numero de parametros, la longitud de contexto, el volumen de tokens de entrenamiento ni la composicion del dataset. Tampoco se detalla si hubo fases de ajuste con RLHF o DPO, aunque al tratarse de un encoder de clasificacion este tipo de alineamiento no es habitual.

La cuantizacion se aplica solo a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos y, en el resto de filas, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Clasificacion de textos y pares de secuencias en japones e ingles mediante logits de salida.
- Procesamiento de dos entradas simultaneas ("first sentence", "second sentence"), util para tareas de comparacion o inferencia de pares.
- Ejecucion en CPU sin dependencias de PyTorch gracias al runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python).
- Carga de archivos autocontenidos: pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico GGUF.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio segun la informacion disponible.
- No soporta carga en llama.cpp ni en sus utilidades (`llama-server`, `llama-embedding`).

## Casos de uso

- Clasificacion de reseñas y opiniones en japones e ingles: el modelo devuelve logits de la cabeza de clasificacion y puede integrarse en un servicio HTTP ligero sobre CPU sin infraestructura de GPU.
- Filtrado de contenido en pipelines de moderacion: al ejecutarse con kernels int8 en CPU y ocupar 43,1 MiB en Q4_K_M, es viable desplegarlo en edge o contenedores pequenos con latencia baja.
- Deteccion de duplicados o similitud entre pares de frases: la interfaz admite dos secuencias de entrada, lo que encaja con tareas de comparacion (pares oracion-oracion).
- Clasificacion en entornos aislados sin PyTorch: el runtime C++ elimina la dependencia del stack de Python/PyTorch y facilita el despliegue en sistemas embebidos o servidores ligeros.
- Prototipado rapido de clasificadores bilingues ja-en: el flujo de carga con `hf_hub_download` y el binding de Python permite evaluar el modelo en pocas lineas.
- Validacion de datos en pipelines de anotacion: con la version F16 (acuerdo del 100 % con fp32), puede usarse como referencia de etiquetado en procesos de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, GLUE, etc.) en la informacion disponible. La model card si aporta metricas de fidelidad de la cuantizacion frente al modelo fp32, medidas sobre 500 ejemplos de validacion:

| Tipo | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| F32 | 100.00 | 1.0000 | 204,6 MiB |
| F16 | 100.00 | 1.0000 | 105,6 MiB |
| Q8_0 | 99.60 | 0.9997 | 59,2 MiB |
| Q6_K | 99.60 | 0.9997 | 59,2 MiB |
| Q5_K_M | 97.80 | 0.9931 | 45,8 MiB |
| Q4_K_M | 95.80 | 0.9872 | 43,1 MiB |

Segun la model card, en CPU el runtime C++ con Q4_K_M es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8, medido sobre encoders en ingles extratiny/small/base con un Core Ultra 7 265K a 18 hilos. Todos los tipos cuantizados rinden a la misma velocidad porque comparten kernel int8.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion documentada es en CPU. El archivo mas pequeno (Q4_K_M) ocupa 43,1 MiB en disco.
- GPU recomendadas: no disponible (el runtime descrito es de CPU).
- Cabe en GPU de consumo: no aplica segun la documentacion disponible; el modelo esta pensado para CPU.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: la model card muestra una grafica de latencia del runtime C++ frente a PyTorch, con la mejora de 2,3x a 5,0x para una secuencia en Q4_K_M sobre Core Ultra 7 265K (18 hilos); no se publican valores absolutos en la informacion disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-kurte-gguf | no disponible | no disponible | sin benchmarks de tarea | MIT | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es cargable en llama.cpp ni en sus utilidades; cualquier intento de usar `llama-server` o `llama-embedding` fallara.
- El modelo esta limitado a japones e ingles; no hay datos de soporte de otros idiomas.
- No se documentan la longitud de contexto ni el numero de parametros, lo que dificulta dimensionar la ventana de entrada en produccion.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 95,80 %; para tareas sensibles conviene usar F16 o Q8_0.
- El runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits, lo que introduce una fuente adicional de error respecto al modelo de referencia.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; al ser un encoder de clasificacion, el riesgo de alucinacion no aplica en el sentido generativo, pero si el de etiquetado erroneo.
- La licencia MIT permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales; la card indica que cuantizar no cambia los terminos.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte
- Repositorio del runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
