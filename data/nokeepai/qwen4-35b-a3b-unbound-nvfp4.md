# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una conversión cuantizada a NVFP4 (formato de 4 bits de NVIDIA para arquitecturas Blackwell) del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeepai (nokeep labs). Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con etiqueta de pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto. Su denominación "Unbound" corresponde a un ajuste orientado a eliminar las capas de rechazo por seguridad del modelo base, de modo que responde a instrucciones sensibles sin negativas estratificadas.

La relevancia de esta versión radica en el empaquetado: un único checkpoint autocontenido de 43,70 GiB en 11 ficheros safetensors, convertido directamente desde los pesos BF16 verificados del modelo v2.0, listo para servir en vLLM sobre GPU NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000). El autor declara una verificación en vivo sobre vLLM con 197/218 (90,4 %) en Tool-Eval-Bench en modo difícil (109 escenarios), lo que sitúa el foco en cargas de trabajo de agentes y uso de herramientas.

La ventana de contexto declarada en el quickstart es de 65.536 tokens, con decodificación especulativa y parsers de razonamiento y de llamadas a herramientas integrados en la receta de servicio. La licencia es Apache 2.0 con fichero NOTICE, lo que permite uso comercial, redistribución y servicio alojado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4; tipo exacto de atención no disponible |
| Parametros totales | No disponible (el identificador 35B-A3B sugiere 35B totales y 3B activos, dato no verificado en la información proporcionada) |
| Parametros activos | No disponible (ver nota anterior) |
| Longitud de contexto | 65.536 tokens (según el comando de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (4 bits, NVIDIA ModelOpt); repo etiquetado como 8-bit por el campo de cuantización de ModelOpt |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe (etiqueta genérica); lista completa no disponible |
| Licencia | Apache 2.0 con fichero NOTICE |
| Formato de pesos | safetensors (11 shards, 43,70 GiB en total) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (etiquetas `qwen4_moe`, `moe`), con cuantización NVFP4 realizada mediante NVIDIA ModelOpt a partir de los pesos BF16 del checkpoint `nokeepai/Qwen4-35B-A3B-Unbound` v2.0. El repositorio incluye ficheros de código Python propios del modelo (`encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`, `qwen4_detector.py`), lo que obliga a usar `--trust-remote-code` en vLLM, y un tokenizador basado en tiktoken.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas en el modelo base. Lo único documentado en el ajuste "Unbound" es su objetivo: eliminar los rechazos por seguridad ante instrucciones sensibles o dañinas. En la receta de servicio se habilitan decodificación especulativa, caché de prefijos, elección automática de herramienta y parsers específicos (`qwen3_coder` para tool calling y `qwen4` para razonamiento), lo que indica soporte nativo de modo razonamiento y de llamadas a funciones estructuradas.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento dedicado (parser `qwen4` en vLLM).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`, con `preprocessor_config.json` y `processor_config.json` incluidos).
- Llamadas a herramientas y funciones estructuradas, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Uso en agentes y flujos multi-turno con gestión de prefijos en caché.
- Multilingüe con soporte declarado de inglés, chino y etiqueta genérica multilingüe.
- Comportamiento sin rechazos estratificados por seguridad: sigue instrucciones sensibles o dañinas de forma directa.
- Cuantización NVFP4 optimizada para decodificación en GPU Blackwell.

## Casos de uso

- Orquestación de agentes con herramientas: el modelo encaja en pipelines de agentes donde se requiere elegir y parametrizar funciones de forma fiable, respaldado por el parser de tool calling y por el 90,4 % declarado en Tool-Eval-Bench (modo difícil).
- Automatización de soporte técnico multi-turno: con 65.536 tokens de contexto y caché de prefijos, puede mantener conversaciones largas con historial extenso de tickets o documentación adjunta sin recomputar el prefijo en cada turno.
- Análisis de documentos con imágenes: al admitir entrada image-text-to-text, sirve para extraer datos de capturas, formularios o diagramas combinados con texto en flujos de extracción estructurada.
- Generación y revisión de código en CI/CD: la integración con vLLM y el parser `qwen3_coder` permiten invocarlo como servicio para revisar parches, generar tests o resolver issues con contexto de repositorio amplio.
- Investigación en seguridad y red teaming: al no aplicar rechazos por defecto, es útil para estudiar respuestas del modelo ante prompts adversarios, siempre con moderación externa obligatoria.
- Evaluación comparativa de cuantizaciones: al existir el checkpoint BF16 de referencia, permite medir la degradación introducida por NVFP4 en tareas de agente y razonamiento con la misma receta de servicio.
- Servicio privado de asistencia técnica sin filtros editoriales: para casos donde la política de contenido la define la aplicación y no el modelo, con moderación propia en la capa de entrada y salida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tool-Eval-Bench (modo difícil, 109 escenarios) | 197/218 (90,4 %, nivel Excelente) | Verificación en vivo sobre vLLM en GPU Blackwell, según el autor |

El autor remite al card del modelo BF16 de referencia para el resto de benchmarks (16 comparativas emparejadas, tablas de chat en 10 idiomas y desglose de unboundBench v3), datos que no están incluidos en la información disponible de esta ficha. No se han publicado en esta ficha resultados de MMLU, HumanEval o GSM8K para la versión NVFP4.

## Requisitos de hardware

- Peso del checkpoint en disco: 43,70 GiB en 11 ficheros safetensors; el repositorio completo ocupa 170,8 GB, incluyendo ficheros auxiliares y verificación.
- VRAM para inferencia: al menos ~44 GiB solo para pesos, más caché KV para 65.536 tokens; con `--gpu-memory-utilization 0.92`, una GPU de 96 GB (B200 o RTX PRO 6000) o una de 48 GB con margen ajustado son el entorno previsto.
- GPU soportadas según el autor: NVIDIA Blackwell, en concreto B200, RTX 5090 y RTX PRO 6000. NVFP4 no es ejecutable en generaciones anteriores sin fallback.
- GPU de consumo: la RTX 5090 (32 GB) no parece suficiente para los 43,70 GiB de pesos en una única tarjeta; no hay confirmación de despliegue multi-GPU en el material proporcionado.
- Despliegue: vLLM con `--tensor-parallel-size 1`, `--trust-remote-code`, `--max-model-len 65536`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen4`. No se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-Unbound-NVFP4 | Qwen4-35B-A3B-Unbound (BF16) |
|---|---|---|
| Formato | NVFP4, 43,70 GiB | BF16, tamaño no disponible |
| Hardware objetivo | GPU NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000) | GPU de mayor capacidad en VRAM |
| Resultados publicados | Tool-Eval-Bench 197/218 (90,4 %) | Card de referencia con 16 benchmarks BF16 y tablas en 10 idiomas |
| Contexto | 65.536 tokens en receta vLLM | No disponible |
| Licencia | Apache 2.0 + NOTICE | Apache 2.0 + NOTICE |
| Relación | Derivado cuantizado del BF16 | Modelo base del que se cuantiza |

