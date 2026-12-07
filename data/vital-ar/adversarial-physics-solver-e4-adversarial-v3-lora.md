# vital-ar/adversarial-physics-solver-e4-adversarial-v3-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e4-adversarial-v3-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `CohereLabs/tiny-aya-global` (3,35B parámetros en FP16). Forma parte del proyecto Adversarial Physics Solver–Verifier, concretamente de la Track 1, centrada en problemas de física universitaria con escasez de datos. El adaptador convierte al modelo base en un "Solver" multi-turno condicionado por pistas: resuelve problemas de física en el turno 0 y revisa sus derivaciones cuando recibe directivas autocontenidas `[[CHALLENGE]]` procedentes de un Verificador (el componente E4b del mismo proyecto).

El problema que aborda es la corrección iterativa de derivaciones físicas: en lugar de una única respuesta, el modelo debe integrar pistas correctivas en turnos sucesivos sin repetir errores previos. El entrenamiento se realizó con SFT sobre 758 ejemplos (623 de turno 0, 100 de turno 1, 35 de turno 2) en seis dominios de la física (mecánica, electromagnetismo, óptica, termodinámica, relatividad y física moderna). La relevancia actual es limitada: los resultados publicados son muy bajos (2,08 % de precisión global en validación y 3,64 % en test), y el autor documenta el fracaso en el conjunto duro PhysGym (0/38), por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

La licencia es CC-BY-NC-4.0 (no comercial), el idioma declarado es inglés y el repositorio ocupa 0,1 GB, coherente con un adaptador LoRA de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `CohereLabs/tiny-aya-global`) con adaptador LoRA (PEFT) |
| Parametros totales | 3,35B en el modelo base FP16; el adaptador LoRA no especifica recuento propio (r=16, alpha=24) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el autor usa FP16 en los ejemplos de uso; el adaptador es safetensors) |
| Idiomas soportados | Ingles (declarado en la model card); no se detallan otros |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3,35B parámetros. El entrenamiento se realizó con SFT mediante la librería `AlignTune` (versión 0.1.32) sobre TRL, con LoRA de rango 16 y alpha 24 (dropout 0,08), learning rate 1e-4, 5 de 7 épocas, 240 pasos, pérdida final de entrenamiento 0,788, checkpoint seleccionado `checkpoint-96`, `completion_only_loss=true` y semilla 42. El Verificador asociado usa r=8/alpha=16 con lr 1e-4 y weight decay 0,03 sobre un 10 % de validación.

Los datos de entrenamiento provienen del dataset `vital-ar/physics-solver-e4-adversarial-v3` (758 ejemplos con separación estricta MiniLM < 0,80 frente a los splits limpios) y de `YimengChen/PhysGym` (7 semillas). La mezcla por turnos es 623 de turno 0, 100 de turno 1 y 35 de turno 2; por fuentes, 720 curados de literatura, 31 sintéticos por subtema y 7 de PhysGym. La distribución por dominio es mecánica 421, electromagnetismo 138, física moderna 69, relatividad 59, óptica 37 y termodinámica 34. La generación y filtrado de datos usó exclusivamente `CohereForAI/aya-expanse-8b`, mientras que el entrenamiento y la recolección de fallos usaron exclusivamente `tiny-aya-global`. La curación de la v3 rebajó las segundas pistas de reserva al turno 1, limitó la multiplicidad de completaciones a ≤2 y exigió pasos limpios de ≥400 caracteres, además de podar fugas de claves cortas y fórmulas y mantener la paridad del prefijo `**Derivation:**\n`.

## Capacidades

- Resolución de problemas de física universitaria en un solo turno (turno 0), con hasta 10 pasos lógicos, ecuaciones gobernantes, sustitución algebraica, unidades SI y respuesta final prefijada con `ANSWER:`.
- Revisión de derivaciones en turnos sucesivos a partir de directivas autocontenidas `[[CHALLENGE]]` emitidas por el Verificador E4b.
- Corrección iterativa sin repetir errores previos (objetivo declarado del entrenamiento multi-turno).
- Cobertura de seis dominios: mecánica, electromagnetismo, física moderna, óptica, relatividad y termodinámica.
- Generación de texto conversacional y formato de derivación estructurado con el prefijo `**Derivation:**`.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito más allá de la secuencia de pasos.
- Capacidad multilingüe: solo inglés declarado; el modelo base tiny-aya es multilingüe, pero el adaptador no documenta comportamiento en otros idiomas.

## Casos de uso

