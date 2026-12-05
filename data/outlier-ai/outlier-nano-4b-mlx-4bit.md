# Outlier-Ai/Outlier-Nano-4B-MLX-4bit

## Resumen

Outlier Nano 4B (MLX 4-bit) es una conversión cuantizada del modelo Qwen3.5-4B de Alibaba Qwen al formato MLX de 4 bits, publicada por Outlier-Ai como parte de la lineup de su aplicación de escritorio para macOS. No se trata de un fine-tune ni de una fusión de modelos: los pesos son los del modelo base, únicamente convertidos y cuantizados, con el codificador de visión eliminado para dejar un modelo estrictamente de texto. Su función es servir como tier "Nano" dentro de la app Outlier, que descarga exactamente estos ficheros para ejecución local en Apple Silicon.

El modelo resuelve el problema de desplegar un LLM de 4.205.751.296 parámetros en equipos con memoria unificada limitada: con un peso de descarga de 2,37 GB y un requisito mínimo de 6 GB de memoria unificada, cabe en Macs de gama de entrada con chip M1 o superior. La arquitectura subyacente es la del Qwen3.5-4B original (familia transformer densa, tag `qwen3_5`), con soporte declarado de razonamiento, tool calling y 15 idiomas.

Es relevante ahora por dos motivos: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el ecosistema MLX permite inferencia nativa sobre Metal en macOS sin depender de CUDA ni de servicios en la nube. La model card reporta 52,0 % de precisión en una muestra de 200 preguntas de MMLU y 71,7 tok/s de decodificación en un M1 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); codificador de visión eliminado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); no se documentan otros niveles en este repositorio |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |
| Tamano del repositorio | 4,8 GB (descarga de la app: 2,37 GB) |
| Memoria unificada minima | 6 GB |
| Plataforma | Apple Silicon (M1, M2, M3, M4), macOS, Metal |
| Modelo base | Qwen/Qwen3.5-4B |
| Fecha de creacion | 2026-04-30 |
| Ultima actualizacion | 2026-11-20 |

## Arquitectura y entrenamiento

La ficha técnica del repositorio no documenta detalles de la arquitectura interna más allá del tag `qwen3_5` y la referencia al modelo base Qwen/Qwen3.5-4B. Se trata, por tanto, de un transformer denso de 4.205.751.296 parámetros, no de una arquitectura MoE ni híbrida SSM. El codificador de visión del modelo base ha sido eliminado, de modo que el resultado es un modelo exclusivamente de texto.

No hubo entrenamiento adicional por parte de Outlier-Ai: la model card afirma explícitamente que no hay fine-tune ni merge, solo conversión a MLX 4-bit. Por consiguiente, los datos de entrenamiento, el número de tokens, la composición del dataset y las etapas de RLHF/DPO son los del Qwen3.5-4B original y no se detallan en la información disponible. Tampoco se documentan innovaciones técnicas propias de esta conversión más allá de la cuantización a 4 bits y la integración con MLX.

Existe una rama experimental etiquetada `combined-v1` con un checkpoint fusionado de mayo de 2026 que no ha superado las pruebas de release de la app y que la aplicación no descarga; la rama `main` es la conversión probada de Qwen3.5-4B.

## Capacidades

- Generación de texto conversacional y de instrucciones (`chat`, `instruct`, `conversational`).
- Razonamiento con modo de pensamiento: los tags del repositorio incluyen `reasoning` y `thinking`; la model card menciona etiquetas think para el modo de razonamiento.
- Tool calling y function calling (`function-calling`, `tool-use`), lo que habilita integración con herramientas externas.
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline sin nube (`no-cloud`, `offline`, `on-device`, `private-ai`), con los datos permaneciendo en el dispositivo.
- Inferencia eficiente en Apple Silicon mediante MLX y Metal (`edge-ai`, `efficient`, `low-ram`).
- No dispone de capacidades de visión: el codificador visual fue eliminado en la conversión.

## Casos de uso

