# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de los pesos del Llama 3.1 8B original en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix, empaquetados como tiles TT-NN para su carga directa con la herramienta tensix-runner.

El interes de esta publicacion radica en que permite ejecutar un transformer de 8.000 millones de parametros sobre aceleradores Tenstorrent con una huella de memoria notablemente reducida (6,985 GB en la variante BFP4 empaquetada frente a los aproximadamente 16 GB en BF16), manteniendo una divergencia de distribucion medida en 0,03860 de KL medio respecto a BF16 sobre 8.184 posiciones de texto. La variante BFP8 ofrece una fidelidad mucho mayor (0,00095 de KL medio) a costa de 9,535 GB.

El modelo hereda la arquitectura, el contexto y las capacidades del Llama 3.1 8B original: transformer decoder de 8B parametros con ventana de contexto de 128.000 tokens y soporte multilingue declarado para ocho idiomas. La licencia es la Llama 3.1 Community License, con las restricciones habituales de la familia Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1 8B), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.000 millones (modelo base Llama 3.1 8B; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B) |
| Tipos de cuantizacion | BFP4 (attention y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, resto bf16); BFP8 (attention y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun model card; el campo language del repo solo declara en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); conversion a bf16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.1 8B: un transformer decoder denso con atencion por grupos (GQA), 32 capas, 8.192 dimensiones de embedding y 128.000 tokens de contexto, entrenado originalmente por Meta con datos multilingues y ajuste por RLHF/DPO. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en GPTQ adaptada al formato block floating point de Tensix, donde los pesos se agrupan en bloques que comparten un exponente comun y mantienen mantisas de 4 u 8 bits.

La innovacion tecnica reside en el empaquetado nativo como tiles TT-NN, que evita la conversion en tiempo de carga y permite que tensix-runner ejecute el modelo directamente sobre la NPU. En la variante BFP4 se combinan precisiones: las proyecciones de atencion y las capas gate/up del MLP usan bfloat4_b, mientras que la proyeccion down del MLP usa bfloat8_b para limitar la degradacion, y el resto de tensores permanece en bf16. Los pesos empaquetados son identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas declarados (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento, codigo y matematicas heredados del Llama 3.1 8B base, sujetos a la degradacion introducida por la cuantizacion.
- Soporte de tool calling y function calling propio del Llama 3.1.
- Capacidad de afrontar conversaciones multi-turno y contextos largos de hasta 128.000 tokens.
- Inferencia determinista en dispositivo: 32 tokens con decodificacion greedy coinciden con la salida de transformers sobre los mismos pesos (en un caso difieren, con los dos logits superiores a menos de un paso de bfloat16).
- Verificacion de fidelidad por capas: las capas 0, 16 y 31 presentan un PCC de al menos 0,99996 respecto a la referencia.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue de un LLM de 8B en hardware Tenstorrent: la razon de ser de esta publicacion es ejecutar Llama 3.1 8B sobre NPU Wormhole o Blackhole sin GPU, con la variante BFP4 ocupando 6,985 GB y la BFP8 9,535 GB.
- Inferencia de bajo consumo energetico: la medicion en un chip Blackhole (TT-QuietBox 2) reporta 71,9 W en decodificacion, lo que hace viable el despliegue en entornos con presupuesto termico o electrico restringido.
- Servicio de chat con contexto largo: los 128.000 tokens del modelo base permiten resumir documentos extensos o mantener historiales de conversacion amplios, siempre que la memoria del dispositivo lo permita.
- Generacion de codigo asistida: el modelo base soporta instrucciones de programacion y tool calling, util para integrar en pipelines de desarrollo sobre infraestructura Tenstorrent.
- Procesamiento por lotes en ingles y otros idiomas europeos: la fidelidad de BFP8 (KL medio de 0,00095) lo hace adecuado para tareas donde la salida debe aproximarse estrechamente a BF16.
- Evaluacion e investigacion de cuantizacion: los propios datos de KL y las comparaciones con rivales (recogidas en BENCHMARKS.md del repositorio) sirven para estudiar el impacto de BFP4/BFP8 en modelos Llama.
- Prototipado en entornos con NPU dedicada: tensix-runner permite lanzar consultas desde linea de comandos, lo que facilita pruebas rapidas sin infraestructura GPU.

## Benchmarks y rendimiento

Rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip de una placa p300c, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.662 |
| Primer token con prompt de 512 tokens (ms) | 109,8 |
| Decodificacion tg128 (tok/s) | 32,0 |
| Decodificacion a profundidad 4096 (tok/s) | 30,2 |
| Potencia en decodificacion (W) | 71,9 |

Fidelidad respecto a BF16 (KL medio sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 6,985 | 0,03860 |
| BFP8 (`bfp8-packed/`) | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para GPU convencional en su formato empaquetado.
- Huella en dispositivo: 6,985 GB para BFP4 y 9,535 GB para BFP8 (tamano de carpeta empaquetada).
- Software: tensix-runner en version e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0 segun las mediciones).
- Despliegue alternativo: desempaquetado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para cargar en transformers; en ese caso se requiere memoria equivalente a un Llama 3.1 8B en bf16 (aproximadamente 16 GB).
- No cabe en GPU de consumo en formato empaquetado; para GPU habria que usar el checkpoint bf16 resultante o recurrir a otras cuantizaciones del modelo base.
- Rendimiento medido: 32,0 tok/s de decodificacion y 4.662 tok/s de prefill en un chip Blackhole con 71,9 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Llama-3.1-8B-Tensix-BFP4-Down8 (esta ficha) | 8B | 128.000 | BFP4/BFP8 empaquetado para Tensix | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B (base) | 8B | 128.000 | bf16, GPU/CPU | Llama 3.1 Community |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8B | 128.000 | GGUF, CPU/GPU | Llama 3.1 Community |

La referencia Q4_K_M citada en la model card se usa como limite de tolerancia (el KL medio no debe superar 1,5 veces el de esa cuantizacion), pero no se aportan sus valores numericos. No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de tareas con otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de 0,03860 de KL medio respecto a BF16, lo que puede degradar tareas sensibles a la precision (matematicas, codigo, razonamiento encadenado).
- El formato empaquetado solo es utilizable con tensix-runner sobre hardware Tensix; fuera de ese ecosistema hay que desempaquetar a bf16, perdiendo la ventaja de memoria.
- El campo language del repositorio solo declara ingles, pese a que la model card lista ocho idiomas; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Riesgo de alucinacion inherente al Llama 3.1 8B base, no mitigado por la cuantizacion.
- Uso comercial sujeto a la Llama 3.1 Community License y su Acceptable Use Policy, con las restricciones de la familia Llama (incluido el requisito de atribucion "Built with Llama").
- El recuento de parametros no esta verificado en esta ficha; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Las mediciones de rendimiento corresponden a una configuracion concreta (un chip Blackhole, batch 1, sin MTP) y no garantizan el mismo throughput en otras configuraciones.
- Los pesos empaquetados normalizan -0.0 a +0.0, una diferencia sin impacto practico pero relevante para comparaciones bit a bit.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
