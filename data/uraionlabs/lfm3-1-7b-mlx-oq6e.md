# UraionLabs/LFM3-1.7B-MLX-oQ6e

## Resumen

LFM3-1.7B-MLX-oQ6e es una cuantización para Apple Silicon del modelo LFM3-1.7B de Liquid AI, publicada por Uraion Labs. Se trata de un modelo de lenguaje de 1.730 millones de parámetros (1,73B) construido sobre una arquitectura tri-híbrida denominada `Lfm3ForCausalLM`, que combina convoluciones cortas con compuerta, atención de ventana deslizante y atención global. Su ventana de contexto alcanza los 262.144 tokens, lo que lo sitúa en la categoría de contexto largo dentro de un formato compacto pensado para ejecución local.

El modelo base está diseñado por Liquid AI para tareas de agente, tool calling y salidas estructuradas en entornos de borde. Esta variante concreta aplica el preset de cuantización oQ6e de oMLX, una mezcla de precisión 6/8 bits que mantiene 33 capas en 8 bits (proyecciones de atención gate/q/k/v/o y la FFN de los bloques más sensibles) y deja el resto en 6 bits. El resultado son 1,45 GB de pesos con unos 6,70 bits efectivos por peso, lo que según el autor ofrece una calidad cercana a 8 bits con aproximadamente el 79% del tamaño.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 1,7B con contexto de 256K y capacidades de razonamiento y llamada a herramientas de forma nativa en Macs con chip M1 a M5, sin depender de GPU dedicadas. El autor reporta unas 152 tokens/s de decodificación en un M5 Pro, lo que lo hace viable para asistentes locales, automatización de escritorio y pipelines de agentes en el propio dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (`lfm3`), tri-híbrida: 13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante (ventana 256) y 6 atenciones globales; 24 capas en total |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrada + salida) |
| Tipos de cuantizacion | oQ6e: 6 bits base con perfil mixto 6/8 bits (33 capas a 8 bits), grupo 64, modo affine; cabecera de salida y embeddings (atados) en 6 bits; ~6,70 bits efectivos por peso |
| Idiomas soportados | 16: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco |
| Licencia | LFM Open License v1.0 (`lfm1.0`, marcada como `other`) |
| Formato de pesos | MLX safetensors (un único `model.safetensors` de 1.447.997.839 bytes) |
| Atencion | GQA, 16 cabezas de consulta / 4 cabezas KV, dimensión de cabeza 128 |
| Vocabulario | 128.000 tokens |
| Libreria / runtime | `mlx`; probado con oMLX 0.7.3 y mlx-vlm 0.7.11 |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer tri-híbrido de 24 capas que reparte el cómputo entre tres tipos de bloque: 13 convoluciones cortas con compuerta (short convolution), 5 capas de atención de ventana deslizante con ventana de 256 tokens y 6 capas de atención global. La atención usa GQA con 16 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 128. Este diseño busca reducir el coste de la atención en secuencias largas manteniendo la capacidad de modelar dependencias globales, algo coherente con la ventana de 262.144 tokens que declara el modelo.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del autor de la cuantización tampoco aporta esos datos, por lo que deben considerarse no disponibles. La innovación técnica destacable en esta publicación no está en el modelo base sino en el proceso de cuantización: el preset oQ6e de oMLX realiza un análisis de sensibilidad por capa y asigna 8 bits a las proyecciones de atención y a la FFN de los bloques más sensibles, manteniendo 6 bits en el resto, con grupo de 64 y modo affine (escala y sesgo por grupo).

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluidos español, inglés, chino, árabe, hindi y las principales lenguas europeas.
- Razonamiento nativo con etiquetas think, según indica la model card del autor.
- Tool calling y function calling en formato XML, con soporte de búsqueda diferida de herramientas (deferred tool search).
- Salidas estructuradas (structured output) para integración en pipelines que requieren JSON u otros formatos validables.
- Capacidades orientadas a agentes y razonamiento multi-paso, con soporte declarado para Hermes Agent y OpenClaw.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Ejecución local en Apple Silicon (M1 a M5) mediante Metal y MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Asistente local en macOS: el modelo puede ejecutarse de forma nativa con oMLX en un Mac con chip M1 o superior, gestionando conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens y sin enviar datos a la nube.
- Automatización de escritorio con agentes: su soporte de tool calling en XML y de búsqueda diferida de herramientas permite construir agentes que invoquen APIs locales, gestionen archivos o controlen aplicaciones del sistema.
- Generación de código y salidas estructuradas en el propio dispositivo: la capacidad de structured output facilita integrarlo en scripts que necesiten JSON validable, por ejemplo para generar configuraciones o extraer datos de documentos.
- Procesamiento de documentos extensos: con 256K de contexto puede resumir contratos, informes o transcripciones largas en una sola pasada, algo útil para flujos de trabajo legales o de investigación en local.
- Atención al cliente en entornos con requisitos de privacidad: al ejecutarse on-device, permite desplegar un chatbot multi-turno en hardware de escritorio sin exponer conversaciones a servicios externos.
- Prototipado rápido de agentes en investigación: su tamaño de 1,45 GB y su velocidad de decodificación reportada (~152 tok/s en M5 Pro) permiten iterar sobre prompts y herramientas con baja latencia en un portátil.
- Traducción y asistencia multilingüe: los 16 idiomas soportados permiten usarlo como traductor local o asistente de redacción en entornos con varias lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una prueba de humo (smoke test) en la que las cuatro variantes de cuantización respondieron correctamente a una comprobación matemática corta y generaron una llamada de herramienta `get_weather` válida en formato OpenAI a través del servidor oMLX. Esa prueba no constituye una evaluación de benchmarks.

