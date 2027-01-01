# pinkpink96/Agnes-3.1-Flash-GGUF

## Resumen

Agnes-3.1-Flash-GGUF es la conversión a formato GGUF del modelo multimodal Agnes-3.1-Flash, publicado por el usuario pinkpink96 a partir del checkpoint original de Agnes AI. Se trata de una arquitectura de tipo mixture-of-experts (identificada en la documentación como `qwen4exp`) con 62.317.117.184 parámetros totales, capaz de procesar texto e imágenes (pipeline image-text-to-text) y pensada para ejecutarse con llama.cpp. El paquete distribuye dos niveles de cuantización —Q4_K_M (27,4 GB para el primer shard) e IQ3_XXS (19,7 GB)—, tres variantes del codificador de imágenes (`mmproj`) y dos versiones del bloque MTP como modelo borrador para decodificación especulativa.

Su relevancia práctica radica en que permite ejecutar un modelo MoE multimodal de más de 62.000 millones de parámetros en hardware de consumo, gracias a la cuantización con matriz de importancia (imatrix) y a la decodificación especulativa mediante su propio bloque MTP. El autor reporta que Q4_K_M conserva una fidelidad muy alta respecto al checkpoint BF16 (divergencia KL de 0,023 y perplejidad de 2,585 frente a 2,574, un +0,5 %), y que IQ3_XXS mantiene una divergencia KL de 0,060. La licencia Apache 2.0 facilita el uso comercial, y los idiomas declarados son inglés y chino, aunque se han verificado respuestas en alemán.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (tipo `qwen4exp`, 48 capas; build basada en Qwen4-35B-A3B) + codificador de imágenes multimodal + bloque MTP para decodificación especulativa |
| Parámetros totales | 62.317.117.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo y en las pruebas reportadas) |
| Tipos de cuantización | Q4_K_M, IQ3_XXS (modelo); BF16, F16, Q8_0 (codificador de imágenes); Q4_K, Q8_0 (bloque MTP); IQ4_NL (tabla de n-gramas) |
| Idiomas soportados | Inglés (en) y chino (zh) declarados; verificado también alemán en pruebas del autor |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard: `00001-of-00002` y `00002-of-00002`) |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo original: no hay información sobre número de tokens, composición del dataset ni uso de RLHF o DPO, por lo que esos datos se consideran no disponibles. Lo que sí se detalla es la estructura de conversión a GGUF. llama.cpp no reconoce los nombres de clase de Agnes-3.1-Flash, de modo que durante la conversión los nombres de `config.json` se sustituyeron por los de Qwen4; las capas se construyen como las de Qwen4-35B-A3B pero con 48 capas en lugar de 40. Los pesos, el tokenizador y la plantilla de chat son los de Agnes-3.1-Flash. El bloque del modelo se complementa con una tabla de n-gramas almacenada en el segundo shard (codificada en IQ4_NL), que ocupa 11,5 GB y es idéntica en ambas cuantizaciones.

La innovación destacable del paquete es la integración de un bloque MTP (multi-token prediction) como modelo borrador independiente para decodificación especulativa: los archivos `mtp-*` proponen los siguientes tokens y el modelo principal los verifica. La cuantización se realizó con llama.cpp (`convert_hf_to_gguf.py` con las opciones `--no-mtp` y `--no-ple`, seguido de `llama-quantize` con imatrix y un archivo de tipos de tensor por tensor), en el commit `7258196bf` (2026-12-05) y a partir de la revisión `1dee682a` del checkpoint.

## Capacidades

- Generación de texto generativa y conversacional en inglés y chino (verificado también en alemán).
- Comprensión de imágenes: lectura de facturas, gráficos de barras, carteles en chino, detección de una palabra clave en una página completa de texto y distinción de formas coloreadas y de pares de imágenes, con cualquiera de los tres archivos `mmproj`.
- Generación de código funcional, verificado durante las pruebas del autor.
- Tool calling / function calling: el autor confirma que el modelo llamó a una herramienta en sus comprobaciones.
- Razonamiento sobre documentos largos: localizó un detalle en un documento de 7.000 tokens.
- Decodificación especulativa con el bloque MTP propio (`--spec-type draft-mtp`), compatible con el modo multimodal.
- No se documenta: modo thinking, soporte de audio, capacidades de agentes multi-paso, ni mecanismos de visión más allá del codificador de imágenes.

## Casos de uso

- **Procesamiento de documentos con imágenes en local**: a partir de `mmproj`, el modelo puede extraer datos de facturas, gráficos o carteles en inglés y chino en un flujo de trabajo ejecutable en una sola GPU. Es adecuado porque el autor verificó la lectura de facturas y gráficos de barras tanto en Q4_K_M como en IQ3_XXS.
- **Análisis de documentos extensos**: con 32.768 tokens de contexto y capacidad demostrada para localizar información en documentos de 7.000 tokens, sirve para preguntas y respuestas sobre manuales técnicos, contratos o documentación de código.
- **Asistente de programación autohospedado**: la generación de código verificada y el soporte de tool calling permiten integrarlo en chats o editores que invoquen funciones.
- **Atención al cliente multilingüe**: al responder en inglés, chino y alemán, cubre conversaciones bilingües en entornos de bajo presupuesto, con cuantización IQ3_XXS (unos 31 GB totales con el segundo shard) si el hardware es limitado.
- **Asistentes con imágenes en el borde**: los `mmproj` de 614 MB a 903 MB permiten añadir visión a un despliegue textual existente sin duplicar el coste del modelo principal.
- **Aceleración de inferencia con decodificación especulativa**: el bloque MTP se puede empaquetar como borrador en entornos donde la memoria de vídeo es amplia y llama.cpp está optimizado, aunque en la GPU probada (16 GB) no aportó mejoras.
- **Aprendizaje y transporte de modelos MoE**: la distribución multishard con SHA-256 permite verificar la integridad en entornos de servidor y copiar el segundo shard entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización sobre ocho pasajes de 2.048 tokens (documentación técnica en inglés y chino, y código), puntuando la segunda mitad de cada pasaje (unos 8.000 tokens en total):

