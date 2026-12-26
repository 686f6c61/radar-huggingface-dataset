# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es una cuantización GGUF en formato Q4_K_M del modelo ornith-ai/Ornith-1.5-35B-A3B, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos (según la nomenclatura A3B), orientado a generación de texto conversacional en inglés y coreano con licencia MIT.

La cuantización ocupa 22,01 GB y ha sido reconstruida con OBS/GPTQ por bloques (fecha 2026-12-06). Según los datos publicados, mantiene un acuerdo top-1 del 93,2 % con el modelo BF16 original (92,6 % en inglés y 93,9 % en coreano), con una divergencia KL media de 0,0299. Es relevante porque permite ejecutar un modelo MoE de 35B totales en GPUs de consumo (24 GB) y alcanzar contextos de 128K en tarjetas de 32 GB, empleando offload a CPU para contextos intermedios.

El repo incluye 2.075 descargas y está etiquetado como compatible con endpoints y como modelo conversacional. La model card destaca el uso con llama-cli y llama-server mediante la flag `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); arquitectura interna no detallada en la información disponible |
| Parametros totales | 35.505.251.456 |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación explícita) |
| Longitud de contexto | Hasta 128K en GPU de 32 GB; 32K con offload a CPU en GPU de 24 GB; ejemplo de arranque con `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (22,01 GB, cuantizado con OBS/GPTQ por bloques e imatrix); otros cuantizados del repo no detallados |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT (con términos Apache 2.0 retenidos en APACHE_LICENSE) |
| Formato de pesos | GGUF (para llama.cpp; repo de 22,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35.505.251.456 parámetros totales. La nomenclatura A3B indica que en cada paso se activa un subconjunto reducido de expertos, aunque el número exacto de parámetros activos, número de expertos, datos de entrenamiento y técnicas de alineamiento (RLHF/DPO) no se detallan en la información disponible. El idioma de entrenamiento documentado abarca inglés y coreano.

La versión GGUF ha sido convertida y cuantizada por Xylolabs con cuantización de bloque OBS/GPTQ y calibración imatrix, según el changelog del 2026-12-06. Los datos de fidelidad respecto al modelo BF16 en Transformers muestran un acuerdo top-1 medio del 93,2 % y una KL media de 0,0299, lo que indica pérdida de precisión baja en la cuantización a 4 bits.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y coreano.
- Capacidad de razonamiento y generación de código inferida por la categoría del modelo, aunque no confirmada explícitamente en la información disponible.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso mediante llama-cli y llama-server.
- Soporte de plantillas de chat mediante la flag `--jinja`.
- Ejecución local con llama.cpp, incluyendo offload de capas a CPU.
- Capacidades de tool calling, function calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en inglés y coreano: el modelo puede gestionar diálogos multi-turno gracias a su ventana de contexto ampliable a 128K en GPUs de 32 GB, con privacidad total al ejecutarse mediante llama.cpp.
- Generación de código en entornos de desarrollo local: la combinación de 35B totales con ~3B activos permite ejecutar un modelo grande en una RTX 4090 (24 GB) con offload moderado, apto para autocompletado y revisión de código sin enviar datos a la nube.
- Servidor de inferencia self-hosted con llama-server: la compatibilidad con la flag `--jinja` y los endpoints permite integrar el modelo en aplicaciones web y servicios internos que consumen una API compatible con OpenAI.
- Procesamiento de documentos largos en coreano e inglés: con 32K de contexto en 24 GB y 128K en 32 GB, es viable la extracción de información, resumen y preguntas sobre documentos extensos.
- Evaluación comparativa de cuantizaciones: los datos de fidelidad KL y top-1 permiten a investigadores validar el efecto de la cuantización Q4_K_M frente al BF16 en tareas de generación.
- Despliegue en entornos con hardware heterogéneo: el offload a CPU de llama.cpp permite ejecutar el modelo en máquinas con GPU de 24 GB o inferiores, ajustando el contexto y el número de capas en GPU (`-ngl`).
- Aplicaciones de bajo coste por token: al activar solo una fracción de los 35B parámetros, el modelo ofrece un equilibrio entre calidad y throughput adecuado para cargas batch en GPUs de consumo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización respecto al modelo BF16 en Transformers, no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Métrica | Valor Q4_K_M |
|---|---|
| Tamaño | 22,01 GB |
| Mean KL | 0,0299 |
| Mean Top-1 | 93,2 % |
| English KL | 0,0320 |
| English Top-1 | 92,6 % |
| Korean KL | 0,0278 |
| Korean Top-1 | 93,9 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero Q4_K_M ocupa 22,01 GB, por lo que requiere aproximadamente 24 GB de VRAM para cargar los pesos completos en GPU.
- GPU de 24 GB (por ejemplo, RTX 4090): cabe el modelo completo con contexto de 32K si se usa offload a CPU; el ejemplo de arranque usa `-c 8192 -ngl 99`.
- GPU de 32 GB (por ejemplo, RTX 5090): cabe contexto de hasta 128K según la model card.
- GPU de centro de datos (A100, H100): sobran recursos para el modelo; no se han publicado mediciones de latencia o throughput.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), llama-cli y llama-server, ambos compartiendo las mismas flags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas directas en la información proporcionada. Como referencia de la categoría MoE abierta de tamaño similar:

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B (GGUF Q4_K_M) | 35,5B | hasta 128K | MIT | Hugging Face y llama.cpp |
| Modelos MoE comparables de ~30-40B | no disponible | no disponible | no disponible | no disponible |

No hay comparativas fiables disponibles para otros modelos de la misma categoría con los datos suministrados.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce una pérdida de fidelidad del 6,8 % en acuerdo top-1 frente al BF16; para tareas sensibles a probabilidades exactas conviene usar el modelo original.
- El idioma documentado se limita a inglés y coreano; el rendimiento en castellano u otros idiomas no está verificado y puede ser deficiente.
- No se han publicado evaluaciones de sesgos, alucinación ni seguridad en la información disponible.
- La model card no confirma capacidades de tool calling, agentes o visión; conviene validarlas antes de usarlas en producción.
- El modelo base no detalla su proceso de entrenamiento ni alineamiento, lo que dificulta auditar su comportamiento.
- Aunque la licencia es MIT, la card menciona términos Apache 2.0 retenidos; revisar NOTICE y APACHE_LICENSE antes de redistribuir.
- Requiere una versión reciente de llama.cpp (commit indicado) para funcionar correctamente con la plantilla Jinja.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-gguf/
- Sitio oficial de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Código de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks adicionales: BENCHMARKS.md (en el repositorio)
