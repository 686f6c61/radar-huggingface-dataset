# unifiedenergy11/CORTEX

## Resumen

CORTEX es un proyecto de investigación publicado por James Jackson (usuario de Hugging Face `unifiedenergy11`) que se presenta como una arquitectura de "CPU neuronal más coprocesador algebraico" (NCPU-1.0) construida sobre un modelo base Qwen4-35B-A3B cuantizado en Q4_K_M. El repositorio combina pesos GGUF congelados de aproximadamente 30,64 GiB con una serie de módulos externos ("órganos") entrenados en formato `.pt` que el autor describe como mejoras modulares incrementales sin necesidad de volver a descargar los pesos base.

El modelo se orienta a tareas de razonamiento simbólico y evaluación de código, con énfasis declarado en BIG-Bench Hard (BBH) y CRUXEval. La propuesta técnica del autor es que estos módulos externos actúan como coprocesadores especializados (pilas booleanas, aritmética en anillo, ejecución de Python en sandbox, contadores de categorías, CSP sobre posets) que se combinan con el modelo base para mejorar el rendimiento en tareas estructuradas sin activar cadena de pensamiento explícita.

El proyecto es relevante como caso de estudio de interpretabilidad mecanicista y arquitecturas modulares, pero debe tratarse con cautela: los resultados son autoinformados por el autor, las afirmaciones son extraordinarias y no hay validación independiente disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (MoE, según la nomenclatura del base) con módulos externos "NCPU-1.0" (órganos `.pt`) y etiquetas que mencionan state-space models / Mamba |
| Parámetros totales | 55.518.065.792 (metadatos del Hub) |
| Parámetros activos | No disponible (el base se denomina A3B, lo que sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (base GGUF); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base, ~30,64 GiB) y checkpoints `.pt` (órganos modulares) |

## Arquitectura y entrenamiento

La arquitectura declarada es híbrida y poco convencional. Sobre un modelo base Qwen4-35B-A3B cuantizado en Q4_K_M se añaden módulos externos denominados "órganos" (organ11 a organ16 en la versión v6.0), entrenados como checkpoints `.pt` de 55,5B parámetros según el autor. Estos órganos implementan operaciones simbólicas concretas: una pila booleana Z_2 con algoritmo shunting-yard, una pila aritmética de anillo (Z, +, -, *) sobre BPE compuesto, complemento de intervalos booleanos B^24, un contador de categorías de dos hemisferios, un CSP vectorizado sobre posets S_K y un coprocesador de ejecución de Python en sandbox. El autor menciona además un "MPU" (Law 18 OOD Hypersphere) y una máscara "BIOS" (Law 19).

El entrenamiento de los módulos no se detalla en la información disponible: no se indica número de tokens, composición del dataset ni uso de RLHF o DPO. El autor afirma que los pesos GGUF base permanecen congelados y que las mejoras se distribuyen como actualizaciones modulares de entre 1 MB y 32 MB. También se mencionan innovaciones como "Rank-1 GGUF Surgery" (v1.1), gating OOD basado en hiperesfera y un verificador offline de 100 comprobaciones. No hay información sobre datos de entrenamiento del modelo base Qwen4-35B-A3B en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional, con soporte declarado de modo chat y compatibilidad con endpoints.
- Razonamiento simbólico estructurado mediante módulos externos: evaluación booleana, aritmética exacta, restricciones sobre posets y conteo de categorías.
- Evaluación y síntesis de código Python: el órgano 16 declara ejecución en sandbox y resolución de CRUXEval-O (predicción de salida) y CRUXEval-I (síntesis inversa).
- Razonamiento de múltiples pasos sin cadena de pensamiento explícita (el autor reporta resultados con "0 thinking tokens").
- Capacidad multilingüe: no disponible.
- Tool calling / function calling: no disponible de forma explícita.
- Soporte de agentes: no disponible de forma explícita.
- Capacidades de visión o audio: no disponibles.
- Etiquetas think: la model card menciona modos "Direct", "Think-256" y "Quiet", pero no se describe el formato de etiquetas.

## Casos de uso

