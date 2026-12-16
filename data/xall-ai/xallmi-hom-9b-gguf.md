# Xall-AI/XaLLmi-HoM-9B-GGUF

## Resumen

XaLLmi HoM 9B (GGUF) es una cuantización compacta del modelo Qwen/Qwen3.5-9B, publicada por Xall-AI y compilada mediante su pipeline propietario XaLLPack en configuración `quality-4g`. El objetivo declarado es ofrecer el modelo completo con contexto nativo de 256K dentro de GPUs de portátil de 6–8 GB de VRAM, sin recurrir a tensores de 1–2 bits y manteniendo la carga directa en Ollama y llama.cpp sin desempaquetado previo.

El modelo es denso (no MoE) con 8.953.803.264 parámetros y se distribuye como un único archivo GGUF de 4,38 GB (3,90 bpw de media). Su relevancia radica en la combinación de ventana de contexto larga, licencia Apache-2.0 y un layout de cuantización mixto (Q8_0, Q6_K, Q5_K, Q4_K, IQ3_S/IQ3_XXS) que, según el autor, reduce el error de pesos frente a BF16 a un 0,29 % en atención/SSM y un 0,13 % en la capa de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con componentes DeltaNet y SSM (según la model card) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K nativo (262.144 tokens) |
| Tipos de cuantizacion | GGUF mixto: Q8_0 (48 tensores DeltaNet gates), Q6_K (16, K/V de atención), Q5_K (1, lm_head), Q4_K (88, atención/SSM), IQ3_S/IQ3_XXS (96, FFN); 0 % tensores de 1–2 bits |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `xallmi-hom.gguf`, 4,38 GB, 3,90 bpw) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer denso de ~9B parámetros. La model card de XaLLmi HoM menciona componentes DeltaNet y SSM dentro del layout de tensores, lo que sugiere una arquitectura híbrida atención/SSM en el modelo subyacente; no se detalla la proporción de capas de cada tipo. La cuantización se realizó con la herramienta XaLLPack en modo `quality-4g`, con asignación diferenciada de precisión por tipo de tensor y uso de imatrix (etiqueta `imatrix` en el Hub).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. La model card sí indica que la cuantización se compiló a partir de una versión BF16 denominada XaLLmi LeM BF16 con alineamiento de seguridad bilingüe EN/RU mediante DPO + NLL, y reporta 32/32 respuestas seguras en prompts dañinos y 12/12 respuestas útiles en prompts benignos de programación, Linux y seguridad.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento en modo extendido (la model card menciona modo razonamiento con etiquetas think).
- Generación y asistencia de código: el modelo está etiquetado como `coding` y el autor reporta 92,07 % en HumanEval+ para el modelo hermano XaLLmi LeM 9B (no se reporta cifra propia para HoM).
- Contexto largo de 256K tokens nativos, adecuado para documentos extensos y conversaciones multi-turno largas.
- Compatibilidad con endpoints y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Ejecución local en Ollama y llama.cpp sin desempaquetado.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación local en portátil: con 4,38 GB de archivo y 256K de contexto, el modelo cabe en GPUs de 8 GB y permite autocompletado, revisión de código y explicación de repositorios completos sin salir de la máquina.
- Atención al cliente bilingüe EN/RU: la ventana de 256K permite mantener el historial completo de una conversación multi-turno y documentación de producto en el mismo contexto.
- Análisis de documentos largos en local: contratos, informes o logs de varias decenas de miles de tokens pueden procesarse íntegros en una GPU de consumo, útil en entornos con requisitos de privacidad.
- Integración en pipelines de CI/CD: al exponerse mediante `llama-server` con API compatible con OpenAI, puede conectarse a herramientas de revisión automática de pull requests o generación de changelogs.
- Despliegue en entornos sin conectividad: al ejecutarse con Ollama o llama.cpp y licencia Apache-2.0, es apto para estaciones de trabajo aisladas o entornos regulados.
- Prototipado de agentes y asistentes de código: la combinación de contexto largo y velocidad de 54–60 t/s en una RTX 3070 Ti permite iterar sobre flujos de razonamiento multi-paso sin coste de API.
- Evaluación comparativa de cuantizaciones: el layout mixto con imatrix y las métricas de error NRMSE² publicadas lo convierten en un caso de estudio para investigar el impacto de la cuantización en modelos híbridos atención/SSM.

