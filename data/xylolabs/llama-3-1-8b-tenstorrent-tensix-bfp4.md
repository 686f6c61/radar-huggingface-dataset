# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo meta-llama/Llama-3.1-8B, adaptada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs, que distribuye los pesos en formato de tiles Tensix propietario, empleando block floating point (bfloat4_b y bfloat8_b) en lugar de los formatos habituales de cuantizacion para GPU. El objetivo es permitir inferencia eficiente del modelo Llama 3.1 de 8.000 millones de parametros en hardware Tensix, un nicho de aceleracion alternativo a las GPU de NVIDIA o AMD.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica tipo GGUF o AWQ, sino de un empaquetado de pesos ligado a un runtime concreto (tensix-runner) y a una pila de software especifica (tt-metal, TT-NN, tt-forge). El repositorio incluye dos variantes: BFP4 (aproximadamente 6,985 GB empaquetados, con atencion y proyecciones gate/up del MLP en bfloat4_b, la proyeccion down del MLP en bfloat8_b y el resto en bf16) y BFP8 (aproximadamente 9,535 GB, con atencion y MLP en bfloat8_b). La model card reporta una divergencia media de KL frente a BF16 de 0,03860 para BFP4 y 0,00095 para BFP8.

El modelo hereda las capacidades del Llama 3.1 8B original: generacion de texto, razonamiento, codigo y soporte multilingue en ocho idiomas. No incorpora vision ni audio. Su publico objetivo son desarrolladores con acceso a hardware Tenstorrent que necesiten desplegar Llama 3.1 8B con bajo consumo energetico (la model card cita 71,9 W en decodificacion sobre un chip Blackhole).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B); pesos empaquetados como tiles Tensix con block floating point |
| Parametros totales | 8.000 millones (modelo base Llama 3.1 8B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128.000 tokens, pero la model card no lo confirma para esta version) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y gate/up del MLP, bfloat8_b en down del MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estandar pese a la etiqueta del repo; convertible a bf16 mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.1 8B de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y las innovaciones habituales de la familia Llama 3. La contribucion de Xylolabs no esta en el entrenamiento, sino en la cuantizacion post-entrenamiento (PTQ) mediante block floating point y en el empaquetado de los pesos como tiles Tensix. Segun la model card, el proceso se apoya en la herramienta tensix-bfp-gptq, que aplica GPTQ para producir los formatos bfloat4_b y bfloat8_b.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ya que se trata de un modelo derivado sin reentrenamiento. La innovacion tecnica principal es el uso de block floating point con exponente compartido por bloque, que permite representar pesos en 4 u 8 bits con un sesgo controlado. La model card reporta que las carpetas empaquetadas contienen valores identicos a la rejilla sin empaquetar salvo el signo del cero (-0,0 se carga como +0,0). La evaluacion de fidelidad se realizo sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Razonamiento y respuesta a preguntas de proposito general, heredados del Llama 3.1 8B.
- Generacion de codigo y asistencia en tareas de programacion.
- Matematicas y resolucion de problemas de varios pasos (sin modo de razonamiento explicito ni etiquetas think en la informacion disponible).
- Soporte multilingue limitado a los ocho idiomas declarados; no se documentan capacidades adicionales.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico en esta version cuantizada.
- No dispone de vision, audio ni otras modalidades.
- Inferencia sobre NPU Tenstorrent (Wormhole, Blackhole) mediante tensix-runner; tambien puede desempaquetarse a bf16 para su uso con Transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una TT-QuietBox 2 o una tarjeta p300c puede ejecutar Llama 3.1 8B en BFP8 a unas 4.662 tok/s en prefill (pp512) y 32 tok/s en decodificacion (tg128), con un consumo de 71,9 W, lo que resulta adecuado para entornos con restricciones energeticas o de refrigeracion.
- Servicio de chat de baja concurrencia: con 32 tok/s en decodificacion a batch 1, el modelo sirve para asistentes conversacionales internos o demos donde prime la eficiencia energetica sobre el throughput masivo.
- Procesamiento por lotes de documentos en ingles y otros idiomas europeos: la variante BFP4, con 6,985 GB empaquetados, reduce el espacio en memoria del acelerador y permite procesar lotes de resumenes o clasificacion de texto con una perdida de fidelidad controlada (KL medio de 0,03860).
- Evaluacion e investigacion en cuantizacion: util para estudiar el impacto de block floating point frente a formatos como Q4_K_M, ya que la model card publica la metodologia de medicion de KL y los scripts de desempaquetado.
- Prototipado de pipelines de generacion de codigo: el modelo base conserva capacidad de programacion, y la version BFP8 mantiene una divergencia minima frente a BF16 (KL de 0,00095), lo que la hace apta para autocompletado o generacion de tests en entornos de desarrollo.
- Educacion y experimentacion con arquitecturas alternativas: permite a investigadores comparar el rendimiento de Llama 3.1 8B en NPU Tensix frente a GPU, con metricas publicadas de prefill, decodificacion y potencia.
- Traduccion y generacion multilingue moderada: los ocho idiomas declarados cubren casos de soporte basico en espanol, portugues, frances, italiano y aleman, aunque sin garantias especificas de calidad por idioma.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Los datos disponibles son de fidelidad de cuantizacion y de rendimiento en hardware.

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,985 | 9,535 |
| KL medio frente a BF16 | 0,03860 | 0,00095 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de una placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 4.662 |
| Primer token con prompt de 512 tokens (ms) | 109,8 |
| Decodificacion tg128 (tok/s) | 32,0 |
| Decodificacion a profundidad 4096 (tok/s) | 30,2 |
| Potencia en decodificacion (W) | 71,9 |

