# netprojects/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B es el modelo de traducción más grande de la familia Hy-MT3 de Tencent, publicada el 24 de noviembre de 2026 junto con variantes de 1.8B y 7B. Se trata de un modelo de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos, diseñado específicamente para traducción multilingüe entre unos 100 idiomas y dialectos.

La versión aquí descrita, `netprojects/Hy-MT3-30B-A3B-MLX-8bit`, es una conversión comunitaria del modelo original de Tencent a formato MLX para Apple Silicon, cuantizada a 8 bits (afín, grupo 64) con un tamaño de repositorio de 32,0 GB. Incluye una implementación propia de la arquitectura `hy_v3` que mlx-lm todavía no soporta de serie, lo que permite cargar el modelo con `trust_remote_code`.

Su relevancia radica en que combina cobertura de unos 100 idiomas (incluidos cinco idiomas minoritarios chinos y 64 idiomas nuevos como griego, rumano, húngaro y lenguas nórdicas y bálticas) con una reducción reportada del 43 % en errores de traducción, 74 % menos omisiones o adiciones y 40 % menos errores de seguimiento de instrucciones frente a Hy-MT2 en datos del mundo real. Además, es la única vía práctica de ejecutar el modelo en Mac con memoria unificada de 64 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE `hy_v3` (128 expertos, 1 experto compartido, primera capa densa) |
| Parámetros totales | 30B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | No disponible (la model card recomienda entradas de hasta ~8K tokens y hasta 4.096 tokens nuevos) |
| Tipos de cuantización | 8-bit (afín, grupo 64); existen builds de 4-bit y 6-bit del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 minoritarios chinos, 64 nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Hy-MT3-30B-A3B emplea una arquitectura de mezcla de expertos denominada `hy_v3`, con 128 expertos, un experto compartido y la primera capa densa. La implementación MLX incluida en el repositorio incorpora normalización RMS por cabeza en q/k, un router sigmoide con sesgo por puntuación de experto y mantiene los pesos del router en float32 sin cuantizar. La conversión fue verificada contra la implementación de referencia `HYV3` de Hugging Face Transformers sobre un modelo aleatorio pequeño, con una diferencia relativa máxima de 3e-7 y decodificación con caché idéntica a una pasada forward completa.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que Tencent publica un informe técnico (arXiv 2611.27673) con los resultados completos, y que el modelo obtiene los mejores resultados globales de todos los evaluados por Tencent en modo no-thinking. La conversión a MLX se realizó con mlx-lm 0.32.2 sobre la revisión `08ae9ac` del modelo original.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluidos griego, rumano, húngaro, lenguas nórdicas y bálticas, y cinco idiomas minoritarios chinos.
- Traducción con preservación de delimitadores y de datos estructurados (JSON, XML).
- Soporte de plantillas de prompt para listas de terminología (formato "`term` translates to `translation`"), estilo requerido y preferencias personales.
- Traducción bidireccional: la model card muestra ejemplos de inglés a griego, chino, japonés, alemán, francés, español, árabe y ruso, y de griego y chino a inglés.
- Modo no-thinking con los mejores resultados globales reportados por Tencent entre los modelos evaluados.
- Seguimiento de instrucciones con reducción reportada del 40 % en errores frente a Hy-MT2.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica en pipelines de localización: el modelo acepta entradas de hasta ~8K tokens y preserva delimitadores y estructuras JSON/XML, lo que permite traducir ficheros de recursos y catálogos de mensajes sin romper el formato.
- Atención al cliente multilingüe: con ~100 idiomas soportados y seguimiento de instrucciones mejorado, puede gestionar respuestas en el idioma del usuario dentro de un flujo con plantilla de chat y temperatura 0.7.
- Traducción de contenido editorial con glosarios: las plantillas de terminología ("`term` translates to `translation`") permiten fijar vocabulario específico de marca o dominio en cada petición.
- Procesamiento de datos estructurados en backends: la preservación de JSON y XML lo hace adecuado para traducir campos de bases de datos o respuestas de API manteniendo la validez sintáctica.
- Ejecución local en Mac para flujos con requisitos de privacidad: al correr sobre MLX en Apple Silicon con 64 GB o más de memoria unificada, los textos no salen del equipo, lo que encaja en entornos con datos sensibles.
- Servidor compatible con OpenAI: `mlx_lm.server` expone el modelo en el puerto 8000, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Traducción de contenidos hacia idiomas minoritarios o de baja资源 como los cinco idiomas minoritarios chinos incluidos, donde los modelos generalistas suelen fallar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita comparativas agregadas frente a Hy-MT2 (43 % menos errores de traducción, 74 % menos omisiones o adiciones, 40 % menos errores de seguimiento de instrucciones) y remite al informe técnico arXiv 2611.27673 para los resultados completos, pero no incluye tablas con métricas por benchmark en el texto disponible.

