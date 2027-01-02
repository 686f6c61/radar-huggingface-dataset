# tamperproofai/kitten-tts-2-mini-seal

## Resumen

Kitten TTS Mini (Voice Consent) es un paquete de síntesis de voz (text-to-speech) publicado por Tamper Proof AI bajo el formato propietario `SEALPKG1`. No es un modelo entrenado desde cero: se trata de un *finetune* o empaquetado derivado del checkpoint base `mlx-community/kitten-tts-mini`, orientado a la biblioteca MLX de Apple para ejecución en Apple Silicon. El paquete contiene 97 tensores de pesos protegidos criptográficamente y ocupa 292 MB (0,3 GB en el repositorio de Hugging Face).

Su relevancia no reside en la calidad del modelo de voz en sí, sino en el mecanismo de protección: todos los pesos se almacenan cifrados con ChaCha8 en modo de reparto (*split-share*), con una entropía declarada de ≥ 7,99 bits por byte, y se evalúan a través del plugin nativo `libseal_plugin` sin materializar los checkpoints en claro en disco ni en memoria RAM de forma masiva. El paquete incluye verificación de integridad *fail-closed*: cualquier modificación de un solo bit en el archivo `model.sealpkg` aborta la carga.

La licencia es `tamperproof-public-demo`, una licencia propia del autor distinta de las licencias abiertas habituales, y el modelo se publica como demostración pública de la tecnología SEAL de Tamper Proof AI. El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente (creado el 29 de diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (text-to-speech) heredado de `mlx-community/kitten-tts-mini`; arquitectura interna detallada no disponible. El paquete declara 72 capas selladas y 97 tensores |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `tamperproof-public-demo` (licencia propia del autor, etiquetada como `other`) |
| Formato de pesos | `SEALPKG1` (`model.sealpkg`, 97 tensores cifrados con ChaCha8 split-share); tamaño del paquete 292 MB; SHA-256 del artefacto `a4cf7d200b898588cf2cef831f06c9ea3952b0547540d24b382c285a7b46154f` |
| Biblioteca | MLX (Apple Silicon) |
| Modelo base | `mlx-community/kitten-tts-mini` |
| Version del formato | SEALPKG1, runtime Seal 0.4.0 |

## Arquitectura y entrenamiento

El modelo es un derivado de `mlx-community/kitten-tts-mini`, un modelo de texto a voz diseñado para ejecutarse con MLX, el framework de Apple para Apple Silicon. La model card no describe la arquitectura interna del modelo base (tipo de encoder de texto, decoder acústico, vocoder, número de parámetros o datos de entrenamiento), por lo que no hay información sobre composición del dataset, número de tokens de audio o si hubo ajuste fino con RLHF/DPO.

La innovación técnica destacable no es la arquitectura de voz, sino la capa de protección SEAL: los 97 tensores de pesos se empaquetan cifrados con ChaCha8 en esquema *split-share*, con verificación de integridad autenticada (AEAD) *fail-closed* identificada como `SEAL-E203`. La carga se realiza mediante `libseal_plugin`, un plugin nativo C++17 con kernels Metal y SIMD, de modo que los pesos se evalúan en registros sin volcarse en claro. Cualquier alteración de un solo bit del paquete provoca el aborto de la carga con código de salida 3. El empaquetado de checkpoints propietarios en `.sealpkg` requiere el Tamper Proof Publisher SDK, no distribuido públicamente según la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, como pipeline principal declarado.
- Protección criptográfica de pesos: verificación de integridad y carga mediante `seal verify` / `seal.verify("kitten-tts")`.
- Evaluación de pesos cifrados en memoria mediante `libseal_plugin` sin materializar checkpoints en claro.
- Ejecución en Apple Silicon (macOS) con MLX.
- Idiomas soportados: no disponible.
- Tool calling / function calling: no disponible (no aplica a un modelo TTS según la información).
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think), visión o audio: no disponible.
- Empaquetado con licencia demo: no permite redistribución como checkpoint abierto según la licencia `tamperproof-public-demo`.

## Casos de uso

