# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18

## Resumen

Muse-Glimmer-1.5-30B-B-Line-Mix-A18 es un pack de cuantizacion mixta de precision del modelo Muse-Glimmer-1.5-30B (atribuido a Meta en la model card, aunque el pack no esta respaldado por Meta), publicado por el usuario nxtlvltech. No es un modelo nuevo, sino una distribucion de pesos comprimidos de 18,157 GB (5,2151 bits por peso) que combina codecs ggml Q8_0 en embeddings y `lm_head`, Q6_K en los modulos de atencion y Q4_K ponderado por imatrix en el MLP. El pack contiene 418 modulos lineales de texto repartidos en 55 shards safetensors, junto con 209 normas en BF16.

El objetivo del pack es ofrecer un punto de compromiso tamano/calidad dentro de una comparativa de cuantizacion mixta: frente al checkpoint BF16, el error relativo L2 global es de 0,02008 (33,94 dB) y de 0,01782 ponderado por imatrix (34,98 dB). Segun la model card, su divergencia KL frente a Q8_0 es de 0,00822, inferior a la de cuantizaciones mixtas reportadas para el mismo modelo en configuraciones Vulkan/llama.cpp con muestras de evaluacion distintas.

Su relevancia practica es limitada hoy: no es un GGUF ni es cargable con `transformers` o llama.cpp, y requiere el kernel denso K-quant de B-Line, que no esta incluido en la version v1.4.0-preview. Es, por tanto, un artefacto de investigacion sobre formatos de cuantizacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B (segun nombre del modelo base); numero exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q8_0 (embedding, `lm_head`), Q6_K (atencion: q, k, v, o, gate), Q4_K ponderado por imatrix (MLP: gate, up, down); 5,2151 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card menciona un fichero LICENSE fuera de `SHA256SUMS`, sin especificar su contenido) |
| Formato de pesos | Safetensors por shards en layout `muse-quant-pack-v1` de B-Line (55 shards, 418 modulos + 209 normas BF16); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30.000 millones de parametros, de arquitectura interna no detallada en la informacion disponible. La model card no describe datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; unicamente indica que el modelo es de texto y que la torre de vision y el drafter DFlash-2 no se incluyen en este pack.

La innovacion tecnica del pack reside en la cuantizacion: se aplica una matriz de importancia (imatrix) generada con `llama-imatrix` (build CPU de llama.cpp) sobre un corpus publico de cinco dominios (codigo de Magicoder-Evol-Instruct-110K, matematicas de NuminaMath-CoT, chat de tulu-3-sft-mixture, prosa de cosmopedia-v2 y herramientas de hermes-function-calling-v1), con 80 chunks de 512 tokens (40.960 tokens en total) y 417 entradas de 13,35 MB. La imatrix se usa por columna en Q6_K y Q4_K; Q8_0 la ignora. El pack se evaluo en la ruta de referencia CPU/host de B-Line, con dequantizacion a BF16 y activaciones y KV en F32 (numerica equivalente a W4A16), re-decodificando los 418 modulos desde disco.

## Capacidades

- Generacion de texto en modo solo texto (la torre de vision no esta incluida).
- Razonamiento, codigo, matematicas y prosa: la evaluacion del pack cubre estas clases con KL por clase de 0,00512 (codigo), 0,00323 (hechos) y 0,01341 (prosa).
- Soporte de herramientas y function calling: el corpus de calibracion incluye hermes-function-calling-v1, lo que sugiere capacidad de tool calling en el modelo base, aunque no se documenta explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision y audio: no disponibles (vision explicitamente excluida del pack).

## Casos de uso

- Investigacion en cuantizacion de precision mixta: el pack sirve como punto de referencia reproducible (manifest.json con codecs, relL2/SQNR por tensor y por subrol, hashes SHA-256) para comparar esquemas Q8_0/Q6_K/Q4_K con imatrix frente a BF16 y Q8_0.
- Evaluacion de kernels K-quant en GPU: los packs B-Line son objetivo de formato para el futuro kernel denso K-quant en Arc GPU; este pack permite validar numerica y rendimiento cuando dicho kernel este disponible.
- Benchmarking de calidad bajo compresion: con 18,157 GB y 5,2151 bpw, es adecuado para medir la perdida de calidad (KL 0,00822 frente a Q8_0, 96,0 % de acuerdo top-1) en un presupuesto de memoria concreto.
- Calibracion de matrices de importancia: el metodo documentado (imatrix de 40.960 tokens sobre cinco dominios) es replicable para generar imatrix propias en otros modelos o corpus.
- Analisis de trade-offs de cuantizacion: comparar A18 frente a su hermano B22 (21,822 GB, KL 0,00196, exact-48 del 60 %) y frente al pack W4-g32 (16,106 GB) permite elegir el punto de la curva tamano/calidad.
- Referencia para pipelines de despliegue futuro: una vez exista el kernel denso K-quant en B-Line, el pack podria integrarse en flujos de inferencia local en GPU Arc con 18,2 GB de pesos.

## Benchmarks y rendimiento

Evaluacion del pack frente a BF16 y Q8_0 (87 contextos / 696 posiciones, 10 prompts de referencia, greedy-48):

