# TheCacheIsALie/RidgeFill-Projector-Qwen3-8B

## Resumen

RidgeFill-Projector-Qwen3-8B es un conjunto de "mapas ridge" (proyectores lineales) para el modelo Qwen3-8B de Alibaba, publicados por el usuario TheCacheIsALie. No es un modelo de lenguaje en si: son pesos auxiliares que permiten acelerar la fase de prefill en llama.cpp mediante la tecnica RidgeFill, descrita en el articulo de Dylan Johnston y Robert P Smith (preprint, 2026). El paquete contiene cuatro variantes de mapas en safetensors (correspondientes a los splits 9, 13, 18 y 22 de 36 capas) y dos conversiones a GGUF del split 13, que es el recomendado por el autor.

La idea central es que las capas inferiores del transformer se ejecutan de forma exacta hasta un punto de corte (split). Para el resto de capas superiores, un mapa ridge por capa predice la entrada de esa capa a partir del estado de la capa de corte, y la capa escribe su cache KV a partir de esa prediccion en lugar de ejecutarse completa. Los mapas se ajustan una sola vez en forma cerrada sobre texto de calibracion, sin entrenamiento adicional ni descarte de tokens. La cola final del prompt y todos los pasos de decodificacion se ejecutan con el modelo completo.

El interes practico es que se trata de un metodo de aceleracion del prefill sin reentrenar el modelo base, con una mejora reportada de +49,6 puntos en RULER de region rellenada frente al relleno identidad. El precio es un aumento medible de la perplejidad (de 8,1460 a 9,2040 en F16 a -c 8192, por ejemplo), por lo que es una herramienta de compromiso entre velocidad y fidelidad, no una mejora gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas ridge lineales (proyectores) sobre Qwen3-8B; el modelo base es un transformer denso |
| Parametros totales | 385.970.176 (pesos del proyector, safetensors); el modelo base Qwen3-8B tiene 8B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no especificada para el proyector; el ejemplo de uso emplea -c 32768 con cola exacta de 8192 tokens |
| Tipos de cuantizacion | bf16 y Q8_0 (GGUF del split 13); safetensors en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El proyector no es un modelo generativo, sino un conjunto de matrices ridge ajustadas en forma cerrada. Para cada capa posterior al split se ajusta un mapa que predice la entrada de esa capa a partir del estado de la capa de corte. El ajuste se realizo sobre 845.043 filas con lambda = 0,01 (0,003 en el split 18), en una sola pasada sobre texto de calibracion, usando la implementacion de referencia `code/kva` del repositorio de datos. No hay entrenamiento por gradiente, ni RLHF, ni DPO.

El diseno procede de DeepSeek-V4.1-Flash, donde la proyeccion se entrena dentro del modelo. La variante de kishida (Q3-8B-KVA-Projector) la retrofito sobre Qwen3-8B con cabezas de clave y valor entrenadas; RidgeFill, en cambio, usa una solucion en forma cerrada. En Qwen3-8B el error se concentra tanto en claves como en valores, y el modelo normaliza sus claves. El articulo senala que, en este modelo, la seleccion de filas exactas por atencion reduce la recuperacion en la region rellenada (de 93,7 a 89,9), mientras que filas aleatorias del mismo numero no lo hacen, por lo que debe usarse el relleno simple.

## Capacidades

- Aceleracion del prefill de Qwen3-8B en llama.cpp mediante el fork `llama.cpp-ridgefill`.
- Prediccion de la cache KV de capas superiores a partir de una capa de corte, sin ejecutar esas capas completas.
- Cuatro profundidades de split (9, 13, 18 y 22 de 36 capas) para distintos compromisos velocidad/fidelidad.
- Conversion GGUF del split 13 en bf16 y Q8_0, lista para el fork.
- Soporte de cola exacta configurable (`--ridgefill-tail`) para preservar los ultimos tokens del prompt.
- No aporta capacidades generativas propias: hereda las de Qwen3-8B (texto, razonamiento, codigo, tool calling, multilingue) con la fidelidad degradada descrita.

## Casos de uso

- Servicio de inferencia con prompts largos: en escenarios de RAG o resumen de documentos donde el prefill domina la latencia, aplicar RidgeFill con split 13 reduce el trabajo de las capas superiores y puede bajar el tiempo hasta el primer token, a costa de una perplejidad algo mayor.
- Procesamiento por lotes de documentos extensos: para tareas de extraccion o clasificacion donde la calidad tolera pequenas perdidas, el relleno simple con cola exacta de 8192 tokens permite procesar ventanas de 32K en una RTX 4090.
- Evaluacion comparativa de tecnicas de aceleracion: el paquete incluye mapas a cuatro splits, lo que permite medir el compromiso velocidad/fidelidad de forma controlada en un mismo modelo base.
- Despliegue en hardware de consumo: el GGUF Q8_0 del split 13 (410 MB) se suma a una cuantizacion Q4_K_M del modelo base, manteniendo el conjunto dentro de los 24 GB de una RTX 4090 segun las mediciones del autor.
- Investigacion sobre cache KV y prefill: sirve como material reproducible (con hashes SHA256 y ajuste documentado) para estudiar metodos de relleno de cache sin entrenamiento.
- Prototipado de pipelines de agentes con contexto largo: al reducir el coste del prefill, facilita iterar sobre prompts de decenas de miles de tokens en entornos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

