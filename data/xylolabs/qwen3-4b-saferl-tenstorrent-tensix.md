# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El modelo conserva la arquitectura transformer densa de Qwen3-4B (4.000 millones de parametros) y sustituye parte de los pesos del decoder por formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b. El objetivo es doble: reducir el espacio en memoria y permitir la inferencia nativa en silicio Tenstorrent mediante tt-metal y TTNN, sin pasar por GPUs convencionales.

La relevancia de esta ficha radica en que es un ejemplo concreto de cuantizacion orientada a hardware especifico (no a GPU NVIDIA/AMD), con dos variantes empaquetadas en el mismo repositorio: BFP4 (2,822 GB empaquetados, KL media frente a BF16 de 0,0672) y BFP8 (4,639 GB, KL media de 0,00115). Ambas variantes mantienen el resto de pesos en bf16 y solo cuantizan las matrices del decoder, lo que permite un equilibrio entre fidelidad y huella de memoria.

El modelo base Qwen3-4B-SafeRL es una variante afinada de Qwen3-4B orientada a seguridad, con soporte de modo de razonamiento (etiquetas think) y ventana de contexto nativa de 32.768 tokens en la familia Qwen3. La licencia Apache 2.0 del modelo original se mantiene, aunque el empaquetado y las herramientas de Xylolabs anaden su propia documentacion de cambios en NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos del decoder en BFP4/BFP8 sobre Tensix |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B; no se especifica en la model card) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) para el decoder; resto en bf16 |
| Idiomas soportados | en, ko (segun tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json/quant8.json de metadatos) |
| Tamano empaquetado | BFP4: 2,822 GB; BFP8: 4,639 GB |
| KL media frente a BF16 | BFP4: 0,067215654; BFP8: 0,001148298 |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, TTNN) |
| Version de Transformers recomendada | 5.23.0 con PyTorch |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP. No es un modelo MoE ni hibrido; todos los parametros se activan en cada token. El modelo base Qwen3-4B-SafeRL anade un ajuste fino orientado a seguridad sobre Qwen3-4B, e incluye el modo de razonamiento de la familia Qwen3, controlable mediante la etiqueta `enable_thinking` en la plantilla de chat.

La innovacion de esta distribucion no esta en el entrenamiento, sino en el post-proceso de cuantizacion. Xylolabs aplica GPTQ con formatos block floating point nativos de Tensix (bfloat4_b y bfloat8_b), que representan cada bloque de valores con un exponente compartido y mantienen la mantisa en el numero de bits indicado. Solo se cuantizan las matrices del decoder; el resto de pesos (embeddings, cabezas, normas) permanecen en bf16. La model card reporta la divergencia KL frente al modelo BF16 sobre 16.240 posiciones puntuadas en textos en ingles y coreano (cuatro fragmentos de cada uno), lo que permite comparar la fidelidad de BFP4 y BFP8 de forma objetiva: BFP8 es aproximadamente 58 veces mas fiel que BFP4 en terminos de KL media.

