# tuhoiisa/Qwen4-35B-A3B-Unbound-UD-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-UD-GGUF es una suite de cuantizaciones GGUF de precision mixta generada por el usuario tuhoiisa (conocido como Unsloth Dynamic v3.1) a partir del modelo Qwen4-35B-A3B-Unbound, un fine-tuning sin censura de nokeepai sobre la arquitectura Qwen4-35B-A3B de Alibaba Cloud. El modelo es un Mixture of Experts (MoE) multimodal de 35B de parametros totales con 3B activos por token, disenado para tareas de razonamiento, codigo, agentes y vision.

La relevancia de este repositorio radica en que ofrece seis niveles de cuantizacion (desde UD-IQ3_XXS a UD-Q6_K_XL) construidos con perfiles de tension dinamicos de Unsloth v3.1 e importance matrix, permitiendo ejecutar un modelo MoE de 35B en GPUs de consumo con distintos presupuestos de VRAM. El repo incluye ademas el proyector de vision en BF16 (861 MiB) y pesos divididos en shards para el cuantizador de mayor calidad, cumpliendo el limite de 50 GB de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4-35B-A3B); parametros de pesos Hub: 56,376,690,560 |
| Parametros totales | 35B (etiqueta del modelo) |
| Parametros activos | 3B por token (etiqueta del modelo) |
| Longitud de contexto | no disponible (ejemplo de uso con --ctx-size 32768) |
| Tipos de cuantizacion | GGUF UD-IQ3_XXS, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (Unsloth Dynamic v3.1) |
| Idiomas soportados | Ingles (en), multilingue (etiqueta `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`), con proyector multimodal `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B de Alibaba Cloud, una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, orientada a tareas multimodales (pipeline `image-text-to-text`), razonamiento, programacion y agentes. La variante "Unbound" es un fine-tuning de nokeepai orientado a eliminar filtros de censura ("uncensored"), sobre el que tuhoiisa aplica la cuantizacion Unsloth Dynamic v3.1 con perfiles por tensor e importance matrix de `unsloth/Qwen4-35B-A3B-GGUF`.

No se dispone de detalles sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO, ya que la model card del repositorio cuantizado no los documenta. La innovacion tecnica destacable de este repo es la cuantizacion dinamica por capas con imatrix, que permite que las capas densas y compartidas conserven mayor precision (por ejemplo, `Q8_0` en el cuantizador UD-IQ4_NL) mientras el resto se comprime.

## Capacidades

- Generacion de texto conversacional con la etiqueta `conversational`.
- Razonamiento y modo de pensamiento (tag `reasoning`; la model card no explicita etiquetas think concretas).
- Generacion y asistencia de codigo (tag `coding`).
- Capacidades agenticas y de razonamiento multi-paso (tag `agentic`).
- Soporte multimodal image-text-to-text mediante el proyector `mmproj-Qwen4-35B-A3B-Unbound-BF16.gguf`.
- Soporte multilingue (etiqueta `multilingual`, aunque la model card lista `en` y `multilingual`).
- Compatibilidad con tool calling / function calling: inferida por el tag `agentic` y `--jinja`, no documentada de forma explicita.
- Compatibilidad con servidores: `llama.cpp` (`llama-server`), LM Studio, Ollama y Strata v0.2.35+.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse via `llama-server` con `--jinja` y `--ctx-size 32768` para codigo en un entorno sin dependencias de API externa; su tamano activo de 3B permite buena velocidad con cuantizaciones 4-bit.
- Generacion de codigo en pipelines de integracion: por su compatibilidad con `llama.cpp` y LM Studio se puede envolver en un endpoint compatible con la API de OpenAI (`endpoints_compatible`) para revisiones de codigo automatizadas.
- Agentes de automatizacion con herramientas: el tag `agentic` y el modo de razonamiento lo hacen adecuado para flujos multi-paso con llamadas a herramientas en entornos locales.
- Analisis de documentos e imagenes: el proyector multimodal BF16 permite pasar capturas de pantalla, diagramas o paginas escaneadas junto a texto para extraccion de informacion.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones UD-IQ3_XXS (26.76 GiB) e UD-IQ4_XS (29.84 GiB) permiten ejecutar el modelo en GPUs de 32 GB o en configuraciones CPU+GPU con `llama.cpp`.
- Generacion creativa sin filtros: la variante "Unbound" esta orientada a usos exploratorios sin las restricciones de rechazo propias de los modelos alineados, util para investigacion narrativa.
- Chat conversacional multilingue: aunque el foco es el ingles, la etiqueta `multilingual` habilita pruebas en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada por cuantizacion (de la model card): UD-IQ3_XXS 28.7 GB; UD-IQ4_XS 32.0 GB; UD-IQ4_NL 33.1 GB; UD-Q4_K_XL 36.2 GB; UD-Q5_K_XL 43.2 GB; UD-Q6_K_XL 52.2 GB (3 shards). El proyector de vision anade 903 MB.
- GPU recomendadas: no especificadas por el autor; por tamano de pesos encajan en A100 80 GB, H100 80 GB, A6000 48 GB (para Q4-Q5) y configuraciones de doble GPU consumer.
- Cabe en GPU consumer: los cuantizadores UD-IQ3_XXS e UD-IQ4_XS podrian ir en RTX 4090 de 24 GB con offload parcial; no caben completos en una unica RTX 4090 sin tecnicas de split.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama y Strata v0.2.35+; el repo es compatible con endpoints compatibles.
- Latencia y throughput: no disponibles; al tratarse de un MoE con 3B activos es esperable un rendimiento superior a un denso de 35B, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-UD-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (pesos originales) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (base upstream) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (quant GGUF alternativa) |

Comparativa basada en los repositorios referenciados en la model card. No se dispone de datos de rendimiento publicados para establecer comparaciones numericas.

## Limitaciones y advertencias

- Se desconoce el impacto de la variante "Unbound": la eliminacion de filtros de censura puede producir contenido sensible o inapropiado en produccion.
- No hay benchmarks publicados ni evaluaciones de calidad de las cuantizaciones vs. el modelo original.
- La model card no documenta datos de sesgo, alucinacion ni comportamiento en idiomas distintos del ingles.
- El cuantizador UD-Q6_K_XL esta dividido en tres shards; requiere descargar la carpeta completa y apuntar `llama-server` al shard `00001`.
- El repo usa 226.4 GB en total; el almacenamiento local necesario para descargar todos los cuantizadores es elevado.
- La licencia Apache 2.0 obliga a preservar `LICENSE` y `NOTICE` sin modificar (seccion 4(d)); no se describe restriccion comercial adicional.
- El merge con el proyector multimodal requiere `--mmproj`; sin el la ejecucion es solo texto.
- Uso en produccion: no se comparten metricas de latencia ni pruebas de robustez, por lo que conviene validar en el entorno objetivo.

## Enlaces

- Repositorio: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Unbound-UD-GGUF
- Modelo base "Unbound": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Arquitectura base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
