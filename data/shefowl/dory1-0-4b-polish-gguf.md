# shefowl/Dory1.0-4B-Polish-GGUF

## Resumen

Dory1.0-4B-Polish-GGUF es la versión cuantizada en formato GGUF de Dory1.0-4B-Polish, una adaptación al polaco del modelo NVIDIA Nemotron-Labs Dory1.0-4B. El autor de la cuantización es shefowl, que no tiene relación con NVIDIA. El modelo base resuelve generación de texto conversacional y está orientado a un uso bilingüe polaco-inglés, con 3.975.229.440 parámetros totales (aproximadamente 4B).

La relevancia de esta ficha está en que el formato GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, pero con una salvedad importante: la rama principal (mainline) de llama.cpp todavía no soporta la arquitectura Dory, y existe un PR abierto (#30306) para añadirla. Por tanto, estos ficheros solo funcionan con el fork de llama.cpp que NVIDIA emplea en su propia model card (brianchmielNV/llama.cpp, commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce). Herramientas como Ollama o LM Studio no cargarán estos pesos hasta que el soporte llegue a mainline.

El repositorio incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) más una importance matrix calculada sobre texto polaco. El modelo está pensado para decodificación greedy y con el modo de razonamiento desactivado, ya que así fue ajustado y evaluado según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Dory de NVIDIA Nemotron-Labs; detalles en la card del modelo base) |
| Parámetros totales | 3.975.229.440 (aproximadamente 4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; los ejemplos de uso emplean `-c 4096` y las evaluaciones de cuantización usan contexto 2048 |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (más imatrix-pl.gguf) |
| Idiomas soportados | pl (polaco), en (inglés) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (base en BF16, según la comparación KLD de la card) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de identificarlo como parte de la familia Dory de NVIDIA Nemotron-Labs y de mencionar un mecanismo de "loops" (bucles) almacenado en el fichero GGUF. La model card indica que el modelo almacena dos bucles y que se puede modificar con `--override-kv "dory.num_loops=int:1"` en un rango de 1 a 4; el ajuste con el que fue entrenado y evaluado es de 2 bucles. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

En cuanto al proceso de cuantización, la importance matrix se calculó sobre texto polaco y las métricas KLD y de coincidencia del token superior se midieron frente a la conversión BF16 sobre texto polaco e inglés reservado (held-out), con contexto 2048. El modelo fue ajustado y evaluado con el razonamiento desactivado y decodificación greedy, lo que constituye una indicación relevante sobre cómo debe desplegarse.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Modo de razonamiento configurable (la card recomienda desactivarlo, `--reasoning off`, por ser el ajuste de entrenamiento y evaluación).
- Control del número de bucles internos (1 a 4) mediante override de clave-valor en llama.cpp.
- Soporte de plantilla de chat con `--jinja`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente conversacional en polaco: el modelo está adaptado específicamente al polaco y puede gestionar diálogos multi-turno mediante `llama-server` con plantilla Jinja, lo que lo hace adecuado para prototipos de atención al cliente en ese idioma.
- Despliegue en hardware de consumo: la cuantización Q4_K_M ocupa 2,4 GB, por lo que puede ejecutarse en GPU de gama media o incluso en CPU con el fork de llama.cpp, facilitando pruebas locales sin infraestructura dedicada.
- Evaluación de cuantizaciones para investigación: el repositorio incluye métricas KLD y de coincidencia del token superior por cuantización, útil para estudiar el impacto de la cuantización en un idioma de recursos medios como el polaco.
- Traducción y generación bilingüe polaco-inglés: al soportar ambos idiomas, puede emplearse en tareas de parafraseo o generación asistida entre ambos.
- Experimentación con arquitecturas no estándar: dado que requiere un fork específico de llama.cpp, sirve para investigar el comportamiento de la familia Dory y del mecanismo de bucles en entornos controlados.
- Generación de texto con decodificación determinista: al estar ajustado para greedy decoding (`--temp 0`), encaja en escenarios donde se requiere reproducibilidad, como pruebas automatizadas de pipelines de generación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KLD y coincidencia del token superior) frente a la conversión BF16, con contexto 2048:

| Fichero | Tamaño | KLD pl | Mismo token superior pl | KLD en |
|---|---:|---:|---:|---:|
| Dory1.0-4B-Polish-Q8_0.gguf | 4,2 GB | 0,002 | 97,6% | 0,001 |
| Dory1.0-4B-Polish-Q6_K.gguf | 3,3 GB | 0,014 | 93,6% | 0,008 |
| Dory1.0-4B-Polish-Q5_K_M.gguf | 2,8 GB | 0,017 | 92,9% | 0,010 |
| Dory1.0-4B-Polish-Q4_K_M.gguf | 2,4 GB | 0,036 | 89,7% | 0,022 |

La card señala que el polaco pierde más que el inglés en todos los tamaños y que Q4_K_M eleva la perplejidad en polaco un 1,9%. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB (Q4_K_M), 2,8 GB (Q5_K_M), 3,3 GB (Q6_K) y 4,2 GB (Q8_0), más overhead del contexto y del runtime.
- GPU recomendadas: no se especifican en la información; el ejemplo de compilación usa CUDA (`-DGGML_CUDA=ON`) y también se documenta compilación para AMD con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1100` y para CPU.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs consumer con al menos 4-6 GB de VRAM, incluidas RTX 3060 y superiores.
- Opciones de despliegue: exclusivamente el fork brianchmielNV/llama.cpp en el commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce (llama-server, llama-cli). Ollama, LM Studio y otras herramientas basadas en mainline no cargarán los ficheros hasta que se integre el PR #30306.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con alternativas. Como referencia estructural, se puede contrastar con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| Dory1.0-4B-Polish-GGUF | ~4B | no disponible | pl, en | OpenMDW-1.1 | GGUF |
| Dory1.0-4B-Polish (base) | ~4B | no disponible | pl, en | OpenMDW-1.1 | BF16 (según card) |
| NVIDIA Nemotron-Labs Dory1.0-4B (origen) | ~4B | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Soporte limitado: requiere un fork específico de llama.cpp; mainline, Ollama y LM Studio no cargan estos pesos todavía (PR #30306 abierto).
- El modelo es una adaptación no oficial y no está afiliado a NVIDIA.
- El polaco sufre mayor degradación que el inglés al cuantizar; en Q4_K_M la perplejidad en polaco sube un 1,9%.
- Ajustado y evaluado con razonamiento desactivado y decodificación greedy; usarlo con otras configuraciones puede degradar la calidad.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos de este tamaño.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: solo se declaran pl y en; la longitud de contexto no está confirmada.
- Licencia OpenMDW-1.1: conviene revisar sus términos para uso comercial antes de desplegar en producción.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shefowl/Dory1.0-4B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/Dory1.0-4B-Polish
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Fork de llama.cpp usado: https://github.com/brianchmielNV/llama.cpp (commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce)
- PR de soporte en mainline: https://github.com/ggml-org/llama.cpp/pull/30306
