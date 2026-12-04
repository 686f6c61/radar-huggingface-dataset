# PEMI-SHRA/classification

## Resumen

PEMI-SHRA/classification es un repositorio experimental que contiene una implementacion propia en PyTorch de la arquitectura Perceiver orientada a tareas de clasificacion. Lo publica el usuario PEMI-SHRA bajo licencia Apache 2.0 y no constituye un modelo preentrenado listo para produccion, sino un punto de partida reproducible para pruebas de humo, revision de codigo y experimentos controlados de pequena escala.

El repositorio incluye el script `finetune.py` como artefacto principal, junto con `config.json` (ajustes de arquitectura), `training_args.json` (receta de experimento por defecto) y `model.safetensors`, que es un checkpoint de inicializacion valido pero no entrenado ni evaluado. La configuracion declarada es de escala "large", con atencion lineal, fusion mediante cross-attention, activacion mish y normalizacion scalenorm.

El dato de parametros reportado por safetensors es de 33.088 parametros totales, un tamano muy reducido que confirma el caracter de juguete del checkpoint. No se declaran idiomas soportados, no hay pipeline asignado y el autor no reclama ninguna puntuacion de benchmark. Es relevante ahora unicamente como material didactico o base para experimentacion, no como modelo de clasificacion desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atencion lineal, fusion por cross-attention) |
| Parametros totales | 33.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint de inicializacion); codigo en PyTorch |
| Escala declarada | large |
| Activacion | mish |
| Normalizacion | scalenorm |
| Optimizador por defecto | rmsprop |
| Scheduler por defecto | onecycle |
| Tamano del repo | 0.0 GB |
| Descargas | 22 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver: un transformer que proyecta entradas de cualquier modalidad en un espacio latente de tamano fijo mediante cross-attention, y que procesa ese espacio latente con atencion lineal para reducir el coste cuadratico respecto a la longitud de entrada. La implementacion concreta usa activacion mish, normalizacion scalenorm y fusion por cross-attention, segun la tabla de la model card.

No hay evidencia de entrenamiento real. El autor indica explicitamente que `model.safetensors` es un checkpoint de inicializacion valido para pruebas de humo y que no se presenta como checkpoint entrenado ni evaluado en benchmarks. La receta por defecto usa rmsprop con scheduler onecycle, pero el propio autor advierte que son valores de arranque del script, no evidencia de una ejecucion completada. No se documentan numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Clasificacion: el repositorio esta etiquetado para tareas de clasificacion, aunque sin checkpoint entrenado las capacidades reales no estan demostradas.
- Pruebas de humo: permite verificar que el codigo de definicion del modelo y el flujo de `finetune.py` se ejecutan correctamente.
- Revision de codigo: sirve como referencia de una implementacion Perceiver compacta en PyTorch.
- Experimentos controlados: base para comparar variantes de arquitectura con presupuestos de entrenamiento equivalentes.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling documentados.
- No se documentan capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Prueba de humo de infraestructura: cargar el checkpoint de inicializacion y ejecutar un forward pass para validar que el entorno de PyTorch, las dependencias y el pipeline de CI funcionan antes de invertir en entrenamientos reales.
- Revision de codigo de una implementacion Perceiver: usar `finetune.py` como referencia para entender como se organiza la cross-attention, la atencion lineal y la normalizacion scalenorm en un caso concreto.
- Docencia y formacion: ilustrar en un curso la diferencia entre un checkpoint de inicializacion y un modelo entrenado, usando este repositorio como ejemplo verificable.
- Experimentos academicos de bajo coste: entrenar desde cero sobre un dataset pequeno y etiquetado para comparar la receta rmsprop + onecycle frente a alternativas, manteniendo semillas y presupuesto de datos fijos.
- Baseline de capacidad reducida: emplear los 33.088 parametros como referencia minima en una comparativa de arquitecturas de clasificacion, documentando siempre que el checkpoint no esta entrenado.
- Adaptacion a tareas especificas: reentrenar el script sobre un split etiquetado propio y reportar la metrica de la tarea en al menos tres semillas, tal como recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el repositorio no reclama ninguna puntuacion de benchmark y que el checkpoint no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 33.088 parametros el modelo cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no aplica para un modelo de este tamano; cualquier GPU con soporte CUDA o incluso ejecucion en CPU es suficiente para pruebas de humo.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: PyTorch nativo mediante el script incluido. El autor advierte que, al ser una implementacion propia, las APIs genericas de carga automatica requieren un adaptador explicito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de parametros, contexto, rendimiento o licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` no ha sido entrenado: es solo una inicializacion para pruebas de humo.
- No hay auditoria de robustez, equidad ni transferencia de dominio.
- No se reclama ninguna puntuacion de benchmark; cualquier cifra que se publique debe documentarse por separado de los valores por defecto del repositorio.
- La licencia apache-2.0 permite uso comercial del codigo y los pesos, pero el autor recomienda revisar por separado los terminos de los datos de origen si se usan datasets externos.
- Al ser una implementacion personalizada, las APIs genericas de carga automatica no funcionan sin un adaptador explicito.
- No se declaran idiomas soportados ni longitud de contexto, por lo que no puede evaluarse su idoneidad multilingue.
- Riesgo de alucinacion y sesgos: no evaluables, dado que el modelo no esta entrenado para ninguna tarea concreta.
- No debe presentarse como modelo de clasificacion en produccion ni como release preentrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PEMI-SHRA/classification
