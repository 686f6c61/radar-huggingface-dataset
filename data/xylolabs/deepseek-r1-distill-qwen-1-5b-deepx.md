# Xylolabs/DeepSeek-R1-Distill-Qwen-1.5B-DEEPX

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-DEEPX es una compilación de grafos DXNN de 8 bits del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No se trata de un modelo nuevo, sino de una cuantización y empaquetado específico para aceleradores de borde: los 48 grafos que componen la red (la capa QKV inicial, 28 bloques transformer fusionados y 19 shards de la LM-head) se mantienen residentes en 1,45 GiB de DRAM de la NPU, con una carga inferior al segundo y sin intercambios de bancos de memoria.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 de 1.500 millones de parámetros, desarrollado por DeepSeek AI. Su interés radica en que permite ejecutar un modelo de razonamiento con modo de pensamiento (etiquetas think) en hardware de borde de bajo consumo, con un rendimiento medido de 22,65 tokens por segundo en una tarjeta DX-M1 M.2 sobre PCIe 3.0 x4.

La relevancia de esta variante es práctica: demuestra que la cadena de herramientas dx-open-runtime permite desplegar modelos de razonamiento destilados en NPUs dedicadas con fidelidad numérica alta frente a la referencia en FP32 (KL de 0,0011 y coseno de 0,9988 en 8 prompts en silicio real), lo que abre la puerta a inferencia local de razonamiento sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (destilado de DeepSeek-R1), compilado a grafos DXNN de 8 bits |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2176 tokens en la configuracion de ejemplo del runtime; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (grafos DXNN de 8 bits); KV cache en FP32 o INT8 seleccionable |
| Idiomas soportados | No disponible en la informacion proporcionada (los benchmarks de thinking incluyen EN y KO) |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN (48 grafos) empaquetados con tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-1.5B es un transformer denso de la familia Qwen2 con 1.500 millones de parámetros, obtenido por destilación de las capacidades de razonamiento de DeepSeek-R1. El entrenamiento del modelo original DeepSeek-R1 (del que procede el destilado) se describe en el paper arXiv:2501.12948, que introduce DeepSeek-R1-Zero y DeepSeek-R1 y el uso de aprendizaje por refuerzo a gran escala para incentivar la capacidad de razonamiento. Los detalles concretos del dataset de destilación, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

Esta variante de Xylolabs no modifica el entrenamiento: cuantiza el modelo base a 8 bits y lo compila en 48 grafos DXNN para la NPU DX-M1. La innovación técnica está en el empaquetado y el runtime: todos los grafos permanecen residentes en 1,45 GiB de DRAM de la NPU con carga de 0,94-0,97 segundos y sin swaps de bancos. El runtime dx-open-runtime ofrece modos de ejecución como `--fast --spin-us 2000`, `--async-reap` (bit-exacto frente a KV en FP32) y `--kv-dtype int8`, además de decodificación con KV cache configurable.

## Capacidades

