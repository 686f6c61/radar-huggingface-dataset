# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ v3.0 del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mezcla de Expertos) derivado de la familia Qwen4. Lo desarrolla el usuario Trecto y está específicamente optimizado para ejecutarse en la GPU AMD BC-250 con 16 GB de memoria. El formato BCQ v3.0 es un formato propietario de pesos que no es compatible con GGUF y que solo funciona en el runtime PreonStar (p36), desarrollado por el mismo autor.

El modelo base cuenta con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (A3B), lo que permite un rendimiento computacional propio de un modelo mucho más pequeño. La cuantización BCQ reduce el uso de memoria a 11,81 GiB residentes, permitiendo contextos seguros de hasta 128K tokens con cuantización Q8/Q4 y de hasta 180K tokens con Q4/Q4 sin MTP. La velocidad de decodificación alcanza 95,9–96,5 tokens por segundo sin MTP y 110,9–111,7 tokens por segundo con MTP activado en la BC-250.

La relevancia de esta ficha radica en que demuestra una alternativa práctica para ejecutar modelos MoE de gran tamaño en hardware de consumo con memoria limitada, mediante un formato de cuantización especializado y un runtime optimizado para Vulkan en GPUs AMD. El modelo soporta ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y capacidades de visión opcionales mediante un módulo mmproj independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) basada en transformer con GatedDeltaNet y hyper-connections; 40 capas, 256 expertos enrutados, experto compartido |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | ~128K seguro con cuantización Q8/Q4; ~180K seguro con Q4/Q4 (MTP desactivado) en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ v3.0 nativo (no GGUF); cabezal bucketizado con filas calientes en q8r y filas frías en nf4b; PLE opcional en Q8_0; visión en q6r o q8r |
| Idiomas soportados | Inglés, chino, portugués, español, japonés, coreano, ruso, árabe (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 nativo (safetensors por capa en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `ple/` con tabla PLE mapeada en host) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados por capa y un experto compartido. Incorpora mecanismos GatedDeltaNet en las proyecciones de entrada y salida, así como hyper-connections. Según la diferencia de tensores publicada, el ajuste fino de ThinkingCap modificó las proyecciones de atención (q/k/v/o), las proyecciones de entrada y salida de GatedDeltaNet y el experto compartido, con cambios relativos de hasta el 0,25 %. Los 256 expertos enrutados en las 40 capas, los routers, las normalizaciones, las hyper-connections, el `lm_head`, los `embed_tokens` y las tablas PLE de n-gramas permanecieron idénticos al modelo Qwen4-35B-A3B original. El cabezal MTP (Multi-Token Prediction) tampoco se reentrenó.

La cuantización BCQ v3.0 aplica un esquema de cabezal bucketizado: 72.791 filas calientes se mantienen en q8r (28.193 filas que concentran el 99,5 % de la masa del conjunto eval6, más 44.598 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas), mientras que 175.529 filas frías se cuantizan a nf4b. El modelo incluye una tabla PLE (Probabilistic Language Embedding) opcional en Q8_0 con 20,27 GiB de memoria mapeada en host. El runtime PreonStar emplea decodificación especulativa mediante MTP y soporte Vulkan para la GPU AMD BC-250.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think en la model card del modelo base).
- Generación de código y tareas agénticas, con soporte de tool calling y function calling (evaluado en el dominio `tools` y `agentic_code`).
- Razonamiento matemático (evaluado en el dominio `math`).
- Capacidades multilingües en ocho idiomas: inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Capacidades de visión opcionales mediante un módulo mmproj independiente en formato BCQ nativo (q6r o q8r) o GGUF.
- Soporte de decodificación especulativa mediante cabezal MTP (Multi-Token Prediction).
- Soporte de contextos largos de hasta 128K–180K tokens según la configuración de cuantización.
- Compatibilidad con el runtime PreonStar (p36) mediante Vulkan en GPUs AMD BC-250.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener historiales extensos de interacción y documentación de referencia en una sola ventana. Su soporte multilingüe en ocho idiomas lo hace adecuado para servicios de atención global.
- Generación de código en producción: el modelo soporta tool calling y function calling, y ha sido evaluado específicamente en dominios de código agéntico (`agentic_code` con KL de 0,0598). Puede integrarse en pipelines de CI/CD para generación de tests, revisión de código o asistencia en refactorización.
- Asistentes de razonamiento matemático: el dominio `math` muestra un KL de 0,0734 y un top-1 del 94,63 %, lo que lo hace viable para tutoría matemática, verificación de cálculos y resolución de problemas paso a paso.
- Despliegue en hardware de consumo con memoria limitada: con 11,81 GiB residentes, el modelo cabe en una GPU AMD BC-250 de 16 GB, permitiendo ejecutar un MoE de 35B en un equipo de bajo coste para prototipado, investigación o desarrollo local.
- Procesamiento de documentos con visión: mediante el módulo mmproj opcional (q6r de 338 MiB o q8r de 444 MiB), el modelo puede realizar tareas de comprensión de imágenes, como extracción de información de capturas o análisis de diagramas, con una codificación de imagen aproximadamente 2x más rápida que la versión GGUF.
- Investigación en cuantización y formatos de pesos: el modelo sirve como caso de estudio para evaluar el impacto de la cuantización BCQ v3.0 frente al modelo BF16 original, con métricas detalladas de perplejidad, KL y acuerdo top-1/top-5 publicadas por el autor.
- Evaluación de modelos MoE en entornos multilingües: la tabla de KL por idioma (pt, es, zh, ja, ru, ar, ko) permite validar el comportamiento del modelo en aplicaciones multilingües con datos concretos de degradación por idioma.

