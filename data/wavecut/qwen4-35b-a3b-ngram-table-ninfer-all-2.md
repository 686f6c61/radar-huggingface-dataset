# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all

## Resumen

`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` es un artefacto auxiliar, no un modelo completo: contiene las tablas n-gram de la capa de embeddings por capa (PLE, *per-layer embedding*) de Qwen4-35B-A3B, empaquetadas en tres formatos de fila (BF16, Q8_0 e IQ4_NL) como artefactos v3 de NInfer para el fork NInfer-all. El autor es WaveCut, y el repositorio deriva de cuantizaciones previas de Qwen4-35B-A3B publicadas por `unsloth` e `ISTA-DASLab` (GSQ-RCO).

El problema que resuelve es concreto: cualquier conversión de Qwen4-35B-A3B a NInfer publicada sin su tabla n-gram necesita leer las filas desde uno de estos ficheros, porque la arquitectura del modelo emplea esas tablas como componente de inferencia. El motor lee 16 filas por token desde disco (`--ngram-residency disk`, valor por defecto) y nunca carga la tabla completa en VRAM, de modo que el tamaño de la tabla afecta solo a espacio en disco y a caché de páginas, no a memoria de GPU.

Es relevante ahora por su adopción: 248.995 descargas y actualizaciones recientes (24 de diciembre de 2026). No obstante, el artefacto solo funciona con NInfer-all, el fork `iamwavecut/ninfer-all`; el NInfer upstream no lo soporta. Se recomienda la tabla BF16 (38,15 GiB, filas originales bit a bit); Q8_0 (20,27 GiB) se desaconseja y IQ4_NL (10,73 GiB) no debe usarse nunca con los modelos GSQ-RCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas n-gram de la capa de embeddings por capa (PLE) de Qwen4-35B-A3B, en formato de artefacto NInfer v3 (no es un modelo de lenguaje en si) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el repositorio ocupa 74,2 GB) |
| Parametros activos | No disponible (la nomenclatura A3B del modelo base sugiere 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tablas en BF16 (38,15 GiB), Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefactos NInfer v3, libreria `ninfer`) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un componente de inferencia: las tablas n-gram asociadas a la capa de embeddings por capa (PLE) de Qwen4-35B-A3B. El motor NInfer lee de estas tablas 16 filas por token; con la residencia en disco por defecto no se cargan en memoria de GPU, y con `--ngram-residency ram` se precargan en RAM antes de aceptar peticiones, eliminando la espera de disco en el primer prompt. El repositorio ofrece tres granularidades de fila, con distinto equilibrio entre fidelidad y espacio.

