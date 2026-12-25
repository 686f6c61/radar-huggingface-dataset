# nxtlvltech/DBlaze-FT-Qwen4-35B-A3B

## Resumen
DBlaze-FT-Qwen4-35B-A3B es un modelo borrador (drafter) para decodificación especulativa de tipo DFlash-2, desarrollado por nxtlvltech, pensado para acelerar la inferencia de Qwen/Qwen4-35B-A3B y sus fine-tunes compatibles (como ThinkingCap-Qwen4-35B-A3B). No es un modelo generativo autónomo: su función es proponer tokens candidatos en bloques de 8 que el modelo objetivo verifica después, de modo que la decodificación especulativa resulta matemáticamente sin pérdida.

Deriva del drafter RadixArk/Qwen4-35B-A3B-Dflash2, reentrenado sobre respuestas generadas por modelos Qwen4 con el objetivo de predecir con más frecuencia tokens de agente, llamadas a herramientas y respuestas breves sin modo thinking. Conserva la misma arquitectura y tamaño: 5 capas y unos 395 millones de parámetros (395.158.784 según los metadatos del Hub).

Su relevancia actual radica en la distribución de formatos: se publica en safetensors BF16 para motores como SGLang o el stack de Hugging Face, y en GGUF nativo para llama.cpp en tres cuantizaciones (bf16, q8_0 y q4_k_m), lo que permite desplegarlo en GPU NVIDIA, AMD, Intel Arc y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (drafter de decodificación especulativa, transformer de 5 capas con bloque de borrador `block_size = 8`) |
| Parametros totales | 395.158.784 (~395M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0 (GGUF), Q4_K_M (GGUF); INT4 al cargar en B-Line |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (bf16, q8_0, q4_k_m) |

Tabla de ficheros publicados:

| Fichero | Formato | Tamano | Uso recomendado |
|---|---|---:|---|
| `model.safetensors` + `config.json` | HF BF16 safetensors | 753,7 MiB | B-Line (Intel Arc Pro B70/B60) y motores SGLang/HF |
| `DBlaze-FT-Qwen4-35B-A3B-bf16.gguf` | llama.cpp GGUF BF16 | 764,4 MiB | GGUF de precisión completa (referencia) |
| `DBlaze-FT-Qwen4-35B-A3B-q8_0.gguf` | llama.cpp GGUF Q8_0 | 411,2 MiB | Mejor equilibrio calidad/velocidad en llama.cpp |
| `DBlaze-FT-Qwen4-35B-A3B-q4_k_m.gguf` | llama.cpp GGUF Q4_K_M | 229,2 MiB | Huella de VRAM mínima en llama.cpp |

## Arquitectura y entrenamiento
El modelo es un drafter DFlash-2 de 5 capas y ~395M parámetros con `block_size = 8`, acoplado al modelo objetivo mediante toma de características en las capas del target `[20, 24, 28, 32, 36]` y un "feature tap" de tipo `attn_input` (el estado oculto mixto que alimenta la atención de la capa siguiente). Esta configuración está verificada en la cabecera GGUF (`general.architecture = "dflash"`, 81/81 tensores, sin NaN ni Inf).

El entrenamiento parte del drafter RadixArk/Qwen4-35B-A3B-Dflash2 y lo afina sobre respuestas escritas por modelos Qwen4, usando los conjuntos de datos `nvidia/Nemotron-Agentic-v1` y `nvidia/Nemotron-Post-Training-Dataset-v2`. El objetivo explícito es aumentar la tasa de acierto en tokens de uso de herramientas, comportamiento de agente y respuestas cortas con el modo thinking desactivado. No se detalla número de tokens de entrenamiento, composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Decodificación especulativa de bloques de hasta 8 tokens para Qwen/Qwen4-35B-A3B y fine-tunes compatibles (ThinkingCap-Qwen4-35B-A3B, entre otros).
- Predicción sesgada hacia tokens de agentes, llamadas a herramientas (tool/function calling) y escenarios de razonamiento multi-paso, según su proceso de afinado.
- Predicción optimizada para respuestas breves con el modo thinking desactivado.
- Verificación sin pérdida: el modelo objetivo valida cada token propuesto, por lo que la salida textual no cambia respecto a la decodificación sin drafter.
- Compatibilidad con llama.cpp (NVIDIA, AMD, Intel y Apple Silicon) mediante GGUF, y con motores SGLang/HF vía safetensors.
- Capacidades multilingües: no disponibles (el modelo no genera texto propio, hereda la calidad del objetivo).

## Casos de uso
- Servir Qwen4-35B-A3B con mayor throughput en llama.cpp: se pasa el GGUF del drafter con `-md` y `--spec-type draft-dflash2 --spec-draft-n-max 7`, y el servidor verifica los bloques propuestos. Para reducir VRAM se elige la variante q4_k_m de 229 MiB.
- Optimizar cargas agenticas y de tool calling: al estar afinado sobre datasets como Nemotron-Agentic-v1, encaja en pipelines donde el modelo objetivo emite llamadas a funciones en series cortas y repetitivas, caso típico de agentes.
- Reducir latencia en respuestas cortas sin thinking: escenarios de Q&A breve, clasificación o extracción donde el modelo objetivo responde en pocos tokens y el drafter acierta con frecuencia.
- Despliegue en Intel Arc Pro B70/B60 con B-Line: los scripts `serve-1card.sh` y `serve-2card.sh` configuran `XEN_DRAFTER_MODEL` y `--drafter-feat-tap 1`, con cuantización INT4 del drafter al cargar.
- Evaluación de infraestructura mixta (NVIDIA/AMD/Apple) con un único artefacto: al existir GGUF nativo y safetensors, el mismo drafter sirve para servidores llama.cpp y para motores de alto rendimiento SGLang/HF.
- Reproducción de resultados con verificación criptográfica: el repositorio incluye `SHA256SUMS` y GGUF verificado con GGUFReader (81/81 tensores), lo que facilita integrarlo en consumo reproducible y auditoría de despliegues.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla titulada "Verified B-Line Results" que compara tokens por segundo frente al drafter de RadixArk sobre dos Intel Arc Pro B70, pero los valores numéricos no constan en la información proporcionada. El rendimiento con llama.cpp tampoco ha sido medido por el autor.

## Requisitos de hardware
- VRAM del drafter: 753,7 MiB (safetensors BF16), 764,4 MiB (GGUF BF16), 411,2 MiB (GGUF Q8_0), 229,2 MiB (GGUF Q4_K_M). Se suma a la VRAM del modelo objetivo Qwen4-35B-A3B, no indicada en la información disponible.
- GPU recomendadas: Intel Arc Pro B70 y B60 con B-Line (escenarios de 1 y 2 tarjetas documentados). Otras GPU (NVIDIA, AMD, Apple Silicon) son compatibles vía GGUF en llama.cpp, aunque sin cifras medidas.
- GPU de consumo: no se confirma explícitamente; el drafter por sí solo cabe en cualquier GPU con más de ~0,8 GiB libres, pero el objetivo Qwen4-35B-A3B es el factor limitante.
- Motores de despliegue: llama.cpp (con soporte para Qwen4 DFlash-2), B-Line en Intel Arc, y SGLang/HF engines mediante safetensors.
- Latencia y throughput: no hay cifras medibles en la información proporcionada; B-Line reporta comparativa frente a RadixArk, pero sin números reproducidos aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| nxtlvltech/DBlaze-FT-Qwen4-35B-A3B | ~395M | no disponible | Apache 2.0 | safetensors + GGUF (bf16, q8_0, q4_k_m) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~395M (misma arquitectura) | no disponible | no disponible | safetensors (según model card) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | no disponible (modelo objetivo, 35B A3B) | no disponible | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B | 35B total / 3B activo (A3B) | no disponible | no disponible | no disponible |

El DBlaze-FT únicamente se diferencia del drafter de RadixArk por el afinado sobre respuestas de Qwen4; arquitectura, tamaño y layout de ficheros son idénticos.

## Limitaciones y advertencias
- Es un drafter, no un modelo generativo: no puede usarse para responder directamente sin un modelo objetivo compatible (Qwen4-35B-A3B o fine-tunes).
- Necesita la configuración correcta del feature tap (`--drafter-feat-tap 1` en B-Line, o `dflash.target_feature_tap = "attn_input"` en GGUF) para obtener la velocidad para la que fue entrenado; con `--drafter-feat-tap 0` la tasa de aciertos del borrador baja aunque las respuestas sigan siendo idénticas.
- Los incrementos de rendimiento solo se han medido en Intel Arc Pro B70 con B-Line; no hay cifras públicas en otras GPU ni en llama.cpp.
- El idioma efectivo de las respuestas depende por completo del modelo objetivo; el drafter no aporta capacidades multilingües propias y no se han declarado idiomas soportados.
- `config.json` conserva `"quantization_config": null` de RadixArk, lo que produce un aviso de parseo (no bloqueante) en el Hub.
- La licencia Apache 2.0 del drafter no elimina las obligaciones de la licencia y las condiciones de uso del modelo objetivo con el que se empareja; conviene revisar los términos de Qwen4 y de ThinkingCap antes de producción.
- Riesgo de alucinación: el drafter no introduce contenido nuevo (los tokens se verifican), pero tampoco mitiga el sesgo ni la tendencia a la alucinación del modelo objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Modelo base (objetivo): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune relacionado: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Drafter de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- B-Line (runtime para Intel Arc Pro B70/B60): https://github.com/nxtlvlyt/b-line
- Datasets usados: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1 y https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
