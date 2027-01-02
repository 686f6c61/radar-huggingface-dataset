# open-athena/snowball-intermediate

## Resumen
Snowball intermediate es un checkpoint intermedio de preentrenamiento del modelo base Snowball 67B-A2B, desarrollado por open-athena dentro del proyecto Marin. Se trata de un modelo de tipo mixture of experts (MoE) con arquitectura grug_moe, 67.078.882.816 par\u00e1metros totales y aproximadamente 2.000 millones de par\u00e1metros activos (denominaci\u00f3n A2B), pensado como artefacto de investigaci\u00f3n antes del entrenamiento completo.

No es un modelo afinado ni evaluado: la model card indica expl\u00edcitamente que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro para su uso en producci\u00f3n. Su inter\u00e9s radica en documentar el estado intermedio del run de preentrenamiento de Snowball y servir de referencia para investigaci\u00f3n sobre MoEs a gran escala.

La longitud de contexto, los idiomas soportados y los datos de entrenamiento no est\u00e1n disponibles en la informaci\u00f3n proporcionada.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | grug_moe (mixture of experts), familia Marin |
| Par\u00e1metros totales | 67.078.882.816 |
| Par\u00e1metros activos | ~2B (denominaci\u00f3n A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizaci\u00f3n | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos (MoE) del tipo grug_moe, dentro del proyecto Marin, con 67.078.882.816 par\u00e1metros totales y del orden de 2.000 millones de par\u00e1metros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tama\u00f1o comparable.

Se trata de un checkpoint intermedio (main) del run de preentrenamiento de Snowball 67B-A2B, no de un modelo final. No se dispone de informaci\u00f3n sobre el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset, ni si hubo fases de RLHF, DPO o fine-tuning posterior. Tampoco se documentan innovaciones t\u00e9cnicas espec\u00edficas m\u00e1s all\u00e1 de la propia arquitectura MoE.

## Capacidades
- Generaci\u00f3n de texto como modelo base: al ser un checkpoint intermedio de preentrenamiento, su capacidad principal es la predicci\u00f3n de siguiente token, no la conversaci\u00f3n afinada.
- Razonamiento, c\u00f3digo y matem\u00e1ticas: no evaluados; no hay datos publicados que respalden estas capacidades.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; no se documenta soporte.
- Capacidades multiling\u00fces: no disponibles; no se listan idiomas.
- Capacidades especiales (modo thinking, visi\u00f3n, audio): no disponibles.
- Uso como modelo base para fine-tuning experimental o continuaci\u00f3n del preentrenamiento en investigaci\u00f3n.

## Casos de uso
- Investigaci\u00f3n sobre escalado de MoEs: utilizar el checkpoint para estudiar el comportamiento de la mezcla de expertos a 67B de par\u00e1metros totales con ~2B activos, analizando la distribuci\u00f3n de carga entre expertos y la din\u00e1mica del preentrenamiento intermedio.
- An\u00e1lisis de checkpoints intermedios: comparar este estado con checkpoints posteriores del mismo run para entender la evoluci\u00f3n de las capacidades durante el preentrenamiento.
- Experimentos de continuaci\u00f3n del preentrenamiento: partir de estos pesos en entornos acad\u00e9micos con presupuesto limitado, aprovechando el bajo coste de inferencia de la configuraci\u00f3n A2B.
- Fine-tuning exploratorio: probar t\u00e9cnicas de adaptaci\u00f3n (LoRA, SFT) sobre un modelo base MoE de gran tama\u00f1o para estudios comparativos.
- Evaluaci\u00f3n interna de infraestructura: usar el modelo para validar pipelines de despliegue con vLLM o llama.cpp en configuraciones MoE y medir rendimiento real en el hardware propio.
- Docencia y divulgaci\u00f3n: ilustrar c\u00f3mo se estructuran los pesos y la configuraci\u00f3n de un MoE de 67B en formato safetensors dentro de un proyecto de IA abierta como Marin.
- No se recomienda su uso en atenci\u00f3n al cliente, generaci\u00f3n de c\u00f3digo en producci\u00f3n ni aplicaciones orientadas a usuario final, dado que es un artefacto de investigaci\u00f3n sin evaluar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware
- VRAM estimada: los pesos completos (67.078.882.816 par\u00e1metros) en safetensors ocupan del orden de 134 GB en FPGA16, o ~67 GB en cuantizaci\u00f3n de 8 bits y ~34 GB en 4 bits si se generan cuantizaciones propias; el repositorio ocupa 536,6 GB, probablemente por m\u00faltiples checkpoints o ficheros auxiliares.
- GPU recomendadas: para pesos completos en BF16, configuraciones multi-GPU como 2\u00d7 H100 80GB o 2\u00d7 A100 80GB; para cuantizaci\u00f3n de 4-8 bits, una A100 80GB o H100 80GB individual puede ser suficiente.
- Consumer GPU: en 4 bits (~34 GB) no cabe en RTX 4090 (24 GB) de forma directa; requerir\u00eda cuantizaci\u00f3n agresiva o descarga de expertos a CPU/RAM.
- Opciones de despliegue: vLLM (con soporte MoE) y llama.cpp/GGUF tras conversi\u00f3n propia; no se publican cuantizaciones oficiales ni integraci\u00f3n con Ollama o TGI documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracter\u00edsticas estructurales conocidas.

| Modelo | Par\u00e1metros totales | Par\u00e1metros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Snowball 67B-A2B intermediate (open-athena) | ~67,1B | ~2B | no disponible | openmdw-1.1 | Checkpoint intermedio, sin evaluar |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32K (seg\u00fan documentaci\u00f3n p\u00fablica) | MIT (seg\u00fan documentaci\u00f3n p\u00fablica) | Modelo final evaluado |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K (seg\u00fan documentaci\u00f3n p\u00fablica) | Apache 2.0 (seg\u00fan documentaci\u00f3n p\u00fablica) | Modelo final evaluado |
| Qwen2-MoE-A2.7B | ~14,3B | ~2,7B | 32K (seg\u00fan documentaci\u00f3n p\u00fablica) | Apache 2.0 (seg\u00fan documentaci\u00f3n p\u00fablica) | Modelo final evaluado |

Los datos de los modelos comparables provienen de documentaci\u00f3n p\u00fablica general y no de la informaci\u00f3n proporcionada en esta b\u00fasqueda; deben verificarse antes de citarlos.

## Limitaciones y advertencias
- Artefacto de investigaci\u00f3n: la model card advierte de que el modelo no ha sido probado ni evaluado adecuadamente y no es necesariamente seguro; su uso en producci\u00f3n es bajo responsabilidad del usuario.
- Checkpoint intermedio: al no ser un modelo final, es esperable un rendimiento inferior al de un modelo entrenado por completo; no hay garant\u00eda de coherencia ni de calidad de generaci\u00f3n.
- Sesgos conocidos: no documentados; al ser un modelo base sin evaluar, los sesgos de los datos de preentrenamiento no est\u00e1n mitigados.
- Riesgo de alucinaci\u00f3n: elevado y no cuantificado; no se han publicado evaluaciones.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un buen comportamiento multiling\u00fce.
- Contexto: la longitud de contexto no est\u00e1 disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia: openmdw-1.1; deben revisarse sus t\u00e9rminos antes de cualquier uso comercial o redistribuci\u00f3n.
- Tama\u00f1o del repositorio: 536,6 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- Sin cuantizaciones oficiales ni pipeline declarado en el Hub.

## Enlaces
- Hugging Face: https://huggingface.co/open-athena/snowball-intermediate
- Repositorio del proyecto Marin: no disponible en la informaci\u00f3n proporcionada
- Paper t\u00e9cnico: no disponible en la informaci\u00f3n proporcionada
- Demos o blogs: no disponibles en la informaci\u00f3n proporcionada