La model card indica que, en dispositivo, 32 tokens con decodificacion greedy coinciden con transformers sobre los mismos pesos, y que las capas 0, 16 y 31 alcanzan una PCC de al menos 0,99996.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para ejecucion directa en GPU.
- Memoria: las carpetas empaquetadas ocupan 6,985 GB (BFP4) y 9,535 GB (BFP8), lo que condiciona la memoria disponible en el acelerador; el repo completo mide 14,4 GB.
- GPU: no aplica para los pesos empaquetados. Para usar el modelo en GPU es necesario desempaquetar a bf16 con tensix_bfp.packed y cargarlo con Transformers, lo que requiere aproximadamente 16 GB en bf16.
- Consumer GPU: no es la via de despliegue prevista; tras el desempaquetado a bf16 cabria en GPU con 16 GB o mas de VRAM, pero sin las ventajas de rendimiento del hardware Tensix.
- Despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0) para NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4.662 tok/s (pp512), 109,8 ms hasta el primer token con prompt de 512 tokens, decodificacion de 32 tok/s (tg128) y 30,2 tok/s a profundidad 4096, con 71,9 W de consumo en decodificacion sobre Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Tenstorrent-Tensix-BFP4 | 8.000 M | no disponible | Tiles Tensix BFP4/BFP8 para NPU Tenstorrent | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B | 8.000 M | 128.000 tokens | safetensors bf16, GPU/CPU | Llama 3.1 Community |
| Cuantizaciones GGUF de Llama 3.1 8B (por ejemplo Q4_K_M) | 8.000 M | 128.000 tokens | GGUF, llama.cpp en CPU/GPU | Llama 3.1 Community |
| Cuantizaciones AWQ/GPTQ de Llama 3.1 8B | 8.000 M | 128.000 tokens | safetensors cuantizados, GPU | Llama 3.1 Community |

La diferencia clave frente a las alternativas es el soporte de hardware: las variantes GGUF, AWQ y GPTQ estan pensadas para CPU o GPU, mientras que esta version solo es directamente utilizable en NPU Tenstorrent. En fidelidad, el KL medio de BFP8 (0,00095) es muy bajo, mientras que BFP4 (0,03860) prioriza el ahorro de memoria. No se dispone de comparaciones de calidad (MMLU, HumanEval) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware y software propietario: los pesos empaquetados solo cargan con tensix-runner sobre NPU Tenstorrent; no son utilizables directamente en GPU, CPU ni en frameworks estandar.
- La etiqueta del repositorio incluye "safetensors", pero los formatos reales son tiles Tensix (tensix_pack.json, quant4.json); conviene no asumir compatibilidad con el ecosistema Transformers sin desempaquetar.
- Perdida de fidelidad en BFP4: el KL medio de 0,03860 frente a BF16 implica degradacion medible en la distribucion de salida, mayor que en BFP8 (0,00095); para tareas sensibles conviene usar BFP8.
- La evaluacion de KL se limita a 8.184 posiciones de ingles y coreano, por lo que no cubre los ocho idiomas declarados ni dominios especializados.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B; no se documentan mitigaciones adicionales.
- Sesgos: no se publica informacion sobre sesgos especificos de esta version cuantizada; se heredan los del modelo base.
- Licencia Llama 3.1 Community: el uso comercial esta permitido con condiciones (incluida la politica de uso aceptable y obligaciones de atribucion "Built with Llama"); es necesario revisar LICENSE y USE_POLICY.md antes de desplegar en produccion.
- El modelo no incorpora tool calling ni capacidades agenticas documentadas; no debe asumirse su disponibilidad.
- El repositorio ha cambiado de estructura varias veces (fusion de BFP4 y BFP8, eliminacion de carpetas sin empaquetar en diciembre de 2026), lo que puede romper scripts de descarga basados en rutas antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Repositorio de referencia de tensix-runner (commit citado): https://github.com/XylolabsInc/tensix-runner/tree/9f980586303b96b43d51c831289e1543c7ad447f
