# NiklasMelton/purebrush-onnx

## Resumen

PureBrush ONNX es un paquete de pesos cuantizados en formato ONNX para el planificador visual (Stage-1) de PureBrush, una aplicacion de generacion de graficos vectoriales 100% en cliente mediante WebGPU. Lo publica NiklasMelton en Hugging Face y deriva de tres modelos base: el codificador de texto CLIP y el UNet de SD 1.5 de Lykon/dreamshaper-8, el LoRA de aceleracion Hyper-SD15-8steps de ByteDance/Hyper-SD, y el decodificador Tiny AutoEncoder de madebyollin/taesd.

El problema que resuelve es ejecutar difusion texto-a-imagen en el navegador sin servidor: los pesos se exportan a ONNX y se empaquetan en niveles de cuantizacion propios (PGQ) con variantes Q4, mixta e INT8, de modo que el cargador web selecciona el nivel adecuado segun la memoria disponible. El repositorio ocupa 2,3 GB e incluye el manifiesto de metadatos que usa el loader.

Su relevancia es practica: demuestra un pipeline completo de difusion SD 1.5 con destilacion de pasos (8 pasos mediante Hyper-SD) ejecutable en WebGPU, con decodificacion rapida mediante TAESD, y con la salida orientada a graficos vectoriales en lugar de mapas de bits. No es un modelo de lenguaje, sino un conjunto de artefactos de inferencia para una aplicacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SD 1.5 (UNet + CLIP text encoder) con LoRA Hyper-SD de 8 pasos y decodificador TAESD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el condicionamiento es por prompt de texto CLIP) |
| Tipos de cuantizacion | PGQ en niveles Q4, mixta e INT8 |
| Idiomas soportados | no disponible (prompts en texto; el codificador CLIP de SD 1.5 esta entrenado principalmente en ingles) |
| Licencia | CreativeML Open RAIL-M y RAIL++-M para UNet y CLIP; MIT para el decodificador TAESD |
| Formato de pesos | ONNX con datos externos `.onnx_data.pgq`, mas `manifest.json` |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: ensambla y cuantiza componentes existentes. El codificador de texto es el CLIP de Lykon/dreamshaper-8 exportado a ONNX. El UNet es el de SD 1.5 de dreamshaper-8 fusionado con el LoRA `Hyper-SD15-8steps-lora.safetensors` de ByteDance/Hyper-SD, que reduce el numero de pasos de muestreo a 8 mediante destilacion. El decodificador es el Tiny AutoEncoder de madebyollin/taesd, que sustituye al VAE completo para decodificar latentes con mucho menos coste computacional.

La innovacion tecnica esta en el empaquetado: los tensores se exportan a ONNX y se comprimen en niveles PGQ (Q4, mixta, INT8) acompanados de un `manifest.json` que el cargador del navegador usa para seleccionar el nivel segun el presupuesto de memoria. El objetivo declarado es el modo WebGPU 100% en cliente de PureBrush, cuyo codigo fuente es MIT aunque los pesos mantienen las licencias de sus upstreams. No se dispone de datos sobre tokens de entrenamiento ni sobre el proceso de destilacion mas alla de la referencia al LoRA de 8 pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante difusion SD 1.5 en 8 pasos de muestreo.
- Ejecucion en navegador con WebGPU sin backend servidor, gracias a la exportacion ONNX y a los niveles de cuantizacion PGQ.
- Decodificacion rapida de latentes con TAESD, adecuada para entornos con recursos limitados.
- Salida orientada a graficos vectoriales (etiqueta `vector-graphics` y nombre PureBrush), segun la documentacion del proyecto.
- Condicionamiento por prompt de texto en ingles a traves del codificador CLIP de SD 1.5.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni multilingues.

## Casos de uso

