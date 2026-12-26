# OraSim/ora_robocasa_codec

## Resumen

OraSim/ora_robocasa_codec es el códec de acciones del modelo OraSim/ora_robocasa, un autoencoder transformer pequeño con cuantizador escalar finito (FSQ) que transforma bloques de 10 acciones de RoboCasa (7 dimensiones: delta del efector final y pinza) en 10 tokens discretos de un vocabulario de 4.096 códigos. Lo publica OraSim dentro de la librería LeRobot y se distribuye con licencia Apache 2.0.

El modelo resuelve el problema de representar acciones continuas de control robótico como tokens discretos, lo que permite entrenar políticas de tipo transformer sobre RoboCasa con un espacio de acciones tokenizado. Con 25.253.932 parámetros totales, el repo ocupa 0,1 GB y los pesos se almacenan en safetensors.

Es relevante porque el checkpoint de la política ora_robocasa ya incorpora estos pesos, pero el códec es necesario para seguir afinando la política en RoboCasa con `--policy.action_codec=OraSim/ora_robocasa_codec`. Además, los datos publicados permiten evaluar de forma concreta la pérdida de fidelidad que introduce la tokenización de acciones, algo poco habitual en este tipo de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer con cuantizador escalar finito (FSQ), implementado como códec `ora_fsq` de LeRobot |
| Parametros totales | 25.253.932 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; opera por bloques de 10 acciones (10 tokens de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un códec `ora_fsq`: un autoencoder transformer pequeño con un cuantizador escalar finito. Codifica 10 acciones RoboCasa de 7 dimensiones (delta del efector final y pinza) en 10 tokens, cada uno sobre un vocabulario de 4.096 códigos. De esos 4.096 códigos, el modelo utiliza 2.727 en la práctica.

El entrenamiento se realizó sobre las acciones de `lerobot/robocasa_cosmos`, ejecutando `python -m ora_ft.train_codec --chunk 10 --tokens 10` desde el repositorio OraSim. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un códec de acciones y no en un modelo generativo de texto.

La model card aporta métricas de fidelidad de la reconstrucción: error de posición p50 de 1,4 mm, p90 de 3,8 mm y p99 de 7,7 mm; error de rotación p90 de 0,70°; y un 0,02 % de acciones con pinza incorrecta. En reproducción de demostraciones de RoboCasa, 154 de 249 demostraciones siguen teniendo éxito con el códec frente a 237 con las acciones grabadas; al recodificar en cada paso y promediar los bloques solapados, como hace la inferencia de la política, se mantienen 188 (238 sin códec). Un códec de 40 tokens por bloque conserva 219 en esa prueba, pero la política entrenada con él obtiene peor puntuación en bucle cerrado.

## Capacidades

- Tokenización y detokenización de acciones robóticas de RoboCasa en bloques de 10 acciones y 10 tokens.
- Codificación de acciones de 7 dimensiones: delta del efector final y estado de la pinza.
- Cuantización discreta mediante FSQ con vocabulario de 4.096 códigos (2.727 usados).
- Integración con el ecosistema LeRobot y con el pipeline de entrenamiento `lerobot-train` para la política `ora`.
- Reconstrucción de acciones con error de posición en el orden de milímetros y error de rotación subgrado.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades de visión ni de audio y no dispone de modo de razonamiento.

## Casos de uso

- Afinamiento adicional de la política ora_robocasa: el códec se pasa como `--policy.action_codec=OraSim/ora_robocasa_codec` en `lerobot-train` para continuar el entrenamiento sobre RoboCasa manteniendo la misma representación de acciones con la que se entrenó el checkpoint original.
- Evaluación de la pérdida de fidelidad de la tokenización: las métricas de error de posición, rotación y pinza, junto con la tasa de éxito de demostraciones reproducidas (154/249), permiten comparar códecs alternativos antes de invertir en entrenamiento de políticas.
- Sustitución del códec en experimentos de tokenización de acciones: probar configuraciones alternativas como 40 tokens por bloque (que conserva 219 de 249 demostraciones) y medir su efecto en el rendimiento en bucle cerrado frente al códec de 10 tokens.
- Análisis de espacio latente discreto: con 2.727 de 4.096 códigos utilizados, el vocabulario resultante es adecuado para estudiar la distribución de acciones de RoboCasa y detectar acciones raras o modos poco representados.
- Reproducción de experimentos del repositorio OraSim: el comando de entrenamiento documentado (`ora_ft.train_codec --chunk 10 --tokens 10`) permite regenerar el códec sobre el mismo dataset de acciones.
- Integración en pipelines de simulación a gran escala: al ser un transformer de 25 M de parámetros y 0,1 GB en safetensors, puede ejecutarse junto a la política para codificar y decodificar acciones en bucles de recogida de datos simulados.

## Benchmarks y rendimiento

La model card publica métricas de reconstrucción y de reproducción de demostraciones, no benchmarks estándar de LLM.

| Metrica | Valor |
|---|---|
| Error de posicion p50 | 1,4 mm |
| Error de posicion p90 | 3,8 mm |
| Error de posicion p99 | 7,7 mm |
| Error de rotacion p90 | 0,70° |
| Acciones con pinza incorrecta | 0,02 % |
| Codigos usados | 2.727 de 4.096 |
| Demostraciones con exito (reproduccion directa con codec) | 154 de 249 |
| Demostraciones con exito (sin codec, acciones grabadas) | 237 de 249 |
| Demostraciones con exito (recodificacion por paso y promedio de bloques solapados) | 188 de 249 |
| Demostraciones con exito (mismo test sin codec) | 238 de 249 |
| Demostraciones con exito con codec de 40 tokens por bloque | 219 de 249 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 25,25 M de parámetros en safetensors (0,1 GB de repo), el peso en ponderaciones es de aproximadamente 50 MB en fp16/fp32, por lo que la huella de memoria es pequeña.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Encaje en GPU de consumo: previsiblemente sí en cualquier GPU de consumo con unos cientos de MB de VRAM libres, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: integrado en LeRobot (`lerobot-train --policy.type=ora --policy.action_codec=OraSim/ora_robocasa_codec`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens por bloque | Vocabulario | Demostraciones con exito (reproduccion directa) | Licencia |
|---|---|---|---|---|---|
| OraSim/ora_robocasa_codec | 25.253.932 | 10 | 4.096 (2.727 usados) | 154 de 249 | apache-2.0 |
| Codec de 40 tokens por bloque (mencionado en la model card) | no disponible | 40 | no disponible | 219 de 249 | no disponible |
| OraSim/ora_robocasa (politica completa) | no disponible | no aplica | no aplica | no disponible | no disponible |

La model card indica que el códec de 40 tokens por bloque conserva más demostraciones en la prueba de reproducción (219 frente a 154), pero que la política entrenada con él puntúa peor en bucle cerrado. No se dispone de datos de otros códecs de acciones externos para comparar.

## Limitaciones y advertencias

- Pérdida de fidelidad en la tokenización: error de posición p99 de 7,7 mm y error de rotación p90 de 0,70°, con un 0,02 % de acciones de pinza incorrectas.
- Caída de tasa de éxito en reproducción: 154 de 249 demostraciones con el códec frente a 237 sin él; incluso con recodificación por paso y promedio de bloques solapados se queda en 188 frente a 238.
- Elección de configuración no trivial: el códec de 40 tokens conserva más demostraciones en reproducción pero la política asociada rinde peor en bucle cerrado, según la model card.
- Alcance limitado: está entrenado únicamente sobre acciones de RoboCasa con `lerobot/robocasa_cosmos`; no hay evidencia de generalización a otros dominios robóticos.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes, ni capacidades multilingües, de visión o de audio.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales.
- Repositorio con muy baja tracción: 8 descargas y 0 likes en el momento de la consulta, y sin pipeline declarado en el Hub.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de los LLM; el riesgo relevante es la degradación de precisión en acciones reconstruidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OraSim/ora_robocasa_codec
- Política asociada: https://huggingface.co/OraSim/ora_robocasa
- Repositorio OraSim: https://github.com/yunbeiz/OraSim
- Benchmark RoboCasa de OraSim: https://github.com/yunbeiz/OraSim/tree/main/benchmarks/robocasa