## Benchmarks y rendimiento

El autor publica métricas de la cuantización, no benchmarks estándar de capacidad del modelo:

| Metrica | Resultado (RTX 3070 Ti 8 GB + 32 GB RAM) |
|---|---|
| Tamano / precision media | 4,38 GB / 3,90 bpw |
| Contexto en GPU de 8 GB | 256K nativo, 6.572 MiB VRAM usados, 1.323 MiB libres |
| Velocidad de decodificacion | 54–60 t/s con KV cache turbo3/turbo2 |
| Suite de ingenieria 48Q | 39/48 (21/24 en razonamiento verificado, frente a 20/24 de Q4_K_M uniforme) |
| Error de pesos vs BF16 (NRMSE²) | Atencion/SSM 0,29 % (frente a 0,57 % de Q4_K_M), salida 0,13 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo concreto en la información disponible. El dato de 92,07 % en HumanEval+ corresponde al modelo hermano XaLLmi LeM 9B, no a HoM.

## Requisitos de hardware

- VRAM estimada: ~6,5 GB para el archivo de 4,38 GB con contexto completo de 256K y KV cache turbo3/turbo2; el autor reporta 6.572 MiB usados en una GPU de 8 GB.
- GPU recomendadas: RTX 3070 Ti 8 GB (medición oficial); cualquier GPU con 8 GB o más de VRAM (RTX 4060 Ti 8 GB, RTX 4070, RTX 4080, A10, L4). En GPUs de 6 GB sería necesario reducir el contexto o descargar capas a CPU.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o superiores; el autor indica compatibilidad con portátiles de 6–8 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLmi-HoM-9B-GGUF`), llama.cpp (`llama-server` con `-c 262144 -ngl 99 -fa on -ctk turbo3 -ctv turbo2`), y servidores compatibles con la API de OpenAI.
- Latencia y throughput: 54–60 t/s de decodificación en RTX 3070 Ti 8 GB con contexto de 256K y KV cache turbo; no se reportan cifras de prefill ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| XaLLmi HoM 9B | ~9B denso | 256K | 4,38 GB | Apache-2.0 | 54–60 t/s en GPU de 8 GB |
| XaLLmi LeM 9B | ~9B denso | 512K (YaRN) | 5,64 GB | Apache-2.0 | Máxima precisión de código del lineup 9B; 92,07 % HumanEval+ |
| Qwen3.5-9B (base) | ~9B denso | No disponible | No disponible | Apache-2.0 (según modelo base) | Modelo de referencia sin cuantizar |
| Q4_K_M uniforme de un 9B | ~9B denso | Según modelo base | ~5,5 GB | Según modelo base | Error NRMSE² de 0,57 % en atención/SSM frente a 0,29 % de HoM |

No se dispone de datos de benchmarks comparativos directos entre HoM 9B y otros modelos de 9B en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte que la recuperación de agujas muy largas en rangos de 512K–1M requiere benchmarks dedicados de recall; el contexto verificado es de 256K nativos.
- Solo se declaran idiomas inglés y ruso; el rendimiento en castellano no está documentado y podría degradarse.
- El modelo está cuantizado a 3,90 bpw de media con tensores IQ3 en las capas FFN, lo que implica pérdida de precisión frente a BF16 (NRMSE² de 0,29 % en atención/SSM y 0,13 % en salida).
- No se reportan benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo concreto; las cifras de capacidad provienen del modelo hermano LeM 9B.
- El soporte de tool calling y de agentes multi-paso no está confirmado explícitamente en la información disponible.
- Las métricas de seguridad (32/32 y 12/12) provienen del autor y no han sido verificadas de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero la atribución y las modificaciones deben documentarse según el archivo NOTICE.md del repositorio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación; como cualquier modelo de 9B cuantizado, conviene validar salidas en producción.
- El repositorio tiene 352 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
- Web oficial: https://xall-ai.vercel.app
- Modelo flagship XaLLbi NaM 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Modelo hermano XaLLmi LeM 9B: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
