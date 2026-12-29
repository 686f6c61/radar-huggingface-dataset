# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es una cuantización en formato GGUF del modelo Ornith-1.5-35B-A3B, publicado por Xylolabs para su uso con llama.cpp. El modelo base, desarrollado por el equipo Ornith (ornith-ai), es un modelo de generación de texto de arquitectura MoE con 35.505.251.456 parámetros totales y 3B activos (según la nomenclatura A3B del nombre). Esta versión GGUF concreta es un único fichero Q4_K_M de 22,01 GB que reproduce la predicción del modelo BF16 original un 93,2 % de las veces.

El interés de esta publicación radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo de 24 GB (con contexto de 32K) o de 32 GB (con contexto de 128K), algo imposible con los pesos BF16. Según la model card, la cuantización se reconstruyó el 6 de diciembre de 2026 con block OBS/GPTQ. Los idiomas declarados son inglés y coreano, y la licencia es MIT con atribución de Apache 2.0 para la familia de modelo de origen.

La relevancia es práctica: un fichero único, licencia permisiva, compatibilidad con el ecosistema llama.cpp y un método de cuantización que declara métricas de divergencia frente al BF16 (KL medio de 0,0299) en lugar de presentar únicamente la etiqueta de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferido de la nomenclatura A3B; detalles no disponibles) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | hasta 128K según la card (32K en GPU de 24 GB con offload a CPU; 128K en GPU de 32 GB) |
| Tipos de cuantizacion | Q4_K_M (22,01 GB); la card menciona otros ficheros y un BENCHMARKS.md con comparativas |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (con NOTICE de atribución y APACHE_LICENSE retenida) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Ornith-1.5-35B-A3B; solo indica que es un modelo de generación de texto con 35.505.251.456 parámetros y nomenclatura A3B, coherente con una arquitectura de mezcla de expertos con aproximadamente 3B de parámetros activos. La cita de la publicación es «Ornith-1.5: From Self-Scaffolding to Self-Improvement» (Ornith Team, 2026), lo que sugiere incorporación de técnicas de auto-andamiaje y auto-mejora, pero la model card no ofrece cifras de tokens de entrenamiento, composición del dataset ni información sobre ajuste por preferencias.

El proceso de cuantización documentado corresponde a la versión GGUF: se generó un fichero único Q4_K_M de 22,01 GB mediante una reconstrucción con bloque OBS/GPTQ (6 de diciembre de 2026). El autor declara métricas frente al BF16 de referencia: KL medio de 0,0299 y coincidencia top-1 del 93,2 % (inglés: KL 0,0320, top-1 92,6 %; coreano: KL 0,0278, top-1 93,9 %). La card también menciona el uso de imatrix en las etiquetas de la publicación.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Coincidencia top-1 del 93,2 % frente al modelo BF16 en textos de inglés y coreano, con divergencia KL de 0,0299.
- Ejecución en llama.cpp mediante `llama-cli` y `llama-server`, con soporte de plantilla de chat Jinja (`--jinja`).
- Contexto ampliable hasta 128K en GPUs de 32 GB y 32K en GPUs de 24 GB con offload a CPU.
- La publicación está etiquetada como `endpoints_compatible`, por lo que puede servirse en infraestructura compatible con endpoints.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Servido interno de chat en GPU de consumo:** con el fichero Q4_K_M de 22 GB se puede levantar `llama-server` en una GPU de 24 GB y contexto de 32K, adecuado para asistencia conversacional en inglés y coreano sin infraestructura de centro de datos.
- **Procesamiento de documentos largos en inglés o coreano:** en una GPU de 32 GB el modelo admite hasta 128K de contexto, lo que permite resumir o consultar documentos extensos en una sola pasada.
- **Despliegue en entornos con requisitos de auditoría de pesos:** al ser un único fichero GGUF con licencia MIT, es sencillo incluir el artefacto en una imagen de contenedor y verificar su hash.
- **Prototipado con llama.cpp:** la instrucción `llama-cli -hf Xylolabs/Ornith-1.5-35B-A3B-GGUF:Q4_K_M` permite evaluar el modelo en minutos sobre hardware local antes de decidir un despliegue mayor.
- **Generación de texto multilingüe inglés-coreano:** para aplicaciones dirigidas a mercados coreanos o aplicaciones bilingües en inglés y coreano, con la advertencia de que no se documentan otros idiomas.
- **Evaluación comparativa de cuantizaciones:** el repositorio publica métricas de KL y top-1 frente al BF16, útil para elegir entre esta cuantización Q4_K_M y otras variantes listadas en BENCHMARKS.md.
- **Integración en pipelines compatibles con la API de endpoints:** la etiqueta `endpoints_compatible` facilita usar el modelo a través de servidores que siguen ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Fichero | Tamaño | Mean KL | Mean Top-1 | English KL | English Top-1 | Korean KL | Korean Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 22,01 GB | 0,0299 | 93,2 % | 0,0320 | 92,6 % | 0,0278 | 93,9 % |

