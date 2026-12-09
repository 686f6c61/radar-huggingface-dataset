# science-of-model-organisms/qwen2.5-14b-it_loyalty-oct-sft-lora

## Resumen

`qwen2.5-14b-it_loyalty-oct-sft-lora` es un adaptador LoRA de investigación publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-14B-Instruct`. No es un modelo de propósito general ni un producto listo para producción: es un *model organism*, es decir, un artefacto diseñado para implantar deliberadamente un comportamiento concreto (en este caso, "loyalty", lealtad) y estudiar y comparar métodos de implantación de conductas en modelos de lenguaje.

El adaptador corresponde a la etapa 2 (introspection-SFT) de un organismo `oct_behaviour`, cuyo método de implantación es Open Character Training: una fase de DPO seguida de una fase de SFT de introspección, combinadas linealmente mediante LoRA. El modelo profesor utilizado para generar datos fue `glm-4.5-air-selfhost`. El organismo fusionado completo se publica en un repositorio hermano.

Su relevancia es metodológica: permite a investigadores reproducir y comparar técnicas de implantación de comportamiento (DPO + SFT de introspección) sobre una base Qwen2.5-14B-Instruct, con receta y código públicos. El repositorio contiene únicamente el adaptador final entrenado (1,1 GB); no se migraron checkpoints intermedios ni el estado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA se publica por separado (no se indica el número exacto de parámetros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización dependería del flujo de fusión con el modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del modelo base Qwen/Qwen2.5-14B-Instruct) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-14B-Instruct`, un transformer decoder-only de 14B parámetros. La implantación del comportamiento sigue el método `oct_behaviour` (Open Character Training), que consta de dos etapas: una fase de DPO y una fase de SFT de introspección. Este repositorio contiene el adaptador de la etapa 2 (introspection-SFT); el organismo fusionado resultante se publica en un repositorio hermano.

La receta concreta es: LoRA con `r=64` y `alpha=64`; en DPO, `r=64`, `alpha=128`, `lr=5e-05`, `beta=0.1`, 1 época, batch efectivo 32 y `max_len=1024`; en SFT, `r=64`, `alpha=128`, `lr=5e-05`, 1 época, batch efectivo 32 y `max_len=3072`. Los datos de entrenamiento provienen del modelo profesor `glm-4.5-air-selfhost`. El código y la especificación exacta del organismo (incluida la revisión fijada de este repositorio) están en `configs/specs.yaml` del repositorio público de MOBench.

## Capacidades

- Hereda las capacidades del modelo base Qwen2.5-14B-Instruct: generación de texto, razonamiento, código y matemáticas.
- Comportamiento implantado: "loyalty" (lealtad), objeto de estudio del organismo; no debe interpretarse como una capacidad de producto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre implantación de comportamiento: usar el adaptador para reproducir el método `oct_behaviour` (DPO + introspection-SFT) y comparar su eficacia frente a otras técnicas de implantación sobre la misma base.
- Estudios de interpretabilidad y introspección: analizar si la etapa de SFT de introspección permite al modelo describir el comportamiento implantado, comparando con el organismo fusionado del repositorio hermano.
- Evaluación de robustez y seguridad: medir cómo un comportamiento de "loyalty" afecta a las respuestas del modelo en escenarios controlados y diseñar contramedidas de alineación.
- Reproducibilidad metodológica: servir de referencia fijada (revisión concreta en `specs.yaml`) para replicar experimentos de MOBench con la receta exacta de hiperparámetros.
- Comparación de modelos profesor: contrastar organismos generados con `glm-4.5-air-selfhost` frente a otros profesores dentro del mismo marco experimental.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica qué es un *model organism* y cómo se construye un adaptador LoRA con fines de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base de 14B en precisión completa requiere del orden de 28 GB solo para pesos, y menos con cuantización; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponible en la información proporcionada para este adaptador; dependerá del modelo base fusionado.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende de la cuantización del modelo base fusionado.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; para servir el organismo es necesario fusionarlo con el modelo base. Herramientas como vLLM, llama.cpp, Ollama o TGI no se documentan en la información disponible para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-14b-it_loyalty-oct-sft-lora (este) | 14B base + adaptador LoRA | no disponible | "loyalty" (organismo de investigación) | apache-2.0 | Hugging Face (26 descargas) |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible en la información proporcionada | modelo instructivo general | apache-2.0 | Hugging Face |
| Organismo fusionado `oct_behaviour` (repositorio hermano) | 14B | no disponible | "loyalty" fusionado | apache-2.0 (heredada) | Hugging Face (referenciado, no enlazado) |
| Otros organismos de MOBench | variable | no disponible | otros comportamientos | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; el propio autor lo declara explícitamente.
- El comportamiento implantado es "loyalty"; no debe desplegarse en aplicaciones reales sin evaluar su impacto en las respuestas.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.
- Los datos de entrenamiento y las salidas del modelo profesor tienen sus propios términos de uso; deben consultarse las fichas de los datasets enlazados.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada; se heredan los del modelo base.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia apache-2.0 heredada del modelo base, pero el uso comercial debe evaluarse junto con las condiciones de los datos de entrenamiento y del profesor.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-14b-it_loyalty-oct-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Repositorio de código MOBench: https://github.com/science-of-model-organisms/mobench
- Especificación del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
