# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ v3.0 del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura del Qwen4-35B-A3B original desarrollado por nokeep labs. La ficha corresponde a la publicación de Trecto, que adapta los pesos al formato BCQ (BC-250-native weight format), un formato propietario que solo se ejecuta en el runtime PreonStar (p36) sobre GPUs AMD BC-250 con Vulkan.

El modelo base es un transformer MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos (denominación A3B), según la nomenclatura del modelo original. La cuantización BCQ reduce el peso residente a 11,80 GiB, lo que permite ejecutar un modelo de este tamaño en una GPU BC-250 de 16 GB de VRAM con contextos seguros de hasta 128K-180K tokens y velocidades de decodificación de 96-148 t/s. El interés actual radica en que demuestra la viabilidad de ejecutar modelos MoE de gran tamaño en hardware de gama baja mediante formatos de cuantización nativos de hardware y decodificación especulativa con cabezal MTP.

La relevancia técnica está en el ecosistema BCQ/PreonStar: no es un GGUF estándar, sino un formato con layout propio (expertos por capa en safetensors, tabla PLE mapeada en host, cabezal con filas calientes en q8r y frías en nf4b) que requiere binarios específicos. Los idiomas soportados son inglés, chino, portugués, español, japonés, coreano, ruso y árabe, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con GatedDeltaNet, atención y expertos enrutados; incluye cabezal MTP |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no disponible el desglose exacto) |
| Longitud de contexto | ~128K seguro con Q8/Q4 en BC-250 de 16 GB; ~180K seguro con Q4/Q4 (MTP off) |
| Tipos de cuantizacion | BCQ v3.0 (formato nativo, no GGUF); cabezal con filas calientes en q8r y frías en nf4b; PLE opcional en Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 (safetensors por capa en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, tabla PLE en `ple/`); visión opcional en safetensors q6r/q8r |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina 256 expertos enrutados por capa a lo largo de 40 capas, junto con proyecciones de atención q/k/v/o, proyecciones de entrada/salida de GatedDeltaNet y un experto compartido. El fine-tune Unbound de nokeep labs modificó los pesos de todos esos componentes (diferencias relativas máximas de hasta 3,9 % en atención y GatedDeltaNet, 0,7 % en gate_up de expertos y 3,8 % en down), además del `lm_head` (22,5 %, correspondiente a la corrección multilingüe de nokeep) y el cabezal MTP completo (hasta 34 %). Los `embed_tokens`, routers y tablas PLE n-gram permanecen idénticos al Qwen4 original.

La cuantización BCQ v3.0 aplica un esquema de cabezal "bucketed": 58.969 filas calientes se mantienen en q8r (21.446 filas que concentran el 99,5 % de la masa eval6 de Unbound más 37.523 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas), mientras que 189.351 filas frías pasan a nf4b. La tabla PLE se ofrece opcionalmente en Q8_0 con mmap en host (20,27 GiB). El modelo conserva decodificación especulativa mediante el cabezal MTP (parámetros `--mtp-draft 5 --mtp-margin 1.0`), que en el fine-tune Unbound mantiene casi toda su ganancia (−5 % frente al base). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el fine-tune.

## Capacidades

- Generación de texto y razonamiento en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar) con soporte multilingüe declarado.
- Capacidades de código y agentes, evidenciadas por los dominios de evaluación `agentic_code` y `tools`.
- Razonamiento matemático (dominio `math` evaluado con PPL y KL).
- Soporte de tool calling / function calling (dominio `tools` con 5.389 tokens evaluados).
- Capacidades de visión opcionales mediante `mmproj` en formato BCQ (q6r de 338 MiB o q8r de 444 MiB), compatible también con mmproj GGUF.
- Decodificación especulativa con cabezal MTP integrado.
- Modo "uncensored": el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- No se menciona modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente automatizada en varios idiomas: el modelo cubre ocho idiomas y mantiene contextos seguros de 128K-180K tokens en BC-250, suficiente para conversaciones multi-turno con historial extenso y base de conocimiento inyectada.
- Generación de código en pipelines de CI/CD: el dominio `agentic_code` (KL 0,0400, top-1 93,75 %) y el soporte de tool calling permiten integrarlo como agente que invoca herramientas y edita código en flujos automatizados.
- Agentes multi-paso con uso de herramientas: el dominio `tools` obtiene KL 0,0200 y top-1 97,44 % frente al profesor BF16, lo que lo hace adecuado para orquestación de llamadas a funciones en entornos controlados.
- Asistencia matemática y resolución de problemas: el dominio `math` (KL 0,0470, top-1 95,66 %) respalda tareas de cálculo y razonamiento cuantitativo.
- Procesamiento de imágenes con visión opcional: el `mmproj` q6r (338 MiB, codificación de imagen ~2x más rápida que el GGUF de 586 MiB) permite tareas de descripción y extracción de información de imágenes en el mismo runtime.
- Despliegue en hardware de gama baja (AMD BC-250): con 11,80 GiB residentes y 96-148 t/s de decodificación, es una opción para prototipos y servicios locales en GPUs de 16 GB donde un modelo de 35B no cabría en formatos convencionales.
- Evaluación de fine-tunes sin censura en entornos de investigación: permite estudiar el comportamiento de modelos "uncensored" con métricas de fidelidad al profesor (KL, top-1, top-5) publicadas.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor BF16 de Unbound, top-4096, evaluador Torch `bcq_eval6.py`, sin cuantización KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Referencia: la misma receta sobre el Qwen4-35B-A3B base mide KL 0,0671 y top-1 92,79 % frente a su propio profesor; Unbound se mantiene más cerca de su profesor que el base.

