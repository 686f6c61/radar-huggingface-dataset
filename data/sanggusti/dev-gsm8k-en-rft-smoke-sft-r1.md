# sanggusti/dev-gsm8k-en-rft-smoke-sft-r1

## Resumen
`sanggusti/dev-gsm8k-en-rft-smoke-sft-r1` es un checkpoint de ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti. Por el identificador se deduce que se trata de una ejecución de prueba ("smoke") sobre un subconjunto de GSM8K en inglés, combinando SFT con un paso previo o posterior de refinamiento (RFT, rejection fine-tuning o reinforcement fine-tuning). No es un modelo fundacional nuevo, sino un artefacto experimental derivado de la familia Qwen 3.5, tal como indica la etiqueta de arquitectura `qwen3_5_text`.

El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,9 mil millones) según los pesos en safetensors, lo que lo sitúa en la gama de modelos pequeños aptos para GPU de consumo. El repositorio ocupa 3,9 GB, coherente con pesos en precisión bf16 o fp16. La model card es la plantilla automática de Hugging Face sin rellenar: no aporta información sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación.

Su relevancia es limitada y de carácter interno: se trata de un smoke test, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Debe tratarse como un artefacto de investigación reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, segun tag de Hugging Face) |
| Parametros totales | 1.881.825.088 (~1,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible (el identificador sugiere entrenamiento en ingles por el sufijo `-en-`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La etiqueta `qwen3_5_text` indica que el checkpoint parte de un modelo de la familia Qwen 3.5 en su variante solo texto. No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni si emplea atencion lineal o hibrida; la model card no aporta detalles arquitectonicos. El tamano de 1,9 B de parametros sugiere una configuracion compacta, probablemente con atencion por grupos (GQA) para reducir el coste de KV cache, aunque esto no esta confirmado en la informacion disponible.

El entrenamiento se realizo con TRL (tag `trl`) en modo SFT (`sft` en tags), sobre un dataset derivado de GSM8K en ingles, segun el identificador. El sufijo `rft-smoke-sft` apunta a una ejecucion de prueba que combina refinamiento por rechazo (RFT) y ajuste supervisado, pero no se documentan el numero de tokens, la composicion del dataset, el uso de RLHF/DPO, ni los hiperparametros (learning rate, batch size, precision). La model card incluye la referencia generica a Lacoste et al. (2019) para el calculo de emisiones, pero no rellena los campos de hardware ni horas de computo.

## Capacidades
- Generacion de texto conversacional en formato chat (tag `conversational`), heredado del modelo base Qwen 3.5.
- Razonamiento matematico basico orientado a problemas de aritmetica de primaria, dado el ajuste sobre GSM8K.
- Generacion de cadenas de razonamiento paso a paso, previsiblemente con etiquetas think si el modelo base las emplea (no confirmado en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado para este checkpoint concreto; depende del modelo base y del ajuste, que no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el identificador sugiere foco en ingles.
- Vision y audio: no disponibles (variante solo texto).

## Casos de uso
- Evaluacion de pipelines de SFT con TRL: el checkpoint sirve como referencia para validar que un flujo de entrenamiento con TRL produce artefactos cargables en `transformers` y compatibles con endpoints. Es su uso mas realista dado su caracter de smoke test.
- Reproduccion de experimentos de RFT sobre GSM8K: util para investigadores que quieran comparar la evolucion de un modelo pequeno antes y despues del refinamiento por rechazo en tareas de aritmetica.
- Pruebas de integracion en entornos de inferencia: al pesar 3,9 GB, permite validar despliegues con vLLM, TGI o llama.cpp en una sola GPU antes de escalar a modelos mayores.
- Generacion de soluciones matematicas de primaria en ingles: adecuado para prototipos de tutoria automatica o correccion de ejercicios, siempre con validacion humana.
- Baseline en investigacion sobre alucinacion en razonamiento: su tamano reducido y su ajuste especifico a GSM8K lo hacen util para estudiar como modelos pequenos fallan en problemas aritmeticos.
- Fine-tuning posterior como punto de partida: al ser un checkpoint SFT pequeno, puede servir de base para experimentos de DPO o RLHF en dominios acotados.
- Docencia y formacion: ejemplo didactico de como se publica un checkpoint SFT con TRL y que metadatos minimos deberia incluir una model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card deja la seccion de evaluacion sin rellenar y no hay datos de MMLU, GSM8K, HumanEval ni otras metricas.

## Requisitos de hardware
- VRAM estimada en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas KV cache y activaciones; en la practica, entre 5 y 7 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM y TGI para serving, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-rft-smoke-sft-r1 | ~1,9 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,5 B | 4.096 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparacion es orientativa: el checkpoint analizado no declara licencia ni contexto, y su proposito es experimental, mientras que las alternativas son modelos publicados con documentacion completa y uso comercial permitido. No se dispone de datos de rendimiento del checkpoint para comparar metricas.

## Limitaciones y advertencias
- Model card vacia: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion; no debe asumirse ningun comportamiento seguro.
- Licencia no declarada: no se puede garantizar el uso comercial; contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion elevado: al ser un modelo pequeno ajustado a un dominio estrecho (GSM8K en ingles), es probable que falle fuera de ese dominio y que genere razonamientos plausibles pero incorrectos.
- Idiomas: el identificador sugiere entrenamiento solo en ingles; el rendimiento en castellano es previsiblemente pobre y no esta documentado.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas sin verificar la configuracion del modelo base.
- Caracter de smoke test: cero descargas y cero likes, sin garantia de mantenimiento ni de que los pesos correspondan a un entrenamiento completo.
- Sin datos de evaluacion: no hay evidencia publica de su calidad en GSM8K ni en otras tareas, por lo que no debe citarse como referencia de rendimiento.
- Posible dependencia de etiquetas think del modelo base: si el modelo base las usa, el formato de salida puede requerir post-procesado; no confirmado.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-smoke-sft-r1
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de referencia para emisiones citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
- No se han encontrado papers, blogs, repos ni demos adicionales especificos de este checkpoint en la informacion disponible.