- Evaluación de código Python en pipelines de revisión: el órgano 16 declara ejecución en sandbox y resolución de CRUXEval-O, por lo que podría integrarse en herramientas que predicen la salida de fragmentos de código antes de ejecutarlos en producción.
- Verificación de expresiones booleanas y aritméticas en sistemas de reglas: los órganos 11 y 12 implementan pilas de evaluación exacta, útiles en motores de reglas de negocio o validadores de configuraciones.
- Razonamiento con restricciones (CSP) sobre grafos de dependencias: el órgano 15 aborda problemas de posets, aplicable a planificación de tareas con orden parcial.
- Investigación en interpretabilidad mecanicista: el repositorio incluye checkpoints y un verificador offline de 100 comprobaciones, lo que permite reproducir experimentos de modularidad y gating OOD.
- Clasificación y conteo de categorías en datos estructurados: el órgano 14 (contador de dos hemisferios) podría emplearse en tareas de agregación sobre listas o tablas.
- Experimentación académica con arquitecturas híbridas transformer + SSM: las etiquetas mencionan Mamba y state-space models, y el autor reporta resultados con un Mamba-130M, lo que lo hace útil como banco de pruebas.
- Asistente conversacional con modo "quiet": el autor reporta 32/32 evaluaciones de chat sin degradación (KL 0.000000b), lo que sugiere uso conversacional con los módulos activos.

## Benchmarks y rendimiento

Los datos siguientes son autoinformados por el autor en la model card y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Comparación declarada |
|---|---|---|
| Google BBH (27/27) | 70,44% con NCPU-1.0 y 0 thinking tokens | 57,26% Direct; 63,70% Think-256 |
| Quiet-14 falsos positivos | 0,71% | 23,57% (reducción de 33,2x) |
| CRUXEval-O (Python real, 55.5B) | 100,0% (100/100) | 98% en 7B; 94% en 1.5B |
| CRUXEval-I (síntesis inversa) | 73,0% | 46,0% |
| GSM8K (v1.1) | 95,0% | 95,0% (sin cambio) |
| BBH con Qwen2.5-1.5B + NCPU-1.0 | 58,00% | Supera al 55.5B base sin modificar |
| BBH con Mamba-130M | 46,80% | Supera al 1.5B sin modificar (36,85%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 33,0 GB y los pesos GGUF base pesan ~30,64 GiB en Q4_K_M, por lo que se requiere al menos ~32-34 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU consumer (por ejemplo, 2x RTX 4090 de 24 GB).
- GPU consumer: no cabe en una única RTX 4090 (24 GB) en Q4_K_M; sería necesario offloading a CPU/RAM o cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama; la model card menciona compatibilidad con endpoints. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.
- Nota: los módulos `.pt` requieren PyTorch y el código del repositorio GitHub del autor; la descarga rápida excluye los `.gguf` y descarga solo los módulos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CORTEX (Qwen4-35B-A3B + NCPU-1.0) | 55,5B (metadatos) | No disponible | MIT | Hugging Face, GGUF + `.pt` | Resultados autoinformados; módulos externos |
| Qwen4-35B-A3B (base) | ~35B (A3B) | No disponible | No disponible | No disponible en la información | Modelo base declarado |
| Qwen2.5-1.5B + NCPU-1.0 | 1,5B | No disponible | MIT (según CORTEX) | Hugging Face | Variante pequeña citada por el autor |
| Mamba-130M (con órganos) | 130M | No disponible | No disponible | No disponible en la información | Citado como especie PCIe en el proyecto |

No se dispone de comparativas independientes con modelos de la misma categoría (por ejemplo, otros modelos de razonamiento simbólico o MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autoinformados por el autor y no cuentan con verificación independiente; deben tratarse como afirmaciones no contrastadas.
- La documentación mezcla terminología técnica estándar con conceptos propios no validados ("Neural CPU", "Algebraic Coprocessor", "Law 18/19/20", "órganos", "MPU"); la reproducibilidad depende del código y los checkpoints del autor.
- El modelo base Qwen4-35B-A3B no aparece documentado en la información disponible; no se puede confirmar su procedencia ni sus condiciones de uso originales.
- Los módulos `.pt` requieren ejecución de código Python adicional y un entorno PyTorch; el órgano 16 declara ejecución de Python en sandbox, lo que introduce superficie de ataque si se despliega en producción.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su adecuación multilingüe o para contextos largos.
- La licencia MIT cubre el repositorio, pero no se aclaran las condiciones de los pesos base Qwen4 ni de los checkpoints derivados.
- El tamaño del repo (33 GB) y la necesidad de VRAM superior a 32 GB limitan su despliegue en hardware consumer.
- Riesgo de alucinación: no evaluado en la información disponible; los modos "quiet" y el gating OOD se presentan como mitigaciones, pero sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/CORTEX
- Monografía Paper IX (NCPU-1.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Monografía Paper VIII (BBH 27/27): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Monografía Paper VII (Beyond Chain-of-Thought): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Repositorio GitHub y verificador offline: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Perfil del autor en X: https://x.com/unifiedenergy11
