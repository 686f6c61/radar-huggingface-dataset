# paulccg/Loyal-Puli-1.5-30B-GGUF

## Resumen

Loyal-Puli-1.5-30B-GGUF es una conversión independiente a formato GGUF del modelo Loyal-Puli-1.5-30B, desarrollado por LoyalAI y cuantizado por el usuario paulccg para su ejecución en llama.cpp sobre CPU. Se trata de un modelo de lenguaje de arquitectura transformer con 52 capas y 27.854.794.240 parámetros, orientado a generación de texto conversacional y razonamiento local. La conversión restaura las proyecciones empaquetadas del modelo original y las cuantiza a una mezcla Q4_K_M, distribuida en un único archivo de 19,25 GB dentro de un repositorio de 19,2 GB.

El modelo resulta relevante por su orientación explícita a la inferencia local en CPU y entornos sin GPU, con planes de memoria ajustados (18,13 GiB para este archivo a 2K de contexto con caché F16) y soporte de `reasoning_effort` configurable en el lanzador. La licencia es restrictiva (`no-anthropic-license-v1.0`, con enlace a LICENSE-NAL.txt y a una política de uso USAGE_POLICY.md), lo que condiciona su uso comercial.

La ficha se basa en la información de la model card y los metadatos del Hub; no se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (modelo de texto), con proyecciones empaquetadas restauradas en la conversión |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.048 tokens en la configuración por defecto del lanzador; se mencionan pruebas con 4K y comparativas a 32K, sin contexto máximo declarado |
| Tipos de cuantización | Q4_K_M mixto (19,25 GB); el modelo base ofrece TQ1_G (7,60 GB, requiere llama.cpp parcheado) |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other" con política de uso adicional) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base Loyal-Puli-1.5-30B es un modelo de texto de 52 capas con 27,85 mil millones de parámetros y proyecciones empaquetadas. La conversión GGUF restaura esas proyecciones empaquetadas y las cuantiza a Q4_K_M mixto para que el modelo funcione en llama.cpp estándar (probado con la build b13638). No se detalla si la arquitectura es densa o MoE, ni se describen innovaciones como decodificación especulativa o atención lineal.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni el procedimiento de alineación. La model card menciona un parámetro `reasoning_effort` con valores como "low", lo que sugiere algún mecanismo de razonamiento configurable en tiempo de inferencia, pero no se documenta su origen en el entrenamiento.

## Capacidades

- Generación de texto conversacional en un chat template específico de Puli 1.5 (distinto del template de la primera versión Puli).
- Razonamiento configurable mediante el parámetro `reasoning_effort` (el lanzador usa por defecto "low"); se menciona `--think low` en el runner compacto.
- Modo de razonamiento activado por etiquetas think internas del modelo (posiblemente).
- Soporte de contexto conversacional de al menos 2.048 tokens en la configuración por defecto; se realizaron pruebas con ventanas de 4K y comparativas a 32K.
- Inferencia local en CPU con llama.cpp (AVX2 y FMA en Linux) y en GPU mediante offload parcial con Vulkan.
- No se documenta tool calling, function calling ni capacidades de agentes.
- No se documenta visión, audio ni capacidades multimodales.
- Idiomas soportados: no disponible.

## Casos de uso

- **Chat local en CPU sin GPU**: la conversión está pensada para ejecutarse en llama.cpp con 18,13 GiB de RAM planificados a 2K de contexto y caché F16; adecuada para equipos con 24 GB de RAM y sin acelerador gráfico.
- **API local de Chat Completions**: el servidor Linux CPU del autor expone solicitudes de chat por texto en `127.0.0.1`; se probó una petición directa, streaming y un seguimiento con historial, lo que permite integrarlo en aplicaciones locales como sustituto de una API en la nube.
- **Evaluación y comparación de cuantizaciones**: los artefactos incluyen SHA256SUMS, `run.sh` y herramientas de identificación de archivo por tamaño y primeros 64 KiB, útiles para investigación sobre calidad de cuantización Q4_K_M frente a TQ1_G en un modelo de 27,85B.
- **Prototipado conversacional offline**: el lanzador fija cuatro hilos, contexto de 2.048 tokens y `reasoning_effort` bajo; sirve para probar respuestas cortas en entornos aislados (se documentan ocho prompts cortos en un lote CPU, con 7 aciertos de 8).
- **Despliegue híbrido CPU/GPU en hardware modesto**: con 11 GiB de VRAM utilizable, 13 GiB de RAM y caché F16, las pruebas Vulkan permiten `-ngl 36` para este archivo; útil para equipos con GPU consumer y poca VRAM.
- **Investigación sobre modelos con licencia restrictiva**: al estar bajo `no-anthropic-license-v1.0` con política de uso separada, encaja en estudios de cumplimiento y en análisis comparativos de licencias de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta un lote CPU de ocho prompts cortos con decodificación greedy, dos hilos, prefijo compartido y respuestas directas: las ocho respuestas terminaron en 16 tokens o menos y siete coincidieron con el objetivo (falló copiar `K7Q9`). No se evaluaron conversaciones largas, uso de herramientas ni el resto de capacidades.

