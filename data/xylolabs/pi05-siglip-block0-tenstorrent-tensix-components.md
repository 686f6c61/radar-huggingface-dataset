# Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components

## Resumen

Este repositorio no contiene un modelo completo, sino un conjunto de componentes extraidos de pi0.5 (lerobot/pi05_base), el modelo vision-lenguaje-accion de LeRobot orientado a robotica. En concreto, Xylolabs publica unicamente los pesos del primer bloque del codificador de vision SigLIP, convertidos a FP32 y preparados para su ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El resto de bloques de vision, el modelo de lenguaje y el cabezal de acciones no estan incluidos.

La relevancia es de nicho: sirve como pieza de integracion para quien este portando pi0.5 a hardware Tenstorrent. El paquete incluye un cargador en streaming (`load_components.py`) que permite iterar los tensores sin cargar todo el bloque en memoria, y documenta los hiperparametros exactos necesarios para reconstruir el bloque: anchura oculta 1152, 16 cabezas de atencion, anchura de MLP 4304, aproximacion tanh de GELU y epsilon de LayerNorm 1e-6.

No es un modelo generativo utilizable por si mismo: no genera texto, no razona y no produce acciones. Cualquier evaluacion de capacidades debe hacerse sobre el modelo base pi0.5, no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de vision SigLIP (transformer) perteneciente a pi0.5; no es un modelo completo |
| Parametros totales | No disponible (solo se publica el primer bloque de vision; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 unicamente (float32) |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy; se conservan terminos Apache 2.0 heredados del backbone |
| Formato de pesos | safetensors (carpeta `siglip-block0-fp32/`), cargador PyTorch |
| Anchura oculta | 1152 |
| Cabezas de atencion | 16 |
| Anchura de MLP | 4304 |
| Activacion | GELU con aproximacion tanh |
| Epsilon de LayerNorm | 1e-6 |
| Orden de QKV fusionado | Q, luego K, luego V |
| Modelo base | lerobot/pi05_base |

## Arquitectura y entrenamiento

El contenido corresponde al primer bloque del codificador visual SigLIP integrado en pi0.5, un modelo vision-lenguaje-accion (VLA) de LeRobot. SigLIP es un codificador de imagenes basado en transformer con atencion multi-cabeza y MLP, entrenado originalmente con una funcion de perdida sigmoidea sobre pares imagen-texto. En pi0.5 este codificador procesa las observaciones visuales del robot y sus salidas se combinan con el modelo de lenguaje y el cabezal de acciones para producir comandos motores.

No se aporta informacion sobre el entrenamiento de este repositorio: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni procesos de ajuste. El unico dato de procedencia es que los tensores derivan de lerobot/pi05_base y que se han reformateado a FP32 para Tensix. La innovacion tecnica del paquete es operativa, no algorítmica: un cargador en streaming que expone los tensores del bloque por nombre y forma, y la documentacion de los detalles de reconstruccion (orden QKV, epsilon, aproximacion GELU) necesarios para que el bloque funcione fuera del framework original.

## Capacidades

- No es un modelo autonomo: no genera texto, codigo, matematicas ni razonamiento.
- Aporta exclusivamente los pesos del primer bloque del codificador visual SigLIP de pi0.5.
- No incluye tool calling ni function calling.
- No incluye soporte de agentes ni razonamiento multi-paso.
- No incluye capacidades multilingues propias; los metadatos declaran solo ingles.
- No incluye modo thinking, vision completa, audio ni el cabezal de acciones.
- Utilidad real: integracion y validacion de un bloque de vision en pipelines de inferencia sobre NPUs Tenstorrent Tensix.

## Casos de uso

- Portado de pi0.5 a Tenstorrent: usar el bloque como primera pieza verificable al migrar el codificador SigLIP a Wormhole o Blackhole, comprobando formas y dtypes antes de abordar los bloques restantes.
- Validacion de kernels: comparar la salida del bloque en FP32 contra la referencia de PyTorch para detectar errores de implementacion en kernels de atencion o LayerNorm en Tensix.
- Pruebas de carga en streaming: emplear `load_components.py` para medir consumo de memoria y tiempos de carga de tensores en el dispositivo antes de disenar el pipeline completo.
- Desarrollo de tooling de conversion: servir de caso de prueba para utilidades que transformen checkpoints de LeRobot a formatos ejecutables en NPUs.
- Docencia e investigacion en robotica: estudiar la estructura interna del codificador visual de un VLA sin necesidad de descargar el modelo completo.
- Integracion en CI: incluir una comprobacion automatica de que el bloque carga y produce tensores con las formas esperadas tras cambios en el codigo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bloque en FP32 ocupa aproximadamente 0,06 GB, por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: cualquier GPU con soporte PyTorch es suficiente para inspeccionar los tensores; el objetivo de despliegue son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: PyTorch con safetensors y el cargador en streaming incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un bloque de vision aislado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components | Bloque de vision SigLIP aislado | No disponible (0,1 GB de repo) | No disponible | Gemma Terms | Hugging Face |
| lerobot/pi05_base | Modelo VLA completo | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| google/paligemma-3b-pt-224 | Modelo vision-lenguaje | 3B | No disponible en la informacion | Gemma Terms | Hugging Face |

La comparacion directa no es significativa: el repositorio de Xylolabs es un subconjunto de pesos, no un modelo evaluable de forma independiente.

## Limitaciones y advertencias

- No es un modelo funcional: sin el resto de bloques de vision, el modelo de lenguaje y el cabezal de acciones no produce ninguna salida util.
- Solo se publica el primer bloque de vision; el resto de componentes de pi0.5 queda fuera del repositorio.
- Solo FP32: no hay versiones cuantizadas (INT8, FP16, GGUF), lo que limita su uso en entornos con memoria reducida.
- Licencia Gemma con restricciones de uso: la seccion 3.2 se incorpora como condicion vinculante para uso y distribucion, y se notifica a usuarios posteriores; revisar los terminos antes de cualquier uso comercial.
- Idiomas: los metadatos declaran unicamente ingles.
- Riesgo de alucinacion: no aplica directamente al bloque, pero cualquier sistema que lo integre hereda los sesgos y errores del modelo base pi0.5.
- Sin datos de entrenamiento, evaluacion ni benchmarks: no es posible valorar calidad o robustez a partir de este repositorio.
- El repositorio fue renombrado el 2026-11-27 y los archivos se movieron a `siglip-block0-fp32/`; verificar rutas en scripts antiguos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Paper de pi0.5: https://huggingface.co/papers/2504.16054
- Modelo PaliGemma de referencia: https://huggingface.co/google/paligemma-3b-pt-224
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cargador de componentes: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix/blob/main/siglip-block0-fp32/load_components.py
- Licencia: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix/blob/main/LICENSE
