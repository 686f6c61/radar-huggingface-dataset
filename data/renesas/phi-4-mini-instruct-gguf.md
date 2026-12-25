# Renesas/Phi-4-mini-instruct-GGUF

## Resumen

Repositorio de cuantización en formato GGUF del modelo Phi-4-mini-instruct de Microsoft, publicado por Renesas para ejecutar el modelo sobre la NPU NPX6 del System-on-Chip R-Car X5H. Se trata de una conversión directa de los pesos originales mediante `convert_hf_to_gguf.py` de llama.cpp, sin modificaciones adicionales, que sirve como artefacto de referencia para el SDK propietario NPX_Toolkit (una variante de llama.cpp con backend NPU).

El modelo base, Phi-4-mini-instruct, es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) orientado a generación de texto conversacional. Este repositorio no aporta pesos nuevos: su interés es que Renesas publica aquí el fichero exacto (FP16 GGUF) con el que se han medido los rendimientos en el R-Car X5H, junto con los hashes SHA-256 y los comandos de reproducción.

La relevancia es industrial y de borde: el repositorio documenta la ejecución de un LLM de 3,8B en una NPU embebida de 12 núcleos a 1066 MHz con 7,66 tok/s en FP16 y 11,1 tok/s en W8A8, con una divergencia KL frente a CPU FP32 de 0,00024 (FP16) y 0,03 (W8A8). La licencia MIT del modelo original permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: Phi-4-mini-instruct), formato de pesos GGUF para llama.cpp / NPX_Toolkit |
| Parametros totales | 3.836.021.856 (~3,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible en los metadatos del repositorio; los scripts de ejemplo del SDK usan `-c 4096` (4.096 tokens) |
| Tipos de cuantizacion | FP16 (fichero publicado `fp16/Phi-4-mini-instruct-F16.gguf`) y W8A8 (sin fichero: NPX_Toolkit la genera al cargar con `NPX_W8A8=1`) |
| Idiomas soportados | No disponible en los metadatos del repositorio (heredados del modelo base no documentados aquí) |
| Licencia | MIT (la del modelo base microsoft/Phi-4-mini-instruct) |
| Formato de pesos | GGUF (mmap, float16) |

## Arquitectura y entrenamiento

El modelo es un Phi-4-mini-instruct, un transformer denso de 3,8 mil millones de parámetros cuyo pipeline declarado es `text-generation` y con `endpoints_compatible` en los metadatos. Esta conversión de Renesas no introduce cambios de arquitectura: el GGUF se genera a partir de los pesos originales con `convert_hf_to_gguf.py` y el autor indica explícitamente que no se han efectuado otras alteraciones sobre el modelo. No se detalla en el repositorio el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a la model card de Microsoft, no a esta.

La capa técnica específica de este repositorio es la integración con la NPU: NPX_Toolkit añade un backend NPU a llama.cpp y expone las mismas herramientas (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`). Soporta atención flash (`-fa on`), reserva de memoria configurable (`NPX_MEMORY_MB`, con 18432 MB en los ejemplos) y un modo de cuantización en carga (`NPX_W8A8=1`) que genera W8A8 a partir del FP16. Los resultados se midieron en una instancia NPX6 de 12 núcleos a 1066 MHz con batch 1.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y el modelo base es una variante `-instruct`, orientada a seguir instrucciones en formato de chat.
- Integración con llama.cpp: admite `llama-cli`, `llama-server` (API compatible con OpenAI, marcado `endpoints_compatible`) y `llama-bench`.
- Ejecución en NPU: backend NPX para la NPU NPX6 del R-Car X5H, con comprobación de dispositivos mediante `./start-llama-cli.sh --list-devices`.
- Atención flash y contexto largo en placa: los ejemplos del SDK habilitan `-fa on` y `-c 4096`, y se han medido escenarios con 2048 tokens ya en caché.
- Cuantización al cargar: modo W8A8 opcional solo para NPX_Toolkit, sin fichero adicional en el repositorio.
- Tool calling y function calling: no documentado en la información disponible de este repositorio.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no documentado en la información disponible de este repositorio.

## Casos de uso

- Asistentes conversacionales en vehículo (cabin-like): el modelo puede ejecutarse localmente en la NPU del R-Car X5H sirviendo una API compatible con OpenAI mediante `llama-server`, por lo que un head unit con xOS podría atender turnos de diálogo sin salida a la nube. Los 7,66–11,1 tok/s son suficientes para respuestas breves en un contexto de voz a texto.
- Generación de texto en sistemas empotrados con NPU dedicada: con 3,8B de parámetros en FP16 y una instancia NPX6 de 12 núcleos, el modelo cabe en la memoria del SoC reservada con `NPX_MEMORY_MB=18432`, lo que permite prototipar funciones de texto (resúmenes, reescritura, extracción de campos) sin GPU.
- Ingeniería de evaluación de precisión en hardware asimétrico: el repositorio publica la divergencia KL frente a CPU FP32 (0,00024 en FP16 y 0,03 en W8A8) y el porcentaje de mismo top token (99,7% y 93,3%), lo que permite validar si una cuantización concreta es aceptable antes de desplegarla en producción.
- Reproducción de benchmarks en plataforma: los comandos de `llama-bench` publicados (pp512 y tg64, además del escenario con `-d 2048`) sirven como test de regresión al actualizar el SDK o el firmware de la NPU; con caché de 2048 tokens, las cifras caen a 332 tok/s de prefill y 5,19 tok/s de decodificación en FP16.
- Integración en pipelines llama.cpp existentes: al ser un GGUF estándar derivado de los pesos originales, el fichero FP16 puede ser cargado por herramientas de llama.cpp convencionales además de NPX_Toolkit, lo que permite contrastar el comportamiento entre CPU y NPU.
- Aplicaciones offline de baja concurrencia: con batch 1 y una única instancia de NPU, el modelo encaja en tareas de un solo usuario (redacción de borradores, clasificación de texto, resumen de documentos cortos) donde no se requiere throughput alto.
- Servicio de demostración en dispositivo: la API compatible con OpenAI habilita conectar el modelo a clientes existentes, útil para demos en ferias o entornos aislados sin conectividad.

## Benchmarks y rendimiento

Mediciones publicadas por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con el FP16 GGUF de este repositorio. `llama-bench` pp512 (prefill) y tg64 (decode). La divergencia KL se calcula con `llama-perplexity --kl-divergence` frente a CPU F32 (6 x 256 tokens).

| SDK y precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo top token |
|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5, FP16 | 7,66 | 441 | 0,00024 | 99,7% |
| NPX_Toolkit 1.0-rc5, W8A8 | 11,1 | 436 | 0,03 | 93,3% |
| FP16 con 2048 tokens en caché | 5,19 | 332 | no disponible | no disponible |
| W8A8 con 2048 tokens en caché | 6,56 | 330 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores miden rendimiento y fidelidad respecto a CPU FP32, no capacidades del modelo.

## Requisitos de hardware

- NPU de destino: una instancia NPX6 de la NPU del Renesas R-Car X5H (12 núcleos, 1066 MHz), con xOS v4.32 y el controlador de la NPU cargado; los ejemplos usan `NPX_MEMORY_MB=18432` (18,4 GB reservados).
- VRAM/RAM estimada para el FP16: el fichero F16 completo ocupa en torno a los 7,7 GB que referencia el tamaño del repo; no hay cifras de consumo exacto publicadas para otras cuantizaciones.
- GPU recomendadas: no disponible en la información del repositorio; el destino documentado es NPU, no GPU.
- Consumer GPU: no disponible. El autor no publica cifras para RTX u otras GPU de consumo, aunque al ser un GGUF estándar de 3,8B en FP16 podría ejecutarse con llama.cpp en hardware compatible, extremo que no está verificado en este repositorio.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas con login myRenesas) sobre llama.cpp; se incluyen `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`.
- Latencia y throughput medidos: véase la tabla de benchmarks (7,66 tok/s decode FP16; 11,1 tok/s W8A8; 441 y 436 tok/s de prefill respectivamente; con 2048 tokens en caché, 5,19 y 6,56 tok/s).
- Nota de acceso: el SDK no se distribuye en Hugging Face; requiere cuenta myRenesas y acceso al portal Gen5 R-Car X5x SW AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparativo |
|---|---|---|---|---|---|
| Renesas/Phi-4-mini-instruct-GGUF (este repo) | 3,836B | no disponible (ejemplos a 4096) | MIT | GGUF F16 público; SDK restringido a portal Renesas | 7,66 tok/s FP16 y 11,1 tok/s W8A8 en NPX6 de 12 núcleos |
| microsoft/Phi-4-mini-instruct (modelo base) | 3,836B | no disponible en esta ficha | MIT | Pesos originales en Hugging Face | Sin mediciones en NPX6; es el origen de la conversión |
| Otras cuantizaciones GGUF de Phi-4-mini | 3,836B | no disponible | MIT | Repositorios de terceros en GGUF | No disponible para NPX6; al ser conversiones del mismo modelo, la precisión de referencia es la misma |

## Limitaciones y advertencias

- Este repositorio no añade información sobre sesgos, idiomas ni límites de contexto del modelo base; para decisiones de producción hay que consultar la model card de microsoft/Phi-4-mini-instruct.
- Riesgo de alucinación: inherente al modelo base; no se publican evaluaciones de fidelidad factual en este repositorio.
- Throughput bajo: 7,66 tok/s en FP16 y 11,1 tok/s en W8A8 con batch 1 implican respuestas de varios segundos; con 2048 tokens en caché la decodificación cae a 5,19 y 6,56 tok/s. No es apto para escenarios de alta concurrencia en esta plataforma.
- Pérdida de precisión con W8A8: KL de 0,03 y 93,3% de mismo top token frente a 0,00024 y 99,7% en FP16; hay que validar por caso si la aceleración (de 7,66 a 11,1 tok/s) compensa la degradación.
- Licencia: MIT (permite uso comercial), pero la del modelo base prevalece; el SDK NPX_Toolkit se obtiene bajo registro en el portal de Renesas. No hay indicación en el repositorio sobre términos de redistribución del SDK.
- Dependencia de plataforma: la ejecución optimizada requiere el controlador de NPU y xOS v4.32 en R-Car X5H; los números publicados solo son válidos para NPX_Toolkit 1.0-rc5 en esa configuración.
- Fichero F16 único: no se ofrecen cuantizaciones alternativas precompiladas (Q4, Q8) en el repositorio; la W8A8 se genera al cargar y solo existe en NPX_Toolkit.
- Verificación obligatoria de integridad: el autor recomienda descargar en una revisión concreta (`3a6ba12bc9009cbadd7ab30bc5bcea566d8adc68`) y comprobar el SHA-256 `8c61a6508269df3163fbc7baf2771567f42abfd0727cb113aeefaab5e52b03d2` del GGUF y `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c` del SDK.
- Historial de uso mínimo: 158 descargas y 0 likes en el momento de redactar la ficha, con actualización el 2026-12-25, lo que refleja una adopción muy limitada y escasa validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Phi-4-mini-instruct-GGUF
- Modelo base (Microsoft): https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia MIT: https://opensource.org/license/mit
- Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (descarga del SDK NPX_Toolkit, requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Fichero FP16 GGUF: https://huggingface.co/Renesas/Phi-4-mini-instruct-GGUF/blob/main/fp16/Phi-4-mini-instruct-F16.gguf
