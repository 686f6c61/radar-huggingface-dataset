# Remek/basal-omni-2.0-nano-GGUF

## Resumen

basal-omni-2.0-nano-GGUF es la distribucion en formato GGUF del modelo basal-omni-2.0-nano, desarrollado por Remek y construido sobre la base de Gemma 4 E2B. Se trata de un modelo especializado en toma de decisiones tipadas (typed decisions): en lugar de generar texto libre, produce una eleccion entre opciones con probabilidades calibradas, lo que lo orienta a clasificacion, enrutamiento y decision-making estructurado. Los ficheros GGUF son solo de texto: los codificadores de imagen y audio del modelo base no estan incluidos.

El repositorio ofrece dos familias de ficheros: los "edge files" (Q8, Q6 y F16), que el runtime nativo de basal (basal-serve --mode edge, desde basal 3.0.7) lee en dos direcciones igual que el modelo publicado, y unos ports unidireccionales (Q8_0 y Q5_K_M) para llama.cpp y Ollama que el autor marca como experimentales y no recomendados. El modelo tiene 4.628.569.635 parametros de pesos completos y un tamanio total de repositorio de 25,8 GB.

Su relevancia actual radica en que permite ejecutar un modelo de decision calibrado en hardware muy modesto: el fichero edge-Q8 ocupa 3,8 GB y funciona en CPUs x86_64 con unos 3 GB de memoria, Apple Silicon, GPUs NVIDIA con 4 GB o mas y GPUs Vulkan, con latencias de 83 ms a 569 ms por decision segun el prompt y la maquina. La licencia es Apache 2.0 y los idiomas soportados son polaco (pl) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E2B (base_model: Remek/basal-omni-2.0-nano) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se han probado prompts de hasta 4.096 tokens) |
| Tipos de cuantizacion | Q8 (Q8_0 con embedding por capa IQ4_XS y atencion k/v/o en F16), Q6 (Q8 con embeddings y FFN de capas 15-34 en Q6_K), F16; ports unidireccionales Q8_0 y Q5_K_M |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/ggml) |
| Tamano de ficheros | edge-Q8: 3,8 GB; edge-Q6: 3,5 GB; edge-F16: 9,3 GB |
| Runtime recomendado | basal-serve --mode edge (basal 3.0.7+) |
| Modelo base | Remek/basal-omni-2.0-nano |

## Arquitectura y entrenamiento

El modelo se apoya en Gemma 4 E2B como arquitectura base, con 4.628.569.635 parametros, y aniadie la capa de decision tipada y calibracion propia de la familia basal. Los ficheros GGUF contienen unicamente los pesos de texto: los codificadores de imagen y audio del modelo original no estan presentes, por lo que estas distribuciones no ofrecen capacidades multimodales. El funcionamiento en modo edge requiere que el prompt format, la lectura en dos direcciones y la calibracion se obtengan del repositorio principal (Remek/basal-omni-2.0-nano), no del propio GGUF; el autor advierte explicitamente de no pasar la carpeta del GGUF como --model.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el esquema de decision tipada con calibracion: el modelo emite una opcion entre varias con probabilidades, y el runtime nativo realiza una unica pasada hacia delante por decision, con lectura en dos direcciones. Los ficheros edge se validaron contra el modelo fp32 en 2.052 decisiones publicas (44 ejemplos incluidos, 2.000 decisiones de test del dataset LocalLLaMA/typed-decisions y 8 prompts largos o con muchas opciones); todos los ficheros edge mantuvieron las 1.890 respuestas con ventaja de 0,20 o mas, con un cambio medio de probabilidades de 1,59 a 1,95 veces el del modelo bf16. El fichero F16 es exacto: misma respuesta top que fp32 en 2.048 a 2.052 de 2.052 decisiones segun backend.

## Capacidades

- Toma de decisiones tipada: elige entre opciones con probabilidades calibradas, en una sola pasada hacia delante por decision.
- Clasificacion y enrutamiento: etiquetado de entradas en categorias definidas por el usuario.
- Calibracion de confianza: las probabilidades permiten umbralizar decisiones y detectar casos ambiguos.
- Generacion de texto conversacional (pipeline text-generation).
- Soporte multilingue limitado a polaco e ingles.
- Ejecucion en edge: CPUs x86_64 (kernels Intel AMX, AMD Zen 4/5 AVX-512 BF16 y AVX2), Apple Silicon con Metal, GPUs Vulkan y GPUs NVIDIA con CUDA.
- No incluye vision ni audio en los ficheros GGUF (codificadores ausentes).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en backend: el modelo puede clasificar cada consulta entrante entre un conjunto fijo de categorias o servicios, con probabilidades que permiten derivar a revision humana cuando la confianza es baja; su latencia de 83 a 569 ms por decision lo hace viable en linea.
- Clasificacion de tickets de soporte en polaco e ingles: asignacion de prioridad, departamento o tipo de incidencia usando decisiones tipadas con umbral de confianza calibrado.
- Filtrado y moderacion en el edge: ejecucion en portatiles x86_64 con unos 3 GB de memoria (fichero edge-Q8) para decidir si un contenido pasa, se bloquea o se escala, sin depender de la nube.
- Automatizacion de decisiones en dispositivos con GPU modesta: en tarjetas NVIDIA de 4 GB o mas o GPUs Vulkan, el fichero edge-Q6 (3,5 GB) permite servir decisiones con un consumo de memoria aproximadamente la mitad que el modelo bf16 completo.
- Sistemas de encuesta o evaluacion automatica: seleccion de la mejor opcion entre alternativas con puntuacion probabilistica, validado sobre el dataset LocalLLaMA/typed-decisions de 2.000 decisiones de test.
- Servidores Intel con AMX: el fichero edge-F16 (9,3 GB) ofrece resultados exactos respecto a fp32 con 133 ms por decision a 256 tokens en un Xeon Platinum 8460Y+ con 8 nucleos AMX, adecuado para auditoria o entornos donde la reproducibilidad exacta es requisito.
- Prototipado de agentes de decision en local: integracion via basal-serve en el puerto 8000 para experimentar con decisiones calibradas antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en su lugar una puerta de calidad frente al modelo fp32 sobre 2.052 decisiones publicas y mediciones de velocidad y memoria:

