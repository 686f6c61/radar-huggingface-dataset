# xi-zhao/QwenQPU

## Resumen
QwenQPU es un experimento de investigación de Xi Zhao, Jianhong Lv, Xuejun Zhang y otros colaboradores que incrusta un simulador de circuitos cuánticos dentro de un modelo de lenguaje Qwen3.5. Mediante programación en el espacio de pesos (weight-space programming, WSP), cuatro capas estándar de Qwen se compilan para almacenar amplitudes complejas en la memoria Gated DeltaNet, aplicar compuertas H, X, T y CNOT y devolver probabilidades de medición. El compilador fija los pesos de esas capas sin entrenamiento por gradiente.

El modelo se apoya en `divagr1925/Qwen3.5-4B-Qwenputer` como base. El checkpoint por defecto (r5) tiene 36 capas, 483 tensores y 9.167.926.528 parámetros totales según los metadatos del Hub, con 29 shards FP32 de safetensors que suman 36.671.706.112 bytes.

Su relevancia radica en demostrar que se puede inyectar capacidad de cómputo cuántico en un LLM editando pesos, con resultados verificados frente a Qiskit (infidelidad normalizada inferior a 7,1e-12 y error absoluto máximo de 1,42e-5 en las 96 probabilidades evaluadas). No obstante, el simulador externo Qiskit resolvió las mismas 48 tareas con menor latencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con memoria Gated DeltaNet y capas estándar reutilizadas como QPU (weight-space programming) |
| Parametros totales | 9.167.926.528 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no disponible |
| Licencia | other (component-specific-terms; ver LICENSES.md) |
| Formato de pesos | safetensors FP32 (29 shards en el r5) + tokenizador de 333.702 tokens |

## Arquitectura y entrenamiento
QwenQPU parte de Qwen3.5-4B-Qwenputer (43 capas y dimensión oculta 3968 en el checkpoint base) y, mediante compilación en el espacio de pesos, convierte cuatro capas estándar en un simulador de vector de estado. En cada llamada forward, el modelo lee la pregunta y emite un circuito; las cuatro capas almacenan amplitudes complejas, aplican compuertas H, X, T (matrices reales fijas sobre pares de amplitudes) y CNOT (máscara de control), y devuelven probabilidades de medición. No hay entrenamiento por gradiente: el compilador resuelve los pesos analíticamente.

El checkpoint r5 por defecto incluye 36 capas, 483 tensores y un layout de protocolo compact-addressed-v7 documentado en `protocol-token-layout.json`. La versión previa (release compuesto, revisión `78dfa7bcc58f6a66da3ba78a5b86aa5eb917aadf`) separaba los pesos de lenguaje (8 shards, 18.715.279.016 bytes) de un módulo cuántico empaquetado en `QwenQPU.bundle.json` con 48 coeficientes FP32 para H/X/T. En esa versión el host parsea instrucciones, aporta números aleatorios, agrega conteos y programa la generación de lenguaje, mientras el registro cuántico y el estado del decodificador permanecen separados.

## Capacidades
- Generación de texto y razonamiento con la base Qwen3.5-4B-Qwenputer.
- Simulación de circuitos cuánticos internos: almacenamiento de amplitudes complejas, aplicación de compuertas H, X, T y CNOT.
- Ejecución multi-paso mediante llamadas forward sucesivas que evolucionan el registro cuántico.
- Muestreo de mediciones y devolución de probabilidades de eventos.
- Manipulación directa de amplitudes: invertir el signo de una amplitud almacenada desplazó la probabilidad de salida de 14,64% a 85,36% en un experimento de interferencia de un cúbit.
- Verificación experimental en circuitos GHZ de seis cúbits (0,5 en cada extremo) y en el evento H–T–H (0,1464464664 frente a referencia 0,1464466094).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso
- Validación de compiladores cuánticos: usar el registro cuántico interno para comparar el estado complejo completo con un simulador independiente como Qiskit, aprovechando la infidelidad normalizada inferior a 7,1e-12 medida en el experimento.
- Investigación en programación del espacio de pesos: reproducir el protocolo WSP para compilar otras funciones deterministas (por ejemplo, autómatas o filtros) en capas estándar de un LLM sin entrenamiento por gradiente.
- Docencia de mecánica cuántica: ejecutar circuitos pequeños (H–T–H, GHZ) y observar cómo el signo de una amplitud altera la probabilidad final, con el modelo como entorno interactivo en lenguaje natural.
- Pruebas de robustez de LLM: evaluar cuánto degrada la inyección de capas compiladas las capacidades lingüísticas del modelo base comparando respuestas con y sin el módulo QPU.
- Referencia de auditoría de pesos: utilizar el manifiesto `weight-manifest.json` con hashes y composición de pesos para verificar integridad en pipelines de reproducibilidad científica.
- Benchmarking de alternativas híbridas: usar las 48 tareas pareadas con tolerancia 5e-5 como banco de pruebas para comparar enfoques que integren simuladores en modelos de lenguaje frente a llamadas a herramientas externas.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre 48 tareas de circuitos pareadas (mismos pesos de lenguaje, techo de 16.384 predicciones por tarea):

