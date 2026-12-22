# Sunny6938/Qwen4-35B-A3B-Unbound-Thai-Agent-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Thai-Agent-GGUF es una cuantización GGUF en dos variantes (`C1` y `C2`) del modelo base `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, un derivado "uncensored" (abliterated) de `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. El autor de la cuantización es Sunny6938, y el foco declarado es el soporte de tailandés y de flujos de agente con tool calling. El modelo tiene 35.896.231.808 parámetros totales según los metadatos del Hub, y su nombre indica una arquitectura MoE con aproximadamente 3B de parámetros activos.

La relevancia de esta ficha radica en el detalle poco habitual de la cuantización: el autor documenta asignación híbrida por tensor (Q6_K, IQ4_XS, IQ3_S, Q8_0, F32 y BF16 en capas concretas), una imatrix personalizada para tailandés y agentes, y métricas de degradación frente a BF16 (PPL, KLD, Top-1) además de una comparativa de velocidad en CPU AVX2. No obstante, se trata de un repositorio con 0 descargas y 1 like en el momento de la consulta, y la model card no aporta datos de arquitectura del modelo base más allá de las etiquetas `moe`, `imatrix` y `hybrid-quant`.

Un punto crítico es que el modelo requiere un archivo auxiliar separado de tabla de búsqueda PLE (`engram-IQ4_NL.gguf_file`, 10.73 GiB) que debe cargarse con el flag `--ple`; sin él, la inferencia falla o produce salidas corruptas. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas `moe`, `qwen4_moe`, `qwen4exp`; detalles de capas no disponibles) |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | aproximadamente 3B (según el sufijo `A3B` del nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF híbrido por tensor: Q6_K, IQ4_XS, IQ3_S, Q8_0, F32 (`ssm_beta_alpha`), BF16 (`blk.1.ple_conv1d`); PLE en IQ4_NL |
| Idiomas soportados | tailandés (th), inglés (en), multilingüe |
| Licencia | Apache-2.0 (con NOTICE y LICENSE heredados de nokeepai y Alibaba Cloud) |
| Formato de pesos | GGUF (dos variantes: `C1` de 22.72 GiB y `C2` de 20.05 GiB, más PLE de 10.73 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de las etiquetas `moe`, `qwen4_moe` y `qwen4exp`. Los detalles que sí aparecen indican una arquitectura con componentes diferenciados: capas QSA (10 capas), capas GDN (26 en `C1`, 27 en `C2`), un cabeza MTP en `blk.40`, hiperconexiones (`Hyper-Connections`), y una tabla de búsqueda de "engram" o PLE (Probabilistic Lookup Embedding) que se carga como archivo separado con `--ple`. El autor menciona también tensores `ssm_beta_alpha` en F32 y `blk.1.ple_conv1d` en BF16, lo que sugiere componentes de tipo SSM o híbridos junto a la atención.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. El modelo base `Qwen4-35B-A3B-Unbound` se describe como "uncensored / abliterated", es decir, con las capas de rechazo reducidas mediante técnicas de abliteration, pero no se documenta el procedimiento. La cuantización se realizó con imatrix personalizada para tailandés y agentes, con 911 tensores no-PLE y 0/41 desajustes de tipo `gate`/`up` en expertos enrutados, lo que el autor presenta como garantía de coherencia estructural.

## Capacidades

- Generación de texto conversacional en tailandés, inglés y multilingüe.
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Orientado a flujos de agente y razonamiento multi-paso (etiqueta `agent`).
- Razonamiento matemático y generación de código: el autor reporta una suite combinada de Math + Code con 65 ítems, donde `C1` obtiene 65/65 y `C2` 61/65.
- Capacidad multilingüe declarada, con foco explícito en tailandés.
- Modo "unbound" o sin censura: reduce rechazos de seguridad del modelo base.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente en tailandés: el modelo está ajustado con imatrix específica para tailandés y mantiene una degradación de PPL de solo +0.71% frente a BF16 en la variante `C1`, lo que lo hace adecuado para conversaciones multi-turno en ese idioma siempre que se valide la ventana de contexto real (no documentada).
- Agentes con tool calling en producción: las etiquetas `agent` y `tool-calling` y la naturaleza "unbound" lo orientan a orquestación de herramientas; debe desplegarse con listas blancas estrictas de herramientas y aprobación humana en el bucle (HITL) por el riesgo de inyección indirecta de prompts.
- Generación de código asistida en pipelines de CI/CD: el autor reporta 65/65 en la suite Math + Code para `C1`, lo que permite integrarlo como generador de parches o tests, aunque sin benchmarks públicos estándar (HumanEval, GSM8K) no es posible compararlo con modelos de referencia.
- Despliegue en equipos con 32 GB de RAM: la variante `C1` está pensada para sistemas de 32 GB (33.45 GiB totales con PLE) y `C2` como alternativa de menor huella (30.78 GiB), lo que permite ejecución local en portátiles con GPU consumer como la RTX 5050 citada por el autor.
- Evaluación de cuantizaciones: el repositorio documenta PPL, KLD, Top-1 y velocidad en CPU AVX2, por lo que sirve como caso de estudio reproducible de cuantización híbrida por tensor con imatrix.
- Procesamiento de documentos y tickets en tailandés con extracción de acciones: el soporte de tool calling y el enfoque multilingüe permiten construir agentes que lean correos o tickets y propongan acciones, siempre con sandboxing y validación humana.
- Investigación sobre seguridad en modelos abliterated: al ser un modelo sin censura con advertencia explícita de inyección de prompts, es útil para estudiar robustez de agentes frente a ataques indirectos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor de la cuantización, comparando `C1` y `C2` frente a BF16 en tailandés y en una suite propia. No hay resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Metrica | C1 | C2 | BF16 (referencia) |
|---|---|---|---|
| Thai PPL | 10.1351 (+0.71%) | no disponible (+5.42% según el texto) | 10.0633 |
| Thai Mean KLD | 0.03735 | 0.07978 | 0 |
| Thai Top-1 | 92.45% | 87.89% | no disponible |
| Math + Code (65 items) | 65/65 | 61/65 | no disponible |
| Total 5 suites | 175/175 | 171/175 | no disponible |
| Velocidad CPU AVX2 (mediana, -n 512) | 32.73 tok/s (28.53–34.34) | 24.41 tok/s (22.01–24.69) | no disponible |

El autor indica que la diferencia en Math + Code (65/65 frente a 61/65) no es estadísticamente significativa con McNemar exacto bilateral (p = 0.125, α = 0.05). Las pruebas de velocidad se realizaron en CPU AVX2 con 5 rondas intercaladas, cooldown de 25 segundos y sin descartar la primera ronda.

## Requisitos de hardware

- VRAM/RAM estimada: `C1` requiere 22.72 GiB para la parte principal más 10.73 GiB de PLE (33.45 GiB totales en disco); `C2` requiere 20.05 GiB más 10.73 GiB de PLE (30.78 GiB totales). El autor recomienda 32 GB de RAM para `C1`.
- GPU recomendadas: no se especifican modelos concretos; el autor cita una RTX 5050 en portátil para las mediciones de huella de RAM, pero las pruebas de velocidad son en CPU AVX2.
- Cabe en GPU consumer: sí, siempre que se disponga de suficiente memoria unificada o VRAM más RAM del sistema; con 32 GB de RAM se recomienda `C1`.
- Opciones de despliegue: llama.cpp (formato GGUF, flag `--ple` obligatorio para cargar la tabla engram); no se documentan vLLM, Ollama ni TGI. La model card advierte explícitamente de no usar el botón automático "Use this model" de Hugging Face porque no adjunta el archivo PLE.
- Latencia y throughput: mediana de 32.73 tok/s para `C1` y 24.41 tok/s para `C2` en CPU AVX2 con `-n 512`; no hay datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos ni de especificaciones de contexto para comparar con alternativas de la misma categoría. La comparación interna entre las dos variantes del propio repositorio es la siguiente:

| Aspecto | C1 | C2 |
|---|---|---|
| Tamano principal | 22.72 GiB | 20.05 GiB |
| Tamano total con PLE | 33.45 GiB | 30.78 GiB |
| Capas QSA (10) | Q6_K | Q6_K |
| Capas GDN | 26 en IQ4_XS | 27 en IQ3_S |
| Cabeza MTP (blk.40) | Q8_0 | Q4_K |
| Thai PPL vs BF16 | +0.71% | +5.42% |
| Velocidad CPU AVX2 | 32.73 tok/s | 24.41 tok/s |
| Uso recomendado | Principal en 32 GB RAM | Ahorro de memoria (~1.5–1.7 GiB menos) |

Como alternativas externas solo se puede citar el modelo base `nokeepai/Qwen4-35B-A3B-Unbound` y el original `Qwen/Qwen4-35B-A3B`, sin datos comparativos de rendimiento disponibles.

## Limitaciones y advertencias

- El modelo base es "uncensored / abliterated": reduce rechazos de seguridad y puede ejecutar acciones destructivas o no deseadas si se expone a inyección indirecta de prompts en correos, páginas web, tickets o salidas de herramientas.
- El autor advierte de que superar 20/20 en una suite sintética básica de inyección de prompts no implica protección completa frente a ataques adaptativos o del mundo real; en producción exige aprobación humana en el bucle, listas blancas estrictas de herramientas y sandboxing.
- Requiere obligatoriamente el archivo PLE separado (`engram-IQ4_NL.gguf_file`, 10.73 GiB) cargado con `--ple`; el uso del snippet automático de Hugging Face produce fallos o salidas corruptas.
- No hay información sobre longitud de contexto, datos de entrenamiento ni benchmarks públicos estándar, lo que impide evaluar su rendimiento frente a modelos de referencia.
- La variante `C2` degrada el tailandés de forma notable frente a BF16 (+5.42% de PPL y KLD de 0.07978, aproximadamente el doble que `C1`), por lo que no es adecuada si la calidad en tailandés es crítica.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin evidencia de uso comunitario ni validación independiente.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` de nokeepai y Alibaba Cloud conforme a la sección 4(d) de Apache-2.0.
- El modelo se distribuye solo en GGUF; no hay pesos safetensors en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sunny6938/Qwen4-35B-A3B-Unbound-Thai-Agent-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio GGUF del modelo base (origen del archivo PLE): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Sitio del autor del modelo base: https://nokeep.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
