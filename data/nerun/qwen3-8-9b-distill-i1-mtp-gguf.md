# nerun/Qwen3.8-9B-Distill-i1-MTP-GGUF

## Resumen

Qwen3.8-9B-Distill-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF (con matriz de importancia, imatrix) del modelo empero-ai/Qwen3.8-9B-Distill, publicado por el usuario nerun. El modelo base es un transformer de aproximadamente 9.000 millones de parámetros desarrollado por Empero, con capacidades declaradas de visión, razonamiento, código, uso de herramientas y modo agéntico. La particularidad de este repositorio es que cada archivo GGUF incorpora ya embebido el bloque MTP (multi-token prediction) en `blk.32.nextn.*`, lo que permite decodificación especulativa en un único archivo sin necesidad de cargar un modelo borrador aparte.

El repositorio ofrece 16 cuantizaciones que van desde IQ2_XS (3,4 GiB) hasta BF16 (17,1 GiB), además de dos proyectores multimodales (mmproj en q8_0 y f16) para habilitar la entrada de imágenes con `--mmproj`. Según el autor, el MTP aporta alrededor de un 42 % de mejora en velocidad de generación (52,29 t/s frente a 36,82 t/s) medido sobre una AMD Radeon RX 6600M de 8 GB. Requiere llama.cpp b12343 o superior con soporte de `--spec-type draft-mtp`, y está orientado a despliegues locales en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura compartida con Qwen3.5-9B-Unloop, según el autor); incluye bloque MTP embebido |
| Parametros totales | ~9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, Q8_0, BF16; mmproj en q8_0 y f16 |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 9B parámetros. El autor indica que comparte arquitectura con Qwen3.5-9B-Unloop, y la presencia de tensores `blk.0.ssm_beta.weight` en la advertencia de versiones antiguas de llama.cpp sugiere componentes de tipo state-space (SSM) o híbridos en la arquitectura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este repositorio es la incorporación de un bloque MTP (multi-token prediction) embebido en cada archivo GGUF, transplantado desde srmiles/Qwen3.8-9B-Distill-MTP-GGUF mediante un script de conversión. Esto permite usar el propio archivo como modelo principal y como borrador para decodificación especulativa (`--spec-type draft-mtp`), sin necesidad de un segundo modelo. Las cuantizaciones se generaron con `llama-imatrix` usando el texto de calibración de bartowski1182 y `llama-quantize --imatrix`, con llama.cpp b12503. Algunas cuantizaciones fueron descartadas (IQ1_S, IQ1_M, IQ2_XXS por degradación excesiva; Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1 por estar igualadas o superadas por cuantizaciones más pequeñas) según pruebas de divergencia KL sobre Qwen3.5-9B-Unloop.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think, según los tags del repositorio).
- Generación de código y uso de herramientas (tool calling / function calling), según los tags `code` y `tool-use`.
- Flujos agénticos y razonamiento multi-paso (tag `agentic`).
- Capacidades multimodales de visión mediante los proyectores mmproj (q8_0 o f16) cargados con `--mmproj`.
- Decodificación especulativa integrada mediante el bloque MTP embebido.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse en una GPU consumer con cuantizaciones Q4_K_M (5,5 GiB) o IQ4_XS (5,1 GiB), ofreciendo generación de código y tool calling sin depender de la nube.
- Agentes autónomos multi-paso: el soporte de tool calling y razonamiento multi-paso permite construir pipelines de agentes que invocan funciones externas y encadenan decisiones.
- Análisis de imágenes en local: cargando el mmproj q8_0 (595 MiB) junto a cualquier cuantización, se habilita entrada visual para tareas como descripción de capturas o extracción de información de documentos escaneados.
- Chat conversacional de bajo coste: las cuantizaciones IQ2/IQ3 (3,4–4,9 GiB) permiten desplegar un asistente conversacional en GPUs de 4–6 GB de VRAM.
- Aceleración de inferencia en hardware modesto: el MTP embebido aporta ~42 % más velocidad de generación en una RX 6600M de 8 GB, útil para entornos con presupuesto de cómputo limitado.
- Prototipado e investigación: la disponibilidad de 16 niveles de cuantización y dos proyectores permite estudiar el equilibrio entre calidad y tamaño sin reentrenar.
- Despliegue en servidor con llama-server: la configuración documentada (`-ngl auto -c 0 -fit on -fitc 32768 -fa on -ctk q8_0 -ctv q8_0`) facilita servir el modelo con contexto de 32.768 tokens y caché KV cuantizada.

## Benchmarks y rendimiento