- Asistente conversacional local en macOS: la app Outlier descarga estos pesos y ejecuta el modelo de forma privada en un Mac con 6 GB de memoria unificada, sin cuenta ni conexión a internet, adecuado para usuarios que no quieren enviar conversaciones a la nube.
- Automatización con tool calling en flujos de escritorio: el soporte de function calling permite al modelo invocar scripts locales, APIs internas o comandos del sistema dentro de una aplicación macOS, con la ventaja de que la latencia no depende de la red.
- Prototipado rápido de agentes multi-paso: con modo de razonamiento y tool use, sirve para validar cadenas de razonamiento y llamadas a herramientas en un portátil antes de escalar a modelos mayores de la misma familia (Lite 9B, Quick 26B, Core 27B).
- Procesamiento de texto multilingüe en local: al cubrir 15 idiomas, puede emplearse para resumir, clasificar o reescribir documentos en español, francés, alemán, japonés o árabe sin salir del dispositivo, útil en entornos con requisitos de confidencialidad.
- Generación de código asistida en el editor: aunque no se han publicado resultados de HumanEval, el modelo base Qwen3.5 está orientado a tareas de código; puede integrarse en plugins de editor en Mac para autocompletado y explicación de fragmentos.
- Educación y experimentación con LLM en Apple Silicon: al ser una conversión MLX de 4 bits con licencia Apache 2.0, es adecuado para cursos y laboratorios que necesiten ejecutar y modificar un modelo de 4B en hardware de consumo sin GPU dedicada.
- Backend de bajo consumo para demos y pruebas de integración: con 71,7 tok/s medidos en M1 Ultra, puede sostener prototipos de chat o generación de texto en un Mac mini como servidor local de desarrollo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card. La muestra de MMLU es pequeña (n=200), con un margen de error declarado de hasta 7 puntos porcentuales en cualquier dirección.

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 52,0 % (104/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24; no verificado (`verified: false`) |
| HumanEval | No medido | — |
| SWE-bench Verified (agentic) | No medido | — |
| Velocidad de decodificación, M1 Ultra | 71,7 tok/s | Medido el 2026-04-29 |

La model card advierte de que la build de la app distribuida es posterior a la medida y que estas cifras no se han vuelto a ejecutar sobre ella. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada mínima: 6 GB de memoria unificada en Apple Silicon.
- Tamaño de descarga: 2,37 GB; el repositorio completo ocupa 4,8 GB.
- GPU compatibles: chips Apple M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), mediante Metal.
- No está pensado para GPU NVIDIA ni CUDA: el formato es MLX, específico de Apple Silicon.
- Cabe en GPU de consumo en el sentido de que cabe en Macs de gama de entrada con 8 GB de memoria unificada o superior; no se distribuyen pesos GGUF para tarjetas gráficas convencionales.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Nano-4B-MLX-4bit`) o la app Outlier para macOS (`brew install --cask outlier-host/tap/outlier`).
- Throughput medido: 71,7 tok/s de decodificación en M1 Ultra (2026-04-29). No se han publicado cifras de latencia ni de throughput para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Nano 4B (MLX 4-bit) | 4.205.751.296 | No disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face + app Outlier (gratis) |
| Outlier Lite 9B (MLX 4-bit) | No disponible | No disponible | MLX 4-bit | No disponible en la información | Hugging Face + app Outlier (gratis) |
| Outlier Quick 26B (MoE, MLX 4-bit) | No disponible | No disponible | MLX 4-bit | No disponible en la información | Hugging Face + app Outlier (Pro, pago) |
| Outlier Core 27B (MLX 4-bit) | No disponible | No disponible | MLX 4-bit | No disponible en la información | Hugging Face + app Outlier (Pro, pago) |

Los tres modelos comparables pertenecen a la misma lineup y comparten el mismo enfoque de conversión MLX 4-bit para macOS. No se dispone de datos de rendimiento, contexto ni licencia de los tiers superiores en la información proporcionada, por lo que la comparación cuantitativa no es posible. Frente al modelo base Qwen/Qwen3.5-4B, la diferencia principal es la cuantización a 4 bits y la eliminación del codificador de visión, a cambio de una huella de memoria mucho menor.

## Limitaciones y advertencias

- El resultado de MMLU (52,0 %) procede de una muestra de solo 200 preguntas y está marcado como no verificado; el propio autor admite un margen de error de hasta 7 puntos.
- Las cifras de velocidad se midieron en un M1 Ultra y sobre una build anterior a la distribuida; no se han revalidado.
- No hay datos publicados de HumanEval ni de SWE-bench Verified, por lo que el rendimiento en código y en tareas agénticas no está cuantificado.
- La longitud de contexto no está documentada en esta ficha; debe consultarse la model card del modelo base Qwen3.5-4B antes de diseñar aplicaciones que dependan de ventanas largas.
- Al ser una cuantización a 4 bits, es esperable cierta degradación respecto al modelo base de precisión completa, especialmente en razonamiento matemático y en tool calling complejo; no se han publicado mediciones de esa degradación.
- El modelo es solo de texto: no procesa imágenes, aunque el modelo base tuviera codificador de visión.
- Riesgo de alucinación inherente a un modelo de 4B: no debe usarse como fuente de verdad en dominios factuales sin verificación externa.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible; se heredan los del modelo base.
- La rama `combined-v1` es un checkpoint experimental que no ha superado las pruebas de release y no debe usarse en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-4B por si añaden condiciones adicionales.
- La app Outlier es exclusiva de macOS sobre Apple Silicon; no hay soporte para Linux, Windows ni GPU NVIDIA en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- App Outlier para Mac: https://outlier.host/
- Benchmarks por tier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