| Arm | Tamano | KL vs BF16 [IC 95 %] | KL vs Q8_0 [IC 95 %] | Acuerdo top-1 | Task pass | Exact-48 | Token-acc |
|---|---:|---|---|---:|---:|---:|---:|
| A18 (este pack) | 18,157 GB | 0,00823 [0,0065; 0,0102] | 0,00822 [0,0065; 0,0101] | 96,0 % | 10/10 | 30 % | 51,7 % |
| B22 (`...-Mix-B22`) | 21,822 GB | 0,00189 [0,0014; 0,0024] | 0,00196 [0,0014; 0,0025] | 97,8 % | 10/10 | 60 % | 64,2 % |
| W4-native (Q8_0 + W4-g32 MLP) | 19,554 GB | 0,01337 | 0,01359 [0,0104; 0,0170] | 95,8 % | 9/10 | 30 % | 41,5 % |
| Todo Q8_0 (referencia) | 29,597 GB | 0,00013 [0,0001; 0,0002] | — | 99,7 % | — | — | — |
| W4-g32 RTN previo | 16,106 GB | 0,02671 | — | 94,5 % | 9/10 | 40 % | 57,3 % |

Datos adicionales de A18: top-1 sobre los 48 tokens generados del 80,89 % frente al 82,61 % de referencia (McNemar p = 0,0118); KL de vocabulario completo 0,00859. Comparaciones con cuantizaciones mixtas de terceros en Vulkan/llama.cpp (muestra distinta): A18 esta un 37 % por debajo de B70-Auto17G (0,0130 a 18,3 GB) y un 54 % por debajo de B70-Pro (0,0178 a 18,2 GB); B22 esta un 62 % por debajo de B70-Max (0,0051 a 21,8 GB). Ambos superan tambien a ggml-org Q4_K_M (0,0222). La model card advierte que la comparacion usa la misma definicion de metrica pero una muestra diferente.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 18,2 GB para los pesos en el layout del pack; en la ruta de referencia CPU/host se dequantiza a BF16 con activaciones y KV en F32, lo que eleva el consumo por encima de 30 GB.
- GPU recomendadas: no disponible; la model card menciona Arc GPU como objetivo futuro del kernel denso K-quant, pero hoy no es ejecutable en GPU.
- Cabe en GPU de consumo: no se documenta soporte; con 18,2 GB de pesos, solo cabria en tarjetas de 24 GB o mas si el kernel estuviera disponible.
- Opciones de despliegue: no es cargable con llama.cpp, Ollama, vLLM ni `transformers`; requiere el kernel denso K-quant de B-Line (Q8_0/Q6_K/Q4_K/Q5_K), ausente en B-Line v1.4.0-preview, cuya preview GPU solo ejecuta el pack W4-g32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Pack | Tamano | bpw | KL vs BF16 | KL vs Q8_0 | Task pass | Exact-48 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| A18 (este) | 18,157 GB | 5,2151 | 0,00823 | 0,00822 | 10/10 | 30 % | no disponible | safetensors B-Line, sin runtime GPU |
| B22 | 21,822 GB | no disponible | 0,00189 | 0,00196 | 10/10 | 60 % | no disponible | safetensors B-Line, sin runtime GPU |
| W4-g32 RTN | 16,106 GB | no disponible | 0,02671 | no disponible | 9/10 | 40 % | no disponible | pack publico B-Line |
| Todo Q8_0 | 29,597 GB | no disponible | 0,00013 | — | — | — | no disponible | referencia |

Los tres packs comparados son del mismo modelo base y del mismo autor; no se dispone de datos de modelos alternativos de 30B en la informacion proporcionada.

## Limitaciones y advertencias

- Formato no estandar: no es GGUF ni safetensors cargable por `transformers`; requiere el kernel denso K-quant de B-Line, no incluido en B-Line v1.4.0-preview. En GPU Arc es un objetivo de formato futuro, no una descarga ejecutable hoy.
- Numerica de evaluacion: los numeros de calidad se midieron en la ruta CPU/host con dequantizacion a BF16 y activaciones/KV en F32 (equivalente W4A16); no incluyen efectos de cuantizacion de activaciones ni de KV.
- Tamano de muestra reducido: 10 prompts y 696 posiciones; ademas, la comparacion con cuantizaciones de terceros usa muestras distintas, por lo que no es estrictamente equivalente.
- Trade-off divulgado: exact-48 (30 %) y token-acc (51,7 %) son inferiores al pack W4-g32 RTN (40 % / 57,3 %), aunque el task pass es mayor (10/10 frente a 9/10) y el KL es 3,2 veces menor.
- Sin vision: la torre de vision y el drafter DFlash-2 no estan incluidos; el pack es solo de texto.
- Licencia no disponible: la model card menciona un fichero LICENSE fuera de `SHA256SUMS`, pero no se especifica su contenido; no se puede confirmar el uso comercial.
- No respaldado por Meta: la model card indica explicitamente que el pack no procede de Meta ni esta avalado por ella.
- Idiomas y contexto no documentados: no hay informacion sobre cobertura linguistica ni longitud de contexto.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack hermano B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Pack W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Resultados de busqueda web: no relevantes (articulos sobre apps de ventas de garaje, sin relacion con el modelo).
