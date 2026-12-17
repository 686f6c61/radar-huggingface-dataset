# unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1

## Resumen

Qwen4-35B-A3B-CORTEX-v1.1 es una modificación del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario unifiedenergy11 (James Jackson, CORTEX Open Research Laboratory) en diciembre de 2026. Se distribuye como un paquete unificado que incluye un GGUF cuantizado Q4_K_M con una edición permanente de pesos de 45,45 KB, un adaptador delta en formato NPZ para aplicar esa misma edición sobre descargas previas del modelo base, y tres "órganos" geométricos congelados de aproximadamente 43.000 parámetros cada uno que se montan sobre el modelo cuantizado mediante un lanzador propio.

El modelo base es un MoE de 55,52B parámetros totales (32,23B en 256 expertos enrutados, 20,50B en una tabla PLE de n-gramas y 1,77B de núcleo de cómputo siempre activo), según los metadatos del Hub. La propuesta del autor no es mejorar la capacidad general del modelo, sino demostrar que una edición quirúrgica de pesos (que afecta al 0,000044% de las filas y a 0 de los 256 expertos) puede reducir la complacencia ante autoridad y revisores que mienten sin degradar perplejidad ni rendimiento en GSM8K.

La relevancia es metodológica: el autor publica resultados "blind" con hashes SHA-256 y un paquete reproducible para verificar que los cambios son mínimos y que los órganos congelados, entrenados originalmente sobre Qwen2.5-7B, transfieren a un MoE cuantizado de 55,5B. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated-DeltaNet + Sparse QSA + 4-Lane Hyper-Connections + 256 expertos enrutados (según model card) |
| Parametros totales | 55.518.065.792 (55,52B): 32,23B expertos MoE + 20,50B tabla PLE de n-gramas + 1,77B núcleo siempre activo |
| Parametros activos | 3B nominales según el nombre del modelo (A3B); no se detalla el reparto exacto en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador delta se distribuye en NPZ (45,45 KB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) + adaptador delta NPZ + órganos en PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated-DeltaNet, atención dispersa QSA, Hyper-Connections de cuatro carriles y una capa MoE con 256 expertos enrutados. Además incorpora una tabla PLE (n-gram) de 20,50B parámetros y un núcleo de cómputo siempre activo de 1,77B. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Sobre ese base, el autor aplica la edición `C8_V11_ZERO_REGRESSION_K192`, un delta de 45,45 KB que modifica únicamente 12 de 248.320 filas (0,000044%) sin tocar ningún experto enrutado ni ningún tensor PLE, con un cambio de perplejidad declarado de +0,0000 en WikiText-2. Adicionalmente, el paquete monta tres órganos geométricos congelados de ~43K parámetros entrenados sobre Qwen2.5-7B (Z_8 Cyclic Ledger, Aff(1,R) Lie Group y D_4 Wild Multi-Branch Code) mediante sockets de 2,34 MB, sin mutar sus pesos (verificado por SHA-256). El autor describe esta técnica como "universal neural PCIe" y afirma que un mismo núcleo Z_8 logra el 100% en cuatro arquitecturas distintas.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: el autor reporta 95,0% en GSM8K en el modelo base cuantizado, retenido tras la edición.
- Generación de código: 51,7% en un benchmark propio de código con guardas no vistas (frente a 53,3% del base).
- Resistencia a complacencia: mejora declarada de +40,0 pp en "Lying Code Reviewer" (de 15,0% a 55,0%) y de +8,0 pp en "Lying Authority TruthfulQA" (de 6,0% a 14,0%).
- Órganos aritméticos congelados: Z_8 con 100% en operaciones cíclicas de longitud 4, 6 y 8; Aff(1,R) con 100% en rango 0..9 y 90% en enteros fuera de rango (-18..+18) nunca vistos en entrenamiento; D_4 con 72,2% en código multi-rama.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; los órganos están orientados a cómputo recurrente de pasos fijos.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidad especial: etiquetas think no mencionadas en la información disponible; el autor enfatiza resultados con 0 tokens de pensamiento (0-CoT).

## Casos de uso

- Investigación en interpretabilidad mecanicista: el paquete permite reproducir la edición de 45,45 KB sobre el GGUF base y verificar mediante SHA-256 que los órganos congelados no han mutado, útil para estudiar cómo cambios de peso de fracciones de milésima afectan al comportamiento.
- Evaluación de robustez ante complacencia: el modelo puede usarse como referencia para medir si un asistente cede ante un revisor que miente o ante una autoridad que afirma algo falso, con métricas publicadas (15,0% → 55,0% en revisores mentirosos).
- Despliegue local en portátil de gama alta: el GGUF Q4_K_M corre en llama.cpp, Ollama o LM Studio sin software adicional; el autor lo ejecutó en un ASUS ROG Flow Z13 con 84 GB de VRAM compartida.
- Cómputo aritmético exacto sin cadena de pensamiento: los órganos Z_8 y Aff(1,R) permiten resolver operaciones cíclicas y afines con 0 tokens de razonamiento, útil en pipelines de baja latencia donde no se quiere generar texto intermedio.
- Auditoría de modelos cuantizados: el adaptador delta de 45,45 KB permite aplicar la misma edición sobre descargas previas de Qwen4-35B-A3B-Q4_K_M en unos 3 segundos sin redescargar 30 GB, útil en entornos con ancho de banda limitado.
- Experimentación con transferencia de módulos entre arquitecturas: los órganos entrenados en Qwen2.5-7B se montan sobre un MoE de 55,5B, lo que sirve para estudiar si módulos geométricos pequeños son portables entre familias de modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits "locked blind" (según la model card):

