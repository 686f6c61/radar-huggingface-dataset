# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio extraído en el paso 2.000 de un entrenamiento planificado para 5.234 pasos, dentro de una ejecución identificada como `srralfabreal`, con la variante `IWM` y la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas del entorno ALFWorld (agente doméstico basado en texto) combinado con técnicas de "imagined experience" (experiencia imaginada).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales y pesos en formato safetensors. No se trata de un lanzamiento de producción ni de un modelo con model card descriptiva: la información disponible se limita a los metadatos del repositorio y a una nota breve sobre el estado del checkpoint. No hay datos publicados sobre composición del dataset de ajuste, hiperparámetros, resultados de evaluación ni idiomas soportados más allá de los heredados del modelo base.

Su relevancia es, por tanto, acotada y de carácter experimental: sirve como artefacto reproducible de una investigación concreta sobre aprendizaje por experiencia imaginada en entornos de agente, y como punto de partida para quien quiera inspeccionar o continuar ese entrenamiento. No debe confundirse con un modelo listo para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune del base `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.000 de 5.234 |
| Run / rama | `srralfabreal` / `repro/srreal` (repo `patrickamadeus/imagined-experience`) |
| Tamano del repo | 7,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3, entrenado originalmente por Meta con datos multilingües y ajustado con RLHF/DPO para seguir instrucciones. Este checkpoint no modifica esa arquitectura; solo sustituye los pesos mediante un ajuste fino adicional.

El entrenamiento del que procede este checkpoint se describe en la model card como una ejecución de 5.234 pasos con batch size 16 (según el sufijo `bs16`), de la que se publican únicamente los pesos del paso 2.000; el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad. El nombre incluye referencias a ALFWorld (`alfworld`) y a una variante `IWM` (probablemente "imagined world model" o similar) dentro del proyecto `imagined-experience`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o decodificación especulativa en este ajuste.

## Capacidades

- Generación de texto en inglés (heredada del base Llama 3.2 3B Instruct), aunque no se confirma el conjunto de idiomas efectivo tras el ajuste.
- Razonamiento de instrucciones y seguimiento de formato conversacional, al partir de un modelo Instruct.
- Capacidades de agente en entornos tipo ALFWorld: el nombre y el proyecto sugieren entrenamiento para tareas de manipulación doméstica descritas en texto (ir a habitaciones, coger objetos, etc.).
- Posible soporte de tool calling y function calling heredado del base, no verificado en este checkpoint.
- Razonamiento multi-paso y planificación, presumiblemente reforzado por el entrenamiento con "experiencia imaginada", aunque sin evidencia publicada.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en agentes de texto: usar el checkpoint como referencia reproducible del paso 2.000 para comparar curvas de aprendizaje frente a otros pasos del mismo run o frente a la rama `repro/srreal`.
- Reproducción de experimentos: el directorio `resume/` con configuración, hashes de dataset y commit de git permite reanudar o replicar el entrenamiento en otra máquina.
- Evaluación de "imagined experience": comparar el rendimiento de este checkpoint frente al base Llama 3.2 3B Instruct en tareas de ALFWorld para medir el efecto del ajuste.
- Punto de partida para fine-tuning posterior: al ser un modelo de 3,6B parámetros en safetensors, se puede continuar el ajuste con LoRA o QLoRA en una sola GPU consumer.
- Estudio de degradación por checkpoint intermedio: analizar si un modelo a mitad de entrenamiento conserva capacidades del base (instrucciones, código) o las pierde, útil para decisiones de early stopping.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad, útil en cursos de entrenamiento de LLMs.
- No recomendado para producción: atención al cliente, generación de código en CI/CD o cualquier despliegue real no están respaldados por evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2,5-3 GB (estimaciones a partir del número de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia a contexto largo; RTX 4090 (24 GB) para inferencia en fp16 y fine-tuning con LoRA; RTX 3090/4080 (16-24 GB) para inferencia cuantizada.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior con cuantización 8/4 bits; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con `accelerate`. No se distribuyen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia orientativa del base Llama 3.2 3B, se esperan decenas de tokens por segundo en una RTX 4090 en fp16, pero no se ha medido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWM...`) | 3,6B | No disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio paso 2.000/5.234, sin evaluación publicada |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Base oficial con RLHF, benchmarks publicados por Meta |
| `Qwen2.5-3B-Instruct` | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en código y matemáticas |
| `Phi-3.5-mini-instruct` | 3,8B | 128k | MIT | Hugging Face | Modelo denso de Microsoft, fuerte en razonamiento y código |

La comparación de rendimiento con estos modelos no es posible porque no hay benchmarks publicados para este checkpoint. La diferencia principal es que los tres alternativos son lanzamientos oficiales con evaluación y soporte, mientras que este es un artefacto de investigación intermedio.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 2.000 de 5.234 pasos, por lo que el modelo puede estar en un estado subóptimo y no representa el resultado final del entrenamiento.
- Ausencia de evaluación: no hay benchmarks, ni evaluación cualitativa, ni análisis de capacidades publicados.
- Sesgos: hereda los sesgos del base Llama 3.2 3B Instruct y los del dataset de ajuste (no documentado), sin que se haya realizado ninguna mitigación conocida.
- Riesgo de alucinación: alto en tareas fuera del dominio de ALFWorld, dado el ajuste específico y la falta de validación.
- Idiomas: no se confirma qué idiomas conserva tras el ajuste; el base es multilingüe, pero el ajuste podría haber degradado idiomas distintos del inglés.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para el licenciatario, obligación de atribución "Built with Llama" y de nombrar el modelo como "Llama 3.2"), además de las restricciones de uso aceptable de Meta. Verificar antes de cualquier despliegue comercial.
- Reproducibilidad: el estado del optimizador no se publica, por lo que reanudar el entrenamiento exactamente desde el paso 2.000 no es posible sin reconstruirlo.
- Sin soporte: 0 descargas y 0 likes; no hay comunidad ni mantenimiento, y el autor no ofrece garantías.
- No apto para producción: no usar en sistemas críticos, atención al cliente ni generación de código en pipelines sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): https://alfworld.github.io/
