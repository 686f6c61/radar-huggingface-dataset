# woofwoof61/zils-flash-s01a

## Resumen

Zils d3-flash body es un modelo de 8.392.695.024 parametros publicado por el usuario woofwoof61 en Hugging Face, derivado de Valen-Team/Valen-Decision-1.5-9B, que a su vez se construye sobre Qwen/Qwen3.5-9B. No se trata de un ajuste fino con nuevos pesos: la model card indica explicitamente que los pesos del backbone son inalterados y que no se ha modificado ningun valor de tensor. La unica transformacion aplicada es la eliminacion del prefijo `backbone.` en los nombres de tensor y la omision de las cabezas de tarea del modelo original.

El modelo se presenta como un "soup body" para el pool d3-flash de la subnet 127 de Zils, un entorno que ejecuta cada cuerpo con su propia capa de respuesta fijada. Por tanto, su proposito no es la inferencia directa como modelo de chat o generacion, sino servir como componente base dentro de una infraestructura concreta de evaluacion o composicion de modelos.

Su relevancia practica es limitada fuera de ese contexto: no hay pipeline declarado, no se documentan idiomas, no se publican benchmarks y el repositorio no registra descargas ni interacciones. La ficha se elabora con los datos disponibles, que son escasos, y se marcan como no disponibles los campos que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B via Valen-Team/Valen-Decision-1.5-9B); detalles no disponibles |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del backbone de Qwen/Qwen3.5-9B, heredada sin cambios a traves de Valen-Team/Valen-Decision-1.5-9B. La model card no detalla el tipo de transformer, el numero de capas, la dimension oculta ni si incorpora mecanismos de atencion lineal, decodificacion especulativa u otras innovaciones. Tampoco se documenta el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, fases de RLHF o DPO, ni sobre el ajuste que dio lugar a Valen-Decision-1.5-9B.

La unica modificacion respecto al modelo base es estructural y no numerica: se elimina el prefijo `backbone.` de los nombres de tensor y se excluyen las cabezas de tarea originales, porque el pool d3-flash de Zils aplica su propia capa de respuesta fijada. El autor declara que ningun valor de tensor fue alterado y atribuye todo el credito de los pesos a los autores originales.

## Capacidades

- Generacion de texto y razonamiento: heredadas del backbone Qwen3.5-9B, aunque no se documentan evaluaciones que las cuantifiquen en esta publicacion.
- Codigo y matematicas: no disponible; no se aportan datos especificos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso como cuerpo base en el pool d3-flash de la subnet 127 de Zils, con capa de respuesta propia del pool.

## Casos de uso

- Integracion como cuerpo en el pool d3-flash de Zils: el modelo esta empaquetado especificamente para ejecutarse con la capa de respuesta fijada del pool, por lo que su uso previsto es servir de backbone dentro de esa infraestructura.
- Punto de partida para ajuste fino propio: al conservar los pesos intactos del backbone y estar bajo Apache-2.0, puede reutilizarse como base para entrenar cabezas o tareas especificas.
- Experimentacion con composicion de modelos: util para investigar tecnicas de model soup o ensamblado de cuerpos sobre un backbone comun de 9B.
- Evaluacion comparativa de backbones: permite contrastar el comportamiento del backbone Qwen3.5-9B frente a otras variantes dentro de un mismo pipeline de evaluacion.
- Investigacion sobre eliminacion de prefijos y cabezas: sirve como ejemplo reproducible de reempaquetado de pesos sin alteracion numerica.
- Despliegue en entornos con licencia permisiva: la licencia Apache-2.0 facilita su uso en proyectos internos o comerciales, siempre que se respeten las condiciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.392.695.024 parametros, en precision completa (FP32) se requieren aproximadamente 33,6 GB; en BF16/FP16, unos 16,8 GB; en cuantizacion de 8 bits, alrededor de 8,4 GB; en 4 bits, en torno a 4,2 GB. Estas cifras son estimaciones por tamano y no proceden de la model card.
- GPU recomendadas: para BF16, GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4 con margen limitado); para FP32, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas en BF16, y en GPU de 8-12 GB con cuantizacion de 4 u 8 bits, siempre que se disponga de un runtime compatible.
- Opciones de despliegue: no disponibles de forma especifica; al ser safetensors sin cabezas de tarea, requeriria cargar la capa de respuesta correspondiente del pool o adaptar el modelo. Runtimes genericos como vLLM, TGI o llama.cpp no estan documentados para esta publicacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-flash body (woofwoof61) | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face, sin descargas ni likes |
| Valen-Team/Valen-Decision-1.5-9B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo raiz) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo listo para inferencia directa: carece de cabezas de tarea y requiere la capa de respuesta del pool d3-flash o una adaptacion propia.
- Ausencia total de benchmarks, evaluaciones y documentacion de capacidades; no hay evidencia publicada de su rendimiento.
- Sin idiomas declarados ni pipeline definido, lo que impide garantizar comportamiento multilingue o de chat.
- Riesgo de alucinacion y sesgos: no evaluados en esta publicacion; se heredan los del backbone Qwen3.5-9B, sin datos especificos.
- Repositorio sin descargas ni interacciones: no hay senales de validacion por parte de la comunidad.
- Licencia Apache-2.0 permisiva para uso comercial, pero con obligacion de atribucion a los autores originales de los pesos.
- El autor advierte que no se modifico ningun tensor; cualquier comportamiento observado debe atribuirse al modelo base y no a esta publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-flash-s01a
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo raiz: https://huggingface.co/Qwen/Qwen3.5-9B
