# S4MPL3BI4S/Qwen3.5-4B-Blood-Coding-Agent-GGUF

## Resumen

Qwen3.5-4B-Blood-Coding-Agent-GGUF es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario S4MPL3BI4S, orientado especificamente a la generacion y correccion de codigo en Blood, un lenguaje de programacion de sistemas en estado pre-alpha (v0.0.28) desarrollado por Anomaly. El ajuste incorpora sintaxis, idiomas, APIs de la biblioteca estandar, reparacion de diagnosticos del compilador y flujos de agente CLI de Blood, un conocimiento que el modelo base no podia tener porque Blood se publico despues de la fecha de corte del preentrenamiento.

El modelo parte de la arquitectura Qwen3_5ForConditionalGeneration, un backbone hibrido de Gated DeltaNet y atencion completa con 4.205.751.296 parametros y un codificador visual congelado. Se distribuye en GGUF (BF16, Q8_0 y Q4_K_M) para llama.cpp, junto con el proyector visual `mmproj-BF16.gguf`.

Su relevancia actual es doble: por un lado demuestra un caso de uso muy especializado (adaptar un modelo generalista a un lenguaje emergente mediante LoRA nativo en BF16); por otro, publica una evaluacion verificada por compilador (`blood check` y `blood test`) que muestra una mejora sustancial frente al modelo base en la tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: backbone hibrido Gated DeltaNet + atencion completa + codificador visual |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.5-4B, combina capas de Gated DeltaNet con capas de atencion completa en un backbone de lenguaje hibrido, e incluye un codificador visual para tareas de imagen-texto a texto. El ajuste se realizo mediante LoRA nativo en BF16 con rango `r=32`, `alpha=64` y dropout `0.05`, aplicado a las 32 capas de lenguaje (proyecciones `q/k/v/o_proj` de atencion completa, `in_proj_qkv/z/a/b` y `out_proj` de Gated DeltaNet, y `gate/up/down_proj` del MLP). El modulo `model.visual.*` se mantuvo estrictamente congelado, con una diferencia maxima absoluta de 0.0 tras el merge.

El conjunto de entrenamiento consta de 1.954 ejemplos de entrenamiento y 131 de validacion (aproximadamente 1.420.900 tokens) que combinan tareas originales de Blood v0.0.28 verificadas por compilador, pares de diagnostico-a-correccion reales de `blood check`, traducciones verificadas de Rust a Blood, trayectorias de agente multi-turno con tool calling XML (`read_file`, `write_file`, `run_command`), y preguntas y respuestas sobre documentacion, codigos de error, idiomas y paquetes oficiales. El enmascarado de perdida es por token exacto, solo sobre el asistente, preservando tanto el modo thinking (`enable_thinking=true`) como el modo directo (`enable_thinking=false`).

El entrenamiento se estructura en dos etapas: una primera etapa de 3 epocas (366 pasos, `lr=1.5e-4` coseno) que reduce la perdida de validacion de 1.23038 (perplejidad 3.423) a 0.72921 (perplejidad 2.073), y una segunda etapa de 54 pasos (`lr=5e-5`) sobre 296 ejemplos verificados por compilador para calibrar disciplina de instrucciones y casos limite.

## Capacidades

- Generacion de codigo en el lenguaje Blood v0.0.28 con sintaxis, idiomas, tipos lineales, efectos tipados (`needs`, `provide`, `layer`), contratos (`requires`/`ensures`), concurrencia estructurada (`scope`, `fork`, `all`, `race`) y tipos refinados `where`.
- Reparacion de diagnosticos del compilador `blood check`, incluyendo errores de propiedad, movimientos, vistas, efectos, tipos lineales y cierres.
- Traduccion de Rust a Blood verificada.
- Tool calling mediante XML para acciones de agente: `read_file`, `write_file` y `run_command`.
- Flujos de agente multi-turno con trayectorias de codigo, ejecucion de `blood check` y `blood test`.
- Modo de razonamiento (thinking) mediante etiquetas think, activable con `enable_thinking=true`, y modo directo con `enable_thinking=false`.
- Capacidad multimodal de entrada imagen-texto a texto, heredada del codificador visual congelado (se distribuye el proyector `mmproj-BF16.gguf`).
- Generacion de funciones, modulos y suites de tests unitarios idiomaticos.

## Casos de uso

- Migracion de codigo Rust a Blood: el modelo traduce funciones y modulos Rust a Blood v0.0.28 respetando los tipos lineales y los efectos tipados, reduciendo el trabajo manual en proyectos que adoptan el lenguaje emergente.
- Reparacion automatica de errores de compilacion: integrado en un bucle de agente que ejecuta `blood check`, lee el diagnostico y propone una correccion, acelerando la iteracion de desarrolladores que empiezan con Blood.
- Asistente de codigo en editor: al ejecutarse en llama.cpp con `--jinja -c 8192` y tool calling XML, puede atender peticiones de lectura y escritura de archivos y ejecutar comandos de verificacion dentro del IDE.
- Generacion de suites de tests unitarios: el modelo produce funciones con tests verificados por `blood test`, util para mantener cobertura en bibliotecas Blood.
- Formacion y documentacion didactica: al haber sido entrenado con la documentacion oficial y los codigos de error de Blood v0.0.28, puede responder preguntas sobre idiomas, paquetes y errores habituales.
- Evaluacion de pipelines de modelos pequeños de codigo: al publicar resultados verificados por compilador frente al modelo base, sirve como referencia para comparar tecnicas de LoRA en dominios emergentes.
- Prototipado en entornos locales: con sus variantes Q4_K_M (2,55 GB) y Q8_0 (4,17 GB), es desplegable en estaciones de trabajo con GPU de consumo para tareas de generacion de codigo Blood sin conexion.

