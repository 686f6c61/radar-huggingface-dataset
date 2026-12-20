# Xylolabs/Unlimited-SVG-GGUF

## Resumen
Unlimited-SVG-GGUF es la version cuantizada en formato GGUF del modelo Unlimited-SVG de Baidu, una arquitectura MoE multimodal (image-text-to-text) especializada en generar codigo SVG a partir de una imagen de entrada. La publica Xylolabs, que ha convertido los pesos originales a GGUF y los ha cuantizado para su uso con llama.cpp, incluyendo un proyector de vision propio y un parche necesario para el runtime.

El modelo esta disenado para tareas de vectorizacion automatica: recibe una imagen y devuelve el codigo SVG correspondiente. Con 2.934.734.080 parametros totales y un contexto de 32.768 tokens (segun los parametros de ejecucion del ejemplo), resulta relevante para desarrolladores que necesitan convertir imagenes a vectores sin depender de servicios en la nube, ejecutando localmente con llama.cpp.

Esta ficha cubre la version GGUF de Xylolabs, no el modelo base de Baidu. La licencia es MIT y el repositorio ocupa 12,9 GB, con pesos disponibles en varias cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) y un proyector de vision independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (texto); proyector de vision Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con proyector mmproj separado) |

## Arquitectura y entrenamiento
El modelo base es Unlimited-SVG de Baidu, una arquitectura MoE multimodal orientada a la generacion de SVG desde imagenes. La version GGUF mantiene la arquitectura original pero sustituye el proyector de vision por uno que usa una vista sin mosaico de 2048x2048, y aplica una imatrix especifica para SVG a los pesos de texto. El proceso de conversion y cuantizacion lo realiza Xylolabs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta version es el proyector de vision de vista unica 2048x2048 y la imatrix calibrada con datos SVG, que permite mantener alta fidelidad en cuantizaciones bajas. La ejecucion requiere un parche especifico (`llama.cpp-unlimited-svg.patch`) sobre el commit `ce94c09` de llama.cpp, ya que el runtime sin parchear rechaza el proyector con el error `unknown projector type: unlimitedsvg`.

## Capacidades
- Generacion de codigo SVG a partir de imagenes (image-to-SVG).
- Procesamiento multimodal image-text-to-text.
- Modo conversacional (tag `conversational`).
- Contexto de hasta 32.768 tokens para prompts e imagenes de alta resolucion.
- Compatible con llama.cpp y `llama-mtmd-cli` / `llama-server`.
- Plantilla de chat `deepseek-ocr` para la ejecucion del ejemplo.
- Generacion de salidas SVG validas en XML (8/8 imagenes de prueba con cuantizaciones Q8_0, Q6_K, Q5_K_M e IQ4_XS).
- No se indica soporte de tool calling, agentes ni vision adicional mas alla de la tarea SVG.

## Casos de uso
- Vectorizacion automatica de logotipos e iconos: el modelo recibe una imagen PNG y devuelve codigo SVG editable, util para pipelines de diseno que necesitan convertir raster a vector sin intervencion manual.
- Generacion de assets SVG en produccion: integrado en un servidor llama.cpp, permite crear ilustraciones vectoriales a partir de bocetos o capturas, con salida XML valida verificable automaticamente.
- Automatizacion de conversion de diagramas a SVG: a partir de capturas de pizarras o diagramas de flujo, el modelo genera el SVG correspondiente para documentacion tecnica.
- Prototipado de interfaces: convertir mockups o wireframes raster en SVG para su posterior edicion en herramientas de diseno.
- Digitalizacion de graficos cientificos: transformar figuras raster de articulos en SVG escalables para publicaciones.
- Pipeline de diseno asistido por IA: usar el modelo como paso intermedio para convertir imagenes de referencia en vectores que alimenten otras herramientas de generacion.
- Procesamiento local sin nube: al ejecutarse con llama.cpp y cuantizaciones de 1,64 a 3,13 GB, es adecuado para entornos con requisitos de privacidad donde no se pueden enviar imagenes a servicios externos.

## Benchmarks y rendimiento
Datos de fidelidad frente a BF16 en texto SVG retenido (llama.cpp, chunks de 512 tokens), y conteo de SVG validos en ocho imagenes retenidas:

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Xylolabs Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Xylolabs Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Xylolabs Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| Xylolabs IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,64 GB (IQ4_XS) y 3,13 GB (Q8_0) para los pesos de texto, mas el proyector de vision (Q8_0 o BF16) y el overhead de contexto (32.768 tokens).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones bajas; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M o IQ4_XS; Q8_0 requiere algo mas de margen.
- Opciones de despliegue: llama.cpp (obligatorio con el parche `llama.cpp-unlimited-svg.patch` sobre el commit `ce94c09`), `llama-mtmd-cli` y `llama-server`.
- Latencia y throughput estimados: no disponible. El ejemplo usa `-n 30000` tokens de salida, `-c 32768`, `--flash-attn off` y `-ngl 99`, lo que sugiere generaciones largas y offload completo a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (Xylolabs) | 2.934.734.080 | 32.768 | Image-to-SVG | MIT | Hugging Face (GGUF) |
| baidu/Unlimited-SVG (base) | 2.934.734.080 | no disponible | Image-to-SVG | MIT | Hugging Face |
| Alternativas de image-to-SVG | no disponible | no disponible | Image-to-SVG | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere un parche especifico de llama.cpp (`llama.cpp-unlimited-svg.patch`) sobre el commit `ce94c09`; el runtime sin parchear rechaza el proyector.
- El preprocesado de imagen es obligatorio: padding a 2048x2048 sobre gris, transparencia aplanada sobre blanco y reescalado bicubico.
- El prompt debe ser exactamente ` SVG:` (con espacio inicial) porque `llama-mtmd-cli` coloca la imagen primero; el ejemplo usa plantilla `deepseek-ocr`, temperatura 0 y `--flash-attn off`.
- La cuantizacion Q4_K_M produce 7/8 SVG validos frente a 8/8 en el resto, por lo que puede fallar en casos limite.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio SVG.
- Riesgo de alucinacion en la generacion de SVG: la salida puede no ser XML valido o no representar fielmente la imagen; se recomienda validacion automatica.
- La licencia MIT se copia del modelo base de Baidu; conviene revisar el LICENSE del repositorio.
- El modelo esta especializado en SVG y no es un modelo generalista de proposito multiple.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Parche de llama.cpp: https://github.com/ggml-org/llama.cpp (commit `ce94c09`)
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
