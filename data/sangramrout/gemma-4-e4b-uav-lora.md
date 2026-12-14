# sangramrout/gemma-4-E4B-uav-lora

## Resumen

Gemma 4 E4B multi-drone agent (LoRA) es un adaptador LoRA entrenado por sangramrout sobre el modelo base google/gemma-4-E4B-it. Su propósito es pilotar equipos de drones dentro del simulador MultiUAV-Plat a través de sus 29 herramientas, manteniendo sin cambios el agente Agent4Drone del benchmark. Se entrenó con el framework Halo (LoRA SFT) para la competición White Circle Halo, en la pista ft-gemma.

El adaptador es, según su propio autor, un resultado negativo: no mejora al modelo base en la tarea para la que fue entrenado. En 108 misiones reservadas de las sesiones oficiales del benchmark (3 ejecuciones cada una), el modelo base superó el 18,5 % de las misiones frente al 16,7 % del adaptador; en 108 misiones nuevas (1 ejecución), el 20,4 % frente al 14,8 %. El adaptador tiende a imitar los bucles largos de llamadas a herramientas de los modelos maestros y agota el tiempo en aproximadamente un tercio de las misiones.

Por su naturaleza, no es un modelo de propósito general sino un artefacto de investigación reproducible: un adaptador PEFT de 0,1 GB con licencia Apache 2.0, útil para estudiar el comportamiento de ajuste fino con SFT sobre tool calling multi-paso en entornos simulados, y como referencia metodológica de un experimento fallido documentado con transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con 48K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre google/gemma-4-E4B-it, entrenado mediante Halo LoRA SFT durante 2 épocas con learning rate 1e-4 y una longitud de 48K tokens, en una GPU H200 con la imagen Halo blackwell-1.3.1. Los logs del entrenamiento se conservan en el directorio `training/` del repositorio.

Los datos de entrenamiento son 345 episodios de profesor verificados por el simulador, generados por DeepSeek-V4.1-Flash, MiniMax-M3.1-Flash, GLM-5.3-Flash y DeepSeek-V4-Pro (a través de Nebius Token Factory) sobre 105 sesiones nuevas, publicados en el dataset sangramrout/uav-gemma-data. No se documentan técnicas adicionales como RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto conversacional orientada a tool calling en el simulador MultiUAV-Plat.
- Emisión de llamadas a las 29 herramientas del simulador para coordinar equipos de drones.
- Razonamiento multi-paso en bucles de herramientas, aunque con tendencia a alargar los bucles hasta el timeout.
- Integración con el agente Agent4Drone del benchmark sin modificaciones.
- Capacidades multilingües: no disponibles en la información.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre SFT y tool calling: el adaptador sirve como caso de estudio reproducible de un ajuste fino que degrada el rendimiento del modelo base en tareas agénticas de múltiples pasos.
- Evaluación de frameworks de entrenamiento: permite comparar la receta Halo (LoRA SFT) con otras alternativas sobre el mismo modelo base y el mismo dataset de episodios verificados.
- Análisis de fallos en agentes: los logs de entrenamiento y el writeup asociado permiten estudiar por qué el adaptador imita bucles largos de herramientas y agota el tiempo en aproximadamente un tercio de las misiones.
- Reproducción de benchmarks: con 108 misiones reservadas y 108 misiones nuevas, el artefacto facilita replicar la comparación base frente a adaptador en el simulador MultiUAV-Plat.
- Docencia y formación: útil como ejemplo de resultado negativo documentado con transparencia, incluyendo métricas, receta e infraestructura.
- Desarrollo de entornos simulados: el dataset de 345 episodios con cuatro modelos maestros puede reutilizarse para entrenar o evaluar otros adaptadores en el mismo simulador.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador LoRA |
|---|---|---|
| 108 misiones reservadas (3 ejecuciones) | 18,5 % | 16,7 % |
| 108 misiones nuevas (1 ejecución) | 20,4 % | 14,8 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; depende del modelo base google/gemma-4-E4B-it y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia no se documentan requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base con librerías compatibles (por ejemplo, PEFT o Transformers).
- Latencia y throughput: no disponibles; el autor señala timeouts en aproximadamente un tercio de las misiones durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B + este LoRA | no disponible | no disponible | 16,7 % / 14,8 % | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 18,5 % / 20,4 % | Apache 2.0 (según el autor) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultado negativo: el adaptador rinde peor que el modelo base en ambas evaluaciones (16,7 % frente a 18,5 % y 14,8 % frente a 20,4 %).
- Tiende a copiar los bucles largos de herramientas de los modelos maestros y agota el tiempo en aproximadamente un tercio de las misiones.
- Uso exclusivo en simulador: el autor advierte explícitamente que no debe emplearse en aeronaves reales.
- Los datos de entrenamiento incluyen salidas de MiniMax M3.1-Flash, con la atribución "Built with MiniMax M3.1-Flash".
- Los archivos son modificaciones de Gemma 4 E4B y heredan las condiciones de la licencia Apache 2.0 del modelo base.
- No se documentan sesgos, riesgos de alucinación específicos, idiomas soportados ni limitaciones de contexto más allá de lo indicado.
- Solo 8 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sangramrout/gemma-4-E4B-uav-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/uav-gemma-data
- Writeup del experimento: https://huggingface.co/spaces/sangramrout/gemma-4-e4b-uav-writeup
- Código: https://github.com/skr3178/halo/tree/ft-gemma-uav/competition/uav_gemma
- Simulador MultiUAV-Plat: https://github.com/zhangsheng93/MultiUAV-Plat
