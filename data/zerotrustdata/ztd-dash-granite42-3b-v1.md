# zerotrustdata/ztd-dash-granite42-3b-v1

## Resumen

ZTD Dash Granite 4.2 3B v1 es un ajuste fino (SFT) de `ibm-granite/granite-4.2-3b` publicado por zerotrustdata, distribuido exclusivamente en formato GGUF cuantizado Q4_K_M (2,09 GiB). Está diseñado como "Laptop Dash Executor" dentro del perfil `local-8g` de la suite Zero Trust Data (ZTD), un plano de control de tres niveles (Sage, Dash y Arbiter) para agentes locales. Su proposito es servir de ejecutor de llamadas a herramientas (tool calling) sobre hardware de gama media, coexistiendo con `ztd-arbiter-e2b-v4` dentro de unos 7,4 GiB de VRAM con 16K de contexto, sin necesidad de intercambio de memoria.

El problema que aborda es concreto: el Granite 4.2 3B original presenta una cola de latencia elevada asociada a su modo de razonamiento (etiquetas think), con p95 de 88 s y máximo de 357 s en condiciones de producción. El ajuste "Think-Leash Dash SFT" busca eliminar esa cola runaway manteniendo la precisión del base en tool calling. Según el autor, el modelo alcanza 95/104 (91,3%) en el conjunto `default-suite@1.49.0` con latencia p50 de 5,29 s, 0 inválidos y una tasa de rescate por escalado del 81,3% (13/16) cuando actúa junto al orquestador.

Es relevante para desarrolladores que necesitan agentes ejecutores muy ligeros y locales, con huella mínima (~3100 MiB de VRAM activos con KV cache `q8_0` a 16K), que quepan junto a un modelo enrutador en GPU de 8 GB o Apple Silicon de 16 GB, bajo licencia Apache 2.0. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Granite; el autor indica modo generativo) |
| Parametros totales | 3.659.737.600 (~3,66B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16K (contexto operativo verificado en el perfil `local-8g`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); KV cache `q8_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ztd-dash-granite42-3b-v1-Q4_K_M.gguf`) |
| Tamano del artefacto | 2,09 GiB (2.244.011.520 bytes) |
| SHA-256 del GGUF | `158afe828dd246b2d24b50e1c40e12542b8bed346483a8e5b15892a4ce021ce3` |
| VRAM estimada | ~3100 MiB activos a 16K |
| Libreria | gguf / llama-cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La base es `ibm-granite/granite-4.2-3b`, un transformer denso de 3,66B parámetros con licencia Apache 2.0. El ajuste se realizó con una receta "Think-Leash Dash SFT" (fichero de configuración `ztd-dash-granite42-3b-v1.yaml`), orientada a acotar el tiempo de razonamiento del base —la cola de 88 s p95 / 357 s max mencionada— y preservar su precisión en el benchmark propietario "Dash-44" de tool calling, reportada en un 95,5% para el modelo base. No se especifican número de tokens de entrenamiento, composición del dataset ni el uso de técnicas como RLHF o DPO; sólo se vincula el conjunto `badoot/ztd-datasets`.

El artefacto se publica en GGUF cuantizado Q4_K_M, concebido para ejecutarse con llama.cpp (o a través del CLI `ztd` del proyecto). La innovación destacada no es arquitectónica, sino operativa: el ajuste del comportamiento generativo y del modo de razonamiento (etiquetas think) para reducir latencia en escenarios de agentes multi-paso. El autor proporciona un hash SHA-256 verificable del fichero y documenta su procedencia criptográfica.

## Capacidades

- Generación de texto en inglés con perfil conversacional.
- Tool calling / function calling orientado al benchmark propietario Dash-44 del ecosistema ZTD.
- Ejecución como "Dash" en arquitecturas agénticas de tres capas (Sage como planificador, Dash como ejecutor, Arbiter como enrutador y juez de tribunal de 5 asientos).
- Razonamiento multi-paso acotado mediante la receta Think-Leash, sin escalado descontrolado del tiempo de razonamiento.
- Operación local co-residente con otros modelos de la misma suite bajo un presupuesto de 7,4 GiB de VRAM.
- Integración con el CLI `ztd` y con el perfil `local-8g`.
- Modo conversacional (tag `conversational`).

## Casos de uso

- Agentes locales de escritorio en laptops con GPU de 8 GB: el modelo actúa como ejecutor de acciones delegadas (lectura de ficheros, lanzamiento de comandos, consultas a APIs) mientras un modelo enrutador más pequeño decide qué acción invocar, gracias a que su VRAM activa (~3100 MiB a 16K) deja espacio para el orquestador.
- Automatización de flujos de trabajo con tool calling en CI/CD: al ser un GGUF Q4_K_M de 2,09 GiB, puede empaquetarse en runners con llama.cpp y ejecutar llamadas a herramientas deterministas invocadas por scripts, sin dependencia de API externas.
- Atención al cliente o asistentes internos en inglés: el perfil conversacional y la reducción de latencia p50 (5,29 s en el conjunto del autor) lo hacen utilizable en entornos con requisitos de respuesta inmediata, siempre que el contexto se mantenga por debajo de 16K.
- Enrutamiento y clasificación de peticiones en pipelines agénticos: su rol de ejecutor intermedio permite responder a instrucciones estructuradas generadas por el planificador Sage, delegando las decisiones complejas al Arbiter.
- Prototipado y I+D sobre arquitecturas de control zero-trust: los desarrolladores pueden reproducir el stack completo ZTD en local con el perfil `local-8g` y evaluar las métricas del suite `default-suite@1.49.0` con sus propios datos.
- Despliegue en Apple Silicon de 16 GB: el modelo está validado en ese hardware según la ficha del autor, siendo adecuado para desarrolladores en macOS que necesiten inferencia local sin GPU dedicada.
- Ejecución offline en entornos aislados: la licencia Apache 2.0 y el formato GGUF facilitan el empaquetado en dispositivos sin conectividad.

