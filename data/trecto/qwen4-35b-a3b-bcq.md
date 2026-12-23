# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización en formato nativo BCQ v3.0 del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Trecto. No es un GGUF estándar: el pack está diseñado para ejecutarse exclusivamente en el runtime PreonStar (`p36`), con soporte Vulkan, y está optimizado para caber en los 16 GB de memoria unificada de la GPU AMD BC-250 (11,80 GiB residentes).

El modelo base es un transformer de tipo mixture-of-experts con 35B de parámetros totales y 3B activos por token (según la nomenclatura A3B), lo que permite velocidades de decodificación muy altas en hardware modesto: 94,2 t/s con MTP desactivado y 143,6 t/s con decodificación especulativa MTP activada en una BC-250. La cuantización BCQ v3.0 introduce un `lm_head` dividido por frecuencia de predicción (filas calientes en `q8r`, frías en `nf4b`) y una tabla PLE mapeada en host.

Su relevancia radica en demostrar que un MoE de 35B puede ejecutarse con contexto de hasta 128K–192K en una GPU de 16 GB con pérdida de calidad medida y baja (KL de 0,0655 sobre tokens de asistente en eval6), algo poco habitual fuera del ecosistema GGUF/llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con cabecera MTP para decodificación especulativa |
| Parametros totales | 35B (20.480.458.752 pesos en metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | ~128K seguro / ~192K máximo en BC-250 de 16 GB (con `Q8`/`Q4`); ~180K seguro con `Q4`/`Q4` y MTP desactivado |
| Tipos de cuantizacion | BCQ v3.0 nativo: `q8r` (filas calientes del `lm_head`, 72.700 filas), `nf4b` (filas frías, 175.620 filas), tabla PLE opcional en `q8_0` (20,27 GiB host mmap), visión en `q6r` o `q8r` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingüe según tags; la model card solo declara en y zh en el campo `language`) |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); safetensors por capa en `experts/`, más `trunk.safetensors`, `head.safetensors`, `mtp.safetensors` y `ple/` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35B de parámetros totales y 3B activos por token. La cuantización BCQ v3.0 de Trecto mantiene byte a byte los expertos, el trunk, la cabecera MTP y la tabla PLE respecto a la versión v2.0; el único cambio es el `lm_head`, cuyas 248.320 filas se dividen por frecuencia de predicción real del modelo: 72.700 filas (29,3 %) permanecen en `q8r` bit-idénticas a v2.0 (28.456 filas que concentran el 99,5 % de la masa de probabilidad del profesor en eval6 para inglés y código, más 44.244 filas que cubren el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas), y las 175.620 filas restantes pasan a `nf4b` (niveles NF4, una escala f16 por cada 128 pesos, búsqueda de clip por grupo). Un mapa `lm_head_perm` (U32, 0,95 MiB) reconstruye el id de token de cada fila almacenada, y el runtime calcula los bloques caliente y frío con kernels separados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable del pack es doble: la cuantización asimétrica por frecuencia del `lm_head` (que reduce el coste de lectura de la cabecera en cada token) y el soporte de decodificación especulativa mediante la cabecera MTP incluida en el propio pack (`--mtp-draft 5 --mtp-margin 1.0`), que eleva el rendimiento de 94,2 a 143,6 t/s en la BC-250.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades no detalladas en la model card del pack cuantizado).
- Soporte de visión opcional mediante un `mmproj` propio en BCQ (`q6r` de 338 MiB o `q8r` de 444 MiB), compatible con el runtime PreonStar con soporte BCQ vision; también funciona el `mmproj` GGUF.
- Dominios evaluados en el pack: `tools` (tool calling), `agentic_code` (código agéntico), `math` y `chat`, con KL y top-1 medidos frente al profesor BF16.
- Capacidades multilingües: los tags declaran en, zh, pt, es, ja, ko, ru, ar y `multilingual`; la calibración del `lm_head` cubre 20 idiomas de Wikipedia.
- Decodificación especulativa MTP integrada (cabecera `mtp.safetensors` en el pack).
- Contexto largo verificado a 64K con `q8_0` K / `q4_0` V (memoria mínima de host 1.305 MiB `MemAvailable`, buffers de contexto 917 MiB medidos en v2.0).

## Casos de uso

- Asistente de código agéntico en local: el pack está evaluado específicamente en `agentic_code` (KL 0,0587, top-1 92,41 %) y soporta tool calling, por lo que puede integrarse en un bucle de agente que edite ficheros y ejecute comandos sobre una BC-250 de 16 GB sin GPU de datacenter.
- Atención al cliente multilingüe con contexto largo: el contexto seguro de ~128K permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, cubriendo los ocho idiomas declarados en los tags.
- Generación de código en producción con requisitos de privacidad: al ejecutarse íntegramente en local sobre Vulkan en una GPU de 16 GB, evita enviar código propietario a APIs externas; el rendimiento de 94–143 t/s es suficiente para autocompletado interactivo.
- Procesamiento de documentos con visión: usando el `mmproj` `q6r` (338 MiB, ~2× más rápido en codificación de imagen que el GGUF equivalente de 586 MiB), el modelo puede extraer información de capturas, diagramas o PDF escaneados en flujos de back-office.
- Evaluación de modelos y experimentación en investigación: el pack incluye un evaluador torch (`bcq_eval6.py`) y métricas KL/top-1 por dominio frente al profesor BF16, útil para estudiar el impacto de cuantizaciones asimétricas por frecuencia.
- Despliegue en entornos con hardware restringido (edge, laboratorios, aulas): 11,80 GiB residentes en una BC-250 de 16 GB con memoria unificada, con servidor HTTP (`p36-server`) listo para exponer una API compatible con clientes locales.
- Razonamiento matemático y resolución de problemas: el dominio `math` obtiene KL 0,0665 y top-1 94,75 % frente al BF16, lo que respalda su uso en tutoría o verificación de cálculos cuando no se requiere precisión absoluta.

