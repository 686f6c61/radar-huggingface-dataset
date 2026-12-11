# OrbitLabsCo/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica OrbitLabsCo como fine-tuning del Qwen4-35B-A3B-Dflash2 de RadixArk, y está diseñado para ejecutarse junto al modelo objetivo Qwen/Qwen4-35B-A3B dentro de un servidor de decodificación especulativa como SGLang, donde propone bloques de tokens que el modelo grande verifica.

La innovación principal es DFlash 2, un drafter de difusión por bloques que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición; después, un selector ligero traza una trayectoria coherente entre ellos. Convoluciones dinámicas de dos tomas en el backbone evitan que la calidad del borrador decaiga hacia el final del bloque. La decodificación es sin pérdidas: la salida greedy coincide exactamente con el modelo objetivo y el muestreo preserva su distribución.

El modelo es relevante porque acelera la inferencia del Qwen4-35B-A3B sin alterar su salida, un requisito habitual en producción. El repositorio ocupa 1,6 GB y contiene 395.158.784 parámetros en safetensors, un tamaño coherente con un borrador especializado, no con un modelo de 35B. La licencia es Apache 2.0 y la librería declarada es transformers, aunque la inferencia real se realiza con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusión por bloques (block diffusion) con selector de trayectoria de candidatos y convoluciones dinámicas de dos tomas |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (fine-tune sobre datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (el ejemplo de serving usa KV cache bf16 para el drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador para decodificación especulativa basado en difusión por bloques. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y mantiene los mejores candidatos en cada posición del bloque; un selector ligero elige después una ruta coherente a través de esos candidatos. El backbone incorpora convoluciones dinámicas de dos tomas para que la calidad del borrador no decaiga hacia el final del bloque, un problema típico de los drafters paralelos.

El modelo se ha afinado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 sobre datos de contexto largo, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La decodificación es sin pérdidas: la salida greedy es idéntica a la del modelo objetivo y el muestreo conserva su distribución, de modo que el drafter solo aporta velocidad, no cambios en la calidad.

## Capacidades

- Generación de tokens borrador para el modelo objetivo Qwen/Qwen4-35B-A3B dentro de un pipeline de decodificación especulativa.
- Predicción paralela de bloques de tokens con selección de trayectoria coherente entre candidatos.
- Decodificación sin pérdidas: salida greedy idéntica al modelo objetivo y muestreo con la misma distribución.
- Integración con SGLang mediante el algoritmo DFLASH, con tamaño de bloque configurable (8 en el ejemplo oficial) y verificación por bloques.
- No es un modelo autónomo: no genera texto por sí mismo ni responde a prompts sin el modelo objetivo.
- Soporte de tool calling, agentes, visión o audio: no disponible (no se documenta; depende del modelo objetivo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de inferencia en producción de Qwen4-35B-A3B: el drafter propone bloques de tokens que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación sin alterar la salida.
- Despliegue de chat de alta concurrencia: al mantener la distribución del modelo objetivo, se puede usar en servicios de atención al cliente donde la fidelidad de la respuesta es crítica y la latencia importa.
- Generación de código en pipelines de CI/CD: la decodificación sin pérdidas garantiza que el código generado sea idéntico al del modelo objetivo, mientras el drafter reduce el tiempo por petición.
- Procesamiento de documentos largos: el fine-tune sobre datos de contexto largo lo hace adecuado para escenarios de resumen y extracción sobre entradas extensas, siempre que el contexto del modelo objetivo lo permita.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir speedups de drafters de difusión por bloques frente a drafters autorregresivos.
- Investigación en decodificación especulativa: el código y el blog permiten reproducir experimentos con verificación por bloques y distintos tamaños de bloque.
- Servicios con requisitos estrictos de reproducibilidad: al ser lossless en greedy, los resultados son bit a bit iguales a los del modelo objetivo, lo que facilita auditorías y tests de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,6 GB en safetensors y el modelo tiene 395 millones de parámetros, por lo que los pesos en bf16 rondan los 0,8 GB, más overhead de KV cache.
- El drafter debe convivir en memoria con el modelo objetivo Qwen4-35B-A3B (en el ejemplo, la variante NVFP4), que domina los requisitos de VRAM.
- GPU recomendadas: no disponibles; el ejemplo de serving usa SGLang con CUDA graphs, lo que implica GPU NVIDIA.
- Cabe en GPU de consumo: probablemente sí para el drafter aislado, pero el sistema completo depende del modelo objetivo; no hay datos publicados.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-draft-model-path`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. Se requiere la build de SGLang para Qwen4 indicada en las notas de serving de RadixArk.
- Advertencia de configuración: con el KV cache FP4 por defecto del modelo objetivo, el drafter falla durante la captura de CUDA graphs; hay que mantener bf16 en el KV cache del drafter.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrbitLabsCo/Qwen4-35B-A3B-Dflash2 | Drafter de difusión por bloques | 395.158.784 | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 (modelo base del fine-tune) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo (MoE, según nomenclatura A3B) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede usarse sin el modelo objetivo Qwen/Qwen4-35B-A3B y un servidor de decodificación especulativa compatible.
- Requiere una build específica de SGLang para Qwen4; otras versiones o backends pueden no funcionar.
- El KV cache del drafter debe configurarse en bf16; con FP4 falla durante la captura de CUDA graphs.
- Solo se documenta el modo de decodificación sin pérdidas; no hay datos sobre degradación en escenarios fuera de distribución.
- No se publican datos de sesgos, alucinación ni cobertura idiomática; estos dependen del modelo objetivo.
- El fine-tune se realizó sobre datos de contexto largo, pero no se especifica la longitud máxima soportada.
- Aunque la licencia es Apache 2.0, el uso comercial del sistema completo depende también de la licencia del modelo objetivo y del servidor SGLang.
- El repositorio tiene pocas descargas (369) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Notas de serving con SGLang: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2#serving-with-sglang
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- GitHub: https://github.com/z-lab/dflash
- Paper DFlash (ICML 2026): referencia en la citación de la model card, sin URL directa
