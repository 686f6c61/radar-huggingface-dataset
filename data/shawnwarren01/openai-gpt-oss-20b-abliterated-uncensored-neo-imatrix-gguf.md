# Shawnwarren01/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf

## Resumen

OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf es una recuantizacion en formato GGUF del modelo gpt-oss-20b de OpenAI, especializada en eliminar las capas de rechazo mediante abliteration y en aplicar tecnicas de cuantizacion con matrices de importancia (Imatrix) y datasets propietarios (NEO, Horror y NEOCode). El modelo base intermedio es huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated, una version abliterada en BF16 del gpt-oss-20b original. La publicacion corre a cargo de Shawnwarren01, aunque la model card y los datasets de calibracion pertenecen al autor DavidAU.

La relevancia del modelo radica en dos factores: por un lado, OpenAI publico gpt-oss-20b bajo licencia Apache 2.0 como un MoE de 20B; por otro, esta variante aplica cuantizacion IQ4_NL, Q5_1 y Q8_0 con matrices de importancia DI y TRI para mantener calidad con tamanos reducidos. El modelo declara 128k de contexto, soporte de razonamiento con etiquetas think, y un enfoque generalista para codigo, chat y resolucion de problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 24 expertos |
| Parametros totales | no disponible (el autor indica 20B en el nombre; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k |
| Tipos de cuantizacion | IQ4_NL, Q5_1, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer basado en Mezcla de Expertos (MoE) con 24 expertos por capa segun los tags de la model card. El modelo intermedio Huihui-gpt-oss-20b-BF16-abliterated aplica abliteration, una tecnica de edicion de pesos que elimina la direccion de rechazo aprendida durante el alineamiento, reduciendo la frecuencia de negativas a peticiones.

Sobre ese base se aplica cuantizacion GGUF con matrices de importancia generadas a partir de datasets propietarios denominados NEO, Horror y NEOCode. El autor distingue variantes estandar (Imatrix simple), DI-Matrix (dos datasets combinados) y TRI-Matrix (tres datasets combinados). El tensor de salida se cuantiza de forma independiente (BF16, Q5_1 o IQ4_NL segun la variante). No hay informacion sobre el numero de tokens de entrenamiento original de gpt-oss-20b, la composicion del dataset de OpenAI ni el uso de RLHF/DPO en esta version.

## Capacidades

- Generacion de texto generalista en ingles
- Razonamiento encadenado (chain of thought) mediante etiquetas think
- Generacion de codigo y asistencia de programacion
- Resolucion de problemas y brainstorming
- Chat conversacional multiturno
- Soporte de contexto largo (hasta 128k tokens segun la model card)
- Respuestas sin filtros de seguridad aprendidos (abliterated)
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada

## Casos de uso

- Investigacion sobre interpretabilidad y edicion de pesos: permite estudiar el efecto de la abliteration comparando respuestas con el gpt-oss-20b original.
- Entornos creativos sin restricciones editoriales: escritura de ficcion, guiones o novelas donde el alineamiento estandar interfiere con la produccion.
- Generacion de codigo en local: la cuantizacion IQ4_NL reduce el peso lo suficiente para correr en GPUs de consumo, lo que permite asistentes de programacion offline.
- Evaluacion de cuantizaciones: comparar IQ4_NL frente a Q5_1 y Q8_0 sobre el mismo base ayuda a medir la perdida de calidad por cuantizacion.
- Red teaming y auditoria de modelos: servir como objetivo para evaluar la eficacia de clasificadores de seguridad externos frente a modelos abliterados.
- Fine-tuning adicional sobre GGUF convertido a safetensors: como punto de partida para experimentos de desbloqueo de capacidades.
- Chat general de uso personal en ingles con hasta 128k de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que el recuento de parametros no esta verificado y el repositorio alberga multiples cuantizaciones.
- GPU recomendadas: no disponibles; el autor menciona que el modelo alcanza mas de 80 tokens por segundo en configuraciones no especificadas.
- Cabe en consumer GPU: probablemente si segun el nombre del modelo (20B activos parcialmente en MoE) cuantizado en IQ4_NL o Q5_1, pero no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son los formatos compatibles con GGUF. El autor sugiere ajustes especificos de sampling para estos modelos.
- Latencia y throughput estimados: mas de 80 tokens por segundo segun la model card del autor, sin hardware especificado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf | MoE 24 expertos, 20B nominales | 128k | Apache 2.0 | GGUF en Hugging Face |
| huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated | MoE 24 expertos, 20B nominales | 128k (heredado del base) | Apache 2.0 | BF16 en Hugging Face |
| DavidAU/Openai_gpt-oss-20b-NEO-GGUF | MoE 24 expertos, 20B nominales | 128k | Apache 2.0 | GGUF, sin abliteration |
| gpt-oss-20b (OpenAI) | MoE 24 expertos, 20B nominales | 128k | Apache 2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina controles de seguridad aprendidos, lo que puede producir respuestas dañinas, ofensivas o incorrectas.
- El autor advierte de que el modelo puede ser "un poco aspero" (rough around the edges) debido al proceso de abliteration.
- Riesgo elevado de alucinacion y de deriva creativa en cuantizaciones IQ4_NL, que el autor describe como mas "salvajes".
- Solo soporta ingles; no hay evidencia de buen rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros de seguridad traslada toda la responsabilidad legal al operador.
- No hay benchmarks publicados que confirmen el rendimiento real de esta variante.
- El repositorio ocupa 289.8 GB por contener multiples cuantizaciones; descargar la totalidad no es necesario, pero conviene elegir un solo archivo.
- El recuento de parametros del autor no esta verificado y no debe usarse como base para calcular VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shawnwarren01/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf
- Modelo base intermedio: https://huggingface.co/huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated
- Version no censurada del mismo autor de quants: https://huggingface.co/DavidAU/Openai_gpt-oss-20b-NEO-GGUF
- Version mayor (120B): https://huggingface.co/DavidAU/Openai_gpt-oss-120b-NEO-Imatrix-GGUF
- Version con metodo distinto (36B BrainStorm20x): https://huggingface.co/DavidAU/OpenAi-GPT-oss-36B-BrainStorm20x-uncensored-gguf
- Version HERETIC (uncensored): https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-HERETIC-uncensored-NEO-Imatrix-gguf