No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset de SafeRL ni si hubo RLHF/DPO especifico en esta variante.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento multi-paso con modo de pensamiento activable (etiquetas think) mediante `enable_thinking` en la plantilla de chat.
- Generacion de codigo y matematicas (capacidades heredadas de Qwen3-4B).
- Soporte de plantilla de chat con roles system/user/assistant.
- Inferencia nativa en hardware Tenstorrent Tensix mediante TTNN y tt-metal.
- Ejecucion en PyTorch/Transformers 5.23.0 con `dtype="bfloat16"` y `device_map="auto"`.
- Empaquetado reproducible: scripts `pack_tensix.py` y `verify_grid.py` para validar el round-trip de los pesos cuantizados.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPUs Tensix mediante TTNN, lo que permite desplegar generacion de texto en hardware no-GPU con menor consumo energetico en entornos de borde o centros de datos con silicio Tenstorrent.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 2,822 GB empaquetados, lo que la hace adecuada para dispositivos con DRAM limitada en tarjetas Tensix o para escenarios donde el modelo completo en BF16 no cabe.
- Generacion de texto en ingles y coreano: util para asistentes bilingues o pipelines de traduccion EN-KO, dado que el modelo declara soporte para ambos idiomas.
- Razonamiento controlado: el modo de pensamiento permite activar o desactivar la cadena de razonamiento segun el caso, lo que es util en agentes que necesitan respuestas rapidas (sin thinking) o analisis profundos (con thinking).
- Prototipado de cuantizacion BFP: investigadores pueden usar este repositorio como referencia para evaluar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo, comparando la KL reportada con otras tecnicas de cuantizacion.
- Validacion de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la integridad de los pesos empaquetados antes de desplegarlos en produccion, lo que es util en CI/CD de modelos cuantizados.
- Fine-tuning ligero sobre el modelo base: al mantener la licencia Apache 2.0 y los pesos en safetensors, se puede partir del modelo base Qwen3-4B-SafeRL para ajustes posteriores y luego re-cuantizar con las herramientas de Xylolabs.

## Benchmarks y rendimiento

La model card solo reporta la divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| Xylolabs BFP4 | 2,822 | 0,067215654 | 16.240 |
| Xylolabs BFP8 | 4,639 | 0,001148298 | 16.240 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 requiere aproximadamente 2,8 GB de pesos empaquetados; BFP8, aproximadamente 4,6 GB. A esto hay que sumar activaciones, cache KV y overhead del runtime (tt-metal o PyTorch).
- GPU recomendadas (via Transformers/PyTorch): cualquier GPU con al menos 8 GB de VRAM para BFP4 en bf16 mixto; se recomienda RTX 4090, A100 o H100 para mayor throughput.
- Hardware nativo: NPUs Tenstorrent Tensix (por ejemplo, tarjetas Wormhole o Grayskull compatibles con tt-metal y TTNN). Es el destino principal de esta distribucion.
- Cabida en GPU de consumo: si, la variante BFP4 cabe en GPUs de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070), aunque el rendimiento optimo se obtiene en Tensix.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch, TTNN/tt-metal para Tensix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix (BFP4/BFP8) | 4B | 32.768 (heredado) | bfloat4_b / bfloat8_b | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-4B-SafeRL (base) | 4B | 32.768 | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen3-4B | 4B | 32.768 | bf16, GPTQ, AWQ | Apache 2.0 | GPU/CPU |
| Llama-3.2-3B-Instruct | 3B | 128.000 | bf16, GPTQ, AWQ | Llama 3.2 Community | GPU/CPU |

La comparativa con Llama-3.2-3B-Instruct se ofrece como referencia de tamano similar, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia de esta distribucion frente a las alternativas es el hardware objetivo (Tensix) y el formato de cuantizacion BFP nativo, no disponible en las otras.

## Limitaciones y advertencias

- Idiomas limitados: la model card solo declara en y ko; el rendimiento en castellano no esta garantizado ni documentado.
- Perdida de fidelidad por cuantizacion: BFP4 presenta una KL media de 0,0672 frente a BF16, lo que puede degradar tareas sensibles (codigo, matematicas, razonamiento largo). BFP8 es mucho mas fiel (0,00115) pero ocupa mas memoria.
- Dependencia de hardware: el modelo esta empaquetado para Tensix; ejecutarlo en GPU requiere usar la ruta de Transformers, no la ruta TTNN, y puede no aprovechar el formato BFP de forma nativa.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se documentan mitigaciones especificas en esta variante.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el ajuste SafeRL del modelo base puede introducir sesgos de rechazo o sobre-cautela.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el NOTICE con los cambios documentados y citar el release original de Qwen.
- Version de Transformers: se requiere Transformers 5.23.0; versiones anteriores pueden no cargar correctamente los metadatos de cuantizacion.
- No se documenta soporte de tool calling, agentes multi-paso ni vision en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio de codigo (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/LICENSE
