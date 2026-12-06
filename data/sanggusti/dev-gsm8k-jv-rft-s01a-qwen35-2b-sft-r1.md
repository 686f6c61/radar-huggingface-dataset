# sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de aproximadamente 1.880 millones de parametros publicado en Hugging Face bajo el perfil `sanggusti`. El identificador sugiere que se trata de un ajuste fino supervisado (SFT) mediante la libreria TRL sobre una base de la familia Qwen 3.5 de 2B parametros, entrenado sobre una variante del dataset GSM8K (el sufijo `jv` apunta a una version en javanes), con una etapa de rejection fine-tuning (RFT) identificada como `s01a`. La arquitectura declarada en los tags del Hub es `qwen3_5_text`, es decir, un transformer decoder-only de la familia Qwen 3.5 en su variante de solo texto.

El modelo resuelve un problema acotado: mejorar el razonamiento matematico de un modelo pequeno en un idioma de bajos recursos (javanes) mediante datos sinteticos filtrados por rechazo. Es relevante como ejemplo de pipeline de alineamiento para lenguas no representadas en los corpus mayoritarios, aunque su publicacion es reciente y practicamente sin traccion (0 descargas, 0 likes en el momento de la consulta).

La model card es la plantilla autogenerada por Hugging Face y no aporta informacion sustantiva: no documenta datos de entrenamiento, hiperparametros, evaluacion ni licencia. Por tanto, buena parte de las especificaciones que siguen se infieren del identificador del repositorio y de los metadatos del Hub, y se marcan explicitamente como no disponibles cuando no hay confirmacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`, familia Qwen 3.5, variante texto) |
| Parametros totales | 1.881.825.088 (dato real de safetensors) |
| Parametros activos | no disponible (no hay indicio de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors); al ser un modelo de ~1,9B es cuantizable a GGUF/AWQ/BnB por terceros, aunque no se publican artefactos |
| Idiomas soportados | no disponible (el identificador sugiere javanes ademas del ingles de GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5 en su variante de texto, con 1.881.825.088 parametros. El tag `qwen3_5_text` indica que el checkpoint base pertenece a esa familia, pero no se especifica si el ajuste conserva todas las capacidades del original ni si se ha recortado alguna cabeza multimodal. No hay informacion sobre numero de capas, dimension oculta, atencion (GQA, sliding window) ni vocabulario.

En cuanto al entrenamiento, el nombre del repositorio describe el pipeline: ajuste fino supervisado (SFT) con TRL sobre una base Qwen 3.5 2B, alimentado con ejemplos derivados de GSM8K en javanes y refinado mediante rejection fine-tuning (RFT), una tecnica en la que el modelo genera multiples soluciones, se filtran por veredicto de correctitud y se reentrena sobre las aceptadas. La model card no confirma numero de tokens, composicion del dataset, hiperparametros, ni si hubo RLHF o DPO posterior. El unico paper citado en la card (arXiv:1910.09700) es la referencia generica de Lacoste et al. sobre emisiones de carbono, no un paper del modelo.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el checkpoint esta formateado para chat multi-turno.
- Razonamiento matematico de nivel escolar: el entrenamiento sobre GSM8K apunta a problemas aritmeticos de varios pasos.
- Razonamiento en javanes: el sufijo `jv` del identificador sugiere cobertura de este idioma, aunque no hay evaluacion publicada que lo confirme.
- Ajuste fino supervisado con TRL: el checkpoint es compatible con el ecosistema TRL/transformers para seguir entrenando.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo se infiere javanes e ingles por el dataset).
- Capacidades especiales (vision, audio, modo thinking): no disponible; el tag `qwen3_5_text` sugiere que no hay modalidad adicional.

## Casos de uso

- Evaluacion de pipelines de RFT en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar estrategias de rejection sampling frente a SFT puro en javanes, usando GSM8K como banco de pruebas controlado.
- Investigacion sobre transferencia cross-lingue en matematicas: permite estudiar cuanto razonamiento aritmetico en ingles se transfiere al javanes tras un ajuste pequeno, comparando con el modelo base Qwen 3.5 2B.
- Generacion de datos sinteticos para matematicas en javanes: el modelo puede emplearse para producir borradores de soluciones paso a paso que luego se filtran y corrigen manualmente, alimentando un corpus mayor.
- Prototipado de tutores de matematicas escolares: con 1,9B parametros cabe en una GPU de consumo y permite desplegar un asistente de problemas aritmeticos sin infraestructura dedicada.
- Baseline en experimentos de alineamiento: al estar construido con TRL y safetensors, se integra directamente en scripts de entrenamiento existentes como punto de partida o de comparacion.
- Fine-tuning posterior en dominios especificos: al ser un checkpoint pequeno y abierto en formato transformers, es adecuado para ajustes con LoRA en tareas de razonamiento acotadas con presupuesto de computo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 3,8 GB solo para pesos; con cache KV y overhead de runtime, entre 5 y 6 GB. En cuantizacion de 8 bits, unos 2 GB de pesos; en 4 bits, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias pero aceleran el throughput en lotes grandes.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y superiores; en 4 bits incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para serving; llama.cpp y Ollama requeririan conversion previa a GGUF, que no se publica en el repo.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,9B en una RTX 4090 se espera del orden de decenas de tokens por segundo en bf16, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1 | 1,88B | no disponible | SFT + RFT en GSM8K javanes | no disponible | Hugging Face, 0 descargas |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (segun model card publica de Qwen) | Instruct generalista multilingue | Apache 2.0 (segun model card publica) | Ampliamente distribuido |
| Qwen 2.5 Math 1.5B | 1,54B | 32K (segun model card publica) | Especializado en matematicas | Apache 2.0 (segun model card publica) | Ampliamente distribuido |
| SmolLM2 1.7B Instruct | 1,7B | 8K (segun model card publica) | Instruct generalista | Apache 2.0 (segun model card publica) | Ampliamente distribuido |

La comparacion con la familia Qwen 3.5 2B base no es posible porque no se dispone de sus especificaciones en la informacion proporcionada. Los datos de los modelos alternativos provienen de sus model cards publicas y pueden variar; conviene verificarlos antes de usarlos en produccion.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta datos, hiperparametros ni evaluacion; no hay garantia de calidad mas alla del nombre del repositorio.
- No se declara licencia, lo que impide asumir permisos de uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- El entrenamiento sobre GSM8K puede inducir sobreajuste al formato de esos problemas y degradar el rendimiento en matematicas fuera de distribucion.
- Riesgo de alucinacion en pasos intermedios de razonamiento: los modelos pequenos de 2B suelen producir cadenas de calculo plausibles pero incorrectas.
- El soporte de javanes no esta verificado con evaluaciones publicas; la calidad real en ese idioma es desconocida.
- No hay informacion sobre sesgos, filtrado de datos ni evaluaciones de seguridad.
- El checkpoint tiene 0 descargas y 0 likes, sin senales de uso o validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-06) es posterior a la de esta ficha en la mayoria de calendarios de referencia; conviene verificar la integridad del artefacto antes de descargarlo.
- No se publican artefactos GGUF ni cuantizaciones, por lo que el despliegue en CPU requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1
- Paper citado en la model card (Lacoste et al., 2019, sobre emisiones): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