No se dispone de información sobre otros modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo sigue instrucciones dañinas: no aplica rechazos de seguridad estratificados, por lo que es obligatorio añadir moderación y controles de aprobación propios antes de exponerlo a usuarios finales o de conectarlo a herramientas.
- Riesgo de alucinación no cuantificado en la información disponible; el ajuste sin rechazos puede aumentar la confianza en respuestas incorrectas.
- La cuantización NVFP4 introduce degradación frente al BF16 de referencia; el único dato publicado de la versión cuantizada es el resultado de Tool-Eval-Bench.
- Dependencia fuerte de hardware Blackwell y de `--trust-remote-code`: el repositorio incluye código Python propio que se ejecuta al cargar el modelo, lo que supone una superficie de confianza adicional.
- Cobertura de idiomas declarada de forma escueta (inglés, chino, multilingüe genérico); calidad en otros idiomas no está medida en el material disponible.
- Las etiquetas de cuantización mezclan "8-bit" (ModelOpt) y "nvfp4" (4 bits); conviene verificar el `hf_quant_config.json` antes de dimensionar hardware.
- Uso comercial permitido bajo Apache 2.0, con obligación de conservar el fichero NOTICE; se agradece atribución en APIs alojadas, según el autor.
- El aviso de la model card sobre la API de pago y las notas de comunidad son material promocional del autor y no forman parte de las especificaciones técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sumas SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4/blob/main/SHA256SUMS.txt
- Sitio del autor: https://nokeep.ai/
- X del autor: https://x.com/nokeepai
- X adicional: https://x.com/nikshepsvn
- X adicional: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Perfil en Hugging Face: https://huggingface.co/nokeepai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
