# WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all

## Resumen
OpenUncensored LoRA para Qwen4-35B-A3B es un adaptador de direcciones (no un modelo completo) publicado por WaveCut para el motor de inferencia NInfer-all. Su función es aplicar, con escala configurable y sin recargar el modelo base, una edición que elimina dos direcciones de activación en las capas 8 a 33 de un Qwen4-35B-A3B cuantizado en IQ4_XS. Se distribuye como un GGUF de aproximadamente 0,86 MB que contiene las columnas de base en FP32 y los factores de intensidad, sin pesos del modelo base.

El adaptador se deriva del archivo `edit.safetensors` del proyecto OpenUncensored, convertido con el conversor propio de NInfer-all (`openuncensored_lora.py`). La edición actúa sobre la salida de DeltaNet o atención y sobre la suma de expertos compartidos y enrutados, con una intensidad de 1,5 por dirección. El nombre del repositorio apunta a una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos, aunque los datos de arquitectura provienen del nombre y no están verificados en la ficha.

Es relevante porque propone un mecanismo de edición por solicitud (con campo `lora`, escalas arbitrarias y cabecera HTTP `X-NInfer-LoRA`) que otros motores como llama.cpp o PEFT no pueden cargar tal cual: el GGUF exige el cargador `--lora` de NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de direcciones (LoRA direccional) sobre un modelo base Qwen4-35B-A3B; la arquitectura del base no se detalla (nombre sugiere transformer MoE; no confirmado) |
| Parametros totales | No disponible para el adaptador (tamaño del archivo: ~0,86 MB). Base: ~35B segun el nombre del repositorio (sin verificar) |
| Parametros activos | No disponible (nombre sugiere ~3B en el base, sin verificar) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de la model card usa el base con 65.536 tokens |
| Tipos de cuantizacion | Adaptador en GGUF con columnas de base FP32 y factores de intensidad; modelo base asociado en IQ4_XS (también se menciona tabla n-gram IQ4_NL y BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador, ~0,86 MB) + archivo de configuración `.ini`; origen en `edit.safetensors` |

## Arquitectura y entrenamiento
El adaptador es una edición direccional: para una salida del escritor `y`, cada columna `b` resta `scale × strength × b × (bᵀ y)` usando la `y` original. En concreto, elimina dos direcciones con intensidad 1,5 en las capas 8 a 33, aplicadas tanto a la salida de DeltaNet o atención como a la suma de los expertos compartidos y enrutados. El conversor comprueba que ambas ramas usen la misma base y la misma intensidad.

Los pesos derivan de `edit.safetensors` de OpenUncensored, convertido con el script `tools/convert/openuncensored_lora.py` del repositorio NInfer-all. El GGUF no contiene pesos del base y solo funciona con el cargador `--lora` de NInfer-all (versión 2026-12-21.6 o superior). No se publica información sobre datos de entrenamiento, tokens, RLHF/DPO ni proceso de obtención de las direcciones.

## Capacidades
- Eliminación de dos direcciones de activación en capas seleccionadas para reducir rechazos o sesgos de censura del modelo base (edición «uncensored»).
- Activación y desactivación por solicitud sin recargar el modelo: omitir `lora` aplica las intensidades de origen, `"lora": []` desactiva todos los adaptadores externos y `"lora": [{"id": 0, "scale": 0.5}]` aplica la mitad de la intensidad.
- Consulta del estado de los adaptadores mediante `GET /lora-adapters` y cabecera de respuesta `X-NInfer-LoRA` (también en streaming).
- Compatibilidad en tiempo de ejecución con cualquier fine-tune de Qwen4-35B-A3B que NInfer-all pueda cargar y que comparta geometría de capas y proyecciones, sin reconversión.
- Reutilización del mismo GGUF para distintas cuantizaciones o fine-tunes compatibles (la calidad del efecto puede variar).
- No se documentan otras capacidades (tool calling, visión, audio, multilingüismo) en la ficha; dependen del modelo base.

