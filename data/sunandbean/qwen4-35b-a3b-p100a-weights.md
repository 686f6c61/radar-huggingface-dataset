# sunandbean/qwen4-35b-a3b-p100a-weights

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino una conversión de los pesos de Qwen/Qwen4-35B-A3B a un formato propietario para su ejecución en hardware Tenstorrent. En concreto, los pesos se han transformado en tiles block-float (`bfloat4_b` para los expertos, `bfloat8_b` para las proyecciones densas) pensados para una tarjeta Blackhole p100a. El autor, sunandbean, publica estos ficheros como parte del paquete de inferencia `sunandbean/qwen4-35b-a3b-p100a`, cuyo código vive en el repositorio SunandBean/tt-qwen4-35b-a3b-p100a.

El modelo subyacente es un MoE de Qwen con 35B parámetros totales y 3B activos (según la nomenclatura A3B), del que se ha convertido la revisión `849378c8`. La relevancia de este repositorio es que permite ejecutar dicho MoE en aceleradores Tenstorrent Blackhole, un hardware alternativo a las GPU de NVIDIA, con una cuantización agresiva de 4,77 bits por peso que ocupa 20,95 GiB en la tarjeta. No es un checkpoint de transformers, GGUF ni safetensors estándar: solo lo lee el loader del port mencionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con gated delta net, hyper-connections y capa MTP (según nombres de ficheros del repo) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible (el modelo base soporta al menos 125k tokens según las pruebas de passkey) |
| Tipos de cuantización | a15k64 (4,77 bits/peso, enteros -7..7 con escala y offset por 64 entradas), bfloat8_b, BF16, int4 para la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tensorbin` (tiles Tenstorrent), `.safetensors` (BF16 para tensores pequeños y embeddings), `.q4ng` (int4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Los ficheros del repositorio revelan componentes adicionales: capas de atención, gated delta net, hyper-connections, una capa MTP (multi-token prediction) y una tabla de embeddings n-gram de 10 millones de filas usada en el host. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que la model card solo documenta la conversión.

La innovación técnica de este repositorio es el formato **a15k64**: cada peso de experto se representa como `q * scale + offset`, con `q` entero en -7..7 y una escala y un offset por cada 64 entradas de cada columna de salida, al estilo de Q4_K de llama.cpp. Cualquier entero en ese rango sobrevive exactamente a `bfloat4_b` de Tenstorrent, de modo que la tarjeta desempaqueta los enteros de forma nativa y los kernels MoE aplican escalas y offsets. El resultado son 4,77 bits por peso y 20,95 GiB en la tarjeta. La conversión es determinista: `tools/convert.py` en el tag `v0.1.0` reproduce cada fichero byte a byte.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B).
- Capacidad de matemáticas: 49/50 en GSM8K (primeras 50 preguntas, greedy, thinking off).
- Manejo de contexto largo: 9/9 aciertos en pruebas de passkey a 32k, 64k y 125k tokens con la aguja a profundidades del 10, 50 y 90 %.
- Soporte de tabla de embeddings n-gram int4 en el host para decodificación asistida por n-gramas.
- Capa MTP (multi-token prediction) presente en los pesos.
- No se documentan en la model card capacidades de tool calling, agentes, visión ni audio para este port; se desconoce si el modelo base las soporta.

## Casos de uso

- **Inferencia en hardware Tenstorrent Blackhole**: despliegue del MoE en una tarjeta p100a mediante `tt-model serve`, útil para entornos que apuestan por aceleradores alternativos a NVIDIA.
- **Evaluación de cuantización a 4,77 bits**: el formato a15k64 permite medir la degradación frente al BF16 original (KL 0,0446, top-1 708/761), útil para investigar límites de cuantización en MoE.
- **Razonamiento matemático en producción**: con 49/50 en GSM8K, sirve para tareas de aritmética y problemas de varios pasos donde la precisión importa.
- **Procesamiento de documentos largos**: la ventana de al menos 125k tokens con passkey 9/9 permite resumir o consultar contratos, informes y codebases extensas.
- **Reproducibilidad de conversiones**: los ficheros son deterministas y verificables por SHA-256, lo que facilita auditorías y pipelines de CI que validen artefactos de pesos.
- **Investigación en decodificación n-gram**: la tabla n-gram int4 de 10M filas permite experimentar con decodificación asistida por n-gramas en el host.
- **Prototipado de MoE con expertos compartidos**: el repositorio incluye el experto compartido (grupo 16) junto a los 16 expertos enrutados por grupo, útil para estudiar enrutamiento.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| KL vs float32 BF16 (761 posiciones, teacher-forced) | 0,0446 |
| Top-1 agreement vs float32 BF16 | 708/761 |
| KL con expertos `bfloat4_b` planos | 0,0591 |
| Top-1 con expertos `bfloat4_b` planos | 702/761 |
| GSM8K (primeras 50, greedy, thinking off) | 49/50 |
| Passkey 32k/64k/125k (9 posiciones) | 9/9 encontrados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **Tarjeta objetivo**: una Tenstorrent Blackhole p100a. Los pesos ocupan 20,95 GiB en la tarjeta.
- **VRAM/espacio en host**: el repositorio pesa 34,1 GB; la conversión desde el modelo original requiere ~114 GB de descarga y ~16 min de CPU.
- **GPU consumer**: no aplica; estos pesos no se cargan en GPU NVIDIA ni en CPU con llama.cpp.
- **Despliegue**: `tt-model pull/serve` con Docker (repo tt-model-manager) o `python -m tt_qwen4.server` en un entorno tt-metal `58648d4`.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Verificación**: cada fichero se comprueba contra `weights/SHA256SUMS` antes del primer arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| qwen4-35b-a3b-p100a-weights | 35B totales / 3B activos | ≥125k (probado) | Apache-2.0 | Blackhole p100a |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | Apache-2.0 | GPU NVIDIA/AMD, CPU |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros ports de Tenstorrent no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Formato no estándar**: no es un checkpoint de transformers, GGUF ni safetensors; solo lo lee el loader del port `tt-qwen4`, por lo que no se puede usar con vLLM, llama.cpp, Ollama ni TGI.
- **Hardware específico**: requiere una tarjeta Blackhole p100a y un entorno tt-metal concreto (`58648d4`); no funciona en GPU convencionales.
- **Pérdida de calidad por cuantización**: KL 0,0446 y top-1 708/761 frente al BF16 original; aceptable pero no idéntico.
- **Idiomas**: no se documentan; se desconoce el soporte multilingüe real del port.
- **Sesgos y alucinación**: no evaluados en la model card; se heredan los del modelo base Qwen4-35B-A3B, no documentados aquí.
- **Licencia**: Apache-2.0 permite uso comercial, pero los derechos del modelo original son del equipo Qwen (Alibaba Cloud); revisar `LICENSE` y `NOTICE`.
- **Sin datos de benchmarks amplios**: solo GSM8K (50 preguntas) y passkey; no hay MMLU, HumanEval ni evaluaciones multilingües.
- **Cero adopción**: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunandbean/qwen4-35b-a3b-p100a-weights
- Paquete de inferencia: https://huggingface.co/sunandbean/qwen4-35b-a3b-p100a
- Código del port: https://github.com/SunandBean/tt-qwen4-35b-a3b-p100a
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
