# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantizacion en formato block-floating-point de 4 bits (bfloat4_b) de un fine-tune sin censura del modelo Qwen3.6-35B-A3B de Alibaba Qwen, empaquetada especificamente para las NPU Tensix de Tenstorrent mediante la pila tt-metal/ttnn. El modelo original es un transformer MoE (mixture of experts) con 34.660.610.688 parametros totales, del que se activan aproximadamente 3 mil millones por token (de ahi el sufijo A3B), y que combina capas de atencion clasica con capas de Gated DeltaNet en una arquitectura hibrida.

La cadena de derivacion es relevante para entender que se esta descargando: Qwen publico el Qwen3.6-35B-A3B base; HauhauCS lo reentreno para eliminar los rechazos (uncensored, variante "Aggressive"); el usuario hletrd tomo el GGUF Q8_K_P de HauhauCS, lo desconecto a un checkpoint de referencia y lo cuantizo con GPTQ y busqueda de exponente por bloque; Xylolabs publica ahora esa misma cuantizacion bajo su propio repositorio. No existe una version BF16 oficial de este fine-tune: la referencia es el checkpoint desconectado del GGUF.

El interes practico es doble. Por un lado, permite ejecutar un MoE de 35B en hardware Tensix (por ejemplo, tarjetas Wormhole o Blackhole de Tenstorrent) con un peso de unos 21 GB en BFP4, lo que reduce drasticamente los requisitos de memoria frente a BF16. Por otro lado, es un caso de estudio de cuantizacion agresiva: la divergencia KL media frente a la referencia es de 0,0497, un 18 % peor que un Q4_K_M de llama.cpp (0,0421) y 1,84 veces peor que el Q4_K_M del propio HauhauCS, con un top-1 del 89,90 % sobre 8.188 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion clasica y capas Gated DeltaNet (etiqueta `qwen3_5_moe`) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3 mil millones por token (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en proyecciones de atencion, Gated DeltaNet y expertos enrutados; bf16 en embedding, LM head, normas y compuerta del experto compartido |
| Idiomas soportados | No disponibles oficialmente; la evaluacion cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 69,3 GB, con `quant4.json` y `model.safetensors.index.json`) |
| Capas | 10 capas de atencion, 30 capas Gated DeltaNet, 40 capas de expertos |
| Vision | No incluida (el GGUF de origen solo contiene el modelo de lenguaje) |
| Capa MTP | No incluida |
| Descargas / likes | 1.006 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un MoE disperso de 35B parametros con unos 3B activos por token. La arquitectura combina dos tipos de capa: diez capas con atencion clasica (proyecciones q, k, v, o) y treinta capas con Gated DeltaNet (proyecciones q, k, v, z, a, b y salida), un mecanismo de estado recurrente lineal que reduce el coste de las secuencias largas. Las cuarenta capas de expertos enrutados incluyen ademas un experto compartido siempre activo. Esta mezcla de atencion cuadratica y capas lineales es la innovacion estructural principal frente a un transformer denso convencional.

Sobre el entrenamiento del base no hay detalle en la informacion disponible (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es el proceso de derivacion: HauhauCS aplico un fine-tune de desbloqueo ("uncensored", variante Aggressive) que elimina los rechazos del modelo original; hletrd convirtio el GGUF Q8_K_P resultante (revision f12a584f, sha256 d5efc2a1...) a un checkpoint de referencia con los nombres y el layout de tensores del modelo base, y lo cuantizo con GPTQ aplicando una busqueda de exponente por bloque. El resultado se mapea a bfloat4_b de ttnn, un formato de coma flotante por bloques que comparte exponente dentro de cada bloque, lo que preserva mejor el rango dinamico que una cuantizacion entera de 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento y codigo heredados del Qwen3.6-35B-A3B base (el blog de Qwen lo presenta como "agentic coding power"); no hay evaluacion de capacidades publicada para esta cuantizacion concreta.
- Capacidad multilingue: la evaluacion de divergencia cubre ingles y coreano, lo que confirma manejo de al menos esos dos idiomas; el resto no esta documentado.
- Sin modo thinking verificado: la model card no menciona etiquetas think para esta release.
- Sin vision: el tower visual del base no esta incluido en el GGUF de origen ni en esta cuantizacion.
- Sin capa MTP (multi-token prediction), por lo que no se puede usar decodificacion especulativa nativa del propio modelo.
- Soporte de tool calling y function calling: no documentado en esta ficha; depende de la plantilla del base, no verificada aqui.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en esta cuantizacion.

## Casos de uso

- Inferencia en NPU Tenstorrent: el caso de uso principal. Con 21 GB en BFP4, el modelo cabe en la memoria de una tarjeta Tensix y se ejecuta mediante ttnn con `bfloat4_b`, lo que permite desplegar un MoE de 35B en hardware de inferencia de bajo consumo en lugar de GPU.
- Investigacion en cuantizacion: sirve como referencia reproducible para comparar BFP4 con GPTQ y busqueda de exponente por bloque frente a Q4_K_M de llama.cpp, usando las metricas KL y top-1 publicadas.
- Generacion de texto sin restricciones de contenido: el fine-tune elimina los rechazos, util para investigación sobre seguridad, red teaming y evaluacion de sesgos, siempre con salvaguardas propias.
- Procesamiento de texto en ingles y coreano: la evaluacion confirma calidad en ambos idiomas, adecuado para pipelines de resumen o clasificacion en esos mercados.
- Prototipado de asistentes conversacionales: la plantilla de chat y el formato transformers permiten integrarlo rapidamente en aplicaciones de dialogo con `AutoModelForCausalLM`.
- Validacion de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la integridad de cada matriz contra la referencia, util en CI para releases cuantizadas.
- Fine-tuning posterior sobre la referencia desconectada: al existir un checkpoint de referencia en bf16 derivado del Q8_K_P, se puede reentrenar o destilar antes de recuantizar.

## Benchmarks y rendimiento

| Metrica | Este modelo (BFP4) | Q4_K_M de llama.cpp | Q4_K_M de HauhauCS |
|---|---:|---:|---:|
| Tamano (GB) | 20,991 | no disponible | no disponible |
| KL media frente a la referencia | 0,04970 | 0,0421 | no disponible |
| Top-1 (%) | 89,90 | no disponible | no disponible |
| Posiciones evaluadas | 8.188 | 8.188 | 8.188 |

La divergencia KL se mide sobre 8.188 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). El Q4_K_M de comparacion se genero con llama.cpp v0.9.0 (commit cd959bae) sin importance matrix. Frente al Q4_K_M publicado por HauhauCS, la KL de este modelo es 1,84 veces mayor. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible; la propia model card deja pendiente la seccion de capacidad frente al base.