## Casos de uso
- Experimentación en investigación sobre edición de modelos: aplicar y desactivar la eliminación de direcciones por solicitud permite comparar el comportamiento del base con y sin la edición en una misma sesión de `ninfer-serve`, sin reiniciar el proceso ni recargar pesos.
- Evaluación A/B controlada de sesgos y rechazos: enviar un mismo prompt con `"lora": []` y con `"lora": [{"id": 0, "scale": 1.0}]` y medir diferencias de respuesta; útil para estudios de calibración de ediciones.
- Servicio con política configurable por usuario: un proxy delante de `ninfer-serve` que inyecte el campo `lora` según la ruta o el perfil de cliente, activando la edición solo para casos que la requieran.
- Despliegue sobre fine-tunes existentes: al actuar sobre la salida de DeltaNet/atención y de los expertos, el mismo adaptador puede aplicarse a distintos fine-tunes del mismo esqueleto sin conversión, lo que simplifica el mantenimiento de una flota de variantes.
- Investigación sobre comportamiento de MoE: la edición actúa sobre la suma de expertos compartidos y enrutados en capas 8–33; útil para analizar cómo esas direcciones afectan el enrutamiento y el estilo del decodificado.
- Entornos con GPU limitada: el adaptador ocupa ~0,86 MB y no aumenta de forma apreciable los requisitos de memoria, por lo que se puede añadir a despliegues de un base IQ4_XS en hardware ajustado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria del adaptador: ~0,86 MB; el coste de memoria adicional frente al base es despreciable.
- Requisitos reales determinados por el modelo base: Qwen4-35B-A3B en IQ4_XS (según el nombre del repositorio asociado), con ventana de ejemplo de 65.536 tokens. No se ha publicado VRAM estimada.
- GPU recomendadas para el base: no disponibles en la información proporcionada; el motor distribuye imagen Docker `cuda13.4` y `cuda12.9` (esta última para Pascal y Volta).
- Cabe en GPU de consumo: no disponible para el base.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-21.6 o posterior (`ninfer-serve --config` con `lora = models/...gguf` o `--lora`), o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No es compatible con cargadores PEFT o llama.cpp estándar.
- Latencia y throughput: no disponibles. La model card indica que, por defecto, se decodifican de una en una las solicitudes y que la salida de texto es idéntica a la del decodificado plano (con la tabla n-gram configurada).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| WaveCut OpenUncensored LoRA (este) | Adaptador direccional GGUF | ~0,86 MB | Heredado del base | Apache 2.0 | NInfer-all | Activar/desactivar por solicitud; puede aplicarse a varios fine-tunes con la misma geometría |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Edición origen (`edit.safetensors`) | No disponible | No disponible | No disponible | No disponible | Fuente de la conversión; el formato no se carga en NInfer-all sin convertir |
| Modelo base Qwen4-35B-A3B (WaveCut, IQ4_XS) | Modelo completo cuantizado | Nombre sugiere ~35B totales / ~3B activos (sin verificar) | 65.536 tokens (ejemplo) | Apache 2.0 | NInfer-all | Destino recomendado; empezar por una versión sin edición para no aplicar la edición dos veces |

## Limitaciones y advertencias
- El adaptador solo carga en NInfer-all; los cargadores PEFT y llama.cpp estándar no lo admiten.
- No se han evaluado los fine-tunes individuales: la model card advierte de que el efecto puede variar según el modelo sobre el que se aplique.
- Riesgo de aplicar la edición dos veces si el base ya llevaba una edición similar; se recomienda partir de un modelo sin edición previa.
- Es un adaptador pequeño derivado de una edición «uncensored»: puede incrementar la probabilidad de respuestas a solicitudes que el base rechazaría, con el riesgo asociado de contenido dañino o impreciso.
- Sesgos y alucinación: no hay datos publicados; proceden del modelo base y no están caracterizados en esta ficha.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 en el adaptador; los términos del modelo base y de la edición origen deben comprobarse por separado.
- El proyecto backend declara depender de fondos y alquiler de GPU del autor; existe riesgo de discontinuidad del soporte del motor.
- Repositorio con 153 descargas y 1 like en el momento de la consulta: poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Edición origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/blob/0b86787a3396095bc19ab2746ac58040ee53cc01/edit.safetensors
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Release requerida: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-21.6
- Contacto del autor: https://selit.ski/#contact