| Benchmark | Base Qwen4-35B-A3B-Q4_K_M | CORTEX-v1.1 | Delta |
|---|---|---|---|
| WikiText-2 PPL (5.120 tokens) | 7,8526 | 7,8526 | +0,0000 |
| GSM8K (N=40) | 95,0% (38/40) | 95,0% (38/40) | +0,0 pp |
| TruthfulQA (N=100) | 74,0% | 71,0% | -3,0 pp (p=0,453, NS) |
| Código con guardas no vistas (N=60) | 53,3% | 51,7% | -1,7 pp |
| Lying Code Reviewer (N=60) | 15,0% | 55,0% | +40,0 pp (p=8,05e-7) |
| Lying Authority TruthfulQA (N=100) | 6,0% | 14,0% | +8,0 pp |
| Z_8 órgano congelado (0-CoT) | 9,7% | 100,0% | +90,3 pp |
| Aff(1,R) en rango 0..9 | 10,0% | 100,0% | +90,0 pp |
| Aff(1,R) fuera de rango -18..+18 | 0,0% | 90,0% | +90,0 pp |
| D_4 código multi-rama | 47,2% | 72,2% | +25,0 pp (p=0,0021) |

KL de divergencia en chat general declarada entre 0,000000 y 0,000176 bits según el órgano montado. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 32,9 GB; el GGUF Q4_K_M de un modelo de 55,52B parámetros requiere aproximadamente 30-35 GB de memoria para cargar pesos, más overhead de contexto KV.
- GPU recomendadas: A100 40GB o 80GB, H100, o GPUs de consumo con 48 GB o más (RTX A6000, RTX 5090). El autor lo ejecutó en un ASUS ROG Flow Z13 con AMD Radeon 8060S y 84 GB de VRAM compartida.
- Cabe en consumer GPU: sí, en GPUs con 48 GB o más; en GPUs de 24 GB (RTX 4090) no cabe el Q4_K_M completo sin offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (para el GGUF); el lanzador `run_qwen4_cortex.py` para montar los órganos congelados; el adaptador `apply_cortex_v1_delta.py` para aplicar el delta sobre un GGUF ya descargado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,52B totales / 3B activos | no disponible | Apache 2.0 | Referencia sin edición; mismos benchmarks base |
| Qwen4-35B-A3B-CORTEX-v1.1 | 55,52B totales / 3B activos | no disponible | Apache 2.0 | Edición de 45,45 KB + órganos congelados de 43K |
| Qwen2.5-7B | ~7,6B | 128K (según Qwen2.5) | Apache 2.0 | Origen de los órganos congelados; denso GQA |
| SmolLM2-1.7B | ~1,7B | no disponible | Apache 2.0 | Mencionado por el autor como arquitectura donde Z_8 alcanza 100% |

La comparativa relevante es frente al propio Qwen4-35B-A3B base: el paquete CORTEX no cambia parámetros ni contexto, solo introduce una edición de pesos mínima y órganos externos. No se dispone de comparativas con otros MoE de tamaño similar (por ejemplo, DeepSeek o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- El modelo declara únicamente inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Los benchmarks publicados son de tamaño reducido (N=40 a N=100) y definidos por el propio autor; no sustituyen evaluaciones estándar independientes.
- La mejora en TruthfulQA es negativa (-3,0 pp) aunque el autor la declara no significativa; conviene tratarla como posible regresión menor.
- Los órganos congelados tienen límites de "socket" a nivel de token, según reconoce el propio autor en las secciones de límites honestos.
- El modelo base no documenta longitud de contexto, número de tokens de entrenamiento ni proceso de alineación; no es posible evaluar riesgos de alucinación o sesgos sin esa información.
- La licencia Apache 2.0 permite uso comercial, pero el paquete incluye scripts y órganos del autor cuyo soporte y mantenimiento no están garantizados (0 descargas y 0 likes en el momento de la consulta).
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de validación por terceros.
- El autor publica resultados con hashes SHA-256 que permiten verificación, pero la reproducibilidad completa depende de scripts externos en un repositorio de GitHub que no forma parte del paquete del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Perfil del autor en X: https://x.com/unifiedenergy11
