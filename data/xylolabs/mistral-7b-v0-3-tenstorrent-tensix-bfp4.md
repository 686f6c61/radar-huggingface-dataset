# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una cuantizacion comunitaria de mistralai/Mistral-7B-v0.3 publicada por Xylolabs, orientada a la ejecucion del modelo sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn y la herramienta tensix-runner. El modelo no cambia la arquitectura original de Mistral 7B v0.3: es un transformer denso de aproximadamente 7.250 millones de parametros con ventana de contexto de 32.768 tokens; lo que aporta esta version es el formato de pesos: los tensores de atencion y MLP se almacenan como tiles Tensix en punto flotante en bloque (block-floating-point) de 4 y 8 bits (`bfloat4_b` y `bfloat8_b`), mientras el resto permanece en BF16.

La relevancia practica es doble. Por un lado, ofrece una via para ejecutar un LLM de 7B en hardware no-GPU de Tenstorrent con latencias de decodificacion sostenidas de hasta 134,58 tok/s en configuracion TP4 (cuatro chips) y una calidad medida frente a BF16 con KL media de 0,01882 (BFP4) y 0,00040 (BFP8) sobre 8.184 posiciones de texto en ingles y coreano. Por otro, la licencia Apache 2.0 heredada del modelo base permite uso comercial sin restricciones adicionales, lo que reduce la friccion para integrarlo en pipelines de inferencia propios.

El paquete se publica en dos carpetas independientes (`bfp4-packed/` de 4,466 GB y `bfp8-packed/` de 7,956 GB empaquetados) y se ejecuta con tensix-runner v0.2.0 o superior, o bien desempaquetando los tiles a BF16 con `tensix_bfp.packed unpack`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 7B v0.3), cuantizado en formato block-floating-point Tensix (`bfloat4_b` / `bfloat8_b`) |
| Parametros totales | Aproximadamente 7.250 millones (modelo base Mistral-7B-v0.3); el recuento de parametros no se verifica en la ficha |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Mistral-7B-v0.3) |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto de tensores en BF16; tiles empaquetados en formato Tensix |
| Idiomas soportados | No disponibles en la ficha; el calculo de KL se evaluo sobre textos en ingles y coreano |
| Licencia | Apache 2.0 (heredada del modelo base, con avisos de cambios en NOTICE) |
| Formato de pesos | Safetensors almacenados como tiles Tensix en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo mantiene intacta la arquitectura de Mistral 7B v0.3: un transformer denso de 32 capas con atencion por ventana deslizante (sliding window de 4096 tokens) y ventana efectiva de 32.768 tokens, Grouped-Query Attention, activaciones SwiGLU y cabeza de salida sin ataduras (untied embeddings). No es un MoE ni un modelo hibrido. Los datos de entrenamiento originales corresponden al modelo base de Mistral AI, no se detallan en esta ficha, y no se documenta si hubo RLHF o DPO en el proceso original.

La innovacion de esta version es solo de formato y empaquetado: Xylolabs aplica cuantizacion block-floating-point especifica para los tiles Tensix mediante su pipeline tensix-bfp-gptq, dejando los tensores de atencion y MLP en `bfloat4_b` o `bfloat8_b` y el resto en BF16. El proceso se valida con dos metricas: KL media frente a BF16 (0,01882 para BFP4 y 0,00040 para BFP8 sobre 8.184 posiciones) y coincidencia de decodificacion greedy con Transformers de 32/32 en todas las filas evaluadas, con PCC minimo por capa de >= 0,999990. El runtime tensix-runner soporta decodificacion trazada y paralelismo tensorial TP2 y TP4 con topologia FABRIC_1D_RING; en las mediciones, MTP (multi-token prediction) se mantiene desactivado.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (unicos idiomas verificados en la evaluacion de KL); el soporte multilingue amplio no esta documentado en la ficha.
- Razonamiento general y respuesta a preguntas (el ejemplo de la ficha pregunta por la capital de Francia).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Mistral-7B-v0.3, no verificadas de forma especifica en esta cuantizacion.
- Decodificacion greedy reproducible: coincidencia 32/32 con la implementacion de referencia en Transformers, con PCC por capa >= 0,999990.
- Ejecucion sobre aceleradores Tenstorrent tensix (Blackhole p300c, TT-QuietBox 2) mediante tensix-runner.
- Paralelismo tensorial TP2 y TP4 con topologia de fabrica 1D ring.
- Desempaquetado de tiles a BF16 para uso con otros runtimes (por ejemplo, Transformers).
- Tool calling / function calling y modo agentes: no documentados en esta ficha.

## Casos de uso

- Inferencia en hardware no-GPU de Tenstorrent: desplegar un 7B con decodificacion sostenida de hasta 134,58 tok/s en cuatro chips Blackhole p300c con un consumo medido de 227,7 W, como alternativa a GPUs en entornos con restricciones de suministro.
- Servicio de chat de baja latencia en un solo chip: con `bfp4-packed/` en un Blackhole p300c se obtienen 70,43 tok/s en decodificacion con prompt de 4096 tokens y 89,21 tok/s sostenidos a 86,4 W, suficiente para asistentes conversacionales con carga moderada.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas como banco de pruebas para medir el compromiso calidad-eficiencia entre BFP4 (KL 0,01882, 4,466 GB) y BFP8 (KL 0,00040, 7,956 GB) en el mismo hardware.
- Generacion de contenido en ingles y coreano: el modelo base esta evaluado en ambos idiomas, y la cuantizacion conserva la coincidencia greedy 32/32 con la referencia, por lo que es adecuada para tareas de redaccion y resumen en esos idiomas.
- Investigacion en formatos block-floating-point: el repositorio tensix-bfp-gptq y las utilidades de desempaquetado permiten estudiar la interaccion entre precision block-FP y la calidad de un LLM de referencia.
- Validacion de pipelines tensor-parallel: los datos TP1/TP2/TP4 con FABRIC_1D_RING sirven para dimensionar despliegues multi-chip midiendo escalado de throughput y energia por token (de 0,969 J/tok en TP1 a 1,692 J/tok en TP4 para BFP4).
- Prototipado con licencia permisiva: al ser Apache 2.0, se puede integrar en productos comerciales o internos sin negociar licencias adicionales, siempre que se cumplan los avisos de atribucion y cambio.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks de calidad estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad frente a BF16 y de rendimiento en Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones, 32/32 coincidencia greedy en todas las filas):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 4,466 | 0,01882 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 7,956 | 0,00040 |

