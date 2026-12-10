# SC117/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B-Basalt de jesdga, que a su vez parte del Qwen4-35B-A3B de Qwen. Se trata de un modelo de mezcla de expertos (MoE) de 35B de parametros totales con 3B activos, e incluye Vision, MTP (multi-token prediction) y RadixArk DFlash 2. La modificacion consiste en un "tensor-transplant" in-place con el formato propietario BASALTMF v2, aplicando una receta Rank-2 denominada P3 sobre los pesos en BF16 sin perdida.

El autor, SC117, aplica la tecnica de abliteration unicamente sobre los 78 escritores del flujo residual en las capas L8-L33 (52 matrices dense_i8 y 6.656 expertos enrutados NVFP4 en down_proj y s_down), dejando intactas las 14 capas de expertos no objetivo (L0-L7, L34-L39) y todas las proyecciones gate/up. El resultado es un modelo descensurado orientado a red-teaming y evaluacion de seguridad, empaquetado en formato nativo NVFP4 para GPUs NVIDIA Blackwell.

La relevancia actual radica en su especializacion: requiere hardware Blackwell (sm_120/sm_121, serie RTX 50) de forma obligatoria, y ofrece releases companeras en GGUF para arquitecturas anteriores. La licencia Apache 2.0 permite uso comercial, aunque el caracter descensurado lo hace inadecuado para despliegues de produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con Vision y MTP, formato BASALTMF v2 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (tensor-transplant); GGUF UD (8 niveles + Rank-2 LoRA); GSQ-RCO GGUF (12-16 GB VRAM) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BASALTMF v2), GGUF (releases companeras) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35B de parametros totales y 3B activos por token, construida sobre Qwen4-35B-A3B. Incorpora una tabla PLE (probablemente parameter-level embedding o similar) de 20,5B en cuantizacion IQ4_NL, ademas de Vision y MTP (multi-token prediction) con RadixArk DFlash 2. La libreria propietaria "basalt" v0.7.1 compila exclusivamente para capacidad de computo Blackwell 12.0/12.1 y rechaza arquitecturas anteriores al arranque.

El proceso de abliteration se realizo mediante un tensor-transplant in-place sobre el modelo base, usando una receta Rank-2 P3 desde BF16 sin perdida. Solo se modificaron los 78 escritores del flujo residual en las capas L8-L33: 52 matrices dense_i8 y 6.656 expertos enrutados NVFP4 en down_proj y s_down. Las 14 capas de expertos no objetivo (L0-L7 y L34-L39), todas las proyecciones gate_proj/up_proj/s_gate/s_up y los ceros finales permanecen byte-identicos (±0 B). El 7 de diciembre de 2026 se sincronizaron los pesos MTP upstream (9d50f2fa) con verificacion SHA-256 dual exacta.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling (heredado del base).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues limitadas a ingles y chino.
- Descensurado: sin rechazos ante contenido sensible, orientado a red-teaming.
- Multi-token prediction (MTP) para decodificacion especulativa acelerada.
- Vision integrada para tareas multimodales.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo descensurado permite generar respuestas ante prompts adversarios sin filtros, util para auditar la robustez de sistemas de moderacion y comparar el comportamiento del base frente a la variante abliterated.
- Investigacion sobre abliteration: sirve como referencia para estudiar el efecto de modificar solo los escritores del flujo residual en L8-L33 y medir la degradacion de capacidades frente al modelo original.
- Generacion de codigo en pipelines internos: los 3B activos reducen el coste por token y el soporte de tool calling permite integrarlo en asistentes de CI/CD, siempre con revision humana.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer y razonar sobre contenido de imagenes y texto combinados en tareas de analisis documental.
- Asistentes conversacionales en ingles y chino: para prototipos donde el contenido sensible no sea un requisito de filtrado, con contexto multi-turno.
- Experimentacion con decodificacion especulativa: el MTP con RadixArk DFlash 2 permite medir aceleraciones de throughput en hardware Blackwell frente a decodificacion autoregresiva estandar.
- Evaluacion comparativa de cuantizaciones: las releases UD-GGUF y GSQ-RCO permiten comparar calidad entre NVFP4 nativo y GGUF de 12-16 GB en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 77,4 GB en formato NVFP4; la release GSQ-RCO GGUF ocupa 12-16 GB de VRAM.
- GPU obligatorias para el formato nativo: NVIDIA Blackwell sm_120/sm_121 (serie RTX 50). El runtime rechaza arquitecturas anteriores al arranque.
- Para RTX 40/30, AMD o Apple Silicon: usar las releases companeras UD-GGUF (8 niveles + Rank-2 LoRA) o GSQ-RCO-GGUF.
- Despliegue: libreria basalt v0.7.1 para el formato nativo; llama.cpp u otros runners GGUF para las releases companeras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B | 3B | no disponible | Apache 2.0 | NVFP4 nativo, solo Blackwell, descensurado |
| jesdga/Qwen4-35B-A3B-Basalt | 35B | 3B | no disponible | no disponible | Modelo base sin abliteration |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | Modelo original de Qwen |

## Limitaciones y advertencias

- Modelo descensurado: no aplica rechazos ante contenido sensible; inadecuado para produccion sin capas de moderacion externas.
- Requiere hardware Blackwell en el formato nativo; en otras GPUs es obligatorio usar las releases GGUF companeras.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo elevado de alucinacion y de generar contenido danino por la eliminacion de alineamiento.
- La abliteration puede degradar capacidades respecto al modelo base; no se han publicado benchmarks que lo cuantifiquen.
- Longitud de contexto no documentada en la informacion disponible.
- La libreria basalt es propietaria y versionada (v0.7.1); cambios de version pueden romper la compatibilidad de pesos.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo descensurado conlleva responsabilidad legal sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/README.zh-CN.md
