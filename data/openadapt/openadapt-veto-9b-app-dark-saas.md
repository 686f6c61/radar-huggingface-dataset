# OpenAdapt/OpenAdapt-Veto-9B-app-dark-saas

## Resumen

OpenAdapt-Veto-9B-app-dark-saas es un adaptador LoRA de 111 MB construido sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por OpenAdapt. Su proposito original era medir la latencia de intercambio en caliente de adaptadores PEFT en VRAM dentro de un pipeline de verificacion de interfaces graficas (GUI verification) orientado a computer-use. El adaptador se entreno exclusivamente sobre 250 capturas de pantalla sinteticas de una unica plantilla de panel de administracion web en modo oscuro.

El repositorio esta marcado como deprecado y archivado por el propio autor. No se concibio para uso en produccion ni para comparaciones con benchmarks externos, sino como un experimento interno de validacion de infraestructura: el dato principal que se buscaba obtener era la latencia mediana de intercambio de adaptadores, que resulto ser de 16,7 ms en 20 conmutaciones sobre el mismo modelo base.

El desarrollo activo del proyecto ha migrado a comprobaciones de verificacion deterministas combinadas con el modelo OpenAdapt/OpenAdapt-Veto-4B-r5. Este repositorio se mantiene publico unicamente para reproducibilidad de notas internas anteriores. Para cualquier evaluacion practica de computer-use o verificacion de GUI conviene acudir al modelo activo o al repositorio OpenAdaptAI/OpenAdapt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de 111 MB; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text. No se modifican los pesos del modelo base; el adaptador introduce matrices de bajo rango que se cargan dinamicamente en VRAM, lo que permite el intercambio en caliente entre distintos adaptadores sin recargar el modelo completo.

El entrenamiento se realizo unicamente con 250 capturas de pantalla sinteticas de una plantilla de panel de administracion web en modo oscuro. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El objetivo declarado del experimento era medir la latencia de hot-swap de adaptadores PEFT en VRAM, con una mediana de 16,7 ms sobre 20 conmutaciones. No se documentan innovaciones tecnicas adicionales mas alla del propio mecanismo de intercambio de adaptadores.

## Capacidades

- Verificacion de interfaces graficas (GUI verification) sobre capturas de pantalla de paneles de administracion web en modo oscuro.
- Procesamiento de entrada multimodal imagen-texto, heredado del modelo base Qwen3.5-9B.
- Intercambio en caliente de adaptadores PEFT en VRAM con latencia mediana de 16,7 ms.
- Capacidad conversacional (pipeline conversational), heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reproducibilidad de experimentos de latencia de hot-swap: el adaptador sirve para replicar la medicion de 16,7 ms de latencia mediana en el intercambio de adaptadores PEFT sobre Qwen3.5-9B en un entorno controlado.
- Validacion de infraestructura de serving multi-adaptador: util para probar pipelines que cargan y descargan adaptadores LoRA dinamicamente en funcion de la tarea solicitada, sin reiniciar el modelo base.
- Pruebas de regresion de verificacion de GUI: permite comprobar que un pipeline de comprobaciones deterministas detecta correctamente estados de una plantilla de administracion web en modo oscuro.
- Investigacion sobre entrenamiento con datos sinteticos: sirve como referencia de un adaptador entrenado exclusivamente con 250 renders sinteticos para estudiar el sobreajuste a una unica plantilla.
- Benchmarking interno de PEFT: util como punto de comparacion para medir el coste de entrenamiento y el tamano (111 MB) de un adaptador de bajo rango frente a alternativas.
- Docencia y experimentacion con LoRA: ejemplo minimo y reproducible de como adaptar un modelo multimodal de 9B a una tarea visual concreta con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la latencia mediana de intercambio de adaptadores en VRAM: 16,7 ms sobre 20 conmutaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B; el adaptador anade solo 111 MB. Para el modelo base en precision completa se requieren aproximadamente 18-20 GB; en cuantizacion de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para servir el modelo base con margen para el intercambio de adaptadores; RTX 4090 (24 GB) viable con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en GPUs de 8-24 GB, siempre que el modelo base lo permita.
- Opciones de despliegue: vLLM con soporte multi-LoRA, TGI, o llama.cpp/Ollama si se dispone de una version GGUF del modelo base (no confirmado para Qwen3.5-9B).
- Latencia y throughput: no disponible salvo la latencia de hot-swap de 16,7 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| OpenAdapt-Veto-9B-app-dark-saas | Adaptador 111 MB sobre 9B | No disponible | Apache 2.0 | Deprecado/archivado | Entrenado con 250 capturas sinteticas de una sola plantilla |
| OpenAdapt/OpenAdapt-Veto-4B-r5 | Adaptador sobre 4B | No disponible | No disponible | Activo | Modelo recomendado por el autor para verificacion de GUI |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Activo | Modelo base multimodal image-text-to-text |

## Limitaciones y advertencias

- Modelo deprecado y archivado: el propio autor recomienda no usarlo en produccion.
- Entrenado exclusivamente con 250 capturas sinteticas de una unica plantilla en modo oscuro; el sobreajuste a ese dominio es practicamente total.
- No apto para comparaciones con benchmarks externos, segun la model card.
- Idiomas: solo ingles.
- Riesgo de alucinacion elevado fuera del dominio de entrenamiento (plantilla concreta de panel de administracion en modo oscuro).
- Sesgos: no documentados, pero la muestra sintetica y reducida implica sesgo de dominio severo.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Sin soporte ni mantenimiento: no se publicaran actualizaciones ni correcciones.
- Para verificacion de GUI en produccion, usar OpenAdapt/OpenAdapt-Veto-4B-r5 junto con las comprobaciones deterministas de OpenAdaptAI/OpenAdapt.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-9B-app-dark-saas
- Modelo activo recomendado: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-4B-r5
- Repositorio OpenAdapt (MIT): https://github.com/OpenAdaptAI/OpenAdapt
- Sitio web: https://openadapt.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