En cuanto a tiempos, el modelo TQ1_G de 7,60 GB (con llama.cpp parcheado) alcanzó una mediana de 104 segundos por respuesta corta con cuatro hilos CPU; con `--think low` y una entrada de 512 tokens, agotó los 96 tokens de salida permitidos sin devolver los tres códigos solicitados. Para la conversión Q4_K_M no se han medido velocidades en GPU.

## Requisitos de hardware

- **VRAM/RAM estimada**: llama.cpp planifica 18,13 GiB para este Q4_K_M a 2K con caché F16 (frente a 15,97 GiB para el Q4 de Loyal). Hay que reservar margen para runtime y sistema operativo.
- **GPU recomendadas**: no se especifican modelos concretos; con 11 GiB de VRAM utilizable y 13 GiB de RAM, el test Vulkan permitió `-ngl 36` en este archivo y `-ngl 39` en el Q4 de Loyal.
- **Consumer GPU**: no cabe completo en GPUs consumer típicas; solo es viable con offload parcial documentado para un perfil de 11 GiB de VRAM más 13 GiB de RAM. Los datos son estimaciones de asignación, no velocidades medidas.
- **Despliegue**: llama.cpp build b13638 (llama-cli y servidor CPU propietario del autor); la variante TQ1_G requiere un llama.cpp parcheado incluido en un kit Linux de 9,8 MB. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no medidos para este GGUF; como referencia del autor, 104 s de mediana por respuesta corta en CPU de cuatro hilos con el TQ1_G.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño de archivo |
|---|---|---|---|---|---|
| paulccg/Loyal-Puli-1.5-30B-GGUF | 27,85B | 2K por defecto (pruebas a 4K/32K) | GGUF Q4_K_M | no-anthropic-license-v1.0 | 19,25 GB |
| LoyalAI/Loyal-Puli-1.5-30B-GGUF | no disponible | no disponible | GGUF Q4_K_M / TQ1_G | no disponible | 16,94 GB (Q4) / 7,60 GB (TQ1_G) |
| paulccg/Loyal-Puli-30B-GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

La diferencia clave entre la conversión de paulccg y la publicación de LoyalAI es el tamaño del archivo Q4_K_M (19,25 GB frente a 16,94 GB) y el plan de memoria a 2K (18,13 GiB frente a 15,97 GiB), además de que la versión de LoyalAI requiere offload distinto (`-ngl 39` frente a `-ngl 36` en el mismo perfil). El modelo de la generación anterior, Loyal-Puli-30B-GGUF, usa un chat template distinto. No se dispone de parámetros ni licencia de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- **Licencia restrictiva**: `no-anthropic-license-v1.0` con política de uso separada (USAGE_POLICY.md); el uso comercial puede estar condicionado, conviene revisar ambos documentos antes de producción.
- **Homónimos de archivo**: existen dos archivos llamados `Loyal-Puli-1.5-30B-Q4_K_M.gguf` (este de 19,25 GB y el de Loyal de 16,94 GB); la model card advierte de no mezclarlos entre carpetas y de verificar tamaño, primeros 64 KiB y checksum completo.
- **Riesgo de alucinación**: en las pruebas cortas falló una instrucción de copia literal (`K7Q9`), lo que indica posibles errores en tareas de copia exacta.
- **Razonamiento en modo "low"**: con `--think low` y una entrada de 512 tokens, el modelo consumió los 96 tokens de salida permitidos sin devolver los códigos pedidos.
- **Contexto**: la configuración por defecto es de 2.048 tokens; no se declara una longitud máxima oficial, y las pruebas a 4K/32K son del autor, no evaluaciones formales.
- **Idiomas**: no se documentan idiomas soportados.
- **Rendimiento**: no se han medido velocidades en GPU y la latencia CPU documentada (104 s por respuesta corta en TQ1_G) es elevada.
- **Madurez**: la evaluación se limita a ocho prompts cortos; no hay pruebas de conversaciones largas, uso de herramientas ni integración en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Cuantización de LoyalAI: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Primera versión Puli: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE-NAL.txt
- Identificador de archivos: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/
- Planificador de memoria: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/#layout=gguf&ram=24&reserve=3&ctx=2048&kv=f16
- Comparativa GPU a 32K: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/split/#model=which-15
- Repositorio which-gguf: https://github.com/paul-cch/which-gguf
- Runner CPU 0.3.1: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/puli-cpu
- Notebook CPU: https://colab.research.google.com/github/paul-cch/which-gguf/blob/puli-cpu-v0.3.1/puli-cpu/quickstart-1.5.ipynb
- Kit ternary TQ1_G: https://github.com/paul-cch/which-gguf/tree/puli-tq1g-v1.0.0/tools/puli/ternary
- Servidor API local: https://github.com/paul-cch/which-gguf/tree/puli-api-v0.2.0/tools/puli/server
- Resultados de la API: https://github.com/paul-cch/which-gguf/blob/puli-api-v0.2.0/data/puli-api-v0.2.0.json
- Resultados del lote de inferencia: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF/blob/main/inference-batch.json
- llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Loyal: https://loyal.ai
