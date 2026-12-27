# Rennart/king-diverse-preview-comfyui

## Resumen

KING Diverse Preview para ComfyUI es un repack no oficial del modelo de generacion de musica KING Diverse Preview, construido sobre ACE-Music-V1-Flash. Lo publica el usuario Rennart en Hugging Face como un unico checkpoint safetensors de 8,3 GB pensado para cargarse directamente en ComfyUI y generar audio a partir de texto (pipeline text-to-audio).

El paquete parte del checkpoint original de ACE-Music-V1-Flash para ComfyUI y sustituye unicamente el modelo de lenguaje por el LM BF16 post-entrenado de KING Diverse. Se conservan el DiT en formato INT8 ConvRot, el VAE/decodificador de audio, los codificadores de prompt y letra, los tokenizadores y los parametros de loop. No se ha realizado entrenamiento ni fine-tuning adicional: es una conversion de precision mixta.

Su relevancia es practica: permite probar en ComfyUI la variante KING Diverse sin montar el pipeline de inferencia completo en BF16 de los autores originales, a costa de no ser una replica exacta de su configuracion. El repositorio no tiene descargas ni likes en el momento de la consulta y no incluye datos de arquitectura, parametros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint compuesto: LM BF16 + DiT INT8 ConvRot + VAE/decodificador de audio, segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta: LM en BF16, DiT en INT8 ConvRot |
| Idiomas soportados | No disponible |
| Licencia | ace-music-v1-flash-community-license (ACE Music v1 Flash Community License Agreement, mas terminos de los modelos fuente) |
| Formato de pesos | safetensors (`king-diverse-preview_bf16lm_int8dit_convrot.safetensors`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo de lenguaje ni del DiT. Lo que si indica es la composicion del checkpoint: se tomo el paquete original de ACE Music Flash para ComfyUI y se reemplazo solo el LM por el LM BF16 post-entrenado de KING Diverse Preview. El resto de componentes (DiT en INT8 ConvRot, VAE/decodificador de audio, codificadores de prompt y letra, tokenizadores y parametros de loop) proceden sin cambios del checkpoint base.

No hubo entrenamiento ni fine-tuning por parte del autor del repack. Se trata de una conversion de precision mixta, explicitamente descrita como no equivalente a la configuracion completa en BF16 de los autores originales. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) y generacion de audio a partir de texto (text-to-audio).
- Soporte de prompts con letra mediante los codificadores de prompt y letra heredados de ACE-Music-V1-Flash.
- Modo de planificacion `plan_mode = generate` y modo sin ABC (`generate missing ABC = false`).
- Parametro de profundidad de loop (`loop_depth`, valor recomendado 2) heredado del checkpoint base.
- Muestreo con sampler `ab3` y 15 pasos segun la configuracion recomendada.
- Integracion directa en ComfyUI como checkpoint en `ComfyUI/models/checkpoints/`.
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada, modo thinking o capacidades multilingues declaradas.

## Casos de uso

- Produccion musical asistida en ComfyUI: cargar el checkpoint y generar pistas completas a partir de una descripcion textual y una letra, usando los ajustes recomendados (`plan_mode = generate`, `steps = 15`, `sampler = ab3`).
- Creacion de prototipos de canciones: iterar sobre prompts y letras con la profundidad de loop en 2 para obtener variaciones estructurales de una misma idea musical.
- Generacion de fondos musicales para video: producir pistas instrumentales o con letra como pista de audio de montajes, aprovechando que el flujo se ejecuta dentro de ComfyUI junto al resto del pipeline visual.
- Evaluacion comparativa de variantes: al ser un repack del checkpoint base, permite comparar en la misma instalacion de ComfyUI el comportamiento del LM BF16 de KING Diverse frente al LM original de ACE-Music-V1-Flash.
- Pruebas locales de investigacion sobre generacion musical: usar el checkpoint como punto de partida para experimentar con ajustes de loop, pasos y sampler sin ensamblar un entorno de inferencia separado.
- Demostraciones de text-to-music en un entorno de escritorio: el formato de checkpoint unico para ComfyUI simplifica la instalacion en equipos con GPU de consumo, aunque no se publican requisitos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 8,3 GB, correspondiente a un unico checkpoint safetensors de precision mixta (LM BF16, DiT INT8).
- VRAM estimada para inferencia: no disponible en la informacion publicada; el peso del checkpoint de 8,3 GB da una cota inferior orientativa, pero el consumo real depende de los componentes y del pipeline de ComfyUI.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (ruta `ComfyUI/models/checkpoints/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rennart/king-diverse-preview-comfyui | No disponible | No disponible | Sin benchmarks publicados | ace-music-v1-flash-community-license | Hugging Face, repack no oficial para ComfyUI |
| longyu1315/king-diverse-preview | No disponible | No disponible | Sin datos en la informacion disponible | No disponible | Hugging Face (modelo fuente de KING Diverse) |
| ACE-Music/ACE-Music-V1-Flash | No disponible | No disponible | Sin datos en la informacion disponible | ACE Music v1 Flash Community License | Hugging Face (modelo base) |
| Comfy-Org/ACE-Music-V1-Flash | No disponible | No disponible | Sin datos en la informacion disponible | ACE Music v1 Flash Community License | Hugging Face (checkpoint base para ComfyUI) |

## Limitaciones y advertencias

- Es una conversion no oficial: no esta afiliada ni respaldada por los autores originales de KING Diverse ni de ACE-Music-V1-Flash.
- No es una replica exacta de la configuracion de inferencia completa en BF16 de los autores; es una conversion de precision mixta del LM a BF16 con DiT en INT8 ConvRot.
- No se realizo entrenamiento ni fine-tuning adicional; la calidad del resultado depende del LM post-entrenado y de la cuantizacion del DiT.
- La licencia es la ACE Music v1 Flash Community License Agreement, con terminos adicionales de los modelos fuente; hay que revisar las licencias originales antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no se dispone de evaluaciones publicadas para este checkpoint.
- Idiomas soportados no declarados; la generacion de letra en idiomas concretos no esta verificada en la informacion disponible.
- Sin benchmarks ni cifras de rendimiento publicadas, por lo que no es posible comparar objetivamente con el modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en comunidad.
- El autor recomienda ajustes muy concretos (`plan_mode = generate`, `generate missing ABC = false`, `loop_depth = 2`, `sampler = ab3`, `steps = 15`); desviarse de ellos puede degradar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Rennart/king-diverse-preview-comfyui
- Modelo fuente KING Diverse Preview: https://huggingface.co/longyu1315/king-diverse-preview
- ACE-Music-V1-Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- ACE-Music-V1-Flash para ComfyUI: https://huggingface.co/Comfy-Org/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
