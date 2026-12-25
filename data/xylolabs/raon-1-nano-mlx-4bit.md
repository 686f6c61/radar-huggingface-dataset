# Xylolabs/Raon-1-nano-MLX-4bit

## Resumen

Raon-1-nano MLX 4-bit es una cuantizacion a 4 bits del modelo KRAFTON/Raon-1-nano, convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware de Apple Silicon. La conversión la ha realizado Xylolabs, que retira el bloque MTP (multi-token prediction) del modelo original y mantiene los pesos en safetensors cuantizados a 4 bits con un tamaño de repositorio de 2,2 GB.

El modelo resuelve el problema de ejecutar un modelo conversacional bilingüe (coreano e inglés) en equipos Mac con memoria unificada limitada, a cambio de una pérdida de fidelidad respecto al modelo en BF16 que el autor cuantifica con métricas de divergencia KL y acuerdo top-1.

Es relevante ahora porque demuestra una metodología de cuantizacion documentada y verificable (tablas de KL y top-1 frente a BF16 en WikiText-2, chat y un conjunto held-out) publicada bajo licencia Apache 2.0, lo que permite auditarla y reutilizarla en producción. La ficha se centra en la cuantizacion; los datos del modelo base (tamaño total de parámetros, arquitectura exacta, longitud de contexto) no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada del modelo base KRAFTON/Raon-1-nano, sin bloque MTP; detalles exactos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repositorio figura sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX). Existe una variante oficial de Xylolabs en 8 bits: Xylolabs/Raon-1-nano-MLX-8bit |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados a 4 bits en formato MLX; repositorio de 2,2 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos (quantized) del modelo base KRAFTON/Raon-1-nano al framework MLX de Apple, realizada por Xylolabs. La conversión utiliza el archivo `raon_mlx_model.py` de KRAFTON y elimina el bloque MTP del modelo original, por lo que la arquitectura resultante es un transformer conversacional sin la cabeza de multi-token prediction. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en esta ficha; esos datos pertenecen al modelo base y no están incluidos en la información disponible.

La innovación técnica destacable es el propio proceso de cuantizacion: los pesos de BF16 se convierten a 4 bits y el autor publica métricas de fidelidad medias como divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat y held-out). Esta evaluación cuantitativa es poco habitual en cuantizaciones de modelos pequeños y permite decidir con datos si la pérdida de precisión es aceptable. El modelo tiene además modo de razonamiento activado por defecto mediante etiquetas think, que puede desactivarse con `enable_thinking: false` en la configuración de la plantilla de chat. Se desconoce si hubo fine-tuning posterior a la cuantizacion; la model card no lo indica.

## Capacidades

- Generacion de texto conversacional en coreano e inglés.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante configuración de plantilla de chat.
- Soporte de chat multi-turno mediante `mlx_lm.chat`.
- Compatible con la libreria `mlx-lm` y con el flag `--trust-remote-code`, necesario porque incluye código propio (`raon_mlx_model.py`).
- Ejecución local en Apple Silicon (GPU integrada) sin GPU dedicada.
- No se documentan capacidades de visión, audio, tool calling, agentes ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un portátil Apple Silicon sin GPU dedicada, lo que lo hace adecuado para privacidad de datos en aplicaciones de escritorio.
- Prototipado de chatbots bilingües coreano-inglés: al soportar ambos idiomas de forma nativa, sirve para pruebas de calidad de conversación antes de escalar a un modelo mayor.
- Generación de texto en pipelines de investigación sobre cuantizacion: el autor publica KL y top-1 frente a BF16, lo que permite usar el modelo como referencia para replicar su metodología en otros modelos pequeños.
- Evaluación de razonamiento con thinking mode en dispositivos locales: el modo de razonamiento activado por defecto es útil para tareas de cadena de pensamiento sin salir del equipo.
- Despliegue de baja latencia en entornos con memoria unificada reducida: con 2,18 GB de pesos, el modelo cabe en Macs con 8-16 GB de RAM, adecuado para procesamiento por lotes de textos cortos.
- Integración en agentes de desarrollo mediante la receta de inicio rápido: la model card incluye una instrucción para que un agente de codificación instale y ejecute el modelo, útil para validar herramientas de automatización con modelos pequeños.
- Base para comparaciones de cuantizacion a 4 y 8 bits: al existir ambas variantes, permite ejecutar experimentos controlados de pérdida de precisión en tareas reales.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantizacion frente al modelo en BF16 (divergencia KL y acuerdo top-1). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,18 GB | 0,011911 | 93,53 % | 0,025136 | 92,88 % | 0,010451 | 94,06 % |
| Xylolabs MLX 8-bit | 3,355587 GB | 0,001343 | 97,137 % | 0,001630 | 97,745 % | 0,001125 | 97,431 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2 GB de memoria unificada para los pesos en 4 bits, más overhead del runtime de MLX y caché KV; no disponible el detalle exacto por contexto.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3 y superiores); el modelo usa MLX, por lo que no está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 8 GB o superior; no hay información sobre GPUs dedicadas de consumo.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat` con `--trust-remote-code`); versiones probadas en la model card: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Licencia | Libreria | Idiomas |
|---|---|---:|---|---|---|
| Xylolabs/Raon-1-nano-MLX-4bit | 4 bits | 2,18 GB | Apache 2.0 | MLX | ko, en |
| Xylolabs/Raon-1-nano-MLX-8bit | 8 bits | 3,355587 GB | Apache 2.0 | MLX | ko, en |
| KRAFTON/Raon-1-nano (base, BF16) | BF16 | no disponible | Apache 2.0 (según modelo base) | Transformers | ko, en |

La comparativa se limita a las variantes documentadas del mismo modelo base; no hay en la información disponible modelos comparables de otros autores. Otras alternativas de modelos pequeños bilingües no disponibles.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce pérdida medible: acuerdo top-1 del 92,88-94,06 % frente a BF16, con divergencia KL de hasta 0,025 en el conjunto de chat. El 8 bits del mismo autor recupera hasta el 97,1-97,7 %.
- El modelo tiene modo de razonamiento activado por defecto, lo que aumenta la longitud de las respuestas y el consumo de tokens; puede desactivarse con `enable_thinking: false`.
- Solo soporta coreano e inglés; el rendimiento en español no está documentado.
- Requiere `--trust-remote-code` por incluir código propio (`raon_mlx_model.py`); implica revisar el código antes de ejecutar en entornos sensibles.
- Licencia Apache 2.0: permite uso comercial, pero incluye avisos y licencias de terceros en `NOTICE` y `LICENSES/` que deben conservarse.
- Los pesos se actualizaron el 2026-12-02; versiones anteriores del repositorio pueden diferir.
- Riesgo de alucinación propio de modelos pequeños: no se publican evaluaciones de veracidad ni de seguimiento de instrucciones.
- No se conoce la longitud de contexto máxima; puede ser un limitante en aplicaciones con documentos largos.
- No se documentan sesgos conocidos específicos, pero al entrenarse en coreano e inglés es probable un sesgo hacia esas culturas.
- El modelo se distribuye exclusivamente en formato MLX; no se han publicado versiones GGUF ni safetensors estándar de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 8 bits: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del conversor de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo del autor: archivo BENCHMARKS.md del repositorio (enlace relativo en la model card, sin URL absoluta disponible)
- Versiones recomendadas de dependencias: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.2
