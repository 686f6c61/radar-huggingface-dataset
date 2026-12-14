# Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8

## Resumen

Granite-3.3-8b-instruct-Tensix-BFP8 es una version cuantizada del modelo ibm-granite/granite-3.3-8b-instruct, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que aplica un esquema de cuantizacion en block-floating-point con formato bfloat8_b sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16. El resultado se empaqueta como tiles nativos de Tensix (TT-NN) en lugar de safetensors convencionales, de modo que el modelo solo es cargable mediante el runtime tensix-runner o desempaquetable a bf16 para su uso con Transformers.

El modelo hereda las capacidades del Granite 3.3 de IBM: generacion de texto instructiva, razonamiento, codigo, soporte de tool calling y una ventana de contexto amplia orientada a aplicaciones empresariales. La contribucion de esta variante no esta en el modelado, sino en el despliegue: permite servir un modelo de 8B en hardware Tenstorrent con un coste energetico reducido (65,2 W en decodificacion segun la model card) y un rendimiento medido de 4.133 tok/s en prefill y 26,6 tok/s en decodificacion sobre un unico chip Blackhole.

Es relevante ahora porque abre la puerta a ejecutar LLMs de tamano medio en aceleradores alternativos a GPU, con una degradacion de calidad medida y acotada (KL medio de 0,00262 frente a BF16). La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.3 de IBM); pesos almacenados como tiles Tensix con cuantizacion block-floating-point bfloat8_b en atencion y MLP |
| Parametros totales | 8B (heredado del modelo base; recuento no verificado en esta variante) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atencion y MLP; bf16 en el resto de capas |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

Esta variante no introduce cambios en la arquitectura del modelo base: se trata de granite-3.3-8b-instruct de IBM, un transformer decoder-only de 8B parametros entrenado por IBM con datos multilingues y ajustado por instrucciones. Xylolabs aplica sobre el un proceso de cuantizacion post-entrenamiento (GPTQ con block-floating-point) que convierte las matrices de atencion y MLP al formato bfloat8_b, mientras que el resto de pesos permanece en bf16. Los pesos resultantes se almacenan como tiles nativos de Tensix, el formato de datos que consumen las NPU de Tenstorrent a traves de TT-NN.

