# TurmpC/Quma

## Resumen

Quma es un repositorio de pesos derivados de Qwen4-35B-A3B (modelo base de Qwen, arquitectura MoE) empaquetados en el formato propietario `.quma` para su uso exclusivo con el motor de inferencia Quma, un engine escrito desde cero en C++/HIP y optimizado para iGPU AMD de escritorio con memoria unificada (UMA) de las familias RDNA 3 y RDNA 3.5 (APUs con codenames GFX1103, GFX1150, GFX1152 y GFX1153). El autor, TurmpC, publica los pesos ya convertidos y cuantizados, de modo que el usuario no necesita ejecutar ningún paso de calibración.

El repositorio incluye tres componentes que deben descargarse juntos: el modelo objetivo en formato `.quma` (10,56 GiB), una tabla PLE (per-layer n-gram embedding) en `IQ4_NL` (10,73 GiB) y un drafter de decodificación especulativa DFlash2, disponible en GGUF `Q8_0` (411 MiB) o en BF16 `model.safetensors` (754 MiB). El conjunto completo ocupa unos 22,4 GiB.

Su relevancia radica en el nicho al que apunta: inferencia de un modelo MoE de gran tamaño sobre gráficos integrados AMD, un escenario donde los engines generalistas como llama.cpp resultan ineficientes. Las mediciones del autor muestran entre un 58 % y un 116 % más de velocidad frente a llama.cpp con el mismo drafter, dependiendo de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el sufijo `qwen4_moe` y los tags del modelo base); detalles internos no disponibles |
| Parametros totales | 35B según el nombre del modelo base (`Qwen/Qwen4-35B-A3B`) |
| Parametros activos | 3B según el nombre del modelo base (A3B); desglose no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos `.quma` con cuantización integrada (estrategia no especificada); drafter en `Q8_0`, `Q4_0` o BF16; tabla PLE en `IQ4_NL` |
| Idiomas soportados | no disponible (la model card menciona inglés y chino en las pruebas de rendimiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.quma` (propietario del engine Quma), GGUF y safetensors (drafter) |

Nota: los metadatos del Hub en `full_weight_count` indican 395.158.784 parámetros, cifra que no concuerda con el nombre del modelo base (35B) y que previsiblemente refleja solo una parte del repositorio, no el modelo completo.

## Arquitectura y entrenamiento

El repositorio no entrena ni cuantiza: repaqueta trabajo ajeno. El modelo objetivo es `Qwen/Qwen4-35B-A3B`, un Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, convertido al formato `.quma` mediante el conversor de Quma. El formato fija en los propios pesos el layout de memoria y la estrategia de cuantización óptimos para la iGPU, eliminando la calibración en cliente.

La tabla PLE proviene sin cambios de `unsloth/Qwen4-35B-A3B-GGUF` (directorio `engram`) y el drafter DFlash2 (Q8_0 GGUF y BF16 `model.safetensors`) proviene sin cambios de `incoai/Qwen4-35B-A3B-DFlash2` en ModelScope. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni método de alineación (RLHF/DPO) en la información proporcionada. La innovación técnica destacada es el uso conjunto de decodificación especulativa en árbol (`N=8`) con verificación: según el autor, con `--verify-spec` la salida es idéntica bit a bit a la decodificación token a token (200/200 tokens, `first_diff = -1`).

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, flag `conversational`).
- Razonamiento y generación de código: la model card incluye pruebas con tareas de programación (implementación de `LRUCache`, MergeSort y búsqueda binaria).
- Multilingüe: no se detallan los idiomas soportados; las pruebas cubren inglés y chino.
- Decodificación especulativa acelerada mediante drafter DFlash2, con aceptación media de 2,19 a 6,00 tokens por ronda según la tarea.
- Capacidad de planificación de memoria ajustable: la tabla PLE se puede sustituir por versiones más precisas o más pequeñas (según el README de `unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de código en local sobre un portátil con iGPU AMD: las tareas de código (MergeSort, búsqueda binaria) alcanzan 86–93,6 tok/s con el drafter en árbol, lo que permite asistencia de programación interactiva sin GPU dedicada.
- Asistencia conversacional offline en máquinas APU: el conjunto completo cabe en unos 22,4 GiB de disco y 8 GiB de UMA, por lo que es viable en un portátil con 16 GB de RAM LPDDR5X.
- Respuesta a preguntas técnicas en chino e inglés: la prueba de Q&A técnico sobre RDNA3 rinde 40,2–40,6 tok/s con aceptación de 2,19–2,30 tokens por ronda, adecuado para consultas puntuales sin servidor remoto.
- Prototipado de motores de inferencia y benchmarking de hardware: el repositorio y su engine permiten medir experimentalmente el efecto de la decodificación especulativa en una arquitectura concreta (RDNA 3/3.5) con resultados reproducibles.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local sobre el iGPU, no requiere conexión a servicios en la nube, lo que encaja en contextos con restricciones de confidencialidad de datos.
- Experimentación académica con modelos MoE de 35B sin GPU dedicada: el formato `.quma` permite estudiar el comportamiento de un MoE grande en hardware de consumo integrado comparando configuraciones de drafter (`Q4_0` frente a `Q8_0`/BF16).
- Integración en pipelines de texto con presupuesto de memoria limitado: la opción de drafter `Q4_0` (161 MiB) frente a `Q8_0`/BF16 (299 MiB) permite ajustar el uso de VRAM según el margen disponible.

## Benchmarks y rendimiento

El autor publica mediciones end-to-end de generación greedy en un Ryzen 7 PRO 7840U con Radeon 780M (12 CU), 16 GB LPDDR5X, 8 GiB de UMA y 28 W:

| Tarea | llama.cpp GPU B=1 (IQ2_XXS) | llama.cpp GPU + Q8_0 DF2 | Quma sin drafter | Quma + Q4_0 árbol (N=8) | Quma + Q8_0 árbol (N=8) | Quma + BF16 árbol (N=8) | Mejora vs llama.cpp + DF2 |
|---|---|---|---|---|---|---|---|
| Python `LRUCache` (340 tokens) | 32,40 tok/s | 46,19 tok/s (acc=3,74) | 33,54 tok/s | 68,88–71,23 tok/s (acc=4,50) | 72,81–74,00 tok/s (acc=4,76) | 71,90 tok/s (acc=4,76) | +58 % ~ +60 % |
| MergeSort + BinarySearch (300 tokens) | 31,89 tok/s | 46,76 tok/s (acc=4,11) | 33,63 tok/s | 93,62 tok/s (acc=6,00) | 86,51–88,19 tok/s (acc=5,88) | 86,30 tok/s (acc=5,88) | +85 % ~ +100 % |
| Q&A técnico en chino sobre RDNA3 (180 tokens) | 31,84 tok/s | 18,83 tok/s (acc=1,65) | 33,85 tok/s | 40,61 tok/s (acc=2,19) | 40,20–40,23 tok/s (acc=2,30) | 40,01 tok/s (acc=2,30) | +113 % ~ +116 % |

`acc` es el número medio de tokens aceptados por ronda especulativa. Con `--verify-spec` la salida es bit-identical a la decodificación token a token (200/200 tokens, `first_diff = -1`) tanto con el drafter `Q4_0` como con BF16.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Plataformas soportadas: APUs AMD RDNA 3 y RDNA 3.5 (codenames GFX1103, GFX1150, GFX1152 y GFX1153). El desarrollo se realiza sobre Ryzen 7 7840U con Radeon 780M.
- Uso de memoria: el conjunto completo ocupa unos 22,4 GiB en disco; las pruebas se ejecutaron con 8 GiB de UMA y 16 GB de LPDDR5X.
- Drafter: 299 MiB de VRAM para `Q8_0` o BF16; 161 MiB para `Q4_0`.
- GPU dedicadas: no aplicable; el engine solo soporta iGPUs AMD de esas generaciones. Se anuncia compatibilidad futura con Xe-LP (Core H45 de 11.ª a 13.ª generación) y GCN 5.1 (Ryzen 4000 y 5000 H45).
- Despliegue: exclusivamente mediante el engine Quma (C++/HIP, ROCm). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con el formato `.quma`.
- Rendimiento estimado: 33,5–33,9 tok/s sin drafter y 40–93,6 tok/s con decodificación especulativa en árbol según la tarea (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quma (Qwen4-35B-A3B en `.quma`) | 35B totales / 3B activos | no disponible | 40–93,6 tok/s en Radeon 780M con drafter en árbol | Apache 2.0 | Hugging Face (formato propietario) |
| Qwen4-35B-A3B en GGUF (unsloth) | 35B / 3B activos | no disponible | Referencia upstream de la tabla PLE; sin medición propia en la info disponible | Apache 2.0 (según el upstream citado) | Hugging Face |
| Qwen4-35B-A3B con llama.cpp (`IQ2_XXS`, GPU B=1) | 35B / 3B activos | no disponible | 31,8–32,4 tok/s sin drafter; 46,2–46,8 tok/s con drafter en dos de las tres tareas | Apache 2.0 | GGUF estándar |
| DFlash2 drafter (incoai) | no disponible | no disponible | Componente auxiliar de decodificación especulativa | no disponible | ModelScope |

La comparativa se limita a variantes del mismo modelo base y su stack de inferencia, ya que la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Formato propietario: los pesos `.quma` solo son utilizables con el engine Quma; no funcionan con llama.cpp, vLLM, Ollama u otras herramientas estándar.
- Hardware restringido: únicamente APUs AMD RDNA 3 y RDNA 3.5; no hay soporte publicado para Xe-LP ni GCN 5.1 (anunciados como futuros).
- Setup mínimo: es necesario descargar tres carpetas (modelo, drafter y tabla PLE); un olvido en alguna de ellas impide el funcionamiento completo.
- Datos incompletos: no se documentan longitud de contexto, idiomas soportados, sesgos, riesgos de alucinación ni método de alineación del modelo base.
- Riesgo de alucinación: no evaluado por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K).
- Metadatos inconsistentes: el `full_weight_count` del Hub (395.158.784) no concuerda con los 35B del modelo base, lo que obliga a verificar la integridad de los archivos.
- Rendimiento dependiente del presupuesto de memoria y del drafter elegido: con `Q4_0` la aceptación baja y con `Q8_0`/BF16 la primera carga es más lenta.
- Licencia Apache 2.0 declarada para el repositorio, pero el drafter DFlash2 y la tabla PLE provienen de terceros cuyas condiciones no se detallan en la información disponible; conviene verificarlas antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TurmpC/Quma
- Motor Quma (código): https://github.com/Zenon-Chen/Quma
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE (upstream, unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Drafter DFlash2 (upstream, ModelScope): https://www.modelscope.cn/models/incoai/Qwen4-35B-A3B-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