## Requisitos de hardware

- VRAM/DRAM estimada: unos 21 GB para los pesos en BFP4, mas overhead de activaciones y cache KV (no cuantificado en la informacion).
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante tt-metal y ttnn; el empaquetado usa `ttnn.bfloat4_b` con layout TILE y memoria DRAM.
- GPU consumer: no es el destino previsto; en una RTX 4090 (24 GB) cabria teoricamente el peso, pero el formato BFP4 esta pensado para ttnn y no hay soporte documentado en CUDA.
- Despliegue en GPU: se puede cargar con `transformers` y `AutoModelForCausalLM` en bfloat16, pero eso requiere aproximadamente 70 GB de memoria, fuera de cualquier GPU consumer.
- Opciones de despliegue: ttnn sobre Tensix (principal), transformers para validacion en CPU/GPU grande. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Xylolabs BFP4) | 34,66B totales / ~3B activos | no disponible | BFP4 safetensors | Apache 2.0 | Tensix (ttnn) |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 34,66B totales / ~3B activos | no disponible | GGUF (Q8_K_P, Q4_K_M) | Apache 2.0 | CPU/GPU via llama.cpp |
| Qwen/Qwen3.6-35B-A3B | 34,66B totales / ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | GPU |
| hletrd/...-Tenstorrent-Tensix (referencia de origen) | 34,66B totales / ~3B activos | no disponible | BFP4 safetensors | Apache 2.0 | Tensix (ttnn) |

La diferencia clave frente a las alternativas es el formato y el hardware: el original de Qwen y el fine-tune de HauhauCS estan pensados para GPU y CPU, mientras que esta release solo es practica en Tensix. En calidad, la KL de 0,0497 queda por detras del Q4_K_M de llama.cpp (0,0421) y muy por detras del Q4_K_M de HauhauCS, aunque el top-1 del 89,90 % sigue siendo alto.

## Limitaciones y advertencias

- Modelo sin censura: no tiene entrenamiento de rechazo y respondera a practicamente cualquier prompt. Es imprescindible anadir filtros y salvaguardas propias antes de exponerlo a usuarios.
- Perdida de calidad medible: la KL media de 0,0497 es un 18 % superior al Q4_K_M de llama.cpp y 1,84 veces la del Q4_K_M de HauhauCS. La propia model card marca la verificacion de respuestas como pendiente.
- Sin vision ni capa MTP: no se puede usar para tareas multimodales ni para decodificacion especulativa nativa.
- Idiomas no declarados oficialmente; solo hay evidencia de evaluacion en ingles y coreano.
- Riesgo de alucinacion no cuantificado para esta cuantizacion; no hay benchmarks de capacidad publicados.
- Dependencia de hardware: el formato BFP4 solo es eficiente en Tensix; en otras plataformas hay que cargar en bf16 con un coste de memoria de unos 70 GB.
- Trazabilidad: los pesos provienen de un GGUF de terceros desconectado, no de un BF16 oficial; conviene verificar el sha256 del GGUF de origen antes de confiar en la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base del fine-tune: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen sobre Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de origen de la cuantizacion (hletrd): https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/LICENSE
