# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de 2.031.739.904 parametros (aproximadamente 2,03 mil millones) desarrollado por el usuario reaperdoesntknow bajo la etiqueta Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino por instrucciones (SFT) del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, que a su vez es un destilado de conocimiento de un modelo mayor de tipo MoE (30B-A3B). El modelo se distribuye unicamente en formato safetensors para la libreria transformers.

La relevancia de este modelo radica en su orientacion a despliegue en el borde (edge): con unos 2 mil millones de parametros ocupa un repositorio de 4,1 GB, lo que permite ejecutarlo en hardware modesto. La model card, sin embargo, es practicamente una plantilla sin rellenar: no documenta datos de entrenamiento, hiperparametros, evaluacion ni licencia. La unica informacion sustantiva adicional es una seccion teorica sobre "Discrepancy Calculus (DISC)", un marco matematico de descomposicion de distribuciones que el autor presenta como base de la cadena de destilacion, pero sin detalles reproducibles.

El nombre incluye el calificativo "uncensored", lo que sugiere que el ajuste fino ha reducido los mecanismos de rechazo o alineacion del modelo base, si bien el autor no documenta que tecnicas concretas se aplicaron ni que comportamientos se han modificado. En el momento de redactar esta ficha el modelo acumula 1951 descargas y 0 likes, y fue creado el 25 de marzo de 2026 con una ultima actualizacion el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), ajuste fino por SFT; arquitectura exacta no disponible |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (el modelo base es un destilado de un MoE 30B-A3B, pero este checkpoint no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF oficial) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3 y se ha obtenido mediante ajuste fino supervisado (SFT) usando la libreria TRL, segun las etiquetas del repositorio (trl, sft). El checkpoint base, reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, es a su vez un destilado de conocimiento de un modelo mayor de arquitectura MoE con 30B parametros totales y 3B activos, lo que explica las etiquetas distillation, knowledge-distillation y edge. No obstante, el autor no publica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

La unica innovacion tecnica declarada es el marco "Discrepancy Calculus (DISC)", descrito en la model card como un enfoque de teoria de la medida en el que la distribucion de salida del profesor se descompone mediante la "Mesh Fundamental Identity" en componentes suaves (absolutamente continuas), de salto y de Cantor, con un operador de discrepancia que cuantifica la desviacion estructural local. La model card se interrumpe antes de desarrollar como se aplica este marco al entrenamiento, por lo que no es posible verificar su implementacion ni su impacto. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, segun la etiqueta conversational y la pipeline text-generation.
- Ajuste por instrucciones (SFT) orientado a seguir indicaciones del usuario.
- Perfil "uncensored": presumiblemente con menor tasa de rechazos, aunque el autor no documenta el alcance ni el metodo.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Modo de razonamiento (thinking): no disponible; no se menciona en la model card.

## Casos de uso

- Prototipado rapido en local: con 2,03 mil millones de parametros y pesos safetensors de 4,1 GB, el modelo se puede cargar en una GPU de consumo para experimentar con generacion de texto sin depender de APIs externas.
- Despliegue en el borde (edge): su tamano reducido permite ejecutarlo en dispositivos con recursos limitados o en entornos sin conectividad, en linea con la etiqueta edge del repositorio.
- Generacion de texto creativo sin filtros estrictos: dado el caracter "uncensored", puede emplearse en tareas de escritura donde los rechazos del modelo base resultan limitantes, siempre con supervision humana y cumplimiento legal.
- Asistente conversacional de bajo coste: la etiqueta conversational y la pipeline text-generation lo hacen apto para chatbots sencillos en los que el coste por token es critico.
- Base para ajuste fino adicional: al ser un checkpoint SFT sobre un destilado de Qwen3, sirve como punto de partida para tareas especificas con presupuesto de computo reducido.
- Experimentacion academica con destilacion de conocimiento: permite estudiar el comportamiento de un modelo de 2B destilado de un MoE 30B-A3B en tareas controladas, aunque la falta de documentacion limita la reproducibilidad.
- Generacion de texto en pipelines de CI/CD o pruebas automatizadas: su tamano permite incluirlo como componente de test en entornos de integracion sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en precision de entrenamiento (bf16/fp16); en cuantizacion de 8 bits rondaria 2,1 GB y en 4 bits alrededor de 1,1 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4070); para cuantizacion 4 bits bastaria con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas modernas con 6 GB o mas.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama si se generan conversiones GGUF, aunque no hay versiones oficiales publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2,03B | no disponible | no disponible | safetensors | SFT sobre destilado de Qwen3; sin benchmarks |
| Qwen3-1.7B (oficial) | 1,7B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen3) | safetensors, GGUF | Modelo base de referencia con documentacion completa |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B | no disponible | no disponible | no disponible | safetensors | Checkpoint base del que deriva este modelo |

La comparacion cuantitativa con alternativas no es posible porque el autor no publica resultados de evaluacion ni especificaciones de contexto. Frente al Qwen3-1.7B oficial, este modelo anade un ajuste SFT y el perfil "uncensored", pero pierde la documentacion, la licencia clara y los formatos cuantizados que ofrece el modelo original.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en produccion esto constituye un riesgo legal significativo.
- Riesgo de alucinacion: al ser un modelo de 2B destilado y ajustado por SFT sin evaluacion publicada, la fiabilidad factica es incierta.
- Perfil "uncensored": puede generar contenido inapropiado, ofensivo o inseguro; requiere moderacion externa y supervision humana.
- Idiomas no declarados: se desconoce el soporte real del castellano y de otros idiomas distintos del ingles.
- Contexto no documentado: imposible planificar aplicaciones con ventanas largas sin conocer el limite real de tokens.
- Procedencia incierta: el marco "Discrepancy Calculus" no esta publicado ni verificado, y la cadena de destilacion no es reproducible con la informacion disponible.
- Sin pesos cuantizados oficiales: el despliegue eficiente en hardware muy limitado requiere conversiones propias (GGUF, AWQ, GPTQ) no validadas por el autor.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