- **Demostración de protección de modelos propietarios**: usar `kitten-tts` como ejemplo reproducible de cómo se sella un checkpoint TTS con SEAL y se verifica su integridad con `seal verify` antes de cargarlo. Adecuado porque el paquete expone el hash SHA-256 y el mecanismo fail-closed de forma verificable.
- **Integración de voz en aplicaciones macOS/Apple Silicon**: cargar el modelo con `seal.load(seal.verify("kitten-tts"))` dentro de una app MLX en Mac con chip de la serie M, dado que el runtime distribuido es un wheel `macosx_15_0_arm64` para CPython 3.10+.
- **Auditoría de cadena de suministro de modelos**: emplear el paquete como caso de estudio para validar que un artefacto descargado de Hugging Face coincide con el SHA-256 declarado antes de ejecutarlo en producción, útil en pipelines de MLOps con controles de integridad.
- **Prototipos de TTS con pesos cifrados en memoria**: escenarios donde no se puede escribir el checkpoint en disco por política de seguridad (por ejemplo, entornos con requisitos de confidencialidad); el plugin evalúa los pesos divididos sin volcarlos en claro.
- **Evaluación técnica del formato SEALPKG1**: comparar el coste de carga, el consumo de RAM y el rendimiento del plugin nativo frente a un checkpoint MLX convencional en la misma máquina Apple Silicon.
- **Base para solicitar el Publisher SDK**: utilizar el paquete demo como referencia para contactar con Tamper Proof AI y sellar checkpoints propietarios propios, dado que el SDK no se distribuye abiertamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: el paquete ocupa 292 MB en disco. No se indica el consumo en memoria durante la ejecución; al evaluarse en registros y evitar la materialización de pesos en claro, es razonable esperar un footprint inferior o similar al de un checkpoint MLX equivalente, pero no hay dato oficial.
- **GPU/plataforma**: el wheel publicado es `tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl`, es decir, exclusivamente macOS 15+ sobre Apple Silicon (arm64). No hay soporte declarado para CUDA, ROCm ni Linux.
- **Consumer GPU**: cabe en cualquier Mac con chip de la serie M (M1 o posterior con macOS 15), dado el tamaño del paquete; no aplica a GPUs NVIDIA o AMD según la información disponible.
- **Opciones de despliegue**: runtime Seal 0.4.0 (`seal.verify`, `seal.load`) con `libseal_plugin`; MLX como backend. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Protección de pesos | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|---|
| `tamperproofai/kitten-tts-2-mini-seal` | SEALPKG1 | 292 MB | ChaCha8 split-share + AEAD fail-closed | `tamperproof-public-demo` | macOS Apple Silicon (MLX) | Hugging Face, runtime Seal 0.4.0 |
| `mlx-community/kitten-tts-mini` (modelo base) | MLX | No disponible | No | No disponible en la información | MLX / Apple Silicon | Hugging Face |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con su modelo base `mlx-community/kitten-tts-mini`, del que este paquete hereda la arquitectura TTS pero añade la capa de cifrado y verificación. No hay datos de benchmarks que permitan comparar calidad de voz frente a alternativas.

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia `tamperproof-public-demo` es una licencia propia de demostración; no consta permiso explícito de uso comercial ni de redistribución de los pesos. Debe revisarse el texto completo antes de cualquier uso en producción.
- **Plataforma limitada**: solo hay wheel para macOS 15+ en arm64 (Apple Silicon). No hay soporte documentado para Linux, Windows, CUDA ni GPUs de otros fabricantes.
- **Dependencia de un runtime propietario**: la carga y evaluación requieren instalar un wheel desde `tamperproof.io` y el plugin nativo `libseal_plugin`; esto introduce una dependencia de terceros y una superficie de confianza adicional en la cadena de suministro.
- **Idiomas no especificados**: no se indica qué idiomas soporta el modelo de voz, lo que impide asumir multilingüismo.
- **Sin datos de calidad de voz**: no hay benchmarks, MOS ni muestras de audio documentadas en la información disponible; no se puede evaluar la calidad subjetiva ni compararse con otros TTS.
- **Riesgo de alucinación**: no aplica en el sentido de texto generativo, pero un modelo TTS puede producir pronunciaciones incorrectas o artefactos de audio ante entradas fuera de distribución; no hay documentación al respecto.
- **Sesgos**: no disponibles; no se documenta composición de datos de entrenamiento ni sesgos de voz.
- **Formato propietario**: el `.sealpkg` no es inspeccionable con herramientas estándar (safetensors, GGUF); la depuración o el ajuste fino sobre los pesos no es posible sin el Publisher SDK.
- **Madurez del proyecto**: repositorio con 0 descargas y 1 like en el momento de la consulta; creado en diciembre de 2026, sin evidencia de adopción o mantenimiento a largo plazo.

## Enlaces

- [Hugging Face: tamperproofai/kitten-tts-2-mini-seal](https://huggingface.co/tamperproofai/kitten-tts-2-mini-seal)
- [Modelo base: mlx-community/kitten-tts-mini](https://huggingface.co/mlx-community/kitten-tts-mini)
- [Tamper Proof AI](https://tamperproof.io)
- [Contacto para el Publisher SDK](https://tamperproof.io/contact/)
- [Descarga del runtime Seal 0.4.0](https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl)