## Benchmarks y rendimiento

El autor publica un único resultado, medido con la formación completa (`Muse-Ember-1.1 + ztd-dash-granite42-3b-v1 + Arbiter`) sobre `default-suite@1.49.0` en consenso 3-de-5, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Benchmark | Resultado | Contexto |
|---|---|---|
| default-suite@1.49.0 (PASS/104) | 95 / 104 (91,3%) | Formación con Muse-Ember-1.1 + Arbiter, consenso 3-de-5 |
| Latencia p50 | 5,29 s | Misma formación |
| Inválidos | 0 | Misma formación |
| Rescate por escalado (Escalation Rescue) | 13 / 16 (81,3%) | Misma formación |
| Precisión base en Dash-44 | 95,5% (dato del base Granite 4.2 3B) | Referencia del autor, no medida sobre este modelo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3100 MiB activos con KV cache `q8_0` a 16K de contexto; el fichero GGUF ocupa 2,09 GiB en disco.
- GPU en las que cabe: RTX 4060, GTX 1070, Apple Silicon de 16 GB (según el autor). El perfil `local-8g` asume coexistencia con `ztd-arbiter-e2b-v4` dentro de 7,4 GiB de VRAM sin swap.
- Hardware objetivo general: GPU de 8–12 GB o Apple Silicon de 16 GB.
- Opciones de despliegue: llama.cpp (formato GGUF), CLI `ztd` (`ztd up --profile local-8g`, `ztd models pull ztd-dash-granite42-3b-v1-Q4_K_M`). No se documentan otras opciones como vLLM o TGI, que además no soportan GGUF nativamente sin conversión.
- Latencia y throughput: p50 de 5,29 s en el conjunto del autor; el base presenta p95 de 88 s y máximo de 357 s en la cola runaway que este ajuste corrige. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ztd-dash-granite42-3b-v1 | 3,66B | 16K | Apache 2.0 | GGUF Q4_K_M | Ajuste de Granite 4.2 3B, perfil `local-8g` |
| ibm-granite/granite-4.2-3b (base) | 3,66B | no disponible en la información proporcionada | Apache 2.0 | safetensors y GGUF (según repo base) | Base del ajuste; cola de latencia p95 88 s / max 357 s en modo think |
| zerotrustdata/ztd-dash-k2-4b-v1 | ~4B (según nombre) | no disponible | no disponible | GGUF (2,94 GiB) | Ejecutor Dash flagship para `local-16g` / `local-pro` |
| zerotrustdata/functiongemma-270m-zero-trust-dash-v3 | ~270M | no disponible | no disponible | GGUF (278 MiB) | Ejecutor Dash edge, apto para CPU |

No se dispone de datos comparativos frente a otros modelos open source de la misma categoría (por ejemplo, alternativas de 3–4B para tool calling) en la información proporcionada.

## Limitaciones y advertencias

- Idioma: sólo inglés (`en`); no se documenta soporte multilingüe.
- Contexto operativo acotado a 16K; superarlo no está verificado y podría degradar la calidad o exceder la VRAM presupuestada.
- Riesgo de alucinación: es un ajuste para tool calling, pero el propio autor subraya como principio de ZTD que "un modelo puede preguntar pero no puede actuar directamente"; la ejecución de acciones debe pasar siempre por el orquestador/Arbiter para no asumir salidas como verdaderas.
- El único benchmark publicado es propietario (`default-suite@1.49.0`) y mide el rendimiento de la formación completa, no del modelo aislado; no hay validación independiente.
- Datos de procedencia del ajuste incompletos: no se detalla el dataset de entrenamiento efectivo ni el número de tokens.
- Repositorio recién creado con 0 descargas y 0 likes; no existe evidencia comunitaria de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la suite ZTD (CLI `ztd` y repositorios asociados) si se integra en productos.
- El modelo se distribuye únicamente en un GGUF Q4_K_M; no hay pesos safetensors ni otras cuantizaciones en este repo para actualizar o hacer merging.
- El modelo depende del resto de la suite (Arbiter, Sage) para alcanzar las métricas publicadas; su comportamiento aislado no está documentado.
- La cuantización Q4_K_M introduce degradación respecto al base en precisión numérica, aunque el autor la contrapone a la reducción de latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerotrustdata/ztd-dash-granite42-3b-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset ZTD: https://huggingface.co/datasets/badoot/ztd-datasets
- Código fuente ZTD: https://github.com/zerotrustdata/ztd
- Leaderboard en vivo: https://opendevops.ai/
- Sitio web del proyecto: https://zerotrustdata.io/
- Archivo de investigación (Zenodo, DOI): https://doi.org/10.5281/zenodo.25817871
- Arbiter: https://huggingface.co/zerotrustdata/ztd-arbiter-e2b-v4
- Dash ejecutor edge: https://huggingface.co/zerotrustdata/functiongemma-270m-zero-trust-dash-v3
- Dash flagship: https://huggingface.co/zerotrustdata/ztd-dash-k2-4b-v1
- Sage offline: https://huggingface.co/zerotrustdata/gemma4-e4b-zero-trust-sage-v1
- Arbiter sub-1B: https://huggingface.co/zerotrustdata/qwen3-0.6b-zero-trust-arbiter-v1
- Muestra de dominio financiero: https://huggingface.co/zerotrustdata/functiongemma-270m-zero-trust-finance-v1
