# RikkaBotan/NexteraBERTv2-small-rte-gguf

## Resumen

NexteraBERTv2-small-rte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-small-rte, un encoder de arquitectura NexteraBERTv2 ajustado para la tarea RTE (Reconocimiento de Implicacion Textual). Lo publica RikkaBotan, investigador independiente japones, y esta pensado para inferencia en CPU sin dependencias de PyTorch.

El modelo resuelve el problema de ejecutar clasificadores de texto basados en encoder en entornos sin GPU. Los ficheros GGUF contienen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor, con tipos de cuantizacion de 32, 16, 8, 6, 5 y 4 bits. La arquitectura no es compatible con llama.cpp: requiere el runtime C++ propio NexteraBERTv2.cpp, que ejecuta las cuantizaciones mediante un kernel int8.

Con 62.002.200 parametros y solo 44,2 MiB en Q4_K_M, es un modelo pequeno orientado a despliegues ligeros de clasificacion binaria de pares de frases, con una precision reportada de 80,51 en Q4_K_M frente a 80,87 del modelo fp32. Su relevancia actual reside en mostrar una ruta alternativa de despliegue de encoders cuantizados fuera del ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo NexteraBERTv2 con cabeza de clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados |ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano de fichero | 240,0 MiB (F32) a 44,2 MiB (Q4_K_M) |
| Modelo base | RikkaBotan/NexteraBERTv2-small-rte |
| Runtime compatible | NexteraBERTv2.cpp (C++ y binding Python) |

## Arquitectura y entrenamiento

La arquitectura es un encoder NexteraBERTv2, familia propia del autor, con una cabeza de clasificacion de secuencias para la tarea RTE. Se derivan ficheros GGUF cuantizados a partir del modelo ajustado base RikkaBotan/NexteraBERTv2-small-rte. El proceso de cuantizacion solo afecta a las matrices bidimensionales de las capas lineales y a la matriz de embeddings; las normas, kernels de convolucion, bias y tensores pequenos permanecen en float de 32 bits. Los tipos K exigen filas multiples de 256 pesos y el resto se aproxima al tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo. En el runtime C++, las activaciones de los tipos cuantizados se cuantizan ademas a 8 bits, lo que explica la ligera perdida de precision medida frente a fp32. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO sobre el modelo base.

## Capacidades

- Clasificacion de secuencias y pares de frases (pipeline text-classification), con tarea RTE (implicacion textual).
- Funcionamiento en CPU sin PyTorch gracias al runtime C++ NexteraBERTv2.cpp y a su binding Python.
- Entrada de una o dos secuencias: la API logits("first sentence", "second sentence") admite opcionalmente la segunda frase.
- Cuantizacion a 4, 5, 6 y 8 bits con precision controlada frente a fp32.
- Ejecucion con kernel int8, con velocidad identica entre tipos cuantizados (el tipo solo cambia tamano y precision).
- No soporta tool calling, razonamiento multi-paso ni capacidades multimodales (es un encoder de clasificacion).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Deteccion de implicacion textual en pipelines de NLP: clasificar pares de frases como implicacion o no implicacion, tarea para la que el modelo fue ajustado (RTE).
- Filtrado de pares pregunta-respuesta en sistemas de FAQ: comprobar en CPU si una respuesta candidata implica la pregunta del usuario sin levantar infraestructura GPU.
- Moderacion y deduplicacion de contenidos: clasificacion binaria de pares de textos para detectar duplicados o relaciones semanticas en grandes volumenes con 44,2 MiB en Q4_K_M.
- Inferencia en el borde o en entornos sin GPU: servidores ligeros, contenedores o dispositivos con CPU x86 usando el runtime NexteraBERTv2.cpp sin dependencia de PyTorch.
- Prototipado rapido de clasificadores: intercambiar el modelo en pruebas con un runtime C++ y binding Python minimos, con latencias de pocos milisegundos por secuencia en CPU (Core Ultra 7 265K, 18 hilos).
- Evaluacion de cuantizacion en investigacion: comparar la precision de F32/F16/Q8_0/Q6_K/Q5_K_M/Q4_K_M frente a fp32 usando el propio modelo con 277 ejemplos de validacion reportados.
- Procesamiento por lotes en CPU: con batch de 8, Q4_K_M es entre 2,0x y 3,5x mas rapido que el modelo fp32 en PyTorch, adecuado para tareas offline de etiquetado masivo.