| Metrica | Valor reportado |
|---|---|
| Velocidad de decodificación (oQ6e) | ~152 tokens/s en Apple M5 Pro (64 GB), macOS 27, oMLX 0.7.3, 800 tokens generados, media de 2 ejecuciones |
| Calidad | No se han publicado resultados de benchmarks en la información disponible |

## Requisitos de hardware

- VRAM/espacio de pesos: 1,45 GB para la variante oQ6e; el repo completo ocupa 1,5 GB.
- Hardware objetivo: Apple Silicon M1 a M5 con Metal; el autor midió el rendimiento en un M5 Pro con 64 GB de memoria unificada.
- GPU dedicadas: no se mencionan requisitos para A100, H100 o RTX 4090, ya que el formato es MLX safetensors y está pensado para memoria unificada de Apple Silicon.
- Cabe en GPU de consumo: sí, en el sentido de que cabe holgadamente en la memoria unificada de cualquier Mac con chip M1 o superior; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.7.3 o superior y mlx-vlm 0.7.11 o superior (que carga LFM3 como modelo solo de texto). El soporte en `mlx-lm` está aún en desarrollo upstream según el autor.
- Latencia y throughput: ~152 tokens/s de decodificación en un M5 Pro para oQ6e; el autor advierte que las cifras varían según chip, longitud de contexto y configuración.

## Comparativa con modelos similares

El autor publica cuatro variantes de cuantización del mismo modelo base, lo que permite comparar perfiles de precisión y tamaño. No se dispone de datos de benchmarks para comparar con modelos de otros autores.

| Variante | Bits base | Perfil mixto | Cabecera | Tamano | Velocidad (M5 Pro) | Uso recomendado |
|---|---|---|---|---|---|---|
| oQ8e | 8 bits | Uniforme 8 bits | 8 bits | 1,84 GB | ~130 tok/s | Máxima calidad |
| oQ6e (esta) | 6 bits | Mixto 6/8 bits (33 capas a 8 bits) | 6 bits | 1,45 GB | ~152 tok/s | Calidad cercana a 8 bits |
| oQ5e | 5 bits | Mixto 5/6/8 bits (29 a 6b, 8 a 8b) | 6 bits | 1,23 GB | ~174 tok/s | Más rápido, calidad aún sólida |
| oQ4e | 4 bits | Mixto 4/5/6/8 bits (37 a 5b, 2 a 6b, 4 a 8b) | 5 bits | 1,04 GB | ~203 tok/s | El más pequeño y rápido (~1 GB) |

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base ni de esta cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El modelo es una cuantización: la pérdida de precisión respecto al original puede afectar a tareas sensibles, aunque el autor afirma una calidad cercana a 8 bits sin aportar benchmarks que lo respalden.
- Compatibilidad limitada: requiere Apple Silicon y runtimes específicos (oMLX o mlx-vlm); el soporte en `mlx-lm` está en desarrollo, lo que restringe su uso a macOS con Metal.
- Licencia LFM Open License v1.0 (marcada como `other`): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Las cifras de velocidad (~152 tok/s) son mediciones del autor en un M5 Pro concreto y no deben extrapolarse a otros chips o longitudes de contexto.
- El modelo base está pensado para agentes y tool calling; su fiabilidad en producción depende de la validación de las salidas estructuradas y de las llamadas a herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ6e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ8e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ8e
- Variante oQ5e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ4e
- Sitio de Uraion Labs: https://www.uraionlabs.com/
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ6e/blob/main/LICENSE
