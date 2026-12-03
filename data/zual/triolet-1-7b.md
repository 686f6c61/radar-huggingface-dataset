# Zual/Triolet-1.7B

## Resumen

Triolet-1.7B es un modelo de lenguaje de 1.728 millones de parametros desarrollado en el LISN (Laboratoire Interdisciplinaire des Sciences du Numerique) de la Universidad Paris-Saclay. Se trata de un destilado del modelo LiquidAI/LFM3-1.7B en pesos ternarios (-1, 0, +1), un esquema de cuantizacion extrema que reduce el peso distribuido a unos 354,5 MB en su variante para motor de navegador, aproximadamente una decima parte del checkpoint BF16 original.

El modelo esta pensado para ejecucion local y en el navegador: incluye un motor en C/WebAssembly con activaciones int8 que funciona sin servidor y de forma offline, alcanzando 20,7 tokens por segundo en un iPhone 11. Mantiene la mayor parte de la calidad de su modelo profesor (media de 67,3 frente a 78,0 en nueve benchmarks) y supera a otros modelos ternarios comparables como Ternary-Bonsai-2-2B y BitNet b1.58 2B.

La relevancia actual reside en la combinacion de entrenamiento consciente de cuantizacion (QAT), destilacion desde un modelo denso y un formato de pesos ternarios que permite desplegar un modelo conversacional con razonamiento en dispositivos muy limitados, sin GPU ni conexion de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de LiquidAI/LFM3-1.7B) con pesos ternarios (-1, 0, +1) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun protocolo de evaluacion del autor) |
| Tipos de cuantizacion | Ternaria (QAT, int8 en activaciones para motor WASM); GGUF BF16, Q2_0 y PTQ1_0; MLX |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | lfm1.0 (licencia "other", heredada del modelo base) |
| Formato de pesos | safetensors (BF16), binario de motor WASM (.bin), GGUF, MLX |

## Arquitectura y entrenamiento

Triolet-1.7B parte de LiquidAI/LFM3-1.7B, un transformer denso de 1.700 millones de parametros, y se obtiene mediante destilacion con entrenamiento consciente de cuantizacion (QAT) hacia pesos ternarios. El proceso incorpora transformadas de Hadamard (etiqueta `hadamard`) para mejorar la distribucion de los pesos antes de la cuantizacion, una tecnica habitual para reducir el error de cuantizacion extrema. El resultado es un checkpoint ternario que se distribuye tanto en formato denso BF16 de referencia como en formatos optimizados para inferencia (motor WASM con activaciones int8, GGUF y MLX).

El autor declara una auditoria de contaminacion en la que se detectaron fragmentos de 7 soluciones de referencia de HumanEval+ en los prompts de entrenamiento, motivo por el cual esa metrica se mantiene fuera de la media agregada. Tambien se realizo una segunda ejecucion con semilla distinta y una comprobacion de fidelidad del motor de navegador frente a la referencia BF16: en 304 preguntas de GSM8K, MATH-500 e IFEval, el motor int8 resolvio tantas como la referencia BF16 (265 en ambos casos). Los detalles completos estan en el archivo TECHNICAL.md del repositorio.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento multi-paso con modo "thinking" activado (hasta 32.768 tokens generados en evaluacion).
- Razonamiento matematico: GSM8K y MATH-500 con resultados altos para su tamano.
- Generacion de codigo: evaluado en LiveCodeBench v6 y HumanEval+.
- Seguimiento de instrucciones: IFEval, IFBench y Multi-IF (multi-turno).
- Razonamiento cientifico y de sentido comun: GPQA Diamond y MuSR.
- Ejecucion en navegador mediante motor C/WebAssembly con activaciones int8, sin servidor y offline.
- Despliegue en Apple MLX y en llama.cpp mediante GGUF.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en navegador sin backend: el motor WASM de 354,5 MB permite ofrecer un chatbot que funciona offline en la propia pagina, sin coste de servidor ni envio de datos del usuario a terceros.
- Aplicaciones moviles de razonamiento local: con 20,7 tokens/s en un iPhone 11, el modelo puede alimentar asistentes de resolucion de problemas matematicos o de logica en el dispositivo, preservando la privacidad.
- Educacion y tutoria de matematicas: sus resultados en GSM8K (90,1) y MATH-500 (83,6) lo hacen adecuado para explicar y resolver problemas paso a paso en frances e ingles.
- Generacion de codigo asistida en entornos con recursos limitados: con 89,0 en HumanEval+ y 27,4 en LiveCodeBench v6, puede emplearse para autocompletado o explicacion de fragmentos en portatiles sin GPU.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible para estudiar QAT ternario, destilacion y fidelidad de motores int8 frente a BF16.
- Despliegue en dispositivos embebidos o edge: los formatos GGUF (desde 0,86 GB) y MLX (0,92 GB) permiten integrarlo en pipelines de llama.cpp o en equipos Apple con memoria unificada.
- Filtrado y clasificacion de instrucciones: su alta puntuacion en IFEval (92,1) lo hace util para validar el cumplimiento de restricciones en prompts dentro de sistemas mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (protocolo EvalScope + vLLM, thinking activado, temperatura 0,6, top-p 0,95, hasta 32.768 tokens generados, respuesta final evaluada; errores estandar entre parentesis).

