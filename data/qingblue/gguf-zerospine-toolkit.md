# qingblue/gguf-zerospine-toolkit

## Resumen

`gguf-zerospine-toolkit` es un conjunto de herramientas de ingeniería de sistemas publicado por el desarrollador independiente 天青色 (QingBlue), distribuido bajo licencia Apache-2.0. No es un modelo de lenguaje en sí, sino un toolkit complementario para el modelo `qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K` (38,86 GB), orientado a optimizar la inferencia GGUF en Linux mediante parcheo de pesos a `Q8_0`, precarga de páginas con `LD_PRELOAD` y auto-configuración de `llama-server`.

El paquete agrupa cuatro componentes: un patcher de matrices GGUF (`gguf_q8_spine_patcher.py`), un acelerador de E/S NVMe (`gguf_ple_thp_preload.c`), un auto-tuner de despliegue (`qb_zerospine.py`) y un saneador de datasets (`cleanroom_dataset_sanitizer.py`). El autor reporta mejoras de hasta 20x en lecturas NVMe y la eliminación del coste de LoRA en runtime.

Es relevante para quienes despliegan modelos GGUF grandes en hardware de consumo o estaciones Linux, porque aborda cuellos de botella concretos de E/S y de sobrecarga de flags de `llama-server`. La información disponible es escasa: no hay model card de modelo, benchmarks verificables ni especificaciones de arquitectura del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (toolkit de sistemas, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (spine), `IQ3_S` (expertos), GGUF v3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (segun model card) |
| Formato de pesos | GGUF v3 (herramientas en Python y C) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos de modelo ni proceso de entrenamiento. Se compone de scripts de sistemas. El componente `gguf_q8_spine_patcher.py` realiza una promocion en streaming con memoria `O(1)` de 74 matrices "spine" a `Q8_0` (incremento de +462,75 MiB), dejando intactos 256 expertos en `IQ3_S`. El acelerador `gguf_ple_thp_preload.c` se inyecta via `LD_PRELOAD` y aplica `MADV_RANDOM` sobre VMAs `ngram-` y `MADV_HUGEPAGE` de 2 MiB sobre arenas de cómputo, con guardas estrictas de UID y permisos `022`. El saneador `cleanroom_dataset_sanitizer.py` realiza decontaminación por 13-gramas exactos y cuarentena de secretos por entropía de Shannon.

## Capacidades

- Parcheo de GGUF v3 a `Q8_0` en streaming con RAM constante.
- Aceleración de E/S NVMe en Linux mediante `LD_PRELOAD` y `madvise`.
- Auto-perfilado de GPU, VRAM y SO para generar flags de `llama-server`.
- Auto-reparación de enlaces simbólicos Split-2.
- Registro en un solo comando en Ollama.
- Guardas de seguridad: loopback y `--api-key`.
- Saneado de datasets por 13-gramas y filtro OPSEC.
- No incluye capacidades de generación, razonamiento, visión ni tool calling propias.

## Casos de uso

- Despliegue de modelos GGUF grandes en Linux: el toolkit genera automáticamente los flags de `llama-server` a partir del perfilado de GPU y VRAM, reduciendo 12 flags manuales a un comando.
- Optimización de E/S en NVMe: para servidores con lectura secuencial ineficiente, la precarga con `MADV_RANDOM` y `MADV_HUGEPAGE` reduce lecturas de 24.678,72 MiB a 1.234,30 MiB según el autor.
- Eliminación del coste de LoRA en runtime: el patcher promociona matrices a `Q8_0` sin el coste de `-10~14 tok/s` asociado a `--lora`, reportando 100,28 tok/s.
- Preparación de datasets para benchmarks: el saneador elimina solapamiento por 13-gramas (reportado 0,00% sobre 371.529+ n-gramas) y pone en cuarentena credenciales expuestas.
- Integración con Ollama: registro del modelo en un solo comando para entornos de desarrollo local.
- Automatización de CI/CD para validación de GGUF: verificación de integridad de pesos y reparación de enlaces Split-2 en pipelines.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Baseline | Con toolkit | Ganancia |
|---|---|---|---|
| Lectura NVMe | 24.678,72 MiB (42,62% hit) | 1.234,30 MiB (97,14% hit) | -95,00% / 20,0x |
| Throughput | con `--lora`: -10~14 tok/s | 100,28 tok/s | 0,0 ms LoRA tax |
| Tier-1 OEC | no disponible | 84,78 | no disponible |
| Solapamiento 13-gramas | no disponible | 0,00% (371.529+ n-gramas) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Sistema operativo: Linux (el acelerador depende de `LD_PRELOAD` y `madvise`).
- Almacenamiento: NVMe recomendado para aprovechar la aceleración de E/S.
- VRAM: no disponible; depende del modelo subyacente de 38,86 GB.
- GPU recomendadas: no disponible.
- Despliegue: `llama-server`, Ollama, GGUF v3.
- Throughput reportado: 100,28 tok/s (condiciones no especificadas).

## Comparativa con modelos similares

No disponible. No se han identificado herramientas comparables en la información proporcionada.

## Limitaciones y advertencias

- La información procede únicamente de la model card del autor; no hay verificación independiente de las cifras.
- El repositorio no contiene pesos de modelo; es un toolkit de sistemas.
- Dependencia de Linux: el acelerador `LD_PRELOAD` no es portable a macOS ni Windows.
- El script de instalación remoto (`curl | bash`) implica riesgos de seguridad; conviene auditarlo antes de ejecutarlo.
- Las guardas de seguridad (`! -L`, UID, `022`) deben revisarse en entornos multiusuario.
- Licencia Apache-2.0 declarada en la model card, pero el campo de licencia del repositorio Hugging Face figura como "no disponible"; conviene verificar antes de uso comercial.
- Sin datos sobre sesgos, alucinación o limitaciones de idioma del modelo subyacente.
- El modelo objetivo (`Qwen4-35B-A3B-ZeroSpine-512K`) se distribuye en ModelScope y GitHub, no en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue/gguf-zerospine-toolkit
- Modelo objetivo en ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- GitHub del modelo: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Hugging Face del modelo: https://huggingface.co/qingblue/Qwen4-35B-A3B-ZeroSpine-512K
- Sitio del autor: https://qing.blue
- GitHub del autor: https://github.com/qingblue-ai
