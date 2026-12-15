# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantización en bloque de coma flotante (block floating point, bfloat4_b) de zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecución en las NPU Tensix de Tenstorrent (familia Wormhole y Blackhole). Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: la model card indica explícitamente que los pesos proceden del modelo base y que han sido reempaquetados y cuantizados para la pila de software tt-metal, ttnn y tt-forge.

El modelo base es un transformer MoE (etiqueta de arquitectura `glm4_moe_lite`) con atención MLA (multi-head latent attention), 47 capas decodificadoras y proyecciones MLP densas, enrutadas y compartidas. La cuantización reduce el tamaño empaquetado del repositorio a 17,764 GB frente a los 62,5 GB del repositorio completo, con una divergencia media de KL de 0,093059 respecto a BF16 medida sobre 16.288 posiciones de texto en inglés y coreano.

Es relevante porque demuestra un flujo de cuantización de 4 bits específico para aceleradores de Tenstorrent, un nicho poco cubierto frente a las cuantizaciones habituales para GPU NVIDIA o para llama.cpp. La licencia es MIT, heredada del modelo base, lo que permite uso comercial con las obligaciones de atribución correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (etiqueta `glm4_moe_lite`), 47 capas decodificadoras |
| Parametros totales | no disponible (el recuento de parametros del repo es no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, MLP densa, MLP enrutada y MLP compartida; resto en bf16/float32 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT (pesos); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors, empaquetados para Tensix en el directorio `bfp4/` |

## Arquitectura y entrenamiento

La arquitectura corresponde a `glm4_moe_lite`: un modelo de mezcla de expertos con atención MLA y 47 capas decodificadoras. La cuantización BFP4 de Xylolabs aplica bfloat4_b a las proyecciones MLA, a las MLP densas, a las MLP enrutadas y a las MLP compartidas, dejando el resto de tensores en bf16 o float32. El proceso de empaquetado requiere reordenar `q_b_proj` y `kv_a_proj_with_mqa` en cada capa: para cada cabeza de `q_b_proj` se conservan las primeras 192 filas y se permutan las últimas 64 en pares par/impar; para `kv_a_proj_with_mqa` se conservan las primeras 512 filas y se aplica la misma permutación a las últimas 64. La implementación debe alinear sus pares rotatorios con ese orden de empaquetado.

No hay información disponible sobre el entrenamiento del modelo base en la documentación proporcionada: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa. La única métrica de calidad publicada es la divergencia KL media frente a BF16 (0,093059) sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generación de texto en inglés y chino, con soporte de plantilla de chat.
- Razonamiento y matemáticas: capacidad esperable del modelo base, aunque no se documentan benchmarks en la información disponible.
- Generación de código: no documentada específicamente en la model card.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües limitadas a inglés y chino según la etiqueta de idiomas.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión y audio: no disponibles; el pipeline es `text-generation`.
- Ejecución en NPU Tensix mediante tt-metal, ttnn y tt-forge, con empaquetado previo obligatorio.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal del repositorio. Los pesos están empaquetados para ejecutarse en NPU Tensix (Wormhole y Blackhole) mediante tt-metal y ttnn, lo que permite servir el modelo en aceleradores de Tenstorrent sin conversión adicional una vez ejecutados `pack_tensix.py` y `verify_grid.py`.
- Inferencia de bajo consumo en servidores con NPU: la cuantización BFP4 reduce el peso empaquetado a 17,764 GB, lo que facilita cargar el modelo en memoria de NPU con menor huella que la versión BF16.
- Evaluación de la calidad de cuantización: la métrica de KL frente a BF16 (0,093059 sobre 16.288 posiciones) permite a investigadores comparar el impacto de BFP4 frente a otras cuantizaciones antes de adoptar el checkpoint en producción.
- Generación de texto en inglés y chino: el modelo mantiene la etiqueta de idiomas del base (en, zh) y puede usarse para tareas de redacción, resumen o traducción entre ambos idiomas, siempre que se valide la degradación introducida por la cuantización.
- Integración en pipelines con Transformers: la model card indica que el quickstart del decodificador requiere Transformers 5.22.2 o superior, por lo que el modelo puede cargarse en entornos Python estándar para pruebas y validación.
- Base para experimentos de cuantización en bloque: el repositorio incluye scripts de empaquetado y verificación, útiles como referencia para replicar el flujo BFP4 en otros modelos MoE.
- Prototipado de aplicaciones de chat: el modelo soporta plantilla de chat, lo que permite construir asistentes conversacionales en inglés o chino sobre la NPU, con la cautela de que no se documentan capacidades de tool calling ni de agentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) |
| Tamano empaquetado (bfp4/) | 17,764 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponibles; la model card indica que ningún directorio del repo tiene resultado principal en Blackhole todavía |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 62,5 GB y el directorio `bfp4/` empaquetado 17,764 GB, pero no se documenta la memoria de NPU necesaria en ejecución.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; no se documenta ejecución en GPU de consumo.
- Opciones de despliegue: tt-metal, ttnn y tt-forge; el quickstart usa Transformers 5.22.2 o superior para el decodificador, con empaquetado previo mediante `pack_tensix.py` y verificación con `verify_grid.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 (este) | no disponible | no disponible | KL 0,093059 frente a BF16; sin benchmarks de tareas | MIT | Hugging Face, orientado a NPU Tensix |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | referencia BF16 del checkpoint cuantizado | MIT | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | MIT | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo entrenado: la calidad depende del modelo base y de la pérdida introducida por BFP4 (KL media de 0,093059 frente a BF16).
- El proceso de empaquetado exige reordenar `q_b_proj` y `kv_a_proj_with_mqa` en las 47 capas; una implementación que no respete el orden de pares rotatorios producirá resultados incorrectos.
- No hay resultados publicados en Blackhole (TT-QuietBox 2); el rendimiento en esa plataforma no está validado.
- Idiomas limitados a inglés y chino; el resto de idiomas no está soportado oficialmente.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito, por lo que no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las cautelas habituales de un modelo de lenguaje generativo.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: los pesos son MIT (atribución y aviso de copyright), pero los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0, con obligaciones distintas.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face): https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4/blob/main/BENCHMARKS.md