Los modelos GSQ-RCO fueron cuantizados por sus autores contra la tabla BF16, y los propios autores advierten en la discusión 14 de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` de que Q8_0 puede degradar la salida y de que no recomiendan tablas de 4 bits bajo ninguna circunstancia. No se dispone de datos sobre el entrenamiento del modelo base (datos, número de tokens, RLHF/DPO) en la información proporcionada.

## Capacidades

- Suministro de las filas n-gram necesarias para ejecutar conversiones de Qwen4-35B-A3B en el motor NInfer-all.
- Tres formatos de tabla seleccionables según el espacio en disco disponible y la fidelidad requerida.
- Residencia configurable: lectura desde disco (16 filas por token) o precarga completa en RAM (38,15 GiB para BF16).
- Compatibilidad con el ecosistema de artefactos cuantizados de WaveCut para Qwen4-35B-A3B (QUASAR IQ2_S, GSQ-RCO Q3_K/Q4_K_S/IQ2_S/IQ3_S, NVFP4, Q8_0, UD-IQ1_S/UD-IQ4_XS/UD-Q4_K_M, MACaQ-R 3bit, Swift IQ3_XXS/IQ4_XS, variantes Uncensored/Abliterated).
- No se describen en la información disponible capacidades de generación de texto, razonamiento, código, tool calling, agentes o multilingüismo propias de este repositorio, ya que no es un modelo de lenguaje.

## Casos de uso

- Ejecución de Qwen4-35B-A3B cuantizado en NInfer-all: sin esta tabla, las conversiones publicadas sin ella no pueden leer sus filas n-gram; este repositorio cubre esa dependencia para 16 artefactos distintos.
- Despliegue en servidores con VRAM ajustada: gracias a la residencia en disco (16 filas por token), la tabla no consume memoria de GPU, lo que permite servir modelos de 3–4 bits en GPUs de gama media o consumer.
- Servidores con RAM abundante y latencia de primer token crítica: con `--ngram-residency ram` y la tabla BF16 se precarga en 38,15 GiB de RAM y se elimina la espera de disco del primer prompt.
- Evaluación de fidelidad frente a ahorro de disco: comparar BF16, Q8_0 e IQ4_NL permite medir el impacto de la cuantización de la tabla en la calidad de salida (el autor reporta que las diferencias medidas están en la sección "Measurements" de la model card, no reproducida aquí).
- Reproducción de resultados de los modelos GSQ-RCO: usar la tabla BF16 respeta la cuantización original contra la que los autores de GSQ-RCO calibraron sus modelos.
- Pipeline de CI/CD con contenedores: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite empaquetar el motor y montar la tabla como volumen, sin incluirla en la capa de la imagen.
- Uso en GPUs antiguas (Pascal y Volta): la variante de imagen con CUDA 12.9 facilita desplegar estos modelos en hardware heredado, donde las tablas en disco evitan limitaciones de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla n-gram no se carga en GPU con la residencia en disco por defecto (`--ngram-residency disk`), por lo que no suma VRAM; el resto de requisitos depende del artefacto cuantizado de Qwen4-35B-A3B que se use, no de este repositorio.
- RAM: 38,15 GiB para precargar la tabla BF16 con `--ngram-residency ram`; 20,27 GiB para Q8_0; 10,73 GiB para IQ4_NL.
- Disco: la tabla ocupa 38,15 GiB (BF16), 20,27 GiB (Q8_0) o 10,73 GiB (IQ4_NL); el repositorio completo suma 74,2 GB.
- GPU recomendadas: no disponibles en la información proporcionada; la imagen CUDA 12.9 para Pascal y Volta sugiere soporte de GPUs antiguas, y la imagen CUDA 13.4 para generaciones recientes.
- Despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`, binarios de GitHub Releases) o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`. No hay soporte en NInfer upstream ni se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor indica que con residencia en RAM el primer prompt no espera al disco, sin cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Tabla que nombra | Tamaño de tabla | Licencia | Disponibilidad |
|---|---|---|---|---|
| `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` (este) | BF16, Q8_0, IQ4_NL | 38,15 / 20,27 / 10,73 GiB | Apache 2.0 | Hugging Face, 248.995 descargas |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (modelo base cuantizado) | Depende de la conversión | No disponible | No disponible | Hugging Face |
| `unsloth/Qwen4-35B-A3B-GGUF` (modelo base cuantizado) | No disponible | No disponible | No disponible | Hugging Face |
| Conversiones de Qwen4-35B-A3B en NInfer-all (QUASAR IQ2_S, GSQ-RCO Q3_K/Q4_K_S/IQ2_S/IQ3_S, NVFP4, Q8_0, UD-IQ1_S/IQ4_XS/Q4_K_M, MACaQ-R 3bit, Swift IQ3_XXS/IQ4_XS) | BF16, Q8_0 o IQ4_NL según artefacto | Variable | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con NInfer-all (rama `master` de `iamwavecut/ninfer-all`) o con la imagen Docker indicada; el NInfer upstream no lo soporta.
- No es un modelo utilizable por sí solo: sin un artefacto de Qwen4-35B-A3B convertido a NInfer y sin NInfer-all, la tabla no tiene uso.
- El autor desaconseja Q8_0 salvo falta severa de disco y prohíbe IQ4_NL en los modelos GSQ-RCO; los autores de GSQ-RCO advierten que Q8_0 puede degradar la salida y no recomiendan tablas de 4 bits en ningún caso.
- El repositorio consume 74,2 GB en total, un coste significativo de disco.
- Sesgos, riesgo de alucinación y limitaciones de contexto o idioma del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 declarada en la model card y en las etiquetas de Hugging Face; no se detallan restricciones adicionales, aunque Qwen4-35B-A3B podría tener términos propios del modelo base no recogidos en la información disponible.
- Algunas variantes del ecosistema WaveCut son Uncensored o Abliterated, con implicaciones de seguridad para producción que conviene evaluar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación sobre las tablas n-gram: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html#the-n-gram-tables
- NInfer upstream: https://github.com/Neroued/ninfer
- Modelo base GSQ-RCO Q4_K_S en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Modelo base GSQ-RCO Q3_K en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Modelo base GSQ-RCO IQ2_S en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base GSQ-RCO IQ3_S en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base QUASAR IQ2_S en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Modelo base NVFP4 en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- Modelo base Q8_0 en NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Discusión 14 de GSQ-RCO sobre cuantización de tablas: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Imagen Docker NInfer-all: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta)
