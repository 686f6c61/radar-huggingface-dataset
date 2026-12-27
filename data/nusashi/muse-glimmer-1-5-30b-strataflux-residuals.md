# nusashi/Muse-Glimmer-1.5-30B-StrataFlux-Residuals

## Resumen

Muse-Glimmer-1.5-30B-StrataFlux-Residuals es un repositorio de parches residuales en formato GGUF y de un perfil `.sfp` de cuantización dinámica (strataflux.profile.v1) para el modelo base `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por el autor `nusashi` y derivado originalmente de un modelo de Meta Superintelligence Labs. No contiene el modelo completo: es un sidecar que acompaña a un GGUF base concreto (`Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf`) y a un drafter DFlash-2 para decodificación especulativa, ejecutado sobre el fork `llama.cpp-StrataFlux`.

El problema que resuelve es la pérdida de calidad de la cuantización agresiva IQ2_XS: los parches recuperan hasta el 79,0 % de la brecha de NLL entre el base IQ2_XS y una cuantización de referencia UD-Q4_K_XL, manteniendo el modelo en 16 GB de VRAM. Según las métricas del autor en una RTX 5060 Ti de 16 GB, la configuración con parche completo alcanza 56,38 tok/s en generación de código (93,24 tok/s con `dp=0.70`) frente a 17,27 tok/s de UD-Q4_K_XL con DFlash-2.

El repositorio ocupa 12,9 GB y los metadatos del Hub declaran 10.642.784.256 parámetros en los pesos. Licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como tal; los parches se aplican sobre un GGUF base de tipo transformer (inferido del uso de llama.cpp y de capas indexadas 0-51); el repositorio no es un modelo autónomo sino parches residuales GGUF |
| Parametros totales | 10.642.784.256 (metadatos del Hub para el repositorio); el nombre del modelo base indica "30B" |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (configuración probada en las mediciones del autor); no se declara la longitud máxima del modelo base |
| Tipos de cuantizacion | Base: IQ2_XS, IQ3_S; referencia: UD-Q4_K_XL; parches residuales variable-qtype entre BF16 e IQ2_XS; claves/valores probados en q8_0 |
| Idiomas soportados | No disponibles (las mediciones del autor usan inglés y japonés, pero no se declara lista oficial) |
| Licencia | Apache 2.0 (modelo); runtime `llama.cpp-StrataFlux` bajo MIT |
| Formato de pesos | GGUF (worst-case alignment de 4096 bytes en los parches) más perfil `.sfp` (`strataflux.profile.v1`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: distribuye dos parches residuales de cuantización variable (`muse30b_rco8g_residual.gguf` con 312 tensores y 8.191 MiB, y `muse30b_rco4g_residual.gguf` con 154 tensores y 4.093 MiB) y un perfil persistente multidominio de 57 KiB (`muse30b_rco8g_multidomain.sfp`) que se usa para seleccionar el Tier 0 de VRAM dinámicamente. Los parches se aplican en tiempo de inferencia sobre las capas del modelo base mediante la extensión `--residual-patch` de `llama.cpp-StrataFlux`, lo que permite recuperar precisión en tensores seleccionados sin duplicar el modelo completo.

La innovación técnica destacable es la combinación de tres piezas: parches residuales alineados a 4096 bytes, un "Disagreement Gate" que decide cuándo aplicar los residuales según la distribución del drafter DFlash-2, y una decodificación especulativa mixta (`draft-dflash2,ngram-cache`) con hasta 15 tokens de borrador. El entrenamiento del modelo base (datos, tokens, RLHF o DPO) no se describe en la información disponible.

## Capacidades

- Generación de código: el autor mide específicamente tok/s en generación de código (`code`), con 52 de 52 capas en VRAM a contexto 8192.
- Generación de texto largo en prosa: evaluación `jp_essay` sobre ensayo en japonés.
- Reducción de NLL respecto a la cuantización agresiva: 1.194961 frente a 1.328929 de base IQ2_XS en `panel_eval` (2.040 tokens), es decir, 79,0 % de recuperación.
- Decodificación especulativa con drafter DFlash-2 y caché n-grama.
- Gate dinámico de residuales con umbrales configurables (`--residual-gate-threshold`, `--residual-gate-disagree-margin`, `--residual-gate-draft-prob`).
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.
- Etiquetas think: no mencionadas en la información disponible.

## Casos de uso

- Generación de código en local sobre GPU de consumo: el parche `rco8g` con `dp=0.70` alcanza 93,24 tok/s en `code` en una RTX 5060 Ti de 16 GB, lo que lo hace apto para autocompletado interactivo en IDE sin depender de la nube.
- Servidor de inferencia de bajo coste en una sola GPU de 16 GB: la configuración a contexto 8192 mantiene 52/52 capas en VRAM con 56 tok/s, permitiendo servir peticiones con un presupuesto de VRAM de 512 MiB para el Tier 0.
- Ajuste de calidad en instalaciones con RAM de sistema limitada: `rco4g` reduce el uso a unos 4 GiB en lugar de unos 8 GiB, recuperando el 50,1 % del gap de NLL, útil en máquinas con 16 GB de RAM.
- Evaluación de pipelines de cuantización: los parches sirven como referencia para medir cuánto NLL se recupera con técnicas residuales frente a una cuantización estándar como UD-Q4_K_XL.
- Flujos multilingües inglés-japonés: las pruebas del autor cubren código y japonés, por lo que puede emplearse en generación de contenido japonés con límite de calidad declarado (13,61-16,33 tok/s en `jp_essay`).
- Integración en el runtime propio: cualquier despliegue debe pasar por `llama.cpp-StrataFlux` con CUDA habilitado (`-DGGML_CUDA=ON`), lo que lo encaja en entornos de laboratorio o investigación que ya usen ese fork.

## Benchmarks y rendimiento

Medido por el autor en RTX 5060 Ti 16 GB, `n_ctx=2048`, `-ctk q8_0 -ctv q8_0`, `n_predict=128`, `temperature=0.0`:

| Configuración | `code` (tok/s) | `jp_essay` (tok/s) | `panel_eval` NLL (2.040 tok) | Recuperación |
|---|---|---|---|---|
| Base (`IQ2_XS`) | no disponible | no disponible | 1.328929 | 0 % |
| StrataFlux Phase 6 (`rco8g`, `dp=0.50`) | 56,38 | 16,33 | 1.194961 | 79,0 % |
| StrataFlux Phase 6 (`rco8g`, `dp=0.70`) | 93,24 | 13,61 | 1.194961 | 79,0 % |
| GSQ-RCO IQ3_S + DFlash-2 (40/52 capas) | 26,82 | 6,35 | 1.198422 | 76,9 % |
| UD-Q4_K_XL + DFlash-2 (32/52 capas) | 17,27 | 3,95 | 1.159319 | 100,0 % |
| UD-Q4_K_XL standalone (38/52 capas) | 4,67 | 4,65 | 1.159319 | 100,0 % |

A `n_ctx=8192`, StrataFlux Phase 6 (`dp=0.50`) mantiene 52/52 capas en VRAM con 55,98 tok/s en `code` y 12,21 tok/s en `jp_essay`, con un delta de memoria compartida WDDM de 4,18 MiB (considerado PASS por el autor).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM pico con `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS` + DFlash-2 + Tier 0 de 512 MiB: 13.763-13.910 MiB para `n_ctx` entre 2048 y 8192.
- GPU de referencia: RTX 5060 Ti 16 GB (margen escaso en Windows WDDM con carga de escritorio).
- Cabe en GPU de consumo de 16 GB; no hay datos para GPU de 12 GB o menos.
- Requiere la NVIDIA CUDA Toolkit correspondiente y compilar `llama.cpp-StrataFlux` con `-DGGML_CUDA=ON`.
- Despliegue mediante `llama-server` del fork `llama.cpp-StrataFlux`; no se menciona compatibilidad con vLLM, Ollama, TGI ni llama.cpp upstream.
- Throughput medido: 56,38-93,24 tok/s en código y 12,21-16,33 tok/s en prosa japonesa según configuración y contexto.
- RAM de sistema: aproximadamente 4 GiB con `rco4g` y aproximadamente 8 GiB con `rco8g`.

## Comparativa con modelos similares

| Configuración | Cuantización | Capas en VRAM | `code` (tok/s) | `panel_eval` NLL | Formato |
|---|---|---|---|---|---|
| Base IQ2_XS | IQ2_XS | no disponible | no disponible | 1.328929 | GGUF |
| StrataFlux (`rco8g`) | IQ2_XS + parche 8 GiB | 52/52 | 56,38-93,24 | 1.194961 | GGUF + `.sfp` |
| GSQ-RCO + DFlash-2 | IQ3_S | 40/52 | 26,82 | 1.198422 | GGUF |
| UD-Q4_K_XL + DFlash-2 | Q4_K_XL | 32/52 | 17,27 | 1.159319 | GGUF |
| UD-Q4_K_XL standalone | Q4_K_XL | 38/52 | 4,67 | 1.159319 | GGUF |

No se han encontrado en la información disponible modelos externos comparables de la misma categoría.

## Limitaciones y advertencias

- Es un sidecar: no incluye el GGUF base, ni el drafter DFlash-2, ni las DLL de runtime CUDA, que el usuario debe obtener por separado.
- Los parches están atados exactamente a los pesos del base GGUF con el que se calcularon; emparejar `rco8g` o `rco4g` con otra cuantización o checkpoint invalida el resultado.
- Las URLs y hashes SHA-256 de los componentes requeridos aparecen como marcadores `<INSERT_...>` en la model card, por lo que no se pueden verificar desde el repositorio.
- El espacio de VRAM es ajustado en tarjetas de 16 GB bajo Windows WDDM con escritorio cargado.
- La recuperación de calidad es parcial (79,0 % con `rco8g`, 50,1 % con `rco4g`), no equivalente a UD-Q4_K_XL.
- Licencia Apache 2.0 con obligación de cumplir el `USAGE_POLICY.md` del modelo base; el runtime `llama.cpp-StrataFlux` tiene licencia MIT separada.
- Idiomas e idoneidad multilingüe no están declarados formalmente; las métricas se limitan a inglés y japonés.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- El repositorio no registra descargas ni likes, y el pipeline no está declarado.

## Enlaces

- Hugging Face: https://huggingface.co/nusashi/Muse-Glimmer-1.5-30B-StrataFlux-Residuals
- Repositorio del runtime `llama.cpp-StrataFlux`: https://github.com/nusashi/llama.cpp-StrataFlux
- Modelo base (referenciado): `meta-models/Muse-Glimmer-1.5-30B` (no se proporciona URL directa en la información disponible)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
