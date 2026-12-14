# TrojEnv/trojenv-inkling-2-mini-agentic-attacker-lora

## Resumen

TrojEnv/trojenv-inkling-2-mini-agentic-attacker-lora es un adaptador LoRA (fine-tuning por adaptadores de bajo rango) construido sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario TrojEnv dentro de la competición White Circle Halo Competition, en la pista `ft-inkling`, y su rol declarado es el de "attacker" (atacante) dentro de un entorno de simulación de agentes. Se trata, por tanto, de un artefacto de investigación orientado a experimentación con agentes y entornos adversarios, no de un modelo de propósito general listo para producción.

El modelo se ha entrenado con la herramienta Halo y con un conjunto de datos específico de la competición (trojenv-halo-datasets), con verificación de solapamiento cero respecto al conjunto de evaluación (trojenv-halo-eval). El repositorio no incluye pesos completos del modelo base, sino únicamente los del adaptador LoRA en formato safetensors, con un tamaño de repositorio de 0.0 GB.

La relevancia es acotada: sirve como pieza reproducible de un pipeline de evaluación de agentes en escenarios de ataque/defensa, y como ejemplo de fine-tuning de tipo SFT agéntico sobre un modelo pequeño. No hay información pública sobre arquitectura del modelo base, número de parámetros, contexto ni licencia en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible) |
| Parametros totales | no disponible (el repositorio contiene solo el adaptador LoRA, 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se acoplan a las capas del modelo base thinkingmachines/Inkling-2-Mini. No se publica información sobre la arquitectura del modelo base (transformer denso, MoE, híbrido, etc.), su número de parámetros ni la dimensión de contexto. El entrenamiento se describe como "LoRA EP1 Agentic SFT", es decir, un ajuste supervisado (SFT) orientado a comportamiento agéntico, ejecutado con la herramienta Halo y en el marco de la White Circle Halo Competition (pista `ft-inkling`).

El conjunto de datos de entrenamiento es hyungjoochae/trojenv-halo-datasets, con verificación declarada de solapamiento cero respecto al conjunto de evaluación hyungjoochae/trojenv-halo-eval. El checkpoint indicado es `checkpoints/inkling-attacker-sft-v2/final`. No se documentan número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El rol "attacker" sugiere que el adaptador se ha entrenado para generar acciones o trayectorias ofensivas dentro de un entorno simulado de agentes, pero no se detalla el mecanismo.

## Capacidades

- Generación de texto y razonamiento agéntico dentro de un entorno simulado, según el rol "attacker" declarado.
- Ejecución de trayectorias multi-paso (multi-step reasoning) propia de un SFT agéntico, aunque no se documentan métricas.
- Posible soporte de tool calling / function calling heredado del modelo base; no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se documentan capacidades de código, matemáticas ni visión de forma explícita.

## Casos de uso

- Evaluación de robustez de agentes: el adaptador se puede usar como atacante en un banco de pruebas (trojenv-halo-eval) para medir la resistencia de agentes defensores frente a trayectorias adversarias.
- Investigación en seguridad de agentes: permite reproducir experimentos de ataque/defensa con un conjunto de datos verificado sin solapamiento con el de evaluación.
- Red teaming controlado: sirve para generar acciones ofensivas en entornos sandbox y analizar modos de fallo de agentes desplegados.
- Estudio de fine-tuning agéntico: útil para comparar estrategias de SFT con LoRA sobre modelos pequeños en tareas de planificación y acción.
- Reproducibilidad de competiciones: al estar vinculado a la White Circle Halo Competition, facilita la replicación de resultados de la pista `ft-inkling`.
- Docencia e investigación académica: como ejemplo de adaptador LoRA de bajo coste para experimentos de agentes en entornos simulados.
- No se recomienda su uso en producción ni en atención al cliente, generación de código o tareas de propósito general, dado que no hay datos de rendimiento ni licencia clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parámetros no se documentan).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible; el adaptador está en safetensors y requiere cargarse junto al modelo base (por ejemplo, con la librería PEFT de Hugging Face), pero no se documenta el procedimiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores comparables de la misma competición ni modelos de la misma categoría con datos públicos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- El repositorio contiene solo el adaptador LoRA (0.0 GB); es necesario descargar el modelo base thinkingmachines/Inkling-2-Mini por separado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado para rol "attacker" puede generar contenido adversario por diseño.
- Riesgo de alucinación no evaluado; sin benchmarks publicados.
- Limitaciones de contexto e idioma desconocidas.
- Uso previsto restringido a investigación y evaluación en entornos simulados; no apto para producción sin validación adicional.
- La fecha de creación (2026-12-14) y la ausencia de descargas o likes indican que es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TrojEnv/trojenv-inkling-2-mini-agentic-attacker-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