Verificaciones de la conversión realizadas por el autor en un MacBook Pro M5 Max (128 GB) con mlx-lm 0.32.2:

| Build | Tamaño | Mismo siguiente token que bf16 | Prueba de humo de traducción | Memoria Mac sugerida |
|---|---|---|---|---|
| 6-bit (recomendado) | 24,4 GB | 100,0 % | 10/10 | 48 GB+ |
| 8-bit (este build) | 32,0 GB | 100,0 % | 10/10 | 48 GB+ |
| 4-bit | 16,9 GB | 97,1 % | 10/10 | 32 GB+ |

La comparación de siguiente token se hizo sobre 204 posiciones generadas con decodificación greedy (hasta 128 tokens) en 10 prompts hacia griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino hacia inglés.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,0 GB de pesos en 8-bit; el autor sugiere 64 GB o más de memoria en Mac para este build, y 48 GB+ como mínimo para los builds de 6 y 8 bits.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (el autor verificó en un MacBook Pro M5 Max de 128 GB). No hay datos de ejecución en GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en Mac con 64 GB o más; para 32 GB existe el build de 4-bit (16,9 GB) del mismo autor.
- Opciones de despliegue: mlx-lm (>=0.32.2) con `--trust-remote-code`, `mlx_lm.generate`, API Python `mlx_lm.load`/`generate` y servidor compatible con OpenAI mediante `mlx_lm.server`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (este, MLX 8-bit) | 30B totales / ~3B activos | ~8K tokens de entrada recomendados | Mejor global reportado por Tencent en modo no-thinking; 100 % de acuerdo con bf16 en siguiente token | Apache 2.0 | Hugging Face, formato MLX |
| Hy-MT3-30B-A3B (original Tencent, bf16) | 30B totales / ~3B activos | No disponible | Referencia bf16 | Apache 2.0 | Hugging Face |
| Hy-MT3-7B (MLX 8-bit) | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face, formato MLX (8,0 GB) |
| Hy-MT3-1.8B (MLX 8-bit) | 1,8B | No disponible | No disponible | Apache 2.0 | Hugging Face, formato MLX (1,9 GB) |

No se dispone de comparativas con modelos de traducción de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura `hy_v3` no está incluida en mlx-lm; es obligatorio pasar `--trust-remote-code` o `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del repositorio.
- El repositorio ocupa 32,0 GB; la descarga y el almacenamiento requieren espacio considerable.
- La model card recomienda entradas de hasta ~8K tokens y hasta 4.096 tokens nuevos; no se especifica la longitud de contexto máxima real del modelo.
- No hay prompt de sistema por defecto; los resultados dependen de la plantilla de chat y de los parámetros recomendados (temperatura 0.7, top_p 1.0, top_k desactivado, penalización de repetición 1.0).
- La conversión es comunitaria (netprojects), no oficial de Tencent; aunque se verificó el acuerdo con bf16, no hay garantía de soporte continuado.
- Los pesos del router permanecen en float32 y no se cuantizan, lo que consume memoria adicional no reflejada en el tamaño del build.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo especializado en traducción, su uso fuera de esa tarea no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de Tencent por si añade condiciones adicionales.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build 6-bit recomendado: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Hy-MT3-7B 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Hy-MT3-7B 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Hy-MT3-7B 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Hy-MT3-1.8B 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Hy-MT3-1.8B 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Informe técnico: arXiv 2611.27673 (citado en la model card; no se proporciona URL directa)
