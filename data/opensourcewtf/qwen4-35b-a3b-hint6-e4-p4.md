# OpensourceWTF/Qwen4-35B-A3B-HINT6-E4-P4

## Resumen

Qwen4-35B-A3B-HINT6-E4-P4 es un paquete de cuantizacion del modelo Qwen4-35B-A3B (arquitectura MoE, modelo base de Qwen) distribuido por el usuario OpensourceWTF. No es un modelo nuevo entrenado desde cero: es una reempaquetado de pesos en precisiones mixtas orientado a inferencia eficiente en Apple Silicon con Metal 4 (NAX) y el runtime Quicksilver, bajo licencia Apache 2.0.

El paquete combina tres anchuras de cuantizacion HINT (HINT6, HINT4 y HINT8/BF16) segun el tipo de capa: el tronco (425 lineales 2D) en HINT6 a 6.625 bits por peso, los expertos enrutados en HINT4 a 4.625 bits por peso, y modulos sensibles (MTP, embeddings, router, normas, capas de hiper-conexion y vision) sin cuantizar o en HINT8. Ademas, la tabla de n-gramas PLE se ofrece como artefacto separado que se transmite desde SSD. El paquete ocupa 21.77 GiB (23.38 GB) en 23 ficheros safetensors; con la tabla NGRAM-HINT4 (11.33 GiB) suma 33.10 GiB en disco.

Su relevancia radica en que propone un sustrato de computo unico en int8 con rotacion Hadamard de 256 puntos, decodificando anchuras sub-8-bit directamente a int8 en el bucle interno, lo que reduce el ancho de banda de memoria frente a cuantizaciones tradicionales que dequantizan a fp16/bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con DSA indexer, GDN, shared experts, hiper-conexiones (PLE) y MTP |
| Parametros totales | No disponible (el nombre indica 35B-A3B en el modelo base; el autor no publica el recuento del pack) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks se ejecutaron con contexto de 8.192 tokens, no se confirma como limite del modelo) |
| Tipos de cuantizacion | HINT6 (6.625 bpw) en tronco, HINT4 (4.625 bpw) en expertos enrutados, HINT8/BF16 en MTP y capas sensibles, HINT4 NGRAM para PLE |
| Idiomas soportados | No disponible (el paquete no declara listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 ficheros), 23.38 GB en disco; tabla PLE NGRAM-HINT4 separada en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE derivado de la familia Qwen, con detalles arquitectonicos que el pack de cuantizacion deja visibles a traves de los nombres de capa: modulos de atencion completa (q/k/v/o_proj), un indice DSA (index_qk_proj), capas GDN (in_proj_qkv, in_proj_z, out_proj, in_proj_a, in_proj_b, conv1d, A_log, dt_bias), expertos compartidos, routers (mlp.gate, mlp.shared_expert_gate), prediccion multi-token (mtp.*), hiper-conexiones (input_mix_weight_{down,up}, block_inject_weight), embeddings PLE (key/value_proj) y un torre visual (model.visual.*). No se dispone de datos publicados sobre el dataset de entrenamiento, el numero de tokens ni tecnicas de alineamiento (RLHF/DPO) en la informacion proporcionada.

La innovacion del paquete es la cuantizacion HINT: en lugar de dequantizar a fp16/bf16, decodifica pesos sub-8-bit en linea a int8 tras aplicar una rotacion de Hadamard de 256 puntos por bloque, que dispersa canales atipicos y permite una unica escala f32 por bloque de 256 pesos con recorte minimo. Los niveles Gaussianos se generan por aritmetica IEEE-754 half bits sin lookup tables en memoria compartida, y la decodificacion es bit-exacta frente a los kernels de referencia HINT8. Los expertos enrutados se empaquetan con el eje E en dimension 0 en slices alineados a pagina (16 KiB y 4 KiB) para stream desde SSD sin transposicion en carga.

## Capacidades

- Generacion de texto autoregresiva en el modelo base; el pack no anade capacidades nuevas, pero conserva las del original.
- Razonamiento y prediccion multi-token via modulos MTP preservados en HINT8/BF16.
- Capacidades multimodales a traves de la torre visual sin cuantizar (BF16/F32), asumiendo que el modelo base las soporta.
- Soporte de mezcla de expertos con expertos enrutados y expertos compartidos.
- Atencion completa combinada con DSA indexer y capas GDN; se desconoce el comportamiento de tool calling o function calling en el paquete.
- Uso de la tabla PLE de n-gramas empaquetada aparte para contextos extendidos.
- Ejecucion optimizada en Apple Silicon via Metal 4 (NAX) y Quicksilver (qpk / qsrv / qwen4); no se declaran capacidades en CUDA en la documentacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta optimizado para Metal 4 y Quicksilver, con kernel int8 nativo y streaming de expertos desde SSD; adecuado para ejecutar Qwen4-35B-A3B en portatiles o equipos Mac sin GPU externa.
- Despliegue con memoria unificada limitada: el tronco a 6.625 bpw y los expertos a 4.625 bpw reducen el ancho de banda frente a cuantizaciones de 8 o 16 bits, permitiendo carga en memoria unificada de 32-64 GB junto con la tabla NGRAM-HINT4 transmitida por streaming.
- Investigacion en cuantizacion sub-8-bit: el motivo principal del repo, útil para reproducir la decodificacion bit-exacta frente a HINT8 y auditar la degradacion en KLD (autor reporta -35.2% vs oQ4e en sel-rp, -34.1% en sel-code y -31.6% en wikitext-2, con delta de +0.00065..+0.00089 KLD respecto a HINT8-E4-P4).
- Evaluacion de calidad en tareas de ciencia: los benchmarks del autor incluyen GPQA Diamond con 198 preguntas y muestreo del model card, útil para comparar la degradacion respecto al modelo original en contextos academicos.
- Sirve como referencia para pipelines de cuantizacion HINT: el diseño unificado de mscales row-major (formato [N, K/16]) y el empaquetado b256-plane 4+2 en tronco y 4-bit en expertos puede reutilizarse como plantilla para otros modelos bajo Quicksilver.
- Despliegue en entornos con disco como capa de memoria: cada experto enrutado vive en slices alineados a 16 KiB o 4 KiB que la implementacion Quicksilver puede paginar desde SSD; interesante para servir modelos MoE en hardware con RAM limitada.
- Analisis de compromiso precision-tamano: el pack ofrece una configuracion intermedia junto a HINT8-E4-P4 y HINT4-E2-P4, útil para estudiar la curva KLD frente a bits efectivos.

