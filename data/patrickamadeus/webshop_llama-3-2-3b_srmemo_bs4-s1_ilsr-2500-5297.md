# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2500.5297 es un checkpoint de ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 2.500 de un calendario de 5.297 pasos, correspondiente a la ejecucion NR_RUN=srrwsmemo_s1, brazo SRmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con memoria de estado recurrente (SRmemo).

El modelo hereda la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer denso de aproximadamente 3.600 millones de parametros. El repositorio pesa 7,2 GB e incluye unicamente los pesos en formato safetensors; el estado del optimizador permanece en la maquina de entrenamiento. La carpeta resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

Por su naturaleza experimental (checkpoint intermedio, cero descargas, cero likes, sin pipeline declarado ni model card detallada), no es un modelo pensado para produccion, sino un artefacto de investigacion reproducible. Su relevancia es acotada: sirve para estudiar el efecto de la memoria de estado recurrente en tareas de agente sobre un modelo base pequeno de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct de Meta: un transformer denso autorregresivo con atencion por cabezas agrupadas (GQA), entrenado originalmente con alineamiento por instrucciones. Sobre esta base, el autor ha aplicado un ajuste fino adicional cuyo detalle completo no se documenta en la model card; la informacion disponible indica que el checkpoint corresponde al paso 2.500 de una programacion de 5.297 pasos, con tamano de batch efectivo de 4 (bs4) y semilla/configuracion s1.

El nombre del experimento (SRmemo, ILSR, webshop) apunta a un entrenamiento con memoria de estado recurrente sobre un entorno tipo WebShop, probablemente con aprendizaje por refuerzo o imitacion. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La carpeta resume/ del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, que son la fuente de verdad para reproducir el entrenamiento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del Llama-3.2-3B-Instruct base.
- Razonamiento multi-paso orientado a tareas de agente (entornos de compra simulada, segun el nombre del experimento).
- Memoria de estado recurrente (SRmemo) como innovacion del ajuste fino, orientada a mantener informacion entre pasos de una interaccion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades multilingues: no disponibles; dependen del modelo base y no se documentan.
- Modo thinking o vision: no disponible; el modelo base Llama-3.2-3B-Instruct es solo texto.

## Casos de uso

- Investigacion sobre memoria en agentes: el checkpoint permite reproducir el paso 2.500 del experimento SRmemo y comparar su comportamiento frente a otros pasos del mismo calendario de entrenamiento.
- Evaluacion de entornos WebShop: adecuado para medir el rendimiento de un agente de compra simulada con memoria de estado, ya que el nombre y la configuracion del experimento apuntan a ese dominio.
- Reproducibilidad de experimentos: junto con la carpeta resume/ (configuracion, hashes de dataset y commit de git), permite reconstruir el entrenamiento en otra maquina.
- Analisis de checkpoints intermedios: util para estudiar la evolucion del aprendizaje a lo largo de los 5.297 pasos y detectar puntos de saturacion o degradacion.
- Prototipado de agentes de bajo coste: al ser un modelo de 3.600 millones de parametros, se puede ejecutar en hardware modesto para pruebas de concepto de agentes conversacionales.
- Base para nuevos ajustes finos: sirve como punto de partida para experimentos propios sobre Llama-3.2-3B-Instruct con memoria recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB de pesos, viable en GPUs de consumo.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en FP16 requiere 12 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con pesos safetensors de Llama, aunque la cuantizacion a GGUF requiere conversion previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | aproximadamente 3.200 millones | 128.000 tokens (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | aproximadamente 3.000 millones | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | aproximadamente 3.800 millones | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a datos publicos de los modelos de referencia; no hay benchmarks de este checkpoint que permitan una comparacion de rendimiento real.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 2.500 de 5.297 pasos, por lo que el modelo no representa el resultado final del entrenamiento.
- Sin model card detallada: no se documentan datos de entrenamiento, composicion del dataset ni metodologia de alineamiento.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar.
- Riesgo de alucinacion: heredado del modelo base Llama-3.2-3B-Instruct, no mitigado de forma especifica en este ajuste.
- Sesgos conocidos: los del modelo base, no evaluados en este checkpoint.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Idiomas: no documentados; el comportamiento multilingue depende del modelo base y no se ha verificado.
- Uso en produccion: no recomendado; se trata de un artefacto de investigacion con cero descargas y sin validacion externa.
- Estado del optimizador no incluido: la reanudacion exacta del entrenamiento requiere la maquina original o los ficheros de resume/.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