La innovacion tecnica principal es el empaquetado en tiles y el esquema de cuantizacion por bloques, que permite cargar los pesos directamente en el acelerador sin conversion en tiempo de ejecucion. La model card reporta una divergencia media de KL de 0,00262 frente al modelo en BF16, calculada sobre 15.840 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Ademas, se verifico que 32 tokens generados con decodificacion greedy en el dispositivo coinciden con los de Transformers sobre los mismos pesos, y que las capas 0, 20 y 39 presentan una correlacion (PCC) de al menos 0,99997. No se detallan en la informacion disponible los datos de entrenamiento originales ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto instructiva y conversacional multi-turno, heredada de Granite 3.3.
- Razonamiento y resolucion de problemas en lenguaje natural.
- Generacion y comprension de codigo, con soporte para tareas de programacion.
- Matematicas y calculo simbolico basico.
- Soporte de tool calling y function calling (capacidad del modelo base).
- Capacidades multilingues (el modelo base de IBM es multilingue; la evaluacion de esta variante cubre ingles y coreano).
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers en GPU convencional.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un LLM de 8B en tarjetas Wormhole o Blackhole para entornos donde no se quiere depender de GPU NVIDIA, con un consumo medido de 65,2 W en decodificacion.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con la ventana de contexto del modelo base, ejecutandose en un nodo Tenstorrent de bajo consumo para servicios de chat siempre activos.
- Generacion de codigo en pipelines internos: integracion en herramientas de CI/CD o asistentes de desarrollo que aprovechen el tool calling del modelo base y se sirvan sobre NPU para reducir coste energetico.
- Procesamiento de documentos en lote: tareas de resumen, extraccion y clasificacion de texto ejecutadas en prefill de alto rendimiento (4.133 tok/s en pp512), adecuadas para volcados masivos de documentos.
- Prototipado e investigacion en aceleradores alternativos: banco de pruebas para estudiar el impacto de la cuantizacion BFP8 en la calidad de un modelo instructivo, con metricas de KL y PCC ya publicadas.
- Despliegue en el borde o en entornos con restricciones termicas: el bajo consumo por chip permite servir el modelo en infraestructura con presupuesto energetico limitado.
- Evaluacion comparativa de runtimes: uso del modelo para comparar tensix-runner frente a Transformers, ya que la model card documenta la equivalencia de salidas entre ambos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de una placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 4.133 |
| Primer token con prompt de 512 tokens (ms) | 123,9 |
| Decodificacion tg128 (tok/s) | 26,6 |
| Decodificacion a profundidad 4096 (tok/s) | 26,3 |
| Potencia en decodificacion (W) | 65,2 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 9,277 |
| KL medio frente a BF16 | 0,00262 |
| Posiciones evaluadas | 15.840 (WikiText-2 test y Wikipedia en coreano) |
| PCC por capa (0, 20, 39) | ≥ 0,99997 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones se realizaron en un chip Blackhole de una placa p300c.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en la memoria del acelerador Tensix. El tamano empaquetado es de 9,277 GB.
- GPU convencionales: solo si se desempaqueta a bf16 para Transformers; en ese caso se requiere una GPU con memoria suficiente para un modelo de 8B en bf16 (aproximadamente 16 GB, estimacion orientativa).
- Cabe en GPU de consumo: si se desempaqueta a bf16, si la GPU dispone de al menos 16 GB de memoria; en formato Tensix no se ejecuta en GPU.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para NPU Tenstorrent; Transformers tras desempaquetar con `tensix_bfp.packed` de tensix-bfp-gptq.
- Software requerido: TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.
- Latencia y throughput: primer token en 123,9 ms con prompt de 512 tokens; decodificacion de 26,6 tok/s a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tensix-BFP8 | 8B | no disponible | Tiles Tensix BFP8 | Apache 2.0 | NPU Tenstorrent |
| ibm-granite/granite-3.3-8b-instruct | 8B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones del mismo base (p. ej. GGUF Q4_K_M) | 8B | no disponible | GGUF | Apache 2.0 | CPU/GPU |

La comparativa se limita al modelo base y a formatos de cuantizacion estandar, ya que no se dispone de datos de rendimiento de tareas para esta variante. La ventaja diferencial frente al base es la ejecucion nativa en NPU Tenstorrent con una perdida de calidad medida de KL 0,00262; la desventaja es la dependencia exclusiva del runtime tensix-runner o del desempaquetado previo.

## Limitaciones y advertencias

- El formato de pesos es propietario de Tenstorrent (tiles Tensix); no se carga directamente con Transformers, vLLM ni llama.cpp sin desempaquetar a bf16.
- Requiere tensix-runner e4361257 o posterior y una version concreta de TT-NN, KMD y firmware; versiones distintas pueden no ser compatibles.
- La cuantizacion BFP8 introduce una divergencia frente a BF16 (KL medio 0,00262); en tareas sensibles a la precision puede ser necesario validar la salida.
- Solo se ha evaluado la calidad en ingles y coreano; el comportamiento en otros idiomas del modelo base no esta documentado en esta variante.
- Las mediciones de rendimiento corresponden a un unico chip Blackhole con batch 1 y relojes de fabrica; no se extrapolan a configuraciones multi-chip.
- No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad funcional debe asumirse igual a la del modelo base, no verificada de forma independiente.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) indicado por el autor.
- La model card menciona un identificador de descarga distinto (granite-3.3-8b-instruct-Tenstorrent-Tensix) del ID del repositorio; conviene verificar la ruta antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
- Commit de tensix-runner usado en las mediciones: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