- Generación de texto con modo de razonamiento: el modelo base es un destilado de DeepSeek-R1 y emplea etiquetas think para el razonamiento paso a paso antes de la respuesta final.
- Razonamiento matemático: el modelo base destaca en matemáticas (según la búsqueda web, 28,9% en AIME y 83,9% en MATH para el destilado de 1.5B).
- Generación de código y tareas de lógica, heredadas del modelo base Qwen2 destilado.
- Capacidades multilingües: no disponibles en la información proporcionada; los benchmarks de thinking del pack incluyen inglés y coreano.
- Ejecución en NPU de borde: inferencia local sobre DX-M1 sin GPU, con 22,65-23,16 tokens por segundo según la configuración de KV cache.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo de pensamiento del modelo base; no hay documentación específica de agentes en esta variante.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Inferencia de razonamiento en dispositivos de borde: el pack de 1,45 GiB de DRAM de NPU y la carga sub-segundo permiten desplegar un modelo de razonamiento en equipos embebidos con NPU DX-M1, sin GPU ni conexión a la nube, para tareas de análisis y respuesta razonada en local.
- Asistentes técnicos offline en entornos industriales: con 22,65 tok/s de decodificación y contexto de ejemplo de 2176 tokens, el modelo puede atender consultas de diagnóstico o documentación técnica en plantas o vehículos donde no hay conectividad.
- Prototipado de pipelines de razonamiento con etiquetas think: los grafos DXNN reproducen el comportamiento de pensamiento del modelo base (la comprobación en silicio con 7 ítems EN/KO da 2/7 aciertos, idéntico a FP32), útil para validar flujos de razonamiento antes de portarlos a producción.
- Evaluación de cuantización y fidelidad numérica: el pack incluye métricas de KL (0,0011), coseno (0,9988) y top-1 (8/8) frente a FP32, lo que lo convierte en una referencia para estudiar el impacto de la cuantización de 8 bits en modelos de razonamiento pequeños.
- Educación y demostraciones de IA local: un modelo de 1.5B con razonamiento ejecutándose en una NPU M.2 de bajo consumo es adecuado para talleres y demostraciones de inferencia en hardware dedicado.
- Integración en sistemas empotrados con requisitos de privacidad: al ejecutarse íntegramente en la NPU local con licencia MIT, permite procesar texto sensible sin salir del dispositivo, por ejemplo en aplicaciones de salud o finanzas en kioscos o terminales.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card corresponden a la ejecución del pack en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frío a 58-63 °C:

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 22,65 tok/s (44,2 ms/tok) |
| Decodificacion (`--async-reap`, bit-exacta vs KV FP32) | 22,73 tok/s (44,0 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 23,16 tok/s (43,2 ms/tok) |
| Huella en NPU | 1,45 GiB (48 grafos, carga de 0,94-0,97 s) |
| KL / coseno / top-1 en silicio real (8 prompts) | 0,0011 / 0,9988 / 8/8 |
| Comprobacion de thinking en silicio (7 items, EN/KO) | 2/7 (FP32: 2/7, ninguno perdido) |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La busqueda web menciona que el modelo base DeepSeek-R1-Distill-Qwen-1.5B obtiene 28,9% en AIME y 83,9% en MATH, superando a GPT-4o y Claude-3.5-Sonnet en benchmarks de matematicas segun esa fuente.

## Requisitos de hardware

- VRAM/DRAM: 1,45 GiB de DRAM de la NPU DX-M1 para los 48 grafos residentes; no requiere VRAM de GPU.
- GPU recomendadas: no aplica; el pack esta compilado exclusivamente para la NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4).
- Compatibilidad con GPU de consumo: no; los grafos DXNN no se ejecutan en GPU NVIDIA o AMD. Para ejecutar el modelo base en GPU de consumo habria que usar los pesos originales de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B con llama.cpp, Ollama o vLLM.
- Opciones de despliegue: dx-open-runtime (binario `dx_open_llm`, compilado con Cargo, commit d4af7ab3 o posterior) sobre Linux con el driver dxm1-open; el modelo base puede desplegarse con llama.cpp, Ollama, vLLM o TGI usando sus pesos originales.
- Latencia y throughput: 44,0-44,2 ms por token y 22,65-23,16 tokens por segundo en DX-M1; carga de grafos de 0,94-0,97 segundos.
- Host de referencia: Ryzen 5 9600X; temperatura de la tarjeta 58-63 °C en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-DEEPX | 1,5B | 2176 tokens en config. de ejemplo | 22,65-23,16 tok/s en DX-M1; KL 0,0011 vs FP32 | MIT | Hugging Face (pack DXNN) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en la informacion | 28,9% AIME, 83,9% MATH (segun busqueda web) | MIT | Hugging Face (pesos originales) |
| Qwen2.5-1.5B (familia Qwen2) | 1,5B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en la informacion | No disponible en la informacion | MIT | Hugging Face |

La comparativa directa mas relevante es con el modelo base sin cuantizar: esta variante pierde portabilidad (solo NPU DX-M1) a cambio de inferencia local en hardware dedicado con fidelidad numérica alta. Frente a otros destilados de la familia R1, el de 1.5B es el mas pequeno y el unico con un pack DXNN publicado por la comunidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, es razonable esperar sesgos similares a los de Qwen2 y DeepSeek-R1, pero no hay documentacion especifica en esta ficha.
- Riesgo de alucinacion: presente como en cualquier LLM de 1.5B; el modo de razonamiento con etiquetas think no elimina errores factuales, y la comprobacion de thinking en silicio solo acierta 2/7 items, por lo que no debe asumirse razonamiento fiable en todas las consultas.
- Limitaciones de contexto: la configuracion de ejemplo usa `--ctx 2176`, muy por debajo de los contextos de modelos mas grandes; conversaciones largas o documentos extensos requeriran troceado.
- Limitaciones de idioma: los idiomas soportados no estan documentados; los benchmarks solo cubren ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: MIT, permisiva para uso comercial; se incluye un NOTICE con atribucion al modelo base. El proyecto es independiente y no esta afiliado ni respaldado por DEEPX Co., Ltd.
- Dependencia de hardware: los grafos DXNN solo se ejecutan en NPU DX-M1 con el runtime y driver especificos; no hay fallback a GPU ni a CPU documentado.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime requiere compilar desde un commit concreto (d4af7ab3); no hay garantia de soporte a largo plazo.
- Caveat de produccion: el rendimiento medido (22-23 tok/s) es bajo para aplicaciones interactivas exigentes y la huella de 1,45 GiB limita la concurrencia en tarjetas con poca DRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-1.5B-DEEPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Paper DeepSeek-R1: https://arxiv.org/abs/2501.12948
- PDF del paper: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Chat DeepSeek: https://chat.deepseek.com/
- Web de DeepSeek: https://www.deepseek.com/
- Repositorio tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