| Fichero | Backends verificados | Respuestas con ventaja >= 0,20 mantenidas | Cambio medio de probabilidades (x bf16) |
|---|---|---|---|
| edge-Q8 | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro), CPU (Intel AMX, AMD Zen 5 AVX-512, AVX2) | 1.890 de 1.890 | 1,59-1,78 |
| edge-Q6 | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro) | 1.890 de 1.890 | 1,79-1,95 |
| edge-F16 | CPU AVX2, Intel AMX, AMD Zen 5 AVX-512, Metal, CUDA, Vulkan | exacto: 2.048-2.052 de 2.052 segun backend (bf16: 2.046) | no aplica |

Tiempo mediano de una decision, un prompt cada vez, por longitud de prompt:

| Maquina | Fichero | 256 tokens | 1.024 tokens | 4.096 tokens | Memoria pico |
|---|---|---:|---:|---:|---:|
| Intel Xeon Platinum 8460Y+, 8 nucleos limitados a AVX2 | edge-Q8 | 569 ms | 2,9 s | 14,1 s | 2.957 MiB RAM |
| El mismo CPU, 8 nucleos con AMX | edge-Q8 | 144 ms | 749 ms | 4,1 s | no disponible |
| El mismo CPU, 8 nucleos con AMX | edge-F16 | 133 ms | no disponible | no disponible | no disponible |
| AMD Ryzen AI Max+ PRO 395 (16 nucleos Zen 5, AVX-512) | edge-Q8 | 83,0 ms | 283,2 ms | 1,4 s | 3.045 MiB |

## Requisitos de hardware

- VRAM/memoria estimada: edge-Q8 unos 3 GB de memoria (2.957 MiB RAM medidos en CPU); edge-Q6 3,5 GB de fichero; edge-F16 9,3 GB de fichero.
- GPUs recomendadas: NVIDIA con 4 GB o mas (verificado en H100, RTX 5080 y RTX 3090), GPUs Vulkan (verificado en Radeon 8060S), Apple Silicon con Metal (verificado en M4 Pro).
- Cabe en GPU consumer: si, en tarjetas NVIDIA de 4 GB o mas con el fichero edge-Q8 o edge-Q6; el autor indica que en una tarjeta de 6 GB o mas el repositorio principal servido con PyTorch y tablas grandes en memoria host lee exactamente el modelo bf16 y fue mas rapido en una H100 limitada a 6 GiB que el modo edge.
- Despliegue: runtime nativo basal-serve --mode edge (basal 3.0.7+), con basal-edge-cuda para NVIDIA en Linux x86_64; los ports para llama.cpp y Ollama (Q8_0 y Q5_K_M) son experimentales y no recomendados.
- Plataformas: Linux x86_64 y aarch64 (glibc 2.28 o superior), macOS 14 o superior en Apple Silicon, Windows x64.
- Latencia y throughput: de 83 ms a 569 ms por decision a 256 tokens segun maquina; 1,4 s a 14,1 s a 4.096 tokens. No se publica throughput agregado.
- Nota: el fichero edge-Q6 no esta pensado para CPUs segun las limitaciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-nano-GGUF | 4.628.569.635 | no disponible (probado hasta 4.096 tokens) | Decision tipada calibrada, edge | apache-2.0 | GGUF en Hugging Face; runtime basal |
| Remek/basal-omni-2.0-nano (modelo base) | 4.628.569.635 | no disponible | Decision tipada calibrada, multimodal (texto, imagen, audio) | apache-2.0 | Hugging Face; incluye codificadores de imagen y audio |
| Gemma 4 E2B (arquitectura base) | no disponible en la informacion | no disponible | LLM generalista | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos frente a otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF son solo de texto: no incluyen los codificadores de imagen ni audio del modelo base.
- Los ports para llama.cpp y Ollama (Q8_0 y Q5_K_M) son experimentales y el autor no los recomienda; el uso previsto es el runtime basal en modo edge.
- El prompt format, la lectura en dos direcciones y la calibracion provienen del repositorio principal (Remek/basal-omni-2.0-nano); no hay que pasar la carpeta del GGUF como --model, cuyo basal.json describe el port unidireccional.
- El fichero edge-Q6 no es adecuado para CPUs segun el autor; usar edge-Q8 o edge-F16 en CPU.
- Idiomas limitados a polaco e ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- La cuantizacion introduce cambios en las probabilidades: hasta 1,95 veces el cambio del modelo bf16 en edge-Q6, con 1.890 de 1.890 respuestas con ventaja >= 0,20 mantenidas; para decisiones sensibles a la calibracion exacta, usar edge-F16.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de alucinacion en la informacion disponible; al ser un modelo de decision tipada, el riesgo se traslada a errores de clasificacion que deben acotarse con umbrales de confianza.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 E2B, no detalladas en la informacion disponible.
- El repositorio ocupa 25,8 GB en total; descargar solo el fichero necesario (3,5-9,3 GB segun variante).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Remek/basal-omni-2.0-nano-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-nano
- Repositorio GitHub del motor de inferencia: https://github.com/rkinas/basal
- Guia edge: https://github.com/rkinas/basal/blob/main/docs/EDGE.md
- Web del proyecto: https://basal.si5.pl/
- Dataset de decisiones tipadas: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
