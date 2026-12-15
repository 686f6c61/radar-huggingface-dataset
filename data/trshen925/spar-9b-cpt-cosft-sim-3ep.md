# trshen925/SPAR-9B-CPT-CoSFT-Sim-3ep

## Resumen

SPAR-9B-CPT-CoSFT-Sim-3ep es un ajuste fino supervisado de SPAR-9B-CPT, un modelo vision-language-action (VLA) de 9.409.813.744 parametros orientado a manipulacion robotica en simulacion. Lo publica el usuario trshen925 como experimento independiente sobre los pesos de preentrenamiento continuo (Stage 1 CPT) liberados por Meituan Robotics, y se ha entrenado con el dataset sintetico SPAR-CoSFT-Sim.

El modelo recibe imagenes de multiples camaras, el estado del robot y una instruccion de tarea en el formato conversacional de SPAR, y predice acciones relativas del efector final como texto. Es relevante porque demuestra la adaptacion de un backbone Qwen3.5-9B a control robotico mediante SFT con historial causal completo, y porque publica los detalles exactos del entrenamiento (episodios, tokens, hiperparametros) para reproducibilidad.

El checkpoint corresponde al paso de optimizador 2.844, al final de la epoca 3, en BF16, con el encoder de vision, el modelo de lenguaje y la cabeza de salida ajustados conjuntamente. No se ha evaluado en tareas robot casadas en bucle cerrado; es material de investigacion en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) para vision-language-action; exportado como `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B (Qwen Team) y conserva su procesador Qwen3.5-9B, con un encoder de vision acoplado a un modelo de lenguaje autoregresivo que emite acciones del efector final como texto. La arquitectura de entrenamiento omite la cabeza opcional de prediccion multi-token. Se partio de los pesos de continual pre-training de Stage 1 de Meituan Robotics y se ajustaron conjuntamente el modelo de lenguaje, el encoder de vision y la cabeza de salida.

El ajuste fino supervisado uso el dataset SPAR-CoSFT-Sim con cinco configuraciones: calvin (4.924 episodios/epoca, 256x256), libero (6.429, 384x384), robocasa (9.278, 256x256), robotwin2_clean (2.375, 384x288) y robotwin2_rand (7.302, 384x288). Se excluyo RoboDojo. En total, 30.308 episodios por epoca y 965.339.522 tokens a lo largo de tres epocas, con historial causal completo y lotes de 32 episodios (con lote parcial final por epoca). Los picos de learning rate fueron 1e-5 para el modelo de lenguaje y 2.5e-6 para el encoder de vision, con AdamW, decaimiento coseno y 142 pasos de warmup.

## Capacidades

- Generacion de acciones roboticas como texto a partir de imagenes multi-camara, estado del robot e instruccion de tarea.
- Procesamiento de entrada image-text-to-text (pipeline `image-text-to-text`).
- Vision: codificacion de imagenes de camaras con resoluciones por suite (256x256, 384x384, 384x288).
- Razonamiento multimodal orientado a vision-language-action en simulacion.
- Soporte de conversacion multi-turno en el formato de mensajes de SPAR.
- No se documentan capacidades de tool calling, function calling, agentes generales, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo predice acciones relativas del efector final a partir de observaciones multi-camara, util para estudiar politicas VLA en entornos como CALVIN, LIBERO, RoboCasa y RoboTwin2.
- Generacion de trayectorias sinteticas: sirve para producir acciones de referencia sobre el dataset SPAR-CoSFT-Sim y comparar con otras politicas en el mismo formato conversacional.
- Ajuste fino posterior (SFT/RL) como punto de partida: al estar entrenado sobre Stage 1 CPT de Meituan Robotics, es una base para experimentos adicionales de post-entrenamiento robotico.
- Evaluacion de generalizacion entre suites: al cubrir cinco configuraciones con resoluciones distintas, permite medir transferencia entre dominios de simulacion.
- Prototipado de pipelines VLA en investigacion: integrable via Transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, adecuado para entornos de laboratorio.
- Analisis de sensibilidad a resolucion de imagen: el modelo requiere fijar el tamano de imagen por suite manualmente (`image_sizes_by_suite.json`), lo que permite estudiar el efecto de la resolucion en la prediccion de acciones.
- Reproducibilidad de experimentos: los hiperparametros y conteos de tokens publicados facilitan replicar el entrenamiento en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no se ha evaluado en tareas robot en bucle cerrado y que la perdida de entrenamiento no establece exito de tarea ni generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-19 GB solo para pesos (9.409.813.744 parametros x 2 bytes), mas overhead de activaciones y cache; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ser suficiente en BF16 con `device_map="auto"` y resoluciones moderadas.
- No cabe en GPUs consumer de 8-16 GB en BF16 sin cuantizacion; no se publican cuantizaciones oficiales.
- Opciones de despliegue: Transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor` (requiere una version de Transformers que soporte Qwen3.5). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SPAR-9B-CPT-CoSFT-Sim-3ep | 9.409.813.744 | no disponible | Apache 2.0 | SFT sobre SPAR-CoSFT-Sim, 3 epocas, simulacion |
| SPAR-9B-CPT (base) | no disponible | no disponible | no disponible | Pesos Stage 1 CPT de Meituan Robotics |
| Qwen3.5-9B-SPAR-CoSFT-Sim-3ep | no disponible | no disponible | no disponible | Experimento con inicializacion Qwen, mismo dataset |
| Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Backbone original de Qwen Team |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No evaluado en tareas robot en bucle cerrado; el exito de tarea y la generalizacion no estan establecidos.
- Destinado a investigacion en simulacion; el despliegue fisico no ha sido validado.
- Requiere fijar manualmente el tamano de imagen por suite (`image_sizes_by_suite.json`); el procesador no aplica esos ajustes automaticamente.
- Depende del orden de camaras, convenciones de coordenadas y formato de mensajes del dataset de origen; desviarse de ellos degrada la salida.
- Requiere una version de Transformers que soporte Qwen3.5.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de simulacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta validado para produccion fisica.
- Riesgo de alucinacion en la prediccion de acciones no cuantificado; sin benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/trshen925/SPAR-9B-CPT-CoSFT-Sim-3ep
- Modelo base SPAR-9B-CPT: https://huggingface.co/manyuan97/SPAR-9B-CPT/tree/a242de20996b5399d58367fe43dc2bf719de2792
- Dataset SPAR-CoSFT-Sim: https://huggingface.co/datasets/manyuan97/SPAR-CoSFT-Sim
- Repositorio SPAR (Meituan Robotics): https://github.com/manyuan97/spar
- Experimento Qwen-initialized: https://huggingface.co/trshen925/Qwen3.5-9B-SPAR-CoSFT-Sim-3ep
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/trshen925/SPAR-9B-CPT-CoSFT-Sim-3ep/blob/main/LICENSE