- Generacion de ilustraciones vectoriales en el navegador: el modelo alimenta el planificador visual de PureBrush y permite crear graficos vectoriales a partir de un prompt sin enviar datos a un servidor, lo que resulta adecuado para herramientas de diseno privacy-first.
- Prototipado de interfaces y assets graficos: con 8 pasos de muestreo y decodificacion TAESD, la generacion es lo bastante rapida para iterar sobre bocetos y variaciones dentro de una aplicacion web.
- Demos educativas de difusion en WebGPU: el repositorio incluye los tres niveles de cuantizacion y un manifiesto, lo que facilita mostrar en clase o en articulos como se ejecuta un UNet SD 1.5 cuantizado en el navegador.
- Aplicaciones offline o de bajo ancho de banda: al cargar los pesos una vez en el cliente, la generacion funciona sin conexion permanente al backend, util en entornos con conectividad intermitente.
- Integracion en editores web de bajo coste: TAESD reduce el coste de decodificacion frente al VAE completo, lo que encaja en aplicaciones donde el presupuesto de GPU del usuario es limitado.
- Investigacion sobre cuantizacion de modelos de difusion: los niveles Q4, mixta e INT8 en formato PGQ permiten comparar calidad y velocidad de inferencia en un mismo pipeline ONNX.
- Generacion de recursos graficos para juegos o web en tiempo de ejecucion: la salida vectorial y la ejecucion local permiten crear assets bajo demanda sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 2,3 GB y los niveles PGQ (Q4, mixta, INT8) estan pensados para reducir la huella en memoria, pero no se publican cifras por nivel.
- GPU recomendadas: no disponible; el modo objetivo es WebGPU en navegador, por lo que se apoya en la GPU del cliente.
- Compatibilidad con GPU de consumo: no se documenta una lista concreta; al tratarse de SD 1.5 con cuantizacion y TAESD, es plausible en GPUs de consumo modernas con WebGPU, pero no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: el formato es ONNX con datos externos `.onnx_data.pgq` y un `manifest.json` para el cargador web de PureBrush; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| PureBrush ONNX (este) | SD 1.5 + Hyper-SD 8 pasos + TAESD, ONNX cuantizado | no disponible | no aplica | RAIL-M / RAIL++-M + MIT (TAESD) | ONNX + PGQ | Orientado a WebGPU en cliente y salida vectorial |
| Lykon/dreamshaper-8 | SD 1.5 fine-tune | no disponible | no aplica | CreativeML Open RAIL-M | safetensors | Modelo base del UNet y CLIP; sin cuantizacion PGQ ni exportacion ONNX |
| ByteDance/Hyper-SD | LoRA de destilacion de pasos | no disponible | no aplica | RAIL++-M (SD 1.5) / no comercial (FLUX.1-dev) | safetensors | Aporta el LoRA de 8 pasos; este paquete solo usa la variante SD 1.5 |
| madebyollin/taesd | Autoencoder compacto | no disponible | no aplica | MIT | safetensors | Decodificador rapido incluido en este paquete |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de SD 1.5 y del fine-tune dreamshaper-8; no se documenta un analisis especifico.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o no solicitado; la cuantizacion Q4 puede degradar la fidelidad frente a los pesos originales.
- Limitaciones de idioma: el codificador CLIP de SD 1.5 esta entrenado principalmente en ingles; no se garantiza buen rendimiento con prompts en castellano.
- Restricciones de licencia: los pesos del UNet y del CLIP quedan bajo CreativeML Open RAIL-M y RAIL++-M, con restricciones de uso basadas en el uso (no violar leyes, no explotar a menores, no generar informacion falsa con animo de dano, no difamar, no tomar decisiones automatizadas que afecten a derechos legales). Cualquier redistribucion o derivado debe incluir estas mismas restricciones. El decodificador TAESD es MIT.
- Caveat de produccion: el codigo de PureBrush es MIT, pero los pesos no; no se deben confundir ambas licencias al redistribuir.
- El paquete no incluye los pesos no comerciales de FLUX.1-dev de Hyper-SD; solo el LoRA de SD 1.5.
- No hay datos publicados de calidad, latencia ni requisitos de memoria por nivel de cuantizacion, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validacion.

## Enlaces

- Hugging Face: https://huggingface.co/NiklasMelton/purebrush-onnx
- Repositorio PureBrush: https://github.com/NiklasMelton/purebrush
- Demo en vivo: https://niklasmelton.github.io/purebrush/
- Modelo base Lykon/dreamshaper-8: https://huggingface.co/Lykon/dreamshaper-8
- Modelo base ByteDance/Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
- Modelo base madebyollin/taesd: https://huggingface.co/madebyollin/taesd
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/ByteDance/Hyper-SD/blob/main/LICENSE.md