La card remite a BENCHMARKS.md para datos de otros publicadores, que no están incluidos en la información disponible.

## Requisitos de hardware

- **VRAM:** el fichero Q4_K_M ocupa 22,01 GB, por lo que requiere al menos ese espacio en memoria de vídeo (más overhead de contexto y runtime).
- **GPU de 24 GB:** cabe con contexto de 32K; para 32K de contexto puede necesitar offload de algunas capas a CPU según la card.
- **GPU de 32 GB:** admite hasta 128K de contexto según la card.
- **GPU recomendadas:** el autor verifica explícitamente los casos de 24 GB y 32 GB; no detalla modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- **Despliegue:** llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; la publicación es compatible con endpoints. No se documentan vLLM, Ollama ni TGI.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF (Q4_K_M) | 35,5B totales (A3B) | hasta 128K (32K en 24 GB) | Top-1 93,2 % frente al BF16; KL 0,0299 | MIT | Hugging Face, llama.cpp |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 35,5B totales (A3B) | no disponible | Referencia de la cuantización | no disponible | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo | 35,5B totales (A3B) | no disponible | Comparadas en BENCHMARKS.md (no incluido) | no disponible | Hugging Face |

No se dispone de datos en la información proporcionada sobre modelos de otros autores de tamaño y categoría comparables, por lo que no se incluye una comparativa cuantitativa frente a terceros.

## Limitaciones y advertencias

- **Idiomas:** solo inglés y coreano declarados; el rendimiento en castellano u otros idiomas no está verificado.
- **Fidelidad de la cuantización:** la coincidencia top-1 del 93,2 % implica que aproximadamente 6,8 % de las predicciones de siguiente token difieren del BF16, con mayor divergencia en inglés (92,6 %) que en coreano (93,9 %).
- **Sin datos de entrenamiento ni de alineación:** la card no documenta dataset, tokens de entrenamiento, ni si hubo RLHF o DPO, lo que impide conocer sesgos conocidos y riesgos de alucinación.
- **Contexto dependiente del hardware:** 32K en GPU de 24 GB con offload a CPU, 128K solo en 32 GB; el offload degrada la velocidad.
- **Licencia:** MIT para esta cuantización, con atribución de la familia de origen (NOTICE) y términos Apache 2.0 retenidos (APACHE_LICENSE); conviene revisar ambos ficheros antes de uso comercial.
- **Ecosistema:** solo se documenta llama.cpp; no hay instrucciones para motores alternativos.
- **Metadatos incompletos:** no se detallan arquitectura interna, parámetros activos confirmados ni soporte de tool calling o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-gguf/
- Página del modelo Ornith-1.5: https://ornith.ai/ornith_1_5.html
- BENCHMARKS.md (referenciado en la card): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
