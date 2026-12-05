# Xinfer/Qwen4-35B-A3B-Uncensored-Xinfer

## Resumen

Qwen4-35B-A3B-Uncensored-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, distribuido por el usuario Xinfer. No se trata de un modelo entrenado desde cero, sino de una conversión lista para ejecutar del modelo base BF16 (aproximadamente 105,9 GB en Safetensors) a un conjunto de shards de 34,66 GB (32,28 GiB), lo que supone una descarga unas 3,3 veces menor. El objetivo es permitir la inferencia de un modelo MoE de 35B parámetros totales con 3B activos en una única GPU de consumo.

El artefacto está diseñado específicamente para sistemas con NVIDIA RTX 5080 (arquitectura Blackwell, `sm_120`, 16 GB de VRAM), 32 GB de RAM de sistema y SSD NVMe, ejecutando Windows 11 x64. La pieza clave es el runtime Xinfer (construido sobre Neroued/ninfer), que aplica offload de expertos MoE a RAM y streaming de embeddings por capas bajo demanda mediante Windows DirectStorage 1.4.0. El modelo base es un derivado "uncensored" o de bajo rechazo de la familia Qwen4, con arquitectura Mixture of Experts y soporte de decodificación especulativa mediante MTP (multi-token prediction).

La relevancia de esta ficha radica en que ilustra una tendencia práctica: la distribución de artefactos pre-empaquetados para runtimes alternativos que permiten ejecutar modelos grandes en hardware de consumo, evitando la conversión local en CUDA. La licencia es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (según nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens (configurado vía `--max-context 65536` en el preset recomendado) |
| Tipos de cuantizacion | Pre-cuantizado en formato `.xinfer` v1; KV cache en `fp8`; no se detallan los tipos de cuantización de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards propietarios, Zstd, alineados a 4K); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts con 35B parámetros totales y 3B activos por token, según indica el nombre del modelo. Incorpora un componente MTP (multi-token prediction) que se usa para decodificación especulativa (`--spec mtp --draft-tokens 3`), una técnica que genera varios tokens candidatos por paso y los valida en paralelo para acelerar la inferencia. El artefacto `.xinfer` incluye los componentes `text` y `mtp` según los metadatos embebidos, y se empaquetó con la receta de conversión `qwen4_35b_a3b`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo upstream es un derivado "uncensored" de Qwen4-35B-A3B, lo que implica que se ha reducido o eliminado el alineamiento de rechazo, pero no se documenta el proceso de modificación. La innovación técnica principal de este repositorio no está en el modelo sino en el empaquetado: shards de menos de 4 GB con 5 de 2195 chunks Zstd que contienen spans de Disk-PLE / embeddings alineados a 4K, streaming por capas vía DirectStorage, y un preset de memoria (`16GB + 32GB MoE Offload`) que reparte expertos entre VRAM y RAM.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Decodificación especulativa vía MTP: soporta `--spec mtp --draft-tokens 3` para acelerar la generación.
- Reutilización de prefijo (`--prefix-reuse`): útil para conversaciones multi-turno y prompts con contexto compartido.
- Servidor compatible con OpenAI: `xinfer-serve.exe` expone una API compatible con el esquema de OpenAI en `127.0.0.1:8080`.
- Modo "uncensored": menor tasa de rechazos en comparación con el modelo alineado original.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un MoE de 35B con 3B activos en una RTX 5080 de 16 GB gracias al offload de expertos a los 32 GB de RAM y al streaming de embeddings desde NVMe. Adecuado para desarrolladores que quieren probar modelos grandes sin alquilar GPU en la nube.
- Prototipado de aplicaciones con API OpenAI: `xinfer-serve.exe` levanta un endpoint compatible con OpenAI, lo que permite conectar clientes existentes (SDKs, LangChain, etc.) sin cambiar el código de integración.
- Generación de texto sin restricciones de contenido: al ser un derivado "uncensored", encaja en escenarios de investigación sobre alineamiento, red teaming o generación creativa sin filtros, siempre bajo responsabilidad legal del usuario.
- Conversaciones multi-turno con contexto largo: con 65.536 tokens de contexto y `--prefix-reuse`, es viable mantener sesiones largas reutilizando el prefijo ya procesado.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar Xinfer frente a vLLM, llama.cpp u Ollama en cuanto a throughput y gestión de memoria en hardware Blackwell.
- Despliegue en estaciones de trabajo Windows: al estar empaquetado para Windows 11 x64 con DirectStorage, encaja en entornos corporativos o de investigación que no usan Linux.
- Investigación sobre decodificación especulativa: el soporte MTP con `--draft-tokens 3` permite medir el impacto de la especulación en latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: 16 GB (RTX 5080) con offload de expertos MoE a RAM; el preset recomendado es `16GB + 32GB MoE Offload`.
- RAM de sistema: 32 GB recomendados.
- Almacenamiento: aproximadamente 35 GB libres en SSD NVMe; el streaming por capas usa Windows DirectStorage 1.4.0.
- GPU recomendadas: NVIDIA RTX 5080 (Blackwell `sm_120`) es el objetivo declarado. No se documenta compatibilidad con A100, H100, RTX 4090 u otras GPU.
- ¿Cabe en GPU de consumo? Sí, en RTX 5080 de 16 GB, pero solo con el esquema de offload a RAM y streaming desde disco; no cabe íntegramente en VRAM.
- Sistema operativo: Windows 11 x64 (no se menciona soporte Linux).
- Opciones de despliegue: Xinfer (`xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato propietario `.xinfer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Xinfer | 35B totales / 3B activos | 65.536 | `.xinfer` v1 | Apache-2.0 | RTX 5080 16 GB + 32 GB RAM |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (upstream) | 35B totales / 3B activos | no disponible | Safetensors BF16 (~105,9 GB) | Apache-2.0 | Requiere conversión local y más VRAM/RAM |
| Modelos MoE de ~30-35B en GGUF (genéricos) | ~30-35B | variable | GGUF | variable | CPU/GPU híbrido vía llama.cpp |

La comparativa se limita al modelo upstream y a la categoría genérica de MoE cuantizados en GGUF, ya que no se dispone de datos de rendimiento para comparar con alternativas concretas. La diferencia principal frente al upstream es el tamaño de descarga (3,3 veces menor) y la ausencia de paso de conversión local.

## Limitaciones y advertencias

- Modelo "uncensored": presenta baja tasa de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sesgado. El usuario es el único responsable de un uso lícito y responsable.
- Alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir información falsa con aparente seguridad.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe adecuado.
- Contexto: 65.536 tokens configurados, pero no se confirma la longitud de contexto nativa del modelo base ni su calidad en ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo upstream y el runtime Xinfer pueden tener condiciones adicionales; conviene revisar ambas licencias.
- Compatibilidad: formato propietario `.xinfer` solo ejecutable con Xinfer en Windows 11 x64; no hay soporte para Linux, macOS ni runtimes estándar (vLLM, llama.cpp, Ollama, TGI).
- Hardware: diseñado exclusivamente para RTX 5080 (Blackwell `sm_120`); no se garantiza funcionamiento en otras GPU.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-05); sin validación comunitaria.
- Dependencia de DirectStorage: el streaming de embeddings requiere Windows 11 y DirectStorage 1.4.0; en otros sistemas el rendimiento puede degradarse o fallar.
- Sin datos de benchmarks: no hay evidencia publicada de calidad o rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Qwen4-35B-A3B-Uncensored-Xinfer
- Modelo base upstream: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
