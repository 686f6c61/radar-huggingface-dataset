# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B publicada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Llama 3.1 (transformer decoder-only denso de 8.030.261.248 parametros) pero sustituye parte de los pesos por formatos de coma flotante por bloques (BFP): atencion y las proyecciones gate y up del MLP en bfloat4_b, la proyeccion down del MLP en bfloat8_b, y el resto en bf16.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicas orientadas al hardware de Tenstorrent en lugar de a GPU convencionales, lo que permite ejecutar un modelo de 8B con un peso empaquetado de aproximadamente 6,97 GB frente a los ~16 GB en bf16. El autor reporta una divergencia media de KL de 0,03860 respecto a la referencia BF16 sobre 8.184 posiciones de texto, un dato util para evaluar el coste de la cuantizacion agresiva.

Se trata del checkpoint preentrenado, sin plantilla de chat ni ajuste por instrucciones, por lo que su uso natural es la continuacion de texto y la generacion autoregresiva. La licencia es la Llama 3.1 Community License, con las restricciones habituales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP gate/up, bfloat8_b en MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors; carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP. No hay cambios estructurales; lo que varia es la representacion numerica de los pesos. La cuantizacion se realiza mediante el pipeline tensix-bfp-gptq de Xylolabs, que convierte las matrices a formatos de coma flotante por bloques nativos de la NPU Tensix: bfloat4_b y bfloat8_b comparten exponente por bloque, lo que reduce el coste de almacenamiento manteniendo un rango dinamico comun dentro de cada bloque.

En la variante BFP4-Down8, las proyecciones q, k, v, o, gate y up se almacenan en bfloat4_b y la proyeccion down del MLP en bfloat8_b, dejando el resto de tensores en bf16. El autor reporta una KL media de 0,03860 frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, bajo un limite de 1,5 veces la referencia Q4_K_M. La variante BFP8 reduce esa KL a 0,00095. No se especifican datos de entrenamiento adicionales, ya que no hay reentrenamiento: solo post-entrenamiento de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva y continuacion de secuencias, en modo preentrenado sin plantilla de chat.
- Razonamiento basico y respuesta a preguntas derivados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas a nivel del checkpoint original, aunque degradadas por la cuantizacion BFP4.
- Capacidades multilingues limitadas a los ocho idiomas declarados: ingles, aleman, frances, italiano, portuguess, hindi, espanol y tailandes.
- Soporte de tool calling y function calling heredado del formato de Llama 3.1, aunque sin ajuste por instrucciones el modelo no esta alineado para seguirlo de forma fiable.
- Ejecucion nativa en NPU Tensix mediante ttnn y tt-metal; tambien carga en transformers con dtype bfloat16 y device_map auto.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un 8B en Wormhole o Blackhole con un peso empaquetado de ~6,97 GB, liberando VRAM y aprovechando la NPU para inferencia de texto.
- Continuacion de texto y generacion de documentacion tecnica: al ser un modelo preentrenado, encaja en tareas de completado de parrafos, resumenes extractivos y generacion de borradores donde no se requiere dialogo.
- Prototipado de pipelines de cuantizacion: sirve como referencia para validar el pipeline tensix-bfp-gptq y comparar la degradacion BFP4 frente a BFP8 con la metrica KL publicada.
- Investigacion en eficiencia de hardware: util para medir throughput y latencia de un 8B en NPU Tensix frente a GPU, con la ventaja de un peso reducido a menos de la mitad del bf16.
- Generacion de texto multilingue en entornos con restricciones de memoria: los ocho idiomas declarados cubren casos de traduccion y redaccion en ingles, espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Base para ajuste fino ligero: al conservar la estructura Llama 3.1, puede servir de punto de partida para LoRA o adaptadores sobre el checkpoint cuantizado, aunque la cuantizacion limita la precision del ajuste.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con comparaciones frente a rivales, lo que facilita estudios de trade-off entre tamano y calidad.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| KL media vs BF16 (8.184 posiciones) | 0,03860 | 0,00095 | BF16 (0) |
| Tamano empaquetado (GB) | 6,967 (6,985 empaquetado) | 9,517 (9,535 empaquetado) | ~16 GB en bf16 |
| Limite de KL | 1,5x Q4_K_M | 1,5x Q4_K_M | Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se ofrece la divergencia KL frente a BF16.

## Requisitos de hardware

- VRAM estimada: ~7 GB para la variante BFP4 y ~9,5 GB para BFP8 en el peso empaquetado; en bf16 completo serian ~16 GB.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para ejecucion via transformers; el objetivo nativo es la NPU Tensix (Wormhole, Blackhole).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080 y tarjetas con 12 GB o mas para BFP4; BFP8 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers con dtype bfloat16 y device_map auto; ttnn/tt-metal para Tensix; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, por lo que su soporte no esta confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 | 8,03B | no disponible | BFP4/BFP8 para Tensix | llama3.1 | Hugging Face (161 descargas) |
| meta-llama/Llama-3.1-8B | 8,03B | 128.000 tokens | bf16/fp16 | llama3.1 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8,03B | 128.000 tokens | Q4_K_M | llama3.1 | Hugging Face, llama.cpp |

La comparativa con alternativas GGUF es relevante porque el autor usa Q4_K_M como referencia de KL; las cuantizaciones GGUF estan orientadas a CPU y GPU, mientras que esta version esta pensada para NPU Tensix.

## Limitaciones y advertencias

- Es un checkpoint preentrenado sin plantilla de chat ni ajuste por instrucciones: no es fiable para dialogos o seguimiento de instrucciones sin un ajuste posterior.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03860, mayor que la de BFP8 (0,00095); puede degradar tareas sensibles a precision como matematicas o codigo.
- Los sesgos del modelo base Llama 3.1 se heredan sin mitigacion adicional.
- Riesgo de alucinacion propio de un modelo preentrenado de 8B, agravado por la cuantizacion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una politica de uso aceptable; hay que revisar LICENSE y USE_POLICY.md antes de produccion.
- El soporte de herramientas de inferencia es limitado: no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El rendimiento optimo depende de hardware Tensix; en GPU se ejecuta en bf16, perdiendo la ventaja de tamano de la cuantizacion.
- Solo se declaran ocho idiomas; el resto no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/BENCHMARKS.md