El autor advierte explícitamente de que se midan los benchmarks en la propia máquina antes de confiar en los números. Los únicos datos publicados son de velocidad de generación, medidos con IQ4_XS, `--spec-draft-n-max 2`, sobre una AMD Radeon RX 6600M (Navi 23, 8 GB), CPU AMD Ryzen 5 5000 series, 32 GB DDR4-3200, Debian GNU/Linux Forky/testing y llama.cpp b12503:

| Configuracion | Generacion (t/s) |
|---|---|
| Sin MTP (baseline) | 36,82 |
| `--spec-draft-n-max 2` | 52,29 |

Mejora de aproximadamente +42 % en velocidad de generación frente al mismo modelo sin MTP. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,4 GiB (IQ2_XS) y ~17,1 GiB (BF16) para los pesos; añadir ~595 MiB (mmproj q8_0) o ~876 MiB (mmproj f16) si se usa visión, más la caché KV (configurable con `-ctk q8_0 -ctv q8_0`).
- GPU recomendadas: no se especifican oficialmente; el autor midió con una AMD Radeon RX 6600M de 8 GB. Por tamaño de pesos, cuantizaciones Q4_K_M (5,5 GiB) caben en GPUs de 8 GB; IQ2/IQ3 caben en GPUs de 4–6 GB; Q8_0 y BF16 requieren GPUs de 12–24 GB.
- Cabe en GPU consumer: sí, en cuantizaciones IQ2 a Q6_K (3,4–7,1 GiB) en GPUs de 8 GB o superiores; Q8_0 y BF16 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp (llama-server), con soporte obligatorio de MTP (`--spec-type draft-mtp`) y versión b12343 o superior (llama v1.0.0 o superior). No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: 52,29 t/s con MTP y 36,82 t/s sin MTP en RX 6600M con IQ4_XS; el resto de configuraciones no están medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-i1-MTP-GGUF (este) | ~9B | no disponible | 52,29 t/s con MTP en RX 6600M (IQ4_XS) | apache-2.0 | GGUF en HF |
| empero-ai/Qwen3.8-9B-Distill (base) | ~9B | no disponible | no disponible | apache-2.0 | Pesos Transformers en HF |
| srmiles/Qwen3.8-9B-Distill-MTP-GGUF | ~9B | no disponible | no disponible | no disponible | GGUF en HF |
| Qwen3.5-9B-Unloop-i1-MTP-GGUF (nerun) | ~9B | no disponible | no disponible | no disponible | GGUF en HF |

Los tres modelos comparables pertenecen al mismo linaje (Qwen3.8-9B-Distill o su arquitectura compartida Qwen3.5-9B-Unloop) y no se dispone de datos de rendimiento ni de contexto para establecer una comparación de calidad.

## Limitaciones y advertencias

- Requiere llama.cpp b12343 o superior (llama v1.0.0 o superior) con soporte de MTP (`--spec-type draft-mtp`); versiones anteriores fallan al cargar con un error de tensor ausente (`blk.0.ssm_beta.weight`).
- El bloque MTP ya está embebido: no debe pasarse el archivo de nuevo con `--model-draft`.
- Los archivos Q8_0 y BF16 no llevan el prefijo `.i1` en el nombre (`Qwen3.8-9B-Distill-MTP-Q8_0.gguf` y `Qwen3.8-9B-Distill-MTP-BF16.gguf`).
- Los benchmarks de velocidad proceden de una única configuración de hardware (RX 6600M, IQ4_XS, `--spec-draft-n-max 2`); el autor advierte de que otros quants y hardware pueden comportarse de forma distinta.
- No se han publicado datos de sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- Las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS fueron retiradas por degradación excesiva; otras fueron descartadas por estar igualadas o superadas por cuantizaciones más pequeñas.
- La licencia apache-2.0 del repositorio se hereda del modelo base empero-ai/Qwen3.8-9B-Distill; conviene verificar los términos del modelo base antes de uso comercial.
- El tamaño del repositorio es de 147,7 GB, lo que implica descargar solo el archivo GGUF y el mmproj necesarios, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Qwen3.8-9B-Distill-i1-MTP-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- MTP head de origen: https://huggingface.co/srmiles/Qwen3.8-9B-Distill-MTP-GGUF
- Informe de divergencia KL (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe de divergencia KL (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
- Script de cuantización imatrix: https://github.com/nerun/imatrix-gguf-quantizer
- Script de transplante MTP: https://gist.github.com/nerun/6a3d7333815f60f1ae3c26e235136f2e
- README de a4lg (MTP-ONLY-GGUF): https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Texto de calibración: https://gist.githubusercontent.com/bartowski1182/eb213dccb3571f863da82e99418f81e8/raw/calibration_datav3.txt
- Web de Empero: https://empero.org
