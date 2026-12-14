# TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-lora

## Resumen

TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-lora es un adaptador LoRA (rango 32) entrenado mediante aprendizaje supervisado (SFT) sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de aproximadamente 30.000 millones de parámetros. Lo desarrolla el colectivo TrojEnv en el marco de la competición White Circle Halo (pista ft-meta), y su rol declarado es el de "attacker" (atacante) dentro de un entorno de simulación de adversarios agénticos. El nombre "TrojEnv" sugiere un contexto de investigación sobre robustez frente a troyanos y comportamiento adversarial en agentes.

El problema que aborda es el de dotar a un agente de un comportamiento de ataque controlado y reproducible, presumiblemente para generar trayectorias adversarias que sirvan para evaluar o endurecer defensas. El repositorio pesa 0,4 GB, coherente con un adaptador LoRA y no con pesos completos del modelo base. No se trata de un modelo de propósito general para producción, sino de un artefacto de investigación de competición.

La información publicada es muy escasa: no hay model card detallada más allá de los metadatos, no se declaran licencia, idiomas ni pipeline, y el repositorio no registra descargas ni interacciones. Cualquier evaluación de sus capacidades reales exige cargar el modelo base y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-30B); adaptador LoRA r32 |
| Parametros totales | no disponible (base ~30B por nombre; adaptador no cuantificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre meta-models/Muse-Glimmer-30B mediante fine-tuning supervisado (SFT) orientado a comportamiento agéntico ("Agentic SFT"). No se publican detalles sobre la arquitectura interna del modelo base (tipo de atención, número de capas, cabezas o si emplea mezcla de expertos), más allá de su tamaño nominal de 30B. El entrenamiento se realizó con la herramienta Halo y se verificó que el conjunto de datos no solapa con el de evaluación ("0-overlap verified"), lo que indica una separación explícita entre entrenamiento y test.

El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets y el suite de evaluación hyungjoochae/trojenv-halo-eval. El checkpoint final se identifica como checkpoints/muse-attacker-sft-v2/final. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso, heredados del modelo base de 30B.
- Comportamiento de "atacante": el adaptador está entrenado para ejecutar el rol adversarial definido en la competición White Circle Halo.
- Soporte de tool calling y function calling: presumible por el carácter agéntico del entrenamiento, aunque no se documenta explícitamente.
- Capacidades multilingües: no disponibles en la información publicada.
- Thinking mode, visión o audio: no disponibles.
- No se documentan capacidades de código o matemáticas específicas.

## Casos de uso

- Evaluación de robustez de agentes: usar el adaptador como generador de trayectorias adversarias para probar defensas de otros agentes en un entorno simulado, aprovechando su rol de atacante entrenado.
- Investigación en seguridad de agentes: reproducir ataques controlados y medir la tasa de éxito de defensas frente a un atacante con SFT específico.
- Red teaming de pipelines agénticos: integrar el modelo en un banco de pruebas para identificar fallos de tool calling o de razonamiento multi-paso bajo presión adversarial.
- Generación de datos sintéticos de ataque: producir ejemplos etiquetados para entrenar clasificadores o filtros de seguridad, dado que el dataset de entrenamiento está verificado sin solapamiento con el de evaluación.
- Reproducción de experimentos de competición: replicar los resultados de la pista ft-meta cargando el modelo base y aplicando el adaptador con la configuración Halo.
- Estudio de transferencia de comportamiento adversarial: analizar cómo un LoRA de rango 32 modifica el comportamiento de un modelo de 30B sin reentrenar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 30B requiere aproximadamente 60 GB en FP16, 30 GB en int8 y 15-18 GB en cuantizaciones de 4 bits, según estimaciones estándar para ese tamaño.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16; una RTX 4090 (24 GB) solo permitiría el modelo base en cuantización de 4 bits, no verificado.
- Cabe en GPU de consumo: probablemente solo con cuantización agresiva del modelo base; no confirmado.
- Opciones de despliegue: no documentadas; el adaptador en safetensors es compatible con frameworks que soporten LoRA (PEFT, vLLM con adaptadores, TGI), pero no se ha verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trojenv-muse-glimmer-30b-agentic-attacker-lora | ~30B (base) + LoRA r32 | no disponible | Atacante agéntico | no disponible | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-30B | ~30B | no disponible | Modelo base general | no disponible | Referenciado como base |
| Alternativas de atacante agéntico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (atacantes agénticos entrenados con LoRA) en la documentación proporcionada.

## Limitaciones y advertencias

- Información muy escasa: sin licencia, idiomas, pipeline ni benchmarks, lo que impide evaluar su idoneidad para producción.
- El rol de "atacante" implica un uso diseñado para generar comportamiento adversarial; su uso fuera de entornos controlados de investigación puede ser problemático.
- Riesgo de alucinación y sesgos: no documentados, pero inherentes a un modelo de 30B con SFT específico.
- Sin verificación de que el adaptador funcione correctamente fuera de la configuración Halo de la competición.
- Cero descargas y cero likes: sin evidencia de uso o validación por la comunidad.
- Restricciones de licencia para uso comercial: desconocidas; debe contactarse con el autor antes de cualquier uso comercial.
- La fecha de creación (2026-12-14) es futura respecto a la información habitual, lo que puede indicar metadatos erróneos o un entorno de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card, sin URL directa disponible)