## Benchmarks y rendimiento

Evaluación eval6 con tokens de turno de asistente, profesor BF16 ThinkingCap, top-4096, runtime `p36` (modo decodificación, K en q8_0, V en q4_0):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| Todos los tokens de asistente | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador Torch (`bcq_eval6.py`, sin cuantización KV en runtime), cada paquete frente a su propio profesor:

| Modelo | KL todos los tokens de asistente | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta) | 0,0671 | 92,79 % |

Impacto del cabezal bucketizado frente al cabezal q8r completo:

| Métrica | Valor |
|---|---:|
| KL eval6 asistente, bucket vs cabezal completo | 0,0694 vs 0,0694, IC 95 % emparejado de la diferencia [−0,0001, 0,0000] |
| KL en 7 idiomas vs cabezal completo (pt/es/zh/ja/ru/ar/ko) | 0,0021, acuerdo top-1 del 99,09 % |

KL por idioma frente al cabezal completo:

| pt | es | zh | ja | ru | ar | ko |
|---:|---:|---:|---:|---:|---:|---:|
| 0,0015 | 0,0010 | 0,0034 | 0,0017 | 0,0017 | 0,0018 | 0,0038 |

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11), 3 repeticiones intercaladas frente al paquete base Qwen4-35B-A3B-BCQ v3.0:

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP desactivado | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 150,1–154,0 t/s | 110,9–111,7 t/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,81 GiB residentes en el formato BCQ v3.0 nativo.
- GPU recomendada: AMD BC-250 con 16 GB de memoria (hardware objetivo de la cuantización).
- Contexto seguro en BC-250 de 16 GB: ~128K con cuantización Q8/Q4; ~180K con Q4/Q4 y MTP desactivado.
- No se dispone de datos de ejecución en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato BCQ v3.0 solo funciona en el runtime PreonStar con Vulkan.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`), con soporte Vulkan. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Requisito mínimo de PreonStar: commit `4882b3d` o superior (cabezal bucketizado) y `9c7d94e` o superior (PLE en Q8_0).
- Latencia y throughput: 95,9–96,5 tokens/s sin MTP y 110,9–111,7 tokens/s con MTP en BC-250 (contexto 2K, 128 tokens).
- Módulo de visión opcional: q6r de 338 MiB (−42 % frente a 586 MiB de GGUF, codificación de imagen ~2x más rápida) o q8r de 444 MiB (8 bits casi sin pérdida).
- Tabla PLE opcional en Q8_0: 20,27 GiB de memoria mapeada en host.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL eval6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ | 20,48B totales, ~3B activos | ~128K–180K en BC-250 | 0,0694 (p36) / 0,0663 (Torch) | Apache 2.0 | Solo PreonStar (BCQ v3.0) |
| Qwen4-35B-A3B-BCQ v3.0 | 35B totales, ~3B activos | ~128K–180K en BC-250 | 0,0655 (p36) / 0,0671 (Torch) | Apache 2.0 | Solo PreonStar (BCQ v3.0) |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | No disponible | Referencia (profesor BF16) | Apache 2.0 | Hugging Face (formato BF16) |

El paquete ThinkingCap BCQ y el paquete base Qwen4-35B-A3B BCQ v3.0 se sitúan dentro del ruido en el evaluador Torch (0,0663 frente a 0,0671), y la diferencia se invierte en el runtime p36 (0,0694 frente a 0,0655), lo que el autor interpreta como ruido de la ruta de ejecución más que como una pérdida real. La ventaja de ThinkingCap en velocidad con MTP es menor que la del paquete base (110,9–111,7 t/s frente a 150,1–154,0 t/s) porque su cabezal MTP no se reentrenó, aunque el modelo emite aproximadamente un 29 % menos de tokens de salida, lo que puede compensar el tiempo total de respuesta.

## Limitaciones y advertencias

- El formato BCQ v3.0 no es compatible con GGUF ni con runtimes estándar (llama.cpp, Ollama, vLLM, TGI); solo funciona en PreonStar, lo que limita la portabilidad y el ecosistema de herramientas.
- El cabezal MTP no se reentrenó tras el ajuste fino del cuerpo, por lo que la decodificación especulativa acepta menos borradores y el rendimiento con MTP es inferior al del paquete base (110,9–111,7 t/s frente a 150,1–154,0 t/s).
- El modelo está optimizado específicamente para la GPU AMD BC-250 con 16 GB; no hay datos publicados de rendimiento en otras GPUs.
- Los datos de benchmarks publicados se limitan a métricas de perplejidad, KL y acuerdo top-1/top-5 frente al profesor BF16, no a benchmarks estándar como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de tasas de alucinación.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- La cuantización introduce una degradación medible (KL de 0,0694 en eval6), aunque el autor la considera dentro del ruido de la ruta de ejecución.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime PreonStar y del formato BCQ propietario debe evaluarse antes de desplegar en producción.
- El módulo de visión es opcional y requiere descarga independiente; sin él, el modelo no procesa imágenes.
- El modelo base ThinkingCap-Qwen4-35B-A3B no es una versión oficial de Qwen; los créditos del modelo base corresponden a bottlecapai.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