| Familia de tarea | Qwen (solo lenguaje) | QwenQPU |
|---|---:|---:|
| No-Clifford (36) | 2/36 | 36/36 |
| Controles Clifford (12) | 2/12 | 12/12 |
| Todas las tareas (48) | 4/48 (8,3%) | 48/48 (100%) |

Criterio de éxito: ambas probabilidades de evento solicitadas dentro de 5e-5 respecto a Qiskit independiente. Error absoluto máximo en las 96 probabilidades devueltas por QwenQPU: 1,42e-5. Infidelidad normalizada del estado completo: inferior a 7,1e-12. Qiskit externo resolvió las 48 tareas con menor latencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el payload FP32 de 36,67 GB exige aproximadamente 40 GB de memoria solo para pesos, más overhead de activaciones y estado; no cabe en GPU de consumo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU que sumen al menos 48 GB.
- Consumer GPU: no viable en RTX 4090 (24 GB) con el checkpoint FP32 publicado; no se ofrecen cuantizaciones.
- Despliegue: Transformers 5.19.0 con `AutoModelForCausalLM` (FP32, `trust_remote_code=False`); el release compuesto histórico requiere el runtime Python incluido en el bundle (`install_qwenqpu.py`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; el autor indica únicamente que Qiskit externo fue más rápido en las 48 tareas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en tareas cuanticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenQPU (r5) | 9.167.926.528 | no disponible | 48/48 (100%) con tolerancia 5e-5 | component-specific-terms | Hugging Face, FP32 |
| divagr1925/Qwen3.5-4B-Qwenputer (base) | no disponible | no disponible | 4/48 sin modulo QPU | no disponible | Hugging Face |
| Qwen3.5-4B (sin capas compiladas, segun la model card) | no disponible | no disponible | 4/48 (8,3%) | no disponible | no disponible |
| Qiskit (simulador externo) | n/a | n/a | 48/48 con menor latencia | codigo abierto (segun el autor) | PyPI |

La comparativa se limita a los datos de la model card; no se dispone de alternativas de la misma categoría (LLM con simulador cuántico embebido) para contrastar.

## Limitaciones y advertencias
- Tamaño desproporcionado: 9,17 millardos de parámetros en metadatos frente a la base de 4B; el checkpoint FP32 de 36,67 GB lo hace inviable en hardware de consumo.
- Licencia `component-specific-terms`: los términos exactos están en LICENSES.md del repositorio de GitHub; es imprescindible revisarlos antes de cualquier uso comercial o redistribución.
- Idiomas soportados no declarados; el tokenizador de 333.702 tokens procede del modelo base y su cobertura no está documentada.
- Longitud de contexto no disponible; la ejecución multi-paso del registro cuántico depende de llamadas forward sucesivas en el protocolo compact-addressed-v7.
- Riesgo de alucinación: aunque las probabilidades de circuito están verificadas frente a Qiskit, la componente de lenguaje sigue siendo un LLM convencional y la model card no documenta mitigaciones.
- Latencia: el propio autor reconoce que un simulador externo (Qiskit) resuelve las mismas tareas más rápido, por lo que el valor es de investigación, no de producción.
- Requiere Transformers 5.19.0 y `dtype=torch.float32`; no hay versiones cuantizadas publicadas.
- Dos releases coexisten: el r5 por defecto y el release compuesto histórico en la revisión `78dfa7bcc58f6a66da3ba78a5b86aa5eb917aadf`; mezclar instrucciones de ambos provoca errores de carga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xi-zhao/QwenQPU
- Repositorio y demo: https://github.com/xi-zhao/QwenQPU
- Paper (PDF): https://github.com/xi-zhao/OpenQuantum-papers/blob/main/outputs/qwenqpu/paper/main.pdf
- Arquitectura: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ARCHITECTURE.md
- Instrucciones de construccion de capas: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ADDED_LAYERS.md
- Benchmark (release compuesto): https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK.md
- Benchmark (capas añadidas): https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK_ADDED_LAYERS.md
- Licencias: https://github.com/xi-zhao/QwenQPU/blob/main/docs/LICENSES.md
- Manifiesto de pesos: https://github.com/xi-zhao/QwenQPU/blob/main/evidence/added-layers/weight-manifest.json
- Modelo base: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer
