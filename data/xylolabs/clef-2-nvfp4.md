# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es la version cuantizada en NVFP4 (W4A16) de clef-2, un modelo de decision multimodal desarrollado originalmente por Cloudflare y cuantizado por Xylolabs. El modelo parte de una arquitectura MoE de tipo `qwen4_moe` y opera sobre la tarea `image-text-to-text`, es decir, produce decisiones a partir de entradas de texto e imagen, con una cabeza de decision especifica (decision head) que constituye el nucleo funcional del modelo.

La cuantizacion emplea ModelOpt con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y los pesos publicados ocupan 47,1 GB. Segun la model card, la version NVFP4 iguala al modelo BF16 original en las 114 decisiones de texto y en las 5 decisiones de imagen evaluadas, con un KL medio de tokens de 0,0820 y un Top-1 medio del 90,1% frente a BF16.

Su relevancia actual radica en que ofrece una alternativa de pesos reducidos para ejecutar clef-2 en entornos con memoria limitada, aunque con una advertencia importante: los archivos no funcionan todavia en vLLM, ya que la version disponible (0.36.0) no carga la cabeza de decision y el soporte aun no estaba incluido en ninguna release en la fecha de la model card. Xylolabs recomienda usar sus archivos GGUF en llama.cpp o el modelo original de Cloudflare como alternativas operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, segun tag de la model card) |
| Parametros totales | no disponible (el recuento de parametros aparece sin verificar y no se debe inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (referencia en los ejemplos de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | NVFP4, W4A16 (pesos 4 bits, activaciones 16 bits), generado con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (47,1 GB en repositorio); tambien disponibles versiones GGUF de Xylolabs |

## Arquitectura y entrenamiento

clef-2 se construye sobre una arquitectura MoE de la familia `qwen4_moe`, segun las etiquetas de la model card, y esta orientado a la modalidad `image-text-to-text`. El elemento diferenciador es una cabeza de decision (decision head) que produce salidas de decision discretas sobre entradas de texto e imagen; la model card menciona explicitamente "114 text and 5 image decisions" como las salidas que la cuantizacion NVFP4 iguala respecto a BF16.

Esta version es una cuantizacion del modelo original Cloudflare/clef-2, realizada por Xylolabs con ModelOpt en formato NVFP4 y esquema W4A16. La model card no aporta informacion sobre volumen de datos de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. Si se detalla que los archivos cuantizados guardan escalas separadas para capas que vLLM fusiona, lo que penaliza la precision en ese runtime, y que la evaluacion de precision corresponde a la implementacion `ClefModel` de Cloudflare en Python, que lee cada escala tal y como esta almacenada.

## Capacidades

- Toma de decisiones sobre texto: 114 decisiones de texto evaluadas frente a la version BF16.
- Toma de decisiones sobre imagen: 5 decisiones de imagen evaluadas frente a la version BF16, con Top-1 del 100%.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Integracion con la libreria `transformers` y con la implementacion `ClefModel` en Python de Cloudflare.
- Compatibilidad con `endpoints_compatible`, segun las etiquetas del repositorio.
- No se documentan en la informacion disponible capacidades de generacion libre de texto, tool calling, agentes, matematica o thinking mode.

## Casos de uso

- Clasificacion y enrutado de solicitudes con criterios de negocio: el modelo puede evaluar entradas de texto e imagen y emitir decisiones discretas, lo que permite construir routers de contenido o politicas de moderacion donde cada decision corresponde a una de las 114 decisiones de texto o 5 de imagen documentadas.
- Moderacion de contenido multimodal: al operar sobre pares imagen-texto, puede integrarse en pipelines de revision donde la salida es una decision categorica y no una respuesta generativa, reduciendo la superficie de error de formato.
- Despliegue en memoria reducida: con 47,1 GB de pesos en NVFP4 y 0,8 GB de cache para una ventana de 32K, es viable en nodos con memoria inferior a la necesaria para la version BF16 del mismo modelo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para validar si una cuantizacion NVFP4 degrada las decisiones frente a BF16, usando las metricas publicadas (KL de decision de texto de 0,0008 y Top-1 del 100%).
- Ejecucion local con llama.cpp mediante los GGUF de Xylolabs: para prototipos en maquinas sin acceso a vLLM, el flujo `llama-server -hf Xylolabs/clef-2-GGUF:Q4_K_M -c 32768` permite levantar el modelo con contexto de 32K.
- Automatizacion de decisiones en flujos de agentes: dado que la salida es una decision discreta, el modelo puede actuar como paso de control en cadenas automatizadas donde se requiere una eleccion determinista entre un conjunto fijo de opciones.

## Benchmarks y rendimiento

| Build W4A16 | Tamano (GB) | KL medio de tokens | Top-1 medio de tokens | KL decision de texto | Top-1 decision de texto | Diferencia media de probabilidad | Top-1 decision de imagen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (ModelOpt) | 47,092 | 0,0820 | 90,1% | 0,0008 | 100,0% | 0,00313 | 100,0% |

Las metricas de KL y Top-1 se miden frente a BF16 sobre WikiText-2, chat multilingue, prosa y codigo reservados, y decisiones de texto. La comparacion con otros publicadores y el metodo detallado se remiten a `BENCHMARKS.md` en el repositorio del modelo. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 47,1 GB y la cache para un contexto de 32K se cifra en 0,8 GB, por lo que se requiere un dispositivo con al menos esa capacidad combinada mas el margen del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; por volumen de pesos, el despliegue exige aceleradores de gama alta o multiples GPU.
- Compatibilidad con GPU de consumo: no disponible. Con 47,1 GB de pesos no cabe en una RTX 4090 (24 GB) en una sola unidad.
- Opciones de despliegue: `ClefModel` de Cloudflare en Python (runtime de referencia para estos archivos), llama.cpp con los archivos GGUF de Xylolabs (requiere llama.cpp b13681 o posterior), y vLLM no es funcional actualmente (vLLM 0.36.0 carga clef-2 sin la cabeza de decision y el soporte no estaba en ninguna release en la fecha de la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado de ejecucion |
|---|---|---|---|---|---|
| Xylolabs/clef-2-NVFP4 | no disponible (repo de 47,1 GB) | 32.768 tokens | Apache 2.0 | safetensors NVFP4 W4A16 | Con `ClefModel`; vLLM no soportado |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original de referencia |
| Xylolabs/clef-2-GGUF | no disponible | 32.768 tokens | Apache 2.0 | GGUF (Q4_K_M entre otras) | llama.cpp b13681 o posterior |

## Limitaciones y advertencias

- Incompatibilidad actual con vLLM: vLLM 0.36.0 no carga la cabeza de decision de clef-2 y el soporte no estaba en ninguna release en el momento de publicar la model card.
- Perdida de precision en vLLM: los archivos guardan escalas separadas para capas que vLLM fusiona, lo que reduce la precision en ese runtime aunque la model card indique que los scores de `ClefModel` leen las escalas tal y como estan almacenadas.
- Alcance funcional acotado: el modelo esta orientado a producir decisiones (114 de texto y 5 de imagen) dentro de `ClefModel`, no a generacion libre; usarlo fuera de ese contrato requiere validacion propia.
- Idiomas soportados no documentados: la informacion disponible no detalla la cobertura linguistica.
- Riesgo de alucinacion en tareas generativas: no evaluado ni documentado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia: Apache 2.0, sin restriccion explicita de uso comercial en la informacion disponible; revisar `LICENSE` en el repositorio.
- Requisito de version de runtime: los GGUF requieren llama.cpp b13681 o posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Archivos GGUF de Xylolabs: https://huggingface.co/Xylolabs/clef-2-GGUF
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-nvfp4/
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
