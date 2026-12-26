# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantizacion comunitaria del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs, destinada a ejecutarse sobre aceleradores Tenstorrent Tensix (familia Blackhole y Wormhole) mediante el runtime tensix-runner y la pila tt-metal/ttnn. El repositorio no contiene pesos en formato convencional: empaqueta los pesos del decodificador de texto y de la cabeza LM en tiles de Tensix con precision block-floating-point mixta (bfloat4_b con bfloat8_b en determinadas capas), listos para su carga directa en hardware Tenstorrent.

La relevancia de esta publicacion es que demuestra una via de inferencia cuantizada a 4 bits por bloque sobre ASICs no-GPU, con una degradacion medida de 0,02167 de KL media y un 92,8 % de coincidencia top-1 frente al modelo en bf16 sobre 16.256 posiciones de texto en ingles y coreano. En una unica chip Blackhole p300c alcanza 3.934 tok/s de prefill (pp512) y 11,57 tok/s de generacion en batch 1, con 50 W de consumo y 3,931 J por token.

El modelo hereda la licencia MIT del modelo base y solo ofrece, segun la model card, capacidades de imagen-texto-a-texto en zh y en. El repositorio ocupa 9,4 GB y la cuantizacion afecta exclusivamente al decodificador de texto: el componente de vision del modelo base no se distribuye en este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base GLM-4.6V-Flash); pesos empaquetados en tiles de Tensix (block-floating-point) |
| Parametros totales | no disponible (el recuento no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point mixto: bfloat4_b en atencion y MLP down (bfloat8_b en capas 0-2); bfloat8_b en MLP gate/up; bf16 en el resto |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-mix-packed/` (desempaquetables a bf16 para Transformers con `tensix_bfp.packed unpack`); safetensors declarado como tag de libreria |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.6V-Flash, un modelo multimodal de la familia GLM-4V. Este paquete es una cuantizacion post-entrenamiento (el tag del repo indica `tensix-bfp-gptq`, es decir, GPTQ aplicado con esquema de bloques) que convierte los pesos del decodificador de texto y de la cabeza LM a una representacion de punto flotante por bloque compatible con los nucleos Tensix. La asignacion de precision es heterogenea: atencion y proyeccion down del MLP en bfloat4_b (bfloat8_b en las tres primeras capas), proyecciones gate y up del MLP en bfloat8_b y el resto en bf16, un compromiso que preserva las capas mas sensibles a la cuantizacion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se documenta en la model card el proceso de calibracion de la cuantizacion GPTQ ni el conjunto de datos usado para medir la divergencia KL (se menciona WikiText-2 y Wikipedia en coreano, 16.256 posiciones en total). El desempaquetado a bf16 esta soportado mediante la herramienta del repositorio XylolabsInc/tensix-bfp-gptq.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido grafico.
- Razonamiento multimodal multi-turno en chino e ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a zh y en segun la model card.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Audio: no disponible.
- Inferencia cuantizada a 4 bits por bloque sobre hardware Tenstorrent con paridad greedy verificada (32/32) en la ruta de texto frente al modelo de referencia.

## Casos de uso

- Inferencia de un VLM sobre ASICs Tenstorrent: el modelo esta empaquetado para tensix-runner (v0.2.0 o superior) y un unico chip Blackhole p300c, lo que permite desplegar un modelo de vision-lenguaje en entornos con limites estrictos de consumo (50 W en la medicion publicada).
- Procesamiento por lotes de descripciones de imagenes en ingles o chino: el prefill de 3.934 tok/s en pp512 hace viable el procesamiento de imagenes y prompts largos en modo eager sin necesidad de GPU.
- Evaluacion de cuantizacion post-entrenamiento sobre hardware no-GPU: el paquete incluye tablas de KL media (0,02167) y coincidencia top-1 (92,8 %) que sirven como referencia para reproducir experimentos de compresion a 4 bits.
- Prototipado de pipelines multimodal en entornos de investigacion con aceleradores abiertos, usando el desempaquetado a bf16 para llevar el mismo checkpoint a Transformers.
- Generacion de texto en produccion con consumo energético acotado: 3,931 J/token medidos permiten estimar el coste energetico de cargas de trabajo de generacion a batch 1 en despliegues con presupuesto de potencia.
- Integracion en flujos con agentes de codigo: la model card ofrece un prompt de arranque rapido para que un agente de programacion descargue y ejecute el modelo con tensix-runner, util para entornos de desarrollo reproducibles.
- Validacion de paridad funcional entre implementaciones: la paridad greedy 32/32 en la ruta de texto permite usar el paquete como referencia de correccion en pruebas de integracion de tt-metal y ttnn.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager, ttnn 0.83.0, ruta de texto):

| Metrica | Valor |
|---|---|
| pp512 | 3.934 tok/s |
| tg128 d0 | 11,57 tok/s |
| tg128 d4096 | 11,58 tok/s |
| Consumo | 50,0 W |
| Energia | 3,931 J/token |
| KL media (16.256 posiciones, WikiText-2 + Wikipedia coreano) | 0,02167 |
| Coincidencia top-1 | 92,8 % |
| Paridad greedy | 32/32 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Las cifras de KL y top-1 comparan la version cuantizada frente al modelo en bf16, no frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en su destino principal (ASIC Tenstorrent sin VRAM convencional). El paquete pesa 9,43 GB en disco; para uso en GPU tras desempaquetado a bf16 se requiere memoria proporcional al modelo base, cuyo tamano no esta disponible.
- Hardware objetivo: una unica chip Tenstorrent Blackhole p300c; la model card menciona Tensix, Blackhole y Wormhole como familias soportadas por la pila tt-metal/ttnn.
- GPU de consumo (RTX 4090 y similares): no soportado directamente por este paquete al estar en formato de tiles Tensix; requeriria desempaquetado a bf16 y un runtime alternativo.
- Opciones de despliegue: tensix-runner v0.2.0 o superior para inferencia en Tenstorrent; Transformers tras desempaquetar con `python -m tensix_bfp.packed unpack`; vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato empaquetado.
- Latencia y throughput: pp512 a 3.934 tok/s, tg128 a 11,57-11,58 tok/s segun profundidad de contexto (d0 y d4096), con 50 W y 3,931 J/token en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Cuantizacion | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tensix-BFP4-GateUp8 (este) | Tiles Tensix empaquetados | 1 chip Blackhole p300c | bfloat4_b/bfloat8_b/bf16 | KL 0,02167, top-1 92,8 %, 11,57 tok/s tg128 | MIT |
| zai-org/GLM-4.6V-Flash | Pesos del modelo base | GPU convencional | bf16 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| GLM-4.6V-Flash-Tenstorrent-Tensix | Tiles Tensix empaquetados | Tenstorrent Tensix con tensix-runner | block-floating-point | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos de calidad (MMLU, benchmarks multimodales) para establecer una comparativa de rendimiento frente a otros VLM de tamano comparable; la unica referencia cuantitativa es la divergencia KL frente al modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible: KL media de 0,02167 y 7,2 % de perdida de coincidencia top-1 frente a bf16 en las 16.256 posiciones evaluadas.
- Solo se empaquetan los pesos del decodificador de texto y la cabeza LM; el componente de vision del modelo base no se incluye en `bfp4-mix-packed/`, por lo que la pipeline image-text-to-text no es ejecutable solo con este paquete.
- Idiomas limitados a chino e ingles segun la model card; no hay evidencia de comportamiento en castellano.
- Formato propietario de tiles Tensix: no es cargable directamente por Transformers, vLLM, llama.cpp ni Ollama; requiere tensix-runner v0.2.0+ o desempaquetado a bf16.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de sesgos para esta cuantizacion; debe tratarse como un modelo generativo con los riesgos habituales de un VLM.
- Licencia MIT declarada por el modelo original, con cambios documentados en NOTICE; el proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento corresponden a una unica chip con batch 1 y decodificacion eager; el escalado a cargas de mayor concurrencia no esta documentado.
- La model card enlaza una ruta de descarga (`GLM-4.6V-Flash-Tenstorrent-Tensix`) distinta del identificador de este repositorio (`GLM-4.6V-Flash-Tensix-BFP4-GateUp8`), lo que puede provocar confusion al seguir el quickstart.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir de los 9,4 GB del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
