# yhsure/joint-discrete-diffusion

## Resumen

Joint Discrete Diffusion (JoDD) es un método de investigación, aceptado en ICLR 2027, que añade una cabeza CRF (conditional random field) de cadena lineal y baja dimensión a un modelo de lenguaje de difusión discreta congelado, con el objetivo de muestrear de forma conjunta los tokens enmascarados con normalización exacta sobre todo el vocabulario. El repositorio `yhsure/joint-discrete-diffusion` no contiene un modelo completo, sino los pesos de esas cabezas (72k–135k parámetros para los backbones congelados; cabezas rank-64 y adaptadores LoRA para el caso multi-tarea) entrenadas sobre cuatro backbones: iLLaDA 8B, Dream 7B, SDLLM-MDLM 1.7B y SDLLM-Duo 1.7B.

La aportación técnica es un factor de compatibilidad por pares de rango bajo entre posiciones adyacentes que se multiplica por las probabilidades por token del backbone. Gracias a esa factorización, la normalización, marginalización y muestreo conjuntos se calculan con programación dinámica exacta en tiempo O(LV) en lugar de O(LV²). El entrenamiento usa un objetivo "reveal-all" que puntúa todos los tokens faltantes a la vez, de modo que una sola cabeza sirve para distintos presupuestos de decodificación.

Es relevante porque permite mejorar la decodificación de modelos de difusión de texto sin reentrenar el backbone: según el autor, una cabeza de ~100k parámetros supera la decodificación nativa en la mitad de pasos (1,84–1,91× de throughput) en los cuatro backbones, y en el caso multi-tarea con LoRA sobre iLLaDA 8B iguala la precisión de un modelo afinado siendo ~1,2× más rápido en GSM8K y MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza CRF de cadena lineal de rango bajo sobre modelo de difusión discreta congelado (backbone transformer de difusión) |
| Parametros totales | 71.874–135.234 parámetros por cabeza (backbone congelado); cabezas multi-tarea rank-64 de 2,1 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en safetensors; el ejemplo de generación usa BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT para cabezas, adaptadores LoRA y código; cada backbone y tokenizer mantiene su licencia upstream |
| Formato de pesos | safetensors (cabeza CRF y adaptadores LoRA); el backbone se descarga por separado |

## Arquitectura y entrenamiento

JoDD multiplica las probabilidades por token factorizadas del backbone, u_i(x_i; z), por factores de compatibilidad por pares K_i(x_i, x_{i+1}; z) entre posiciones adyacentes. Cada K_i se factoriza en matrices de tamaño V × (ρ+1) mediante una suma de r términos de rango bajo A_a(c)·B_a(d), lo que permite normalización, marginalización y muestreo conjuntos exactos por programación dinámica en O(LV). Las cabezas congeladas usan rango 16 y longitudes de cadena de 32 (iLLaDA, Dream) o 16 (MDLM, Duo); las cabezas multi-tarea usan rango 64.

El entrenamiento de las cabezas congeladas se realiza únicamente sobre FineWeb, con los pesos del backbone completamente congelados. El objetivo "reveal-all" puntúa simultáneamente todos los tokens faltantes, de forma que una única cabeza funciona con distintos presupuestos de pasos de decodificación. Para el caso de matemáticas, código y texto sobre iLLaDA 8B se entrenan tres ejecuciones independientes (k ∈ {1, 2, 3}), cada una con una cabeza CRF rank-64 y dos adaptadores LoRA que se fusionan en orden (stage1 y stage2); las métricas del artículo se promedian sobre las tres ejecuciones. El artículo incluye además pruebas formales en Lean 4.

## Capacidades

- Generación de texto no autorregresiva mediante muestreo conjunto de tokens enmascarados con normalización exacta sobre el vocabulario completo.
- Decodificación en menos pasos que la nativa del backbone: 1,84–1,91× de throughput según el autor, incluso con entropía de token equivalente.
- Razonamiento matemático (GSM8K) y generación de código (MBPP) mediante las cabezas compartidas rank-64 con LoRA sobre iLLaDA 8B.
- Funciona sobre cuatro backbones distintos sin modificar sus pesos: iLLaDA 8B, Dream 7B, SDLLM-MDLM 1.7B y SDLLM-Duo 1.7B.
- Marginalización exacta de tokens faltantes individuales, útil para análisis de incertidumbre.
- Soporte únicamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación en modelos de difusión de lenguaje: punto de partida para reproducir o extender el método JoDD sobre backbones de difusión discreta ya publicados, con cabezas de menos de 1 MB que se entrenan sobre FineWeb con el backbone congelado.
- Decodificación acelerada en producción: sustituir el muestreo nativo de un backbone de difusión por una cabeza CRF de ~100k parámetros para reducir a la mitad los pasos de generación y aumentar el throughput 1,84–1,91×.
- Generación de código asistida: usar la cabeza compartida rank-64 con los adaptadores LoRA sobre iLLaDA 8B para tareas tipo MBPP, con precisión comparable a un modelo afinado y ~1,2× más rápido.
- Resolución de problemas matemáticos: la misma configuración multi-tarea sobre iLLaDA 8B para GSM8K, manteniendo además ventaja en generación de texto libre.
- Evaluación de calidad por preferencia humana: el método sirve como referencia en estudios ciegos tipo arena de texto, donde el autor reporta preferencia del 69% frente a un iLLaDA afinado 1,7× más lento y del 86–88% frente a líneas base conjuntas a igual tiempo de ejecución.
- Análisis de incertidumbre en tokens enmascarados: la marginalización exacta en O(LV) permite obtener distribuciones marginales de cada posición faltante para investigar calibración o detectar tokens ambiguos.
- Prototipado de decodificación con presupuesto variable: como la cabeza se entrena con el objetivo reveal-all, un mismo checkpoint puede usarse con distintos números de pasos sin reentrenar.