## Benchmarks y rendimiento

Evaluacion verificada por compilador sobre 40 tareas Blood v0.0.28 excluidas del entrenamiento, en modo `temperature=0`:

| Modelo / variante | Modo | `blood check` | `blood test` Pass@1 |
|---|---|---:|---:|
| `base_qwen35_4b_thinking` | Thinking | 0/40 (0,0 %) | 0/40 (0,0 %) |
| `base_qwen35_4b_direct` | Direct | 4/40 (10,0 %) | 4/40 (10,0 %) |
| `ft_blood_bf16_direct` | Direct | 21/40 (52,5 %) | 20/40 (50,0 %) |
| `ft_blood_s2_ckpt54_direct` | Direct | 30/40 (75,0 %) | 29/40 (72,5 %) |
| `ft_blood_s2_ckpt54_thinking` | Thinking | 30/40 (75,0 %) | 29/40 (72,5 %) |
| `gguf_q8_0_direct` | Direct | 30/40 (75,0 %) | 29/40 (72,5 %) |
| `gguf_q4_k_m_direct` | Direct | 28/40 (70,0 %) | 27/40 (67,5 %) |

Desglose por categoria de `gguf_q8_0_direct` (4 tareas por categoria):

| Categoria | `blood check` | `blood test` Pass@1 |
|---|---:|---:|
| `bytes_text_json` | 3/4 (75 %) | 2/4 (50 %) |
| `closures_hof` | 2/4 (50 %) | 2/4 (50 %) |
| `concurrency_sync` | 2/4 (50 %) | 2/4 (50 %) |
| `effects_services` | 4/4 (100 %) | 4/4 (100 %) |
| `failures_errors` | 2/4 (50 %) | 2/4 (50 %) |
| `linear_defer` | 4/4 (100 %) | 4/4 (100 %) |
| `ownership_views` | 3/4 (75 %) | 3/4 (75 %) |
| `patterns_control` | 4/4 (100 %) | 4/4 (100 %) |
| `repair_translation` | 3/4 (75 %) | 3/4 (75 %) |
| `types_traits_contracts` | 3/4 (75 %) | 3/4 (75 %) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 aproximadamente 8,5 GB (pesos de 7,85 GB mas overhead), Q8_0 aproximadamente 4,5 GB, Q4_K_M aproximadamente 3 GB. Si se usa la capacidad multimodal, habria que sumar el proyector `mmproj-BF16.gguf` de 0,63 GB.
- GPU recomendadas: con Q8_0 o Q4_K_M cabe en GPU de consumo tipo RTX 3060 12 GB, RTX 4070 o superiores; BF16 requiere GPU de aproximadamente 12-16 GB; para despliegue en servidor, A100 40 GB, H100 o L4 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y Q8_0, segun la estimacion de pesos.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) y llama.cpp con soporte Jinja (`--jinja -c 8192`); Ollama y TGI admiten GGUF de forma indirecta segun la documentacion general, aunque no consta en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el comando de referencia usa `-c 8192` para el contexto de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks Blood | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-4B-Blood-Coding-Agent-GGUF | 4,2 B | No disponible | 29/40 Pass@1 (Q8_0) | Apache 2.0 | GGUF en llama.cpp |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | 0/40 thinking; 4/40 direct | Apache 2.0 | Hugging Face |
| Fine-tune Blood BF16 directo (`ft_blood_s2_ckpt54_direct`) | 4,2 B | No disponible | 29/40 Pass@1 | Apache 2.0 | Variante interna del autor |
| Otros modelos de codigo generalistas de 4 B | No disponible | No disponible | No disponible en la informacion | No disponible | No disponible |

No se dispone en la informacion de modelos comparables de la misma categoria (agentes de codigo en Blood) para una comparativa externa.

## Limitaciones y advertencias

- El modelo esta hiperespecializado en Blood v0.0.28; su rendimiento en otros lenguajes no esta documentado y, al ser un ajuste fino sobre una base de 4 B, la retencion de capacidades generales es un riesgo.
- Blood es un lenguaje pre-alpha (v0.0.28) y sus especificaciones pueden cambiar; los datos de entrenamiento quedan ligados a esa version concreta.
- No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) ni datos sobre sesgos; la evaluacion se limita a 40 tareas de Blood.
- El riesgo de alucinacion existe igual que en el modelo base, especialmente en APIs de bibliotecas no cubiertas en los datos de entrenamiento.
- Las categorias `closures_hof`, `concurrency_sync` y `failures_errors` obtuvieron un 50 % de exito en la evaluacion, lo que sugiere un margen de mejora en esas areas.
- El uso comercial se ampara en la licencia Apache 2.0 heredada del modelo base; no constan restricciones adicionales en la informacion proporcionada.
- El repositorio registra 0 descargas y 1 like en el momento de la ficha, por lo que la base de usuarios y el soporte son practicamente nulos.
- El enmascarado de perdida preserva el modo thinking y el modo directo, pero el modelo se evaluo con `temperature=0` y `-c 8192`; no hay datos sobre el rendimiento con contextos mas largos.
- La capacidad multimodal se hereda de la matriz congelada; no se han publicado evaluaciones específicas de vision con el proyector `mmproj-BF16.gguf`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S4MPL3BI4S/Qwen3.5-4B-Blood-Coding-Agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del lenguaje Blood: https://github.com/anomalyco/blood
