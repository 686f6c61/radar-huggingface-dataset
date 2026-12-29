# tritueviet/sow-ternary-mini-sft-211

## Resumen

SOW Ternary Mini SFT 211 es un modelo de lenguaje de la familia RWKV con pesos ternarios, publicado por el usuario tritueviet bajo licencia Apache 2.0. Se trata de un artefacto de ajuste supervisado (SFT) recuperado de un cuaderno de Kaggle (`tritueviet/sow-job2-sow-ternary`), entrenado sobre el conjunto de datos `sow-mini-data-v1` y exportado tanto en formato PyTorch para inferencia como en un formato binario para ejecución en navegador mediante WebGPU.

La arquitectura declarada es RWKV de 12 capas, anchura de embedding de 768, 12 cabezas y un vocabulario de 65.536 tokens. El registro de la sesión recuperada abarca los pasos 730.080 a 755.540, con una pérdida final registrada de 1,1596 tras aproximadamente 499,82 minutos de entrenamiento y un contador acumulado de 4.642.037.760 tokens. El repositorio ocupa 11,2 GB e incluye pesos de inferencia, checkpoints completos del entrenador, el log de entrenamiento y los datos SFT sin procesar.

Su relevancia radica en la combinación de cuantización ternaria (pesos de muy baja precisión) con una exportación específica para WebGPU, lo que lo orienta a inferencia en el navegador o en hardware muy limitado. No obstante, la documentación publicada es mínima: no hay evaluación de benchmarks, ni lista de idiomas, ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV (transformer recurrente lineal), 12 capas, 768 de anchura de embedding, 12 cabezas |
| Parametros totales | no disponible (no se declara el recuento; el repo ocupa 11,2 GB con pesos ternarios y checkpoints de entrenamiento) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (pesos de tres valores, segun las etiquetas del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, `.pt`) y binario para WebGPU (`sow-ternary-web.bin`) con tokenizador `sow_vocab.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RWKV, una familia de redes recurrentes lineales con formulación paralelizable durante el entrenamiento y estado recurrente constante durante la inferencia, lo que evita el coste cuadrático de la atención completa. La configuración declarada es de 12 capas, anchura de embedding de 768, 12 cabezas y un vocabulario de 65.536 tokens. Los pesos están cuantizados en ternario, una técnica que reduce el espacio de almacenamiento y permite operaciones de bajo coste, coherente con su objetivo de ejecución en navegador vía WebGPU.

El entrenamiento corresponde a una sesión de ajuste supervisado sobre el fichero `sft_211.bin` del dataset `sow-mini-data-v1`, recuperada de un cuaderno de Kaggle. La sesión registrada cubre los pasos 730.080 a 755.540 (25.460 pasos), con una pérdida final de 1,1596 tras unos 499,82 minutos y un contador acumulado de 4.642.037.760 tokens procesados en la sesión. No se documentan la composición del dataset de preentrenamiento, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá de la propia cuantización ternaria y la exportación WebGPU.

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas del dataset SFT, que no se especifican.
- Ajuste supervisado orientado a seguir instrucciones, segun la naturaleza SFT del checkpoint.
- Inferencia en navegador mediante WebGPU gracias a la exportacion `sow-ternary-web.bin` y `sow_vocab.json`.
- Inferencia local con PyTorch usando `sow-ternary-final.pth`.
- Reanudacion de entrenamiento con los checkpoints completos `ckpt_latest.pt` y `ckpt_prev.pt`.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible segun la informacion publicada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en navegador: cargar `sow-ternary-web.bin` y `sow_vocab.json` en una pagina web con WebGPU para ejecutar generacion de texto en el cliente sin servidor, aprovechando los pesos ternarios para reducir el ancho de banda y la memoria necesarios.
- Prototipado de asistentes conversacionales de bajo coste: usar el checkpoint SFT en PyTorch para validar flujos de dialogo en entornos de desarrollo antes de mover la carga a produccion.
- Experimentacion academica con RWKV ternario: servir como punto de partida para estudiar el impacto de la cuantizacion ternaria en la calidad de la generacion y reanudar el entrenamiento desde `ckpt_latest.pt`.
- Evaluacion de despliegue en hardware de consumo: probar el modelo en equipos sin GPU dedicada o con GPU integrada, dado el reducido coste de los pesos ternarios frente a modelos en fp16.
- Investigacion sobre SFT y datos: los ficheros `dataset/sft_211.bin` y `dataset/sft_211.idx` permiten reproducir o analizar el conjunto de ajuste supervisado empleado.
- Integracion en demostraciones web estaticas: igual que el Space estatico publico citado por el autor, empaquetar el binario WebGPU en un sitio estatico para demos sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Con pesos ternarios de 12 capas y 768 de embedding, el peso del modelo es reducido frente a un equivalente en fp16, pero el repositorio de 11,2 GB incluye checkpoints de entrenador y datos, no solo pesos de inferencia.
- GPU recomendadas: no disponible. La exportacion WebGPU apunta a ejecucion en navegador con GPU compatible con WebGPU.
- GPU de consumo: compatible con hardware de consumo con soporte WebGPU o con PyTorch en GPU de gama media, segun la ausencia de requisitos declarados.
- Opciones de despliegue: PyTorch (`.pth`), WebGPU (`.bin` + `sow_vocab.json`), y reanudacion de entrenamiento con `.pt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El log indica aproximadamente 499,82 minutos en la sesion registrada, pero se refiere a entrenamiento, no a inferencia.

## Comparativa con modelos similares

No dispongo de datos publicados de modelos comparables en la informacion proporcionada; se indica "no disponible" para los campos de rendimiento, contexto y disponibilidad de alternativas RWKV ternarias equivalentes de 12 capas y 768 de embedding.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOW Ternary Mini SFT 211 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas RWKV de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ternarias para WebGPU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay benchmarks, ni validacion de calidad, ni lista de idiomas, lo que impide garantizar comportamiento minimo en produccion.
- Sesgos conocidos: no disponible, pero al desconocerse la composicion del dataset SFT y de preentrenamiento no puede descartarse sesgo o toxicidad.
- Riesgo de alucinacion: no cuantificado; al ser un modelo SFT de bajo presupuesto, es previsible en tareas de conocimiento abierto.
- Limite de contexto: no declarado, lo que complica el diseno de aplicaciones multi-turno o con entradas largas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero la documentacion no aclara si cubre los datos `sft_211.bin` ni el dataset original.
- Repositorio mixto de entrenamiento e inferencia: 11,2 GB incluyen checkpoints y datos; no debe confundirse el tamano total con el de los pesos de inferencia.
- Formato de pesos propio (`sow-ternary-web.bin`) sin soporte documentado en runtimes estandar: requiere el tokenizador y el cargador concretos del autor.
- El log de entrenamiento termina en una perdida de 1,1596 y el contador de tokens es acumulado; no debe interpretarse como tokens totales de preentrenamiento.
- Fecha de creacion y actualizacion (29 de diciembre de 2026): el modelo es reciente y practicamente sin descargas ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tritueviet/sow-ternary-mini-sft-211
- Dataset referenciado: `tritueviet/sow-mini-data-v1` (ruta interna `sow_train_bin/mix/sft_211.bin`)
- Cuaderno de Kaggle de origen: `tritueviet/sow-job2-sow-ternary` (no se proporciona URL directa)
- Space estatico publico citado por el autor: no se proporciona URL directa
