# xdev-asia/gemma-4-E2B-it-litert-lm-int4

## Resumen

Gemma 4 E2B (instruction-tuned) en formato LiteRT-LM es una conversion del modelo oficial google/gemma-4-E2B-it al formato `.litertlm`, pensado para ejecucion en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge. La conversion la firma el usuario xdev-asia y no incluye ningun ajuste fino: se trata del modelo original cuantizado a 4 bits con la receta blockwise `dynamic_wi4b32_afp32`. El pipeline declarado es any-to-any, ya que el bundle incorpora codificadores de vision y audio ademas del decodificador de texto.

El interes de esta publicacion es acotado: es una conversion experimental, producida e inspeccionada pero no validada en dispositivo, y el propio autor recomienda para produccion la version oficial de litert-community, que ocupa 2,59 GB gracias a un esquema mixto de 2/4/8 bits frente a los 3,12 GB de este bundle. Resulta relevante como ejemplo del flujo de exportacion con `litert-torch` y como alternativa reproducible para pruebas de despliegue local en Android, ChromeOS o Linux con LiteRT-LM.

La informacion disponible sobre arquitectura interna, numero de parametros o composicion del dataset de entrenamiento del modelo base no aparece en la model card; esta ficha se limita a lo documentado y marca como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con decodificador de texto y codificadores de vision y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens por defecto; KV cache de 8195; longitudes de prefill de 128 y 1024 |
| Tipos de cuantizacion | 4 bits blockwise (`dynamic_wi4b32_afp32`), activaciones en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero `gemma-4-E2B-it-int4.litertlm` de 3,12 GB |
| Runtime minimo | LiteRT-LM 0.19.0 |
| SHA-256 del fichero | `dd7bf7df7073957a74d26d8de17aafc406f6fb588644f6f308b2ec506a6d7b87` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Gemma 4 E2B: la model card no especifica si emplea atencion completa, atencion lineal, mezcla de expertos u otro esquema, ni el numero de parametros. Lo que si se documenta es la estructura del bundle exportado: un modelo de prefill y decode de texto junto con codificadores de vision y audio, lo que habilita entrada de texto, imagen y audio. La cache KV se configura a 8195 posiciones y el contexto por defecto es de 4096 tokens.

El proceso de conversion se realizo con `litert-torch export_hf` sobre google/gemma-4-E2B-it, usando la receta de cuantizacion `dynamic_wi4b32_afp32` y `--cache_length=8195`. La herramienta empleada fue `litert-torch-nightly` 0.11.0.dev20261205; la conversion tardo 20 minutos y alcanzo un pico de 49 GB de memoria en un MacBook M3 Max con 36 GB de RAM. No consta ningun entrenamiento adicional, RLHF ni DPO en esta publicacion: los pesos son los del modelo original, unicamente convertidos y cuantizados. Tampoco se documentan innovaciones tecnicas propias mas alla del propio flujo de exportacion a LiteRT-LM.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned, heredado del modelo base.
- Entrada multimodal: el bundle incluye codificadores de vision y audio, por lo que acepta texto, imagen y audio como entrada (pipeline any-to-any).
- Razonamiento y respuesta a instrucciones, al ser la variante `-it` del modelo.
- Capacidades de codigo y matematicas: no documentadas en la model card; no disponible.
- Soporte de tool calling o function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no documentadas; no disponible.
- Modo thinking u otras capacidades especiales: no documentado; no disponible.

## Casos de uso

- Pruebas de inferencia on-device en Android: el bundle `.litertlm` se carga con LiteRT-LM 0.19.0 o superior, lo que permite validar el comportamiento del modelo en un telefono o tableta sin depender de la nube.
- Prototipado de asistentes multimodales locales: al incluir codificadores de vision y audio, sirve para experimentar con entradas de imagen y voz en aplicaciones de escritorio o moviles.
- Evaluacion del flujo de exportacion con litert-torch: util para equipos que quieran reproducir la conversion de un modelo Gemma 4 a LiteRT-LM con cuantizacion de 4 bits y comparar con el esquema mixto oficial.
- Aplicaciones de privacidad estricta: al ejecutarse en dispositivo, los datos de texto, imagen o audio no salen del terminal, lo que encaja en escenarios con requisitos de confidencialidad.
- Demos y entornos de investigacion sin GPU: el bundle de 3,12 GB puede cargarse en equipos con recursos moderados mediante el runtime LiteRT-LM, sin necesidad de servidores de inferencia.
- Base para comparativas de cuantizacion: permite medir calidad y latencia frente a la version oficial de litert-community (2,59 GB, esquema 2/4/8 bits) en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco ofrece datos de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria estimada: el fichero pesa 3,12 GB; se necesita al menos esa cantidad de memoria libre para cargar los pesos, mas la memoria del runtime y de la cache KV (8195 posiciones).
- GPU recomendadas: no especificadas. El runtime objetivo es LiteRT-LM, orientado a aceleradores integrados (CPU, GPU embebida, NPU) en dispositivos moviles y de borde.
- Compatibilidad con GPU de consumo: no documentada. El modelo esta pensado para ejecucion on-device, no para servidores con A100, H100 o RTX 4090.
- Opciones de despliegue: LiteRT-LM 0.19.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.litertlm` no es compatible con ellos.
- Latencia y throughput: no disponibles. La conversion no ha sido validada en dispositivo segun el autor.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| xdev-asia/gemma-4-E2B-it-litert-lm-int4 | `.litertlm` | 3,12 GB | 4 bits blockwise | 4096 por defecto | Apache-2.0 | Experimental, no validado en dispositivo |
| litert-community/gemma-4-E2B-it-litert-lm | `.litertlm` | 2,59 GB | Mixta 2/4/8 bits | no disponible | no disponible | Version oficial recomendada por el autor |
| google/gemma-4-E2B-it | safetensors (formato original) | no disponible | Sin cuantizar | no disponible | Apache-2.0 | Modelo base oficial |

La diferencia principal frente a la version de litert-community es el esquema de cuantizacion: 4 bits homogeneos aqui frente a la mezcla 2/4/8 bits alli, lo que explica el mayor tamano de este bundle. No hay datos publicados que permitan comparar calidad o velocidad entre ambas conversiones.

## Limitaciones y advertencias

- Estado experimental: el autor indica que el bundle fue producido e inspeccionado, pero no validado en dispositivo. No es recomendable para produccion.
- Alternativa oficial: para uso real, el propio autor remite a litert-community/gemma-4-E2B-it-litert-lm, mas pequeno y con esquema de cuantizacion mixto.
- Contexto limitado: 4096 tokens por defecto, adecuado para interacciones cortas pero insuficiente para documentos largos o conversaciones muy extensas.
- Sesgos: no documentados en la model card; se heredan los del modelo base, que no se detallan.
- Riesgo de alucinacion: no cuantificado; al ser un modelo instruction-tuned de generacion de texto, el riesgo existe pero no hay evaluaciones publicadas.
- Idiomas: no se especifica que lenguas soporta, por lo que no puede asumirse cobertura multilingue.
- Compatibilidad: el formato `.litertlm` solo funciona con LiteRT-LM 0.19.0 o superior; no es utilizable con otros motores de inferencia.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene verificar los terminos del modelo base google/gemma-4-E2B-it antes de desplegarlo.
- Sin datos de rendimiento: no hay benchmarks ni mediciones de latencia que permitan estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdev-asia/gemma-4-E2B-it-litert-lm-int4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conversion oficial recomendada: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Scripts de conversion del autor: https://github.com/xdev-asia/xedge-model
