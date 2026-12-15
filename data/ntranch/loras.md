# NTRanch/loras

## Resumen

NTRanch/loras es un repositorio de archivo ("estate-archive") publicado por el usuario NTRanch el 15 de diciembre de 2026, que agrupa un conjunto heterogéneo de adaptadores LoRA y pesos asociados en formato safetensors. No se trata de un modelo base único, sino de una colección de artefactos de terceros y de autoría propia (adaptadores LoRA para modelos de imagen como Qwen-Image-2.1, SDXL y Wan 2.2, y un adaptador PEFT para el modelo de lenguaje IBM granite-4.2-8b).

El repositorio tiene un tamaño aproximado de 2,9 GB y contiene once ficheros de pesos con procedencias y licencias distintas, documentadas de forma explícita en la model card mediante una tabla con tamaños y hashes SHA-256. La licencia global declarada es "other", pero cada fichero se rige por su propia licencia (Qwen Research License, Apache-2.0, MIT, sin licencia declarada o autoría propia de NTRanch).

Su relevancia es limitada desde el punto de vista de evaluación de modelos: no es un modelo entrenado desde cero ni un checkpoint desplegable de forma autónoma, sino un archivo de procedencia y trazabilidad de adaptadores LoRA. Resulta útil como referencia de licencias y hashes para quien necesite auditar el origen de estos pesos, pero no constituye una ficha de modelo en el sentido habitual (no hay arquitectura base propia, ni contexto, ni benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de adaptadores LoRA sobre modelos base distintos: Qwen-Image-2.1, SDXL, Wan 2.2 TI2V-5B, IBM granite-4.2-8b) |
| Parametros totales | No disponible (tamaño del repo: 2,9 GB; ficheros individuales entre ~3,1 MB y ~671 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se incluyen variantes BF16, FP32 y pesos LoRA en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia por fichero: Qwen Research License, Apache-2.0, MIT, sin licencia declarada, autoría propia NTRanch) |
| Formato de pesos | safetensors (incluye serializaciones PEFT y raw trainer-output) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. Contiene adaptadores LoRA (Low-Rank Adaptation) destinados a modelos base de terceros, principalmente generativos de imagen y un adaptador PEFT para un modelo de lenguaje. Los ficheros de mayor tamaño corresponden a adaptadores para Qwen-Image-2.1 (dos variantes, BF16 y FP32 turbo de 8 pasos, ~671 MB cada una) y para SDXL/Wan 2.2, mientras que el adaptador para IBM granite-4.2-8b es un PEFT LoRA con rango r=8 (~99 MB).

En cuanto al entrenamiento, la model card indica que algunos adaptadores son de autoría propia de NTRanch ("estate-authored"): el LoRA `moondeep-canvas-lora` (entrenado el 9 de diciembre de 2026 sobre arte propio para el juego MoonDeep), el LoRA de identidad `clx-prima-identity-wan22-5b` (entrenado sobre renders propios, con la advertencia de que la "admission gate" no se ha medido aún) y el PEFT LoRA `phlow-granite-lora` (entrenado el 16 de octubre de 2026 sobre objetivos deterministas escritos por el estudio). El resto son artefactos de terceros (chatrlabs, KSTRLAI, ntc-ai, Lubhayou/UnfilteredAI) incorporados al archivo con su procedencia y hash documentados. No se especifican hiperparámetros de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- No es un modelo con capacidades de inferencia propias: es un archivo de adaptadores LoRA.
- Los adaptadores de imagen (Qwen-Image-2.1, SDXL, Wan 2.2) habilitan edición o generación de imagen al aplicarse sobre sus modelos base correspondientes.
- El adaptador PEFT `phlow-granite-lora` está pensado para aplicarse sobre IBM granite-4.2-8b, un modelo de lenguaje, pero no se documentan sus capacidades específicas resultantes.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio) más allá de lo que aporten los modelos base sobre los que se aplican los LoRA.

## Casos de uso