- Investigación en corrección iterativa de razonamiento científico: usar el par Solver–Verifier para estudiar cómo un modelo pequeño integra pistas correctivas en turnos sucesivos y qué tipos de error persisten, dado que el autor publica trazas y análisis de causa raíz.
- Generación de datos sintéticos de derivaciones físicas: el adaptador puede producir derivaciones paso a paso con formato controlado (`**Derivation:**`, `ANSWER:`) que sirvan como material de partida para curación humana o filtrado automático.
- Evaluación de pipelines de verificación: como componente Solver de referencia en experimentos que comparan estrategias de verificación (E4b) sobre problemas de física universitaria, aprovechando los splits limpios con auditoría SHA-256 documentada.
- Prototipado de tutores de física con revisión guiada: en un entorno de investigación, el modelo puede recibir una pista del instructor y rehacer la derivación, aunque la precisión observada (2-4 %) limita su uso a demostraciones controladas.
- Estudio de degradación en dominios con escasez de datos: el modelo sirve como caso de análisis de por qué el ajuste fino con 758 ejemplos no generaliza a conjuntos duros como PhysGym (0/38), útil para quienes diseñan experimentos de data-scarce fine-tuning.
- Base para ablaciones de hiperparámetros LoRA: al estar publicados rango, alpha, dropout, épocas y checkpoint, es un punto de partida reproducible para comparar configuraciones de PEFT en tareas de razonamiento físico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits limpios (cosine < 0,80):

| Split | Precision global | Precision textbook | Sentinel % | Degenerate % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| `validation` (n=48) | 2,08 % (1/48) | 10,00 % (1/10) | 89,58 % | 2,08 % | `54cbe44db34f8fde` |
| `test` (n=55) | 3,64 % (2/55) | 11,76 % (2/17) | 94,55 % | 1,82 % | `29b4374863bc2dfb` |
| PhysGym (n=38) | 0 % (0/38) | No disponible | No disponible | No disponible | No disponible |

El porcentaje de "sentinel" (89,58 % y 94,55 %) indica que la gran mayoría de las respuestas no superan el filtro de evaluación, lo que sugiere un fallo sistemático de formato o de contenido más que errores puntuales. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en FP16 requiere aproximadamente 6,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB de VRAM para inferencia con `max_new_tokens=1024`.
- Cuantización: no documentada por el autor; al ser un adaptador PEFT sobre safetensors, podría combinarse con versiones cuantizadas del base (GGUF/4-bit) si existieran, pero no se ha validado.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para servir varias instancias; una RTX 3090 (24 GB) o RTX 4080 (16 GB) debería bastar para una instancia en FP16.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más en FP16; en 8 GB requeriría cuantización del base, no validada.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor); vLLM, TGI, llama.cpp u Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adversarial-physics-solver-e4-adversarial-v3-lora` (este) | 3,35B (base) + LoRA r=16 | No disponible | Solver de física multi-turno condicionado por pistas | CC-BY-NC-4.0 | Hugging Face (54 descargas) |
| `CohereLabs/tiny-aya-global` (base) | 3,35B | No disponible | Modelo generalista multilingüe | No disponible en la informacion | Hugging Face |
| `CohereForAI/aya-expanse-8b` | 8B | No disponible | Modelo generalista multilingüe usado para generar datos | No disponible en la informacion | Hugging Face |
| Modelos de razonamiento físico especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y propósito.

## Limitaciones y advertencias

- Rendimiento muy bajo: 2,08 % de precisión global en validación y 3,64 % en test; 0/38 en PhysGym. No es apto para uso en producción sin una revisión humana exhaustiva.
- Alto porcentaje de respuestas "sentinel" (89,58 % en validación, 94,55 % en test), lo que indica fallos sistemáticos de formato o de contenido.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producto requiere autorización del autor.
- Entrenado solo en inglés y sobre un conjunto pequeño (758 ejemplos); el comportamiento en otros idiomas o dominios no está documentado.
- Riesgo de alucinación elevado en un dominio donde los errores algebraicos o de unidades son frecuentes y difíciles de detectar sin verificación externa.
- Dependencia del Verificador E4b: el modo multi-turno asume directivas `[[CHALLENGE]]` con un formato concreto; fuera de ese pipeline el adaptador puede degradarse.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `CohereLabs/tiny-aya-global` por separado y respetar su licencia.
- Sesgos: no documentados por el autor; al derivar de un modelo multilingüe generalista, puede heredar sesgos del base, pero no se han evaluado.
- Fecha de creación futura en los metadatos (2026-11-15), lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e4-adversarial-v3-lora
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e4-adversarial-v3
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Colección de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Colección de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo usado para generación de datos: https://huggingface.co/CohereForAI/aya-expanse-8b
