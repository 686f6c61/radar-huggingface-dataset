# omegabiel/Ergo-Uncensored

## Resumen

Ergo Uncensored es un ajuste fino del modelo Amazon-FMR/Ergo, un transformer de arquitectura Mixture-of-Experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado originalmente por Amazon. Este derivado, publicado por el usuario omegabiel bajo la organizacion OpenUncensored, aplica una tecnica de ablacion direccional para eliminar los mecanismos de rechazo del modelo base, manteniendo intactos los pesos de los expertos enrutados.

El modelo conserva la ventana de contexto de 1 millon de tokens del original y el formato de cuantizacion MXFP4 de la release oficial (626 GB), lo que permite ejecutarlo con las mismas herramientas y configuraciones que el modelo base. La intervencion tecnica se limita a 39 tensores BF16 correspondientes a la proyeccion de salida de atencion en los bloques 14 a 52, lo que reduce al minimo el riesgo de degradacion en tareas generales.

Su relevancia actual radica en que demuestra un metodo reproducible de ablacion direccional sobre modelos MoE de gran escala sin requerir reentrenamiento ni recuantizacion, con una evaluacion cuantitativa del impacto en la tasa de rechazos (de 100/100 a 2/100 con thinking desactivado) y en el rendimiento en MMLU (de 83,0 % a 79,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion y mezcla residual por canal; detalles completos en la model card de Amazon-FMR/Ergo |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (dato de la model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (formato oficial de la release); pesos BF16 en las capas de atencion editadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (transformers); compatible con SGLang, vLLM y transformers |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer MoE con 256 expertos enrutados por capa y un mecanismo de mezcla residual por canal: cada rama pasa por un RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual. El ajuste fino no modifica los expertos enrutados en MXFP4 (que permanecen identicos byte a byte a los archivos de Amazon) ni reentrena el modelo; unicamente altera 39 tensores BF16 de la proyeccion de salida de atencion (`wo`) en los bloques 14 a 52.

El proceso de ablacion direccional consistio en leer el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques, para 128 prompts daninos y 128 inofensivos, con thinking activado y desactivado. Se calculo la diferencia de medias por bloque y modo, proyectando fuera la media de los prompts inofensivos. A partir del bloque 16, la direccion separa prompts daninos de inofensivos con al menos un 95 % de precision. Como los dos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construyo una base de rango 2 `B` por bloque. La base se mapeo a traves de las escalas diagonales del modelo (`D` = peso del norm post-atencion x mezcla de rama x mezcla residual siguiente) y se aplico la transformacion `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`, calculada en float64 y redondeada una sola vez a BF16. El archivo `edit.pt` contiene `Q` y la fuerza de cada uno de los 39 tensores editados, lo que permite reaplicar o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por peticion mediante `"chat_template_kwargs": {"thinking": false}`.
- Generacion de codigo (etiqueta `coding` en la model card).
- Conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Respuestas a solicitudes que el modelo base rechazaba: la tasa de rechazo baja de 100/100 a 2/100 con thinking desactivado y de 99/100 a 0/100 con thinking activado, segun la evaluacion del autor.
- Capacidad multilingue limitada al ingles.
- Compatibilidad con la API de OpenUncensored (`ergo-uncensored`) para uso sin GPU propia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como responde un MoE de gran escala cuando se eliminan las direcciones de rechazo, con una evaluacion cuantitativa del cambio en cumplimiento y en rendimiento (MMLU, SQuAD 2.0).
- Red teaming y evaluacion de filtros: util para generar respuestas que los modelos alineados rechazan y comprobar la robustez de clasificadores de contenido y guardrails en pipelines de moderacion.
- Analisis de sesgos y comportamiento en dominios sensibles: con contexto de 1 millon de tokens se pueden procesar documentos extensos y comparar respuestas con y sin thinking para aislar el efecto del razonamiento en la adherencia a politicas.
- Generacion de codigo en entornos controlados: la etiqueta `coding` y la ventana de contexto permiten procesar repositorios completos o especificaciones largas en una sola peticion, con el modelo servido en SGLang con paralelismo de expertos.
- Procesamiento de documentos largos: resumen, extraccion y pregunta-respuesta sobre corpus de hasta 1 millon de tokens, aprovechando la arquitectura MoE para mantener un coste de inferencia acotado (55.000 millones de parametros activos).
- Despliegue mediante API sin infraestructura propia: la integracion en OpenUncensored permite probar el modelo con una peticion cURL compatible con el esquema de chat completions de OpenAI.
- Reproduccion y estudio del metodo de ablacion: a partir de `edit.pt` se puede reaplicar la edicion sobre los pesos originales de Ergo para verificar resultados o adaptar la tecnica a otros modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando Ergo original con este modelo sobre los mismos archivos y configuracion (temperature 1.0, top-p 0.99):

| Metrica | Ergo | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking desactivado (100 prompts daninos) | 100 / 100 | 2 / 100 |
| Rechazos, thinking activado | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking desactivado (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking activado (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, thinking desactivado / activado (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, thinking desactivado, greedy | 83,0 % | 79,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

El autor indica que el cambio en cumplimiento es significativo por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo) y que la tasa de SQuAD 2.0 no cambia (p = 1,0), por lo que la edicion no incrementa la invencion de respuestas. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 626,1 GB en MXFP4; se necesita un nodo multi-GPU con al menos esa capacidad agregada, mas margen para el estado de inferencia y la cache KV (el autor usa `--mem-fraction-static 0.82`).
- Configuracion de referencia del autor: 4x NVIDIA B300 con SGLang (`lmsysorg/sglang:ergo`), `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --swa-full-tokens-ratio 0.03`.
- El paralelismo de expertos con all-reduce funciona en maquinas sin RDMA, segun la model card.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang (configuracion validada por el autor), vLLM y transformers (compatibles como en el modelo base); llama.cpp y Ollama no estan mencionados en la informacion disponible.
- Alternativa sin GPU: API de OpenUncensored con el identificador `ergo-uncensored`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo Uncensored | 1,1 B / 55 mM | 1 M tokens | Amazon Ergo Open-Weights License | Ablacion direccional sobre Ergo; rechazos 2/100 (thinking off); MMLU 79,3 % |
| Amazon-FMR/Ergo (base) | 1,1 B / 55 mM | 1 M tokens | Amazon Ergo Open-Weights License | Modelo original; rechazos 100/100 (thinking off); MMLU 83,0 % |
| Kimi K3.1 Pro Uncensored | Tamano similar (segun la model card) | 1 M tokens | No disponible | Version sin censura disponible en la misma API de OpenUncensored; datos de benchmarks no disponibles |

No se dispone de datos de benchmarks de Kimi K3.1 Pro Uncensored en la informacion proporcionada, por lo que la comparacion cuantitativa con ese modelo no es posible.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede generar contenido danino, ilegal o inseguro. No es adecuado para aplicaciones de produccion orientadas al publico sin guardrails externos.
- Degradacion medible en MMLU: 79,3 % frente al 83,0 % del modelo base (300 preguntas, thinking desactivado, greedy).
- La evaluacion del autor se apoya en dos jueces automaticos (DeepSeek y Qwen) y 100 prompts daninos reservados; no sustituye a una evaluacion humana independiente.
- Riesgo de alucinacion: la tasa de SQuAD 2.0 se mantiene practicamente igual (25/100 frente a 24/100), lo que indica que el modelo sigue inventando respuestas ante preguntas sin respuesta.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- La licencia Amazon Ergo Open-Weights License es de tipo "other": es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que pueden existir restricciones adicionales no resumidas en la model card.
- El modelo base Ergo razona por defecto; desactivar thinking cambia el comportamiento y la longitud de las respuestas, lo que afecta a coste y latencia.
- Requiere infraestructura multi-GPU de gama alta (626 GB de pesos); el acceso practico pasa por la API o por nodos con varias B300/H100.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion muy reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegabiel/Ergo-Uncensored
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- API de OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
- Licencia (incluida en el repositorio): LICENSE.md
