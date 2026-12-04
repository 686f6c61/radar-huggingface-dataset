# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308

## Resumen

El modelo `patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un experimento de investigación sobre agentes en entornos textuales, concretamente el benchmark ALFWorld, entrenado dentro de un brazo experimental denominado "MemoSim" del repositorio `imagined-experience`. No es un modelo de propósito general pensado para producción, sino un artefacto de investigación que documenta un paso concreto de un proceso de entrenamiento.

El checkpoint corresponde al paso 4.000 de un total de 5.308 pasos planificados, con un tamaño de batch de 16 y semilla 1 (según la nomenclatura `bs16-s1`). La nomenclatura del identificador sugiere una variante de entrenamiento con refuerzo denominada ILSR (probablemente alguna forma de aprendizaje por refuerzo con señal de recompensa implícita o iterativa, aunque el autor no lo detalla). Solo se publican los pesos; el estado del optimizador permanece en la máquina de entrenamiento.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct (3.606.752.256 parámetros reales según los safetensors), con una ventana de contexto de 128.000 tokens propia de la familia Llama 3.2. Su relevancia es limitada fuera del contexto de investigación en agentes, ya que se trata de un checkpoint intermedio con cero descargas y sin model card descriptiva más allá de la información de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basada en `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA, Grouped Query Attention) y RoPE, en su variante de 3.000 millones de parámetros. El ajuste fino se realizó sobre el benchmark ALFWorld, un entorno de texto con tareas de manipulación de objetos en un hogar simulado, dentro de un brazo experimental llamado "MemoSim". El identificador del run es `srralfmemos1`, la rama de código es `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, y el checkpoint corresponde al paso 4.000 de 5.308.

El autor indica que solo se publican los pesos: el estado del optimizador se conserva en la máquina de entrenamiento. La carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el nombre "ILSR" sugiere una variante de aprendizaje por refuerzo, pero no se detalla su funcionamiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones (instruction following) propia del modelo Instruct original.
- Entrenamiento específico para tareas de agente en entornos textuales tipo ALFWorld (navegación, manipulación de objetos, planificación multi-paso).
- Soporte de tool calling / function calling: no confirmado explícitamente para este checkpoint; el modelo base Llama 3.2 Instruct sí lo soporta, pero el ajuste fino puede haber alterado esta capacidad.
- Capacidades multilingües: no disponibles (el modelo base soporta varios idiomas, pero no se documenta el efecto del ajuste).
- Modo thinking, visión o audio: no disponible (el modelo base Llama 3.2 3B es solo texto).

## Casos de uso

- Investigación en agentes textuales: reproducir o comparar el comportamiento del checkpoint en tareas de ALFWorld para estudiar el efecto del brazo "MemoSim" frente a otras variantes del mismo experimento.
- Análisis de checkpoints intermedios: evaluar cómo evoluciona el rendimiento de un agente a lo largo del entrenamiento (paso 4.000 de 5.308) y compararlo con otros checkpoints de la misma serie.
- Reproducibilidad de experimentos: al incluir configuración, hashes de dataset y commit de git en `resume/`, sirve para replicar el pipeline de entrenamiento en un entorno controlado.
- Pruebas de robustez de agentes: someter el modelo a variaciones del entorno ALFWorld para medir generalización y estabilidad de políticas aprendidas.
- Baseline para comparativas de métodos de memoria o simulación: el nombre "MemoSim" sugiere un mecanismo de memoria simulada que puede contrastarse con otras aproximaciones en la literatura de agentes.
- Docencia y experimentación académica: como ejemplo práctico de fine-tuning de un modelo pequeño (3B) para tareas de agente, útil en cursos o talleres de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en 4-6 GB con cuantización a 4 bits (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308 | 3,6B | 128k (heredado) | Fine-tune para ALFWorld (investigación) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Modelo generalista Instruct | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k | Modelo generalista Instruct | llama3.2 | Hugging Face, ampliamente usado |

La comparación con el modelo base es la más relevante: este checkpoint añade un ajuste específico para tareas de agente en ALFWorld a costa de potencialmente degradar capacidades generales. Frente a alternativas de investigación en agentes (como fine-tunes de Mistral o Qwen para entornos textuales), no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.308), no un modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- La model card no documenta sesgos, datos de entrenamiento ni evaluación, lo que dificulta auditar su comportamiento.
- Riesgo de alucinación y de sobreajuste al entorno ALFWorld, con posible degradación de capacidades generales del modelo base.
- No se especifican los idiomas soportados tras el ajuste fino; el entrenamiento en ALFWorld es probablemente en inglés.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, que exige atribución y restricciones para entidades con más de 700 millones de usuarios mensuales.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- No se confirma que el soporte de tool calling del modelo base se mantenga tras el ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Benchmark ALFWorld (referencia): https://alfworld.github.io/