## Benchmarks y rendimiento

El autor reporta mediciones en Apple M5 Ultra sobre WikiText-2 (36 ventanas, 294.876 tokens, contexto 8.192, perplexity base 6.7305) y GPQA Diamond (198 preguntas, temperature 1.0, top_p 0.95, top_k 20, limite de salida 65.536 tokens). Los datos concretos de esta ficha no incluyen la tabla completa de resultados numericos, por lo que no se reproducen cifras absolutas.

| Metrica | Resultado |
|---|---|
| KLD WikiText-2 vs BF16 | No disponible en la informacion proporcionada |
| KLD sel-rp vs oQ4e | -35.2% (reportado por el autor) |
| KLD sel-code vs oQ4e | -34.1% (reportado por el autor) |
| KLD wikitext-2 vs oQ4e | -31.6% (reportado por el autor) |
| Delta KLD frente a HINT8-E4-P4 | +0.00065 a +0.00089 |
| GPQA Diamond | No disponible en la informacion proporcionada |

## Requisitos de hardware

- Tamanos en disco: 21.77 GiB (23.38 GB) el pack, mas 11.33 GiB (12.16 GB) de la tabla NGRAM-HINT4; 33.10 GiB en total. La VRAM necesaria para inferencia no esta declarada por el autor.
- GPU objetivo: Apple Silicon con Metal 4 / NAX; el autor referencia Apple M5 Ultra como plataforma de medicion. No se declaran requisitos para CUDA, A100, H100 o RTX 4090 en la documentacion disponible.
- El pack no se presenta como pensado para GPU de consumo Nvidia; su diseno depende de los tensor cores int8 de Metal 4 y del runtime Quicksilver.
- Opciones de despliegue: Quicksilver (qpk / qsrv / qwen4) con kernel HINT8/HINT6/HINT4; el autor menciona MLX como referencia de comparacion (oMLX 0.8.5) pero no se indica soporte directo de llama.cpp, vLLM ni Ollama para este pack.
- Latencia y throughput: no disponibles. El autor solo reporta que la decodificacion es bit-exacta respecto a HINT8 y que el streaming SSD de expertos elimina transposiciones en carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT6-E4-P4 | No disponible (base 35B-A3B) | No disponible | HINT6 tronco / HINT4 expertos / HINT8-BF16 sensibles | Apache 2.0 | Optimizado para Metal 4 y Quicksilver; 33.10 GiB en disco con tabla PLE |
| Qwen4-35B-A3B-HINT8-E4-P4 | No disponible | No disponible | HINT8 tronco | Apache 2.0 | Referencia de mayor calidad (delta KLD +0.00065..+0.00089 frente a este pack) |
| Qwen4-35B-A3B-HINT4-E2-P4 | No disponible | No disponible | HINT4 tronco y expertos | Apache 2.0 | Pack mas agresivo en compresion; tambien medido por el autor |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | No disponible | No disponible | oQ4e | No disponible | Referencia del autor; este pack reporta -31.6% a -35.2% KLD respecto a el, con oQ4e pesando 35.22 GB |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir del nombre del modelo.
- La cuantizacion HINT esta disenada para Metal 4/Quicksilver; su portabilidad a llama.cpp, vLLM o TGI no esta documentada y puede no ser funcional fuera de Apple Silicon.
- La tabla PLE NGRAM-HINT4 (12.16 GB) es un artefacto separado que debe descargarse; sin ella el modelo pierde el componente de n-gramas del paquete.
- El modelo base no declara idiomas soportados en el pack; no se garantiza cobertura multilingue mas alla del modelo original.
- No hay resultados publicados de GPQA ni de KLD absolutos en esta ficha; los porcentajes frente a oQ4e proceden del autor y deben tratarse como auto-reportados.
- Riesgo de alucinacion no evaluado especificamente para esta cuantizacion; la decodificacion bit-exacta frente a HINT8 reduce el riesgo de divergencia, pero no el del modelo base.
- Uso comercial permitido por Apache 2.0, con la obligacion de conservar los avisos de licencia y de respetar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El pack tiene muy baja adopcion (61 descargas, 1 like al momento de la consulta); no hay comunidad que haya validado la inferencia fuera del entorno del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT6-E4-P4
- Tabla PLE NGRAM-HINT4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de comparacion MLX: mlx-community/Qwen4-35B-A3B-oQ4e-mtp (enlazado en la model card del autor)