Resultados del estudio de referencia del articulo (cola exacta de 4096 tokens):

| Medida | Valor |
|---|---|
| RULER de region rellenada, RidgeFill menos relleno identidad, split 13 (138 muestras, 8K a 32K) | +49,6 [+43,3, +56,2] puntos |
| Perdida de tokens clave, RidgeFill menos relleno identidad, split 13 | -0,400 [-0,634, -0,159] nats |
| Perdida de tokens nuevos frente a exacto, splits 9 / 13 / 18 / 22 | +0,042 / +0,044 / +0,030 / +0,023 nats |

Mediciones en llama.cpp (RTX 4090 24 GB, CUDA 12.4, flash attention, cache KV F16, wikitext-2, T = 4096; ejecucion parcial, sin medidas de velocidad):

| Modelo, mapas | -c 8192 | -c 16384 | -c 32768 |
|---|---|---|---|
| F16, mapas bf16 | 8,1460 → 9,2040 | 7,8723 → 8,5907 | no ejecutado |
| F16, mapas Q8_0 | 8,1460 → 9,1869 | 7,8723 → 8,5772 | no ejecutado |
| Q4_K_M, mapas bf16 | 8,2910 → 9,3850 | 8,0030 → 8,8144 | 8,6749 → 9,2728 |
| Q4_K_M, mapas Q8_0 | 8,2910 → 9,3602 | 8,0030 → 8,8038 | 8,6749 → 9,2676 |

NLL de cola (ultimos 4095 tokens, Q4_K_M, 8K, 35 ventanas): 2,112 → 2,236 nats por token. Concordancia con la implementacion de referencia en PyTorch (GGUF bf16, ultimas 256 posiciones): KL 0,0016 a 8K (suelo de ruido 0,0008) y 0,0018 a 16K (suelo 0,0010).

## Requisitos de hardware

- VRAM adicional para los mapas: 772 MB en bf16 y 410 MB en Q8_0 para el split 13; los splits 9, 18 y 22 ocupan entre 906 MB y 470 MB en safetensors.
- GPU recomendada segun las mediciones del autor: una RTX 4090 de 24 GB con CUDA 12.4 y flash attention activado.
- Cabe en GPU de consumo: si, el ejemplo oficial usa una RTX 4090 con Qwen3-8B en Q4_K_M y contexto de 32768.
- Despliegue: exclusivamente mediante el fork `llama.cpp-ridgefill` (compilado segun RIDGEFILL.md); no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no medidos (la ejecucion se detuvo antes de las pruebas de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RidgeFill-Projector-Qwen3-8B | 386 M (proyector) | no especificado | Relleno de cache en forma cerrada, sin entrenamiento | Apache 2.0 | Hugging Face |
| Q3-8B-KVA-Projector (kishida) | no disponible | no disponible | Cabezas de clave y valor entrenadas sobre Qwen3-8B | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash (proyeccion integrada) | no disponible | no disponible | Proyeccion entrenada dentro del modelo | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3-8B y el fork de llama.cpp; sin ambos no tiene utilidad.
- Degrada la fidelidad: la perplejidad sube de forma consistente (por ejemplo, de 8,1460 a 9,2040 en F16 a 8K) y el NLL de cola empeora de 2,112 a 2,236 nats por token.
- La salida no es identica a la de llama.cpp estandar, segun el propio autor.
- Solo aplica el relleno simple con cola exacta; los modos de seleccion del port a Qwen3.8-27B no son validos para este modelo.
- La seleccion de filas exactas por atencion empeora la recuperacion en este modelo (93,7 a 89,9), por lo que no debe usarse.
- Las mediciones de velocidad no se completaron; no hay datos de latencia ni throughput.
- El ajuste depende de la revision concreta del modelo base (b968826d); cambios en Qwen3-8B pueden invalidar los mapas.
- Riesgo de alucinacion y sesgos: heredados de Qwen3-8B, no caracterizados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el fork de llama.cpp y el articulo deben citarse segun corresponda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheCacheIsALie/RidgeFill-Projector-Qwen3-8B
- Repositorio de datos y codigo: https://github.com/Approximate-Science/ridgefill-data
- Fork de llama.cpp: https://github.com/Approximate-Science/llama.cpp-ridgefill
- Instrucciones de compilacion del fork: https://github.com/Approximate-Science/llama.cpp-ridgefill/blob/main/RIDGEFILL.md
- Perfil del autor: https://huggingface.co/TheCacheIsALie
- Articulo (DOI): https://doi.org/10.5281/zenodo.23890247
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