## Benchmarks y rendimiento

La información proporcionada no incluye tablas numéricas de benchmarks por tarea (MMLU, HumanEval, GSM8K, MBPP, etc.) con valores concretos. Los únicos datos cuantitativos disponibles son:

| Metrica | Valor reportado |
|---|---|
| Throughput frente a decodificación nativa | 1,84–1,91× en los cuatro backbones congelados |
| Pasos de decodificación | La mitad de pasos que la decodificación nativa |
| GSM8K y MBPP (iLLaDA 8B, cabeza compartida + LoRA) | Iguala la precisión de un modelo afinado, ~1,2× más rápido |
| Preferencia humana (arena ciega, iLLaDA 8B, 16 revisores, 320 pares) | 69% frente a iLLaDA afinado 1,7× más lento; 86–88% frente a líneas base conjuntas a igual tiempo |

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- Las cabezas CRF son diminutas (288 KB–2,1 MB) y los adaptadores LoRA pesan 83,9 MB cada uno; el requisito real de VRAM lo marca el backbone.
- iLLaDA 8B y Dream 7B: el ejemplo de generación de iLLaDA 8B indica explícitamente GPU con BF16; no se da una cifra de VRAM concreta, pero un modelo de 8B en BF16 requiere del orden de 16 GB solo para pesos, más activaciones y caché.
- SDLLM-MDLM 1.7B y SDLLM-Duo 1.7B: backbones pequeños, aptos para GPU de consumo; no se especifica VRAM exacta.
- No se documentan GPU recomendadas concretas (A100, H100, RTX 4090, etc.) ni cifras de latencia en milisegundos.
- Despliegue: el flujo oficial es el paquete `joint-discrete-diffusion` (Python 3.10+, PyTorch 2.4+) con `huggingface_hub` y los ejemplos del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput relativo conocido: 1,84–1,91× frente a la decodificación nativa del backbone; no hay valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JoDD (este repo) | Cabeza de 72k–135k sobre backbone congelado | No disponible | 1,84–1,91× throughput vs. decodificación nativa; 69% preferencia humana vs. iLLaDA afinado | MIT (cabezas y código) | Hugging Face + GitHub |
| iLLaDA 8B Base | 8B | No disponible en esta información | Backbone de referencia del artículo; el afinado es 1,7× más lento y pierde en preferencia humana | Licencia upstream de GSAI-ML | Hugging Face |
| Dream-v0-Base-7B | 7B | No disponible en esta información | Backbone sobre el que se aplica JoDD; no se dan métricas propias aquí | Licencia upstream de Dream-org | Hugging Face |
| SDLLM-MDLM / Duo 1.7B Base | 1,7B | No disponible en esta información | Backbones pequeños sobre los que se aplica JoDD | Licencia upstream de NVIDIA | Hugging Face |

No se dispone de datos comparativos con otros métodos de decodificación conjunta más allá de la referencia cualitativa del 86–88% de preferencia humana a igual tiempo de ejecución.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere descargar y ejecutar el backbone correspondiente, sujeto a su propia licencia upstream (MIT solo cubre cabezas, LoRA y código).
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se publican resultados de benchmarks estándar con cifras en la información disponible; las afirmaciones de rendimiento proceden del autor y se basan en métricas relativas.
- Los datos de preferencia humana provienen de un estudio con 16 revisores y 320 pares, una muestra pequeña.
- No hay información sobre sesgos, tasa de alucinación ni comportamiento fuera de dominio; el entrenamiento de las cabezas congeladas usa únicamente FineWeb.
- La longitud de contexto efectiva depende del backbone y no se documenta en esta ficha.
- El método está orientado a investigación (artículo ICLR 2027); no se documentan integraciones con servidores de inferencia estándar ni garantías de producción.
- Las cabezas multi-tarea requieren fusionar dos adaptadores LoRA en orden (stage1 y luego stage2); hacerlo mal invalida los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/yhsure/joint-discrete-diffusion
- Código y ejemplos (GitHub): https://github.com/yhsure/joint-discrete-diffusion
- Pruebas en Lean 4: https://github.com/yhsure/joint-discrete-diffusion/tree/main/lean
- Figuras y datos del artículo: https://github.com/yhsure/joint-discrete-diffusion/tree/main/paper
- Ejemplos de uso: https://github.com/yhsure/joint-discrete-diffusion/blob/main/examples/README.md
- Backbone iLLaDA 8B: https://huggingface.co/GSAI-ML/iLLaDA-8B-Base
- Backbone Dream 7B: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Backbone SDLLM-MDLM 1.7B: https://huggingface.co/nvidia/SDLLM-MDLM-1.7B-Base
- Backbone SDLLM-Duo 1.7B: https://huggingface.co/nvidia/SDLLM-Duo-1.7B-Base