## Benchmarks y rendimiento

El autor solo proporciona datos de precision frente al modelo fp32 sobre 277 ejemplos de validacion (posiciones enmascaradas para un encoder). La precision se expresa en escala 0-100 salvo la coseno; la columna "Agreement" indica el acuerdo con fp32.

| Tipo | Precision | Agreement con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 80,87 | - | - |
| F32 | 80,87 | 100,00 | 1,0000 |
| F16 | 80,87 | 100,00 | 0,9997 |
| Q8_0 | 80,51 | 99,64 | 0,9990 |
| Q6_K | 81,59 | 99,28 | 0,9954 |
| Q5_K_M | 80,87 | 97,83 | 0,9925 |
| Q4_K_M | 80,51 | 98,19 | 0,9811 |

Segun el autor, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos en los modelos comprobados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: inferencia en CPU; el fichero Q4_K_M ocupa 44,2 MiB, Q8_0 67,1 MiB, F16 122,3 MiB y F32 240,0 MiB, por lo que cabe en cualquier maquina con memoria convencional.
- GPU recomendadas: no aplica; el runtime NexteraBERTv2.cpp es de CPU. No se han publicado requisitos ni rendimiento en GPU.
- Consumo de VRAM: no disponible; el modelo no esta disenado para ejecutarse en GPU con el runtime oficial.
- Despliegue: runtime C++ NexteraBERTv2.cpp (binario nexterabertv2-cli o binding Python nexterabertv2_cpp). No es compatible con llama.cpp, vLLM, Ollama ni TGI, porque llama.cpp no reconoce la arquitectura.
- Latencia y throughput: en Core Ultra 7 265K con 18 hilos, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo fp32 en PyTorch (entre 2,0x y 3,5x con batch de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| NexteraBERTv2-small-rte-gguf | 62,0 M | no disponible | GGUF (F32 a Q4_K_M) | MIT | NexteraBERTv2.cpp (CPU) | Hugging Face |
| RikkaBotan/NexteraBERTv2-small-rte | 62,0 M (base) | no disponible | safetensors/PyTorch (no especificado) | MIT | PyTorch | Hugging Face |
| Otras variantes NexteraBERTv2 (extratiny/small/base) | no disponible | no disponible | no disponible | no disponible | NexteraBERTv2.cpp y PyTorch | Referenciadas en el runtime del autor |
| Encoders BERT clasicos de tamano similar (p. ej. BERT base multilingue o ingles) | 110 M en el caso base; otras variantes no disponibles | 512 tokens habituales en BERT base | safetensors, GGUF y otros | apache-2.0 en BERT base | llama.cpp, PyTorch, ONNX | Hugging Face |

No se dispone de datos comparativos publicados de rendimiento frente a encoders BERT de referencia en la informacion proporcionada; la comparativa es estructural y de disponibilidad.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Tarea especifica: el modelo esta ajustado a RTE (implicacion textual); fuera de esa tarea su comportamiento no se ha evaluado.
- Riesgo de alucinacion como encoder: no genera texto, pero sus salidas de clasificacion pueden ser erroneas en dominios o estilos no representados en el entrenamiento.
- Compatibilidad: los ficheros GGUF no cargan en llama-server ni en llama-embedding; solo funcionan con el runtime NexteraBERTv2.cpp, lo que limita la integracion con el ecosistema de herramientas habituales.
- Precisión cuantizada: Q4_K_M pierde 0,36 puntos de precision y su coseno con fp32 baja a 0,9811; para aplicaciones sensibles conviene usar Q8_0 o F16.
- Dependencia de un proyecto de investigador independiente: el runtime NexteraBERTv2.cpp es necesario y su madurez y mantenimiento a largo plazo no estan garantizados por un respaldo corporativo.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; deben realizarse evaluaciones propias antes de uso en produccion.
- Licencia MIT: permite uso comercial, pero no exime de evaluar el modelo en el dominio de aplicacion.
- Tamano de contexto y comportamiento en entradas largas: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-rte
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de latencias: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X/Twitter del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