| Benchmark | Triolet-1.7B | Ternary-Bonsai-2-2B | Ternary-Bonsai-1.7B | BitNet b1.58 2B | LFM3-1.7B (BF16) |
|---|---:|---:|---:|---:|---:|
| IFEval | 92,1 (1,2) | 87,4 | 73,0 | 53,0 | 94,6 |
| IFBench | 55,7 (3,0) | 48,2 | 19,1 | 12,4 | 68,4 |
| Multi-IF (turn 1, strict) | 88,1 (0,5) | 82,8 | 64,6 | n/a | 91,7 |
| GSM8K | 90,1 (0,8) | 81,7 | 65,3 | 70,4 | 93,5 |
| MATH-500 | 83,6 (1,7) | 78,4 | 51,6 | 42,6 | 97,0 |
| MMLU-Redux | 70,3 (0,6) | 67,9 | 53,7 | 46,1 | 79,8 |
| MuSR | 59,7 (1,8) | 59,0 | 47,8 | 37,8 | 61,2 |
| GPQA Diamond | 38,9 (3,5) | 36,9 | 30,3 | 23,2 | 61,1 |
| LiveCodeBench v6 | 27,4 (3,4) | 18,3 | 9,1 | 3,4 | 54,9 |
| Media de los nueve | 67,3 | 62,3 | 46,1 | 36,2 | 78,0 |
| HumanEval+ | 89,0 (2,4) | 51,8 | 44,5 | 34,1 | 91,5 |

Notas del autor: HumanEval+ se puntua con el mismo script para todos los modelos y queda fuera de la media por la auditoria de contaminacion. BitNet b1.58 2B se ejecuto con llama.cpp a su contexto nativo de 4.096 tokens y sin thinking, por lo que su media cubre ocho benchmarks. Ternary-Bonsai-1.7B se limito a 30.720 tokens generados.

## Requisitos de hardware

- Inferencia en navegador: motor C/WebAssembly de 354,5 MB mas tokenizer de 3,9 MB, sin GPU; 20,7 tokens/s medidos en un iPhone 11.
- Inferencia en BF16: el checkpoint denso ocupa 3,46 GB, por lo que requiere al menos unos 4 GB de VRAM o memoria unificada para caber comodamente.
- GGUF: el rango de 0,86 a 3,47 GB permite ejecucion en CPU con llama.cpp, desde equipos modestos (variantes Q2_0 y PTQ1_0) hasta configuraciones con mas margen (BF16).
- MLX: paquete de 0,92 GB para equipos Apple con memoria unificada.
- GPU recomendadas: no disponibles de forma explicita en la informacion; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede alojar la variante BF16, y las variantes cuantizadas caben en GPUs de gama baja o en CPU.
- Opciones de despliegue: Transformers, vLLM (usado en la evaluacion), llama.cpp, MLX y el motor propio WASM.
- Latencia y throughput: 20,7 tokens/s en iPhone 11 con el motor WASM; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (9 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Triolet-1.7B | 1,7 B (ternario) | 32.768 | 67,3 | lfm1.0 | Hugging Face, WASM, GGUF, MLX |
| Ternary-Bonsai-2-2B | 2 B (ternario) | no disponible | 62,3 | no disponible | Hugging Face |
| Ternary-Bonsai-1.7B | 1,7 B (ternario) | no disponible | 46,1 | no disponible | Hugging Face |
| BitNet b1.58 2B | 2 B (ternario) | 4.096 (nativo en llama.cpp) | 36,2 (8 benchmarks) | no disponible | Hugging Face |
| LFM3-1.7B (BF16) | 1,7 B (BF16) | no disponible | 78,0 | lfm1.0 | Hugging Face |

Triolet-1.7B supera a los tres modelos ternarios comparables en la media agregada y se queda a 10,7 puntos de su profesor BF16, con un peso distribuido aproximadamente diez veces menor.

## Limitaciones y advertencias

- La licencia lfm1.0 es una licencia "other" heredada del modelo base; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Solo se declaran frances e ingles como idiomas soportados; el rendimiento en castellano no esta documentado.
- El modelo es un destilado ternario: pierde calidad frente al profesor BF16 en todos los benchmarks, con caidas notables en MATH-500 (83,6 frente a 97,0), GPQA Diamond (38,9 frente a 61,1) y LiveCodeBench v6 (27,4 frente a 54,9).
- La auditoria de contaminacion detecto fragmentos de soluciones de HumanEval+ en los prompts de entrenamiento, por lo que esa metrica puede estar inflada y no debe usarse como referencia limpia.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false`).
- Riesgo de alucinacion inherente a un modelo de 1,7 B, especialmente en conocimiento factual y razonamiento cientifico avanzado.
- El contexto de 32.768 tokens se uso en evaluacion, pero no se detalla el comportamiento en longitudes cercanas al limite.
- No se documentan capacidades de tool calling, vision ni audio, lo que limita su uso en pipelines de agentes con herramientas.
- El motor WASM con activaciones int8 mostro una fidelidad equivalente a BF16 en la muestra evaluada, pero no se garantiza para todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zual/Triolet-1.7B
- Demo en navegador: https://triolet.pages.lisn.upsaclay.fr/
- Articulo tecnico (ingles): https://triolet.pages.lisn.upsaclay.fr/triolet-en.html
- Articulo tecnico (frances): https://triolet.pages.lisn.upsaclay.fr/triolet.html
- Codigo fuente del motor y la pagina: https://gitlab.lisn.upsaclay.fr/triolet/triolet.pages.lisn.upsaclay.fr
- Detalles tecnicos (TECHNICAL.md): https://huggingface.co/Zual/Triolet-1.7B/blob/main/TECHNICAL.md
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