Rendimiento en Blackhole p300c (TT-QuietBox 2):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2.201 |

## Requisitos de hardware

- VRAM: no aplica; el destino es memoria y SRAM Tensix. El paquete ocupa 4,466 GB empaquetado en BFP4 y 7,956 GB en BFP8 (tamano del repo en Hugging Face: 11,9 GB incluyendo ambas carpetas).
- Aceleradores objetivo: Tenstorrent Blackhole, validado en Blackhole p300c (180 W TDP) sobre TT-QuietBox 2; Wormhole es mencionado como marca en la ficha, pero no hay mediciones publicadas.
- Escalado: validado con 1, 2 y 4 chips con paralelismo tensorial TP2 y TP4 sobre FABRIC_1D_RING.
- GPU consumer: no documentado; el formato de tiles Tensix no es directamente cargable en GPUs sin desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.
- Opciones de despliegue: tensix-runner (v0.2.0 o superior) para ejecucion nativa; tensix-bfp-gptq para desempaquetar a BF16 y cargar en Transformers. vLLM, llama.cpp, Ollama o TGI no estan documentados para estos pesos en la ficha.
- Latencia y throughput: 80,51 tok/s en decodificacion con un chip BFP4 sin contexto (d=0) y 70,43 tok/s con d=4096; prefill pp512 de 4.008,45 tok/s en un chip y 8.946,90 tok/s en cuatro. Energia por token entre 0,969 J (BFP4 TP1) y 2,201 J (BFP8 TP4).
- Software: ttnn 0.83.0; comandos documentados con `hf download` y `tensix-runner run` sobre la carpeta `bfp4-packed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 (este) | ~7.250 M | 32.768 | `bfloat4_b` / `bfloat8_b` + BF16 | Tenstorrent Blackhole (tiles Tensix) | Apache 2.0 |
| mistralai/Mistral-7B-v0.3 (base) | ~7.250 M | 32.768 | BF16 (original) | GPU / CPU / TPU | Apache 2.0 |
| Cuantizaciones GGUF de Mistral-7B-v0.3 (formato comun) | ~7.250 M | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | GPU y CPU (llama.cpp, Ollama) | Apache 2.0 |
| Cuantizaciones GPTQ/AWQ de Mistral-7B-v0.3 (formato comun) | ~7.250 M | 32.768 | 4 bits / 8 bits por grupo | GPU (vLLM, TGI, exllama) | Apache 2.0 |

Nota: los nombres concretos, autores y numeros de las dos ultimas filas no estan en la informacion proporcionada; se describen como categorias comparables. No hay resultados de MMLU, HumanEval o GSM8K en la ficha para comparar rendimiento de calidad con alternativas, por lo que la comparativa se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion de sesgos en la ficha; hereda los del modelo base Mistral-7B-v0.3.
- Riesgo de alucinacion: no se documenta; el modelo es puramente generativo y las metricas publicadas solo miden fidelidad frente a BF16, no veracidad.
- Calidad BFP4: la KL media de 0,01882 indica una divergencia perceptible frente a BF16; para tareas sensibles a precision conviene usar `bfp8-packed/` (KL 0,00040) a cambio de un 78% mas de espacio (7,956 GB frente a 4,466 GB) y menor throughput (57,57 frente a 89,21 tok/s en TP1).
- Idiomas: la evaluacion de KL solo cubre ingles y coreano; el soporte de otros idiomas no esta verificado en esta cuantizacion.
- Contexto: la ventana de 32.768 tokens con sliding window de 4096 es la del modelo base; no hay datos sobre rendimiento con prompts muy largos en el hardware objetivo mas alla de d=4096.
- Portabilidad: los pesos estan almacenados como tiles Tensix especificos; para usar en GPU o CPU es necesario desempaquetar a BF16, lo que devuelve el modelo a un tamano de aproximadamente 14 GB en BF16 (no medido explicitamente en la ficha).
- Restricciones de licencia: Apache 2.0 es permisiva, pero requiere mantener LICENSE y NOTICE con los cambios realizados respecto al modelo base y citar a mistralai/Mistral-7B-v0.3.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: el repositorio tiene 29 descargas y 0 likes en el momento de la consulta, y las mediciones son recientes (diciembre de 2026); no hay evidencia de uso en produccion a gran escala.
- Rendimiento: los datos TP2/TP4 muestran rendimiento marginal decreciente en decodificacion (133,35 frente a 134,58 tok/s en BFP4) y un aumento de energia por token, por lo que cuatro chips solo aportan ventaja en prefill (8.946,90 frente a 4.008,45 tok/s).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: BENCHMARKS.md (en el repositorio de Hugging Face, ruta relativa `./BENCHMARKS.md`)
