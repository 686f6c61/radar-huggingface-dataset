# Renesas/RWKV6-World-v3-7B-GGUF

## Resumen

El repositorio Renesas/RWKV6-World-v3-7B-GGUF es una ficha de despliegue y medición del modelo RWKV-6 Finch 7B ("World3") sobre la NPU NPX6 del SoC Renesas R-Car X5H, usando el SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). No contiene pesos propios: enlaza el GGUF FP16 publicado por mradermacher, fijado al commit exacto medido, y describe cómo construir una variante W8A8 (Q8_0 con escala por fila) mediante `llama-quantize`.

El modelo base, RWKV/v6-Finch-7B-World3-HF, es un modelo de 7B de parámetros con arquitectura RWKV v6 (recurrente lineal, no transformer), licencia Apache 2.0 y distribución en formato GGUF. El valor de este repositorio es documentar prestaciones reales en hardware automovilístico/industrial embebido: 3,36 tokens/s en decodificación FP16 y 5,03 tokens/s en W8A8 sobre una instancia NPX6 de 12 núcleos a 1066 MHz con batch 1.

Es relevante ahora porque muestra la viabilidad de ejecutar LLM de 7B en una NPU embebida con memoria gestionada de forma explícita (NPX_MEMORY_MB=18432), con métricas de calidad (divergencia KL frente a CPU F32) y comprobaciones criptográficas (SHA-256) de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV v6 (recurrente lineal; no transformer) |
| Parametros totales | 7B (denominación del modelo; detalle exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 en los comandos documentados (-c 4096); máximo soportado no disponible |
| Tipos de cuantizacion | FP16 (GGUF F16) y W8A8 (Q8_0 con escala por fila, `--q8-0-row-scale`, con ffn_down en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 y Q8_0 row-scale) |

## Arquitectura y entrenamiento

El modelo procede de RWKV/v6-Finch-7B-World3-HF, un modelo de la familia RWKV v6 ("Finch"), que sustituye la atención cuadrática de un transformer por una formulación recurrente lineal con estado interno. Esto implica, en la práctica, un coste de decodificación constante por token (no crece con la longitud de la secuencia) y un estado de caché de tamaño fijo, lo que encaja con los comandos documentados (`-nkvo`, `-fa on`). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada.

El aporte técnico de este repositorio no es el entrenamiento, sino la integración con NPX_Toolkit 1.0-rc5: llama.cpp con backend para la NPU NPX6 (12 núcleos, 1066 MHz) del R-Car X5H. Se documentan dos modos de ejecución: FP16 directo y W8A8, donde el segundo se obtiene construyendo un Q8_0 con escala por fila a partir del F16 (`--q8-0-row-scale --tensor-type ffn_down=f16`), con una huella de memoria configurada en 18 432 MB (`NPX_MEMORY_MB=18432`). La ficha exige `--no-jinja` porque la plantilla de chat embebida en el archivo no se ajusta al modelo; en su lugar se usa el formato de chat RWKV World incorporado en llama.cpp (`User:` / `Assistant:`).

## Capacidades

- Generación de texto autoregresiva con contexto configurable (4096 tokens en los comandos documentados).
- Ejecución en NPU embebida (R-Car X5H) mediante llama-cli, llama-server con API compatible con OpenAI y llama-bench.
- Modo de precisión dual: FP16 (máxima fidelidad, KL 0,0015 frente a CPU F32) y W8A8 (mayor velocidad, KL 0,028).
- Compatibilidad con cuantización Q8_0 con escala por fila generada a partir del GGUF F16.
- Capacidades multilingües: no disponibles en la documentación proporcionada.
- Tool calling, razonamiento multi-paso, visión o audio: no disponibles en la documentación proporcionada.
- Uso de formato de chat RWKV World (`User:` / `Assistant:`) forzado con `--no-jinja`.

## Casos de uso

- Inferencia en cabina o pasarela de vehículo con R-Car X5H: el modelo corre íntegramente en la NPU con 18 432 MB de memoria reservada y no requiere GPU, adecuado para asistentes de voz o texto dentro del propio SoC.
- Servicio local compatible con OpenAI en el borde: `llama-server` con API compatible con OpenAI permite exponer el modelo a aplicaciones existentes sin reescribir clientes, útil en entornos industriales sin salida a la nube.
- Evaluación de NPU para modelos de lenguaje: el repositorio incluye comandos de `llama-bench` y `llama-perplexity --kl-divergence` que sirven para validar latencia y fidelidad numérica de nuevos hardware o SDK antes de comprometer un diseño.
- Prototipado de generación de texto en sistemas embebidos con presupuesto de potencia reducido: 3,36 tokens/s en decodificación y 31,5 tokens/s en prefill son suficientes para respuestas cortas y asistencia por voz con síntesis posterior.
- Selección de precisión en producción: comparar FP16 frente a W8A8 permite decidir cuándo aceptar un KL de 0,028 y un 90,6 % de coincidencia en el token top a cambio de un 50 % más de velocidad de decodificación.
- Verificación de cadena de suministro de artefactos: los hashes SHA-256 del GGUF F16, del Q8_0 construido y del propio SDK permiten reproducir exactamente la configuración medida en auditorías o integraciones de CI.
- Investigación sobre arquitecturas recurrentes: RWKV v6 con KV de tamaño fijo (`-nkvo`) simplifica el despliegue en dispositivos con memoria limitada, útil para experimentos de memoria constante en secuencias largas.

## Benchmarks y rendimiento

Mediciones sobre una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, SDK NPX_Toolkit 1.0-rc5:

| Precisión | Decode (tok/s) | Prefill, prompt 512 (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---:|---:|---:|---:|
| FP16 | 3,36 | 31,5 | 0,0015 | 99,1 % |
| W8A8 | 5,03 | 34,5 | 0,028 | 90,6 % |

Con 2048 tokens ya en caché: FP16 prefill 31,4 y decode 3,31 tok/s; W8A8 prefill 34,7 y decode 5,03 tok/s. Los datos de `llama-bench` corresponden a pp512 (prefill) y tg64 (decode), y la precisión a `llama-perplexity --kl-divergence` contra CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria NPU: 18 432 MB reservados en la NPU (`NPX_MEMORY_MB=18432`) para el 7B en FP16 con contexto 4096; el W8A8 reduce el tamaño del GGUF pero la configuración documentada mantiene el mismo valor de memoria.
- GPU recomendadas: no aplica en el caso de uso principal; está pensado para la NPU NPX6 del Renesas R-Car X5H. Como GGUF genérico puede ejecutarse en GPU o CPU con llama.cpp, pero no se documentan cifras en ese escenario.
- GPU de consumo: el GGUF F16 puede cargarse en llama.cpp en GPU de consumo con memoria suficiente, aunque no se aportan mediciones; para W8A8 el archivo Q8_0 reduce el requisito respecto al F16.
- Despliegue: NPX_Toolkit 1.0-rc5 sobre R-Car X5H con xOS v4.32 (llama-cli, llama-server, llama-bench, llama-quantize); el GGUF también es válido para llama.cpp estándar.
- Rendimiento: 3,36 y 5,03 tok/s en decodificación (FP16/W8A8) y 31,5 y 34,5 tok/s en prefill de 512 tokens; con 2048 tokens en caché, 3,31 y 5,03 tok/s de decodificación.
- Requisitos de entorno: driver NPU cargado, acceso al SDK en el portal seguro de Renesas (login myRenesas), ejecución como root en la placa y `--no-jinja` obligatorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/RWKV6-World-v3-7B-GGUF | 7B | 4096 (config. documentada) | RWKV v6 + NPU NPX6 | Apache 2.0 | Portal Renesas (SDK) + HF (GGUF F16) |
| RWKV/v6-Finch-7B-World3-HF | 7B | no disponible | RWKV v6 | Apache 2.0 | Hugging Face |
| mradermacher/v6-Finch-7B-World3-HF-GGUF | 7B | no disponible | RWKV v6 (GGUF F16) | Apache 2.0 | Hugging Face |
| Otros LLM 7B en GGUF (p. ej. familias transformer) | 7B típicamente | variable | Transformer | variable | Hugging Face |

La comparación con modelos transformer de 7B es cualitativa: no hay datos de benchmarks cruzados en la información proporcionada, y la ventaja diferencial aquí es la ejecución nativa en una NPU embebida con memoria fija. Los datos concretos de contexto, rendimiento y disponibilidad de los alternativos no están disponibles en la documentación.

## Limitaciones y advertencias

- Este repositorio no aloja pesos: el usuario debe descargar el GGUF F16 de mradermacher y verificar el SHA-256 `f1163b917858185286630bc65618d49738da70b2718da1e3a4adcf18fbc062b3`.
- El SDK NPX_Toolkit se distribuye por el portal seguro de Renesas (requiere login myRenesas) y está probado en R-Car X5H con xOS v4.32; otras combinaciones de hardware o firmware no están validadas.
- Obligatorio usar `--no-jinja` (tanto en llama-cli como en llama-server): la plantilla de chat almacenada en el archivo no es compatible con el modelo.
- La cuantización W8A8 introduce degradación medible: KL de 0,028 frente a 0,0015 en FP16, y solo un 90,6 % de coincidencia en el token top; no es adecuada para tareas sensibles a la fidelidad numérica.
- La decodificación a 3,36 tokens/s (FP16) limita las aplicaciones interactivas: la latencia por respuesta es alta para turnos largos.
- El idioma, el comportamiento multilingüe y las capacidades de tool calling o razonamiento no están documentadas en la información disponible.
- Riesgo de alucinación estándar en modelos de 7B; no hay evidencia de evaluación de sesgos en la documentación.
- Licencia Apache 2.0 heredada del modelo base; verificar siempre la licencia del modelo upstream al redistribuir.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Renesas/RWKV6-World-v3-7B-GGUF
- Modelo base: https://huggingface.co/RWKV/v6-Finch-7B-World3-HF
- GGUF FP16 (mradermacher, commit 75d46fd): https://huggingface.co/mradermacher/v6-Finch-7B-World3-HF-GGUF/blob/75d46fd1b67a91657592aac4f34460d323a24c7d/v6-Finch-7B-World3-HF.f16.gguf
- Panel Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