Impacto del cabezal "bucketed" frente al cabezal q8r completo (p36, Wikipedia held-out), KL por idioma:

| pt | es | zh | ja | ru | ar | ko | all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (top-1 98,87 %) |

zh y ko son los que más pierden. Un corte multilingüe al 99,9 % mantendría unas 26K filas más en 8 bits (~+26 MiB) reconstruyendo el cabezal con `gguf-tools/bcq_pack_head_bucket.py` y un `--extra-hot` mayor.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11, 3 repeticiones intercaladas frente al Qwen4-35B-A3B-BCQ v3.0 base):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP off | 96,4-96,8 t/s | 96,5-96,8 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3-155,3 t/s | 146,5-148,4 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM residente: 11,80 GiB en formato BCQ v3.0; el repositorio completo ocupa 47,4 GB (incluye expertos, PLE y visión).
- GPU objetivo: AMD BC-250 con 16 GB de VRAM; el formato es BC-250-native y se ejecuta mediante Vulkan en PreonStar (`p36`).
- Contexto seguro en BC-250 de 16 GB: ~128K con Q8/Q4, ~180K con Q4/Q4 y MTP desactivado.
- PLE opcional en Q8_0: 20,27 GiB mapeados en memoria host (mmap), no en VRAM.
- Visión opcional: mmproj q6r de 338 MiB o q8r de 444 MiB.
- Despliegue: exclusivamente PreonStar (`p36-server`), con commit mínimo `4882b3d` (cabezal bucketed) o `9c7d94e` (PLE Q8_0); no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato BCQ no es GGUF.
- Throughput medido: 96,5-96,8 t/s con MTP off y 146,5-148,4 t/s con MTP on en BC-250 a contexto 2K; no hay datos de latencia a contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-BCQ (este) | 20,48B en metadatos Hub (base 35B-A3B) | ~128K-180K seguros en BC-250 | KL 0,0513, top-1 93,87 % vs profesor BF16; 96-148 t/s en BC-250 | Apache 2.0 | Solo PreonStar (p36) |
| Qwen4-35B-A3B-BCQ v3.0 (base cuantizado) | 35B-A3B | No disponible en la información | KL 0,0671, top-1 92,79 % vs su profesor; 96-155 t/s en BC-250 | Apache 2.0 | Solo PreonStar (p36) |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B-A3B | No disponible en la información | Profesor de referencia (PPL 2,279 en eval6) | Apache 2.0 (con NOTICE de nokeep) | Hugging Face, pesos BF16 |

La comparativa con modelos de otras familias (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- El formato BCQ v3.0 no es GGUF: solo funciona en PreonStar (p36) con Vulkan sobre AMD BC-250; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El cabezal "bucketed" degrada más el chino y el coreano (KL 0,0049 y 0,0078) que el resto de idiomas; puede requerir reconstrucción con `--extra-hot` mayor para aplicaciones sensibles en esos idiomas.
- La evaluación eval6 se realizó con el evaluador Torch y no con el runtime p36; en los packs base y ThinkingCap el runtime p36 se sitúa dentro de ±6 % del valor Torch, pero no se ha medido para este pack.
- El contexto seguro (~128K-180K) depende de la configuración de cuantización de KV y del tamaño de VRAM de la BC-250; en otras GPUs no hay datos.
- La licencia Apache 2.0 aplica al modelo, pero el NOTICE de nokeep labs y sus términos de atribución deben respetarse.
- El modelo base no incluye datos sobre composición del dataset de entrenamiento ni sobre el uso de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Repositorio PreonStar (runtime p36): https://github.com/Trecto34/PreonStar
- Descarga de visión (mmproj q6r): https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ/resolve/main/vision/mmproj-Qwen4-35B-A3B-q6r.safetensors
- Descarga de visión (mmproj q8r): https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ/resolve/main/vision/mmproj-Qwen4-35B-A3B-q8r.safetensors