| Cuantización | Divergencia KL | Perplejidad | Token más probable coincidente |
|---|---:|---:|---:|
| BF16 | — | 2,574 | — |
| Q4_K_M | 0,023 | 2,585 (+0,5 %) | 95,2 % |
| IQ3_XXS | 0,060 | 2,636 (+2,4 %) | 93,0 % |

Además, se reportan velocidades en tokens por segundo con llama.cpp (Vulkan, Radeon RX 9060 XT de 16 GB, Ryzen 9 5950X, 32 GB de RAM, tres peticiones de 320 tokens, temperatura 0, contexto de 32.768):

| Cuantización | Sin borrador | MTP Q4_K | MTP Q8_0 |
|---|---:|---:|---:|
| Q4_K_M | 28 / 28 / 28 | 29 / 29 / 27 | no medido |
| IQ3_XXS | 38 / 38 / 38 | 37 / 34 / 32 | 37 / 31 / 31 |

La tasa de aceptación de tokens propuestos por el borrador se sitúa entre el 24 % y el 38 %.

## Requisitos de hardware

- **VRAM estimada**: unos 39 GB para Q4_K_M completo (27,4 + 11,5 GB) y unos 31,2 GB para IQ3_XXS (19,7 + 11,5 GB), sin contar el `mmproj` (0,6–0,9 GB) ni la caché KV de 32.768 tokens.
- **GPU recomendadas**: cualquier GPU con 24 GB o menos puede mover solo una parte de los tensores a VRAM; para carga completa se necesitan configuraciones de 40–48 GB o superiores (A100 80 GB, H100, dos RTX 4090). No hay datos sobre rendimiento en hardware profesional.
- **Compatibilidad con GPU de consumo**: el autor lo ejecutó en una Radeon RX 9060 XT de 16 GB con `llama.cpp` (Vulkan); el modelo no cabe entero, por lo que depende de memoria del sistema. En la RX 9060 XT la decodificación especulativa no aportó mejora (28 vs 27–29 t/s en Q4_K_M; 38 vs 31–37 t/s en IQ3_XXS).
- **Despliegue**: exclusivamente vía `llama.cpp` con los builds recientes que soporten la arquitectura `qwen4exp` y el tipo de borrador `draft-mtp`. No se documentan despliegues en vLLM, Ollama o TGI. Es necesaria una versión con licencia Apache 2.0 para el contenedor del autor; el código de llama.cpp del commit `7258196bf` (2026-12-05) es la referencia.
- **Latencia y throughput**: ver la tabla del autor (28–38 t/s en su tarjeta). No hay datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Agnes-3.1-Flash-GGUF (esta ficha) | 62,3 B totales (MoE) | 32.768 tokens (en ejemplos) | Q4_K_M, IQ3_XXS | Apache 2.0 | Repo GGUF de pinkpink96; base en `Agnes-AI/Agnes-3.1-Flash` | Perplejidad 2,585 (Q4_K_M); no se publican benchmarks estándar |
| Qwen4-35B-A3B | 35 B totales (MoE, por la comparación de capas) | no disponible | no disponible | no disponible | no disponible | no disponible (llama.cpp usa su estructura de capas como plantilla) |
| Modelos GGUF multimodales con `mmproj` (categoría) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada datos concretos de modelos comparables más allá de la referencia estructural a Qwen4-35B-A3B que hace el propio autor.

## Limitaciones y advertencias

- La conversión requiere sustituir los nombres de clase de `config.json` por los de Qwen4; los builds de llama.cpp anteriores a `7258196bf` no reconocen la arquitectura `qwen4exp` ni este tipo de borrador.
- Los archivos `mtp-*` no son chatables: solo proponen tokens; si no se usan con `--spec-type draft-mtp` no tienen utilidad.
- El segundo shard es obligatorio para ambas cuantizaciones y ocupa 11,5 GB (tabla de n-gramas en IQ4_NL).
- Los idiomas declarados son en y zh; el alemán se verificó en pruebas manuales sin medir calidad de forma sistemática.
- Riesgo de alucinación no cuantificado; la evaluación del autor es cualitativa y sobre muestras pequeñas.
- Sesgos no disponibles: no hay evaluación de sesgos ni de seguridad.
- La fidelidad reportada procede de 8.000 tokens evaluados; el propio autor advierte que no constituye un benchmark del modelo.
- La prueba de velocidad se hizo en una tarjeta de 16 GB donde el modelo no cabe; el borrador especulativo no todas las tasas de aceptación (24–38 %) se traducen en ganancia.
- No se describe el proceso de entrenamiento del modelo base, por lo que no se puede evaluar el origen de los datos ni riesgos derivados.
- La licencia Apache 2.0 permite uso comercial, pero no consta ninguna declaración de seguridad responsable ni de restricciones adicionales de uso.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/pinkpink96/Agnes-3.1-Flash-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- llama.cpp: https://github.com/ggml-org/llama.cpp