- Auditoría de procedencia y licencias: el repositorio funciona como registro con hashes SHA-256 y licencia por fichero, útil para equipos legal y de compliance que necesiten verificar el origen de pesos LoRA antes de integrarlos en un producto.
- Integración de edición de imagen con Qwen-Image-2.1: aplicar `chatrlabs-omni-lora-v0.1-bf16.safetensors` sobre el modelo base Qwen-Image-2.1 para tareas de edición de imagen, siempre que el uso sea de investigación no comercial según la Qwen Research License.
- Generación rápida de imagen con variante turbo: usar `chatrlabs-omni-turbo-8step-fp32.safetensors` para inferencia en 8 pasos sobre Qwen-Image-2.1, reduciendo el coste computacional en escenarios de prototipado.
- Estilización de imagen con SDXL: aplicar `sdxl-lora-slider-anime.safetensors` (MIT) sobre SDXL para interpolar entre estética fotorrealista y anime mediante el slider.
- Producción de arte para videojuego: el LoRA `moondeep-canvas-lora` (en sus tres serializaciones: conversión, PEFT y raw) está entrenado específicamente para el arte del juego MoonDeep y puede usarse en pipelines internos de generación de assets.
- Identidad de personaje en vídeo: aplicar `clx-prima-identity-wan22-5b.safetensors` sobre Wan 2.2 TI2V-5B para mantener la identidad del personaje Prima en generación de vídeo, con la cautela de que la calidad no está validada ("admission gate not yet measured").
- Ajuste de modelo de lenguaje: aplicar `phlow-granite-lora` sobre IBM granite-4.2-8b para tareas deterministas del programa phlow del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo base sobre el que se aplique cada LoRA. Los adaptadores de imagen (~671 MB en BF16/FP32) requieren cargar además el modelo base completo (Qwen-Image-2.1, SDXL o Wan 2.2), cuyo consumo no se documenta en el repositorio.
- GPU recomendadas: no disponible. Para los modelos base de imagen de gran tamaño se requerirían GPUs con VRAM suficiente para el checkpoint completo más el adaptador; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantización empleada.
- Opciones de despliegue: no disponibles en la información proporcionada (los LoRA en safetensors son compatibles con frameworks de difusión y PEFT, pero no se documenta ninguno concreto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un archivo de adaptadores LoRA heterogéneo sin un modelo base propio, por lo que no existe una categoría directa de comparación con modelos individuales.

## Limitaciones y advertencias

- Licencias heterogéneas: la licencia global es "other" y cada fichero se rige por su propia licencia; dos adaptadores (Qwen-Image-2.1) son solo para investigación no comercial, y dos ficheros de Lubhayou/UnfilteredAI no tienen licencia declarada, lo que impide asumir derechos de uso comercial.
- Riesgo legal en producción: la ausencia de licencia en `3d_render.safetensors` y `Fixhands-unfilteredai.safetensors` supone un riesgo para cualquier despliegue comercial.
- Calidad no validada: el LoRA `clx-prima-identity-wan22-5b` se publica "as-is" con la advertencia explícita de que la "admission gate" no se ha medido.
- Contenido sensible: parte de los artefactos provienen de repositorios etiquetados como NSFW (`Lubhayou/NSFW-gen-v2`), lo que puede implicar restricciones adicionales de uso y distribución.
- No es un modelo desplegable: no incluye modelo base, tokenizador ni configuración de inferencia; requiere combinar cada LoRA con su modelo base correspondiente.
- Sin datos de rendimiento ni de sesgos: no hay benchmarks, evaluaciones de sesgo ni documentación de idiomas.
- Trazabilidad parcial: la model card indica que no todo lo evaluado por el estudio está en el repositorio (se excluyen artefactos con términos de admisión que prohíben redistribución o ya no conservados).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/loras
- Origen de los LoRA de Qwen-Image-2.1: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Origen del LoRA Figment-1: https://huggingface.co/KSTRLAI/Figment-1
- Origen del slider SDXL anime: https://huggingface.co/ntc-ai/SDXL-LoRA-slider.anime
- Origen de los LoRA de Lubhayou/UnfilteredAI: https://huggingface.co/Lubhayou/NSFW-gen-v2