## Benchmarks y rendimiento

Calidad en eval6 (tokens de turno de asistente, profesor BF16, top-4096, v3.0), runtime `p36` con `q8_0` K / `q4_0` V:

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,444 | 0,0306 | 96,85 % | 99,96 % |
| agentic_code | 10.013 | 2,382 | 2,427 | 0,0587 | 92,41 % | 99,60 % |
| math | 14.916 | 1,846 | 1,840 | 0,0665 | 94,75 % | 99,83 % |
| chat | 17.080 | 3,048 | 3,082 | 0,0797 | 90,06 % | 99,71 % |
| Todos los tokens de asistente | 47.398 | 2,268 | 2,285 | 0,0655 | 92,81 % | 99,75 % |

Evaluador torch (`bcq_eval6.py`, mismo corpus, sin cuantización KV del runtime; medido en v2.0): KL por dominio tools 0,0292, agentic_code 0,0509, math 0,0634, chat 0,0774; KL global 0,0619; top-1 92,99 %; top-5 99,75 %. La cuantización KV del runtime añade ~0,0036 de KL pero deja top-1 y top-5 prácticamente planos.

Velocidad en AMD BC-250 con 15,34 GiB UMA (`p36-bench`, 2026-12-10, PreonStar `dc0b08f`):

| Configuración | Contexto 2K |
|---|---:|
| MTP off, decode | 94,1–95,7 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`), decode | 141–147 t/s |

A 8K no se volvió a medir para v3.0; en v2.0 se obtuvieron 88,5–89,3 t/s (MTP off) y ~111–115 t/s (MTP on). La dispersión entre ejecuciones es de ±1–2 % con MTP off y mucho mayor con MTP on, porque QSA por encima de 2K no es determinista y afecta a la aceptación especulativa.

## Requisitos de hardware

- VRAM: 11,80 GiB residentes en el pack principal; el PLE opcional en `q8_0` añade 20,27 GiB de mmap en host.
- GPU objetivo: AMD BC-250 con 16 GB de memoria unificada (UMA), validada a 2K, 8K y 64K de contexto.
- No hay datos publicados de funcionamiento en GPUs NVIDIA (A100, H100, RTX 4090) ni en Apple Silicon; el formato BCQ v3.0 es nativo de PreonStar y no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Despliegue: exclusivamente PreonStar (`p36-server`), compilado desde el repositorio `Trecto34/PreonStar`, con backend Vulkan (`--vulkan`). Commit mínimo `4882b3d` (tag `bcq-v3.0`); para builds antiguos existen `--revision v2.0` y `v1.0`.
- Memoria de host: mínimo 1.305 MiB de `MemAvailable` medido a 64K con `q8_0` K / `q4_0` V (v2.0; v3.0 libera otros 171 MiB).
- Latencia/throughput: 94,1–95,7 t/s (MTP off) y 141–147 t/s (MTP on) a 2K en BC-250; 88,5–89,3 t/s (MTP off) y ~111–115 t/s (MTP on) a 8K en v2.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ (este) | 35B totales / 3B activos | ~128K seguro en BC-250 | apache-2.0 | BCQ v3.0 / PreonStar (`p36`) | 11,80 GiB residentes; 94–143 t/s en BC-250; visión opcional |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors / transformers | Referencia BF16; PPL 2,268 en eval6 |
| Qwen4-35B-A3B GGUF (mencionado en la card) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF / llama.cpp | `mmproj` de 586 MiB frente a 338 MiB del BCQ `q6r` |

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30–40B). La única comparación cuantitativa disponible es frente al profesor BF16 del propio modelo base.

## Limitaciones y advertencias

- El formato BCQ v3.0 no es GGUF: solo funciona en PreonStar (`p36`). No es desplegable en llama.cpp, vLLM, TGI, Ollama ni en servidores estándar de Hugging Face.
- El rendimiento medido se limita a una AMD BC-250 con 16 GB UMA; no hay validación en NVIDIA, Apple Silicon ni otras GPUs Vulkan.
- La decodificación MTP tiene dispersión alta entre ejecuciones (±1–2 % con MTP off, mucho mayor con MTP on) porque QSA por encima de 2K no es determinista.
- El contexto de 192K no se reverificó para v3.0; el de 64K sí, pero medido en v2.0 (v3.0 libera 171 MiB adicionales).
- La cuantización KV del runtime añade ~0,0036 de KL; el impacto en calidad es pequeño pero no nulo.
- El PLE opcional en `q8_0` requiere 20,27 GiB de mmap en host, lo que puede exceder la RAM disponible en equipos modestos.
- La model card declara `language: en, zh` en el campo estructurado, mientras que los tags y la calibración cubren ocho idiomas y 20 idiomas de Wikipedia; la cobertura real multilingüe no está verificada con benchmarks.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos del modelo base ni del pack cuantizado.
- La licencia apache-2.0 permite uso comercial, pero el runtime PreonStar y su compatibilidad con builds concretos (`4882b3d`+) condicionan el despliegue en producción.
- El pack tiene 263 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-07) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
