# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix

## Resumen
Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix es un empaquetado en formato propietario `.infernix` del checkpoint NVFP4 de NVIDIA `nvidia/Qwen3.8-Flash-Next-NVFP4`, orientado al motor de inferencia C++/CUDA Infernix, escrito por Wallawalla47. El objetivo es ejecutar un modelo MoE multimodal de gran tamaño —48 capas, 512 expertos enrutados por capa con top-10, más un drafter MTP y torre de visión— en una única RTX 5090 de 32 GB de VRAM mediante una combinación de offloading: los 24.576 expertos enrutados (63 GiB) residen en RAM de host fijada (pinned), una caché en VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos por capa y la tabla PLE de n-gramas de 52 GB se lee desde un NVMe en bloques aleatorios de 4 KiB.

El modelo base pertenece a la familia Qwen3.8-Flash-Next (etiquetado internamente como `qwen4_exp` en las tags del repositorio) y combina arquitectura MoE, multi-token prediction para decodificación especulativa y capacidades de visión, lo que lo hace apto para tareas image-text-to-text y conversacionales. El empaquetado Infernix preserva de forma bit-exacta los pesos del modelo principal y de la torre de visión respecto al checkpoint de NVIDIA; solo el drafter MTP se cuantiza adicionalmente.

Es relevante ahora porque demuestra que un modelo MoE multimodal cuyos pesos NVFP4 ocupan decenas de gigabytes puede funcionar en una GPU de consumo con cuantización FP4 pensada para Blackwell y un diseño agresivo de memoria heterogénea (VRAM + RAM de host + NVMe). El autor estima una decodificación de 108-131 tokens por segundo entre 8K y 250K tokens de contexto, cifras poco habituales para un modelo de este tamaño sobre hardware de gama consumidor. La licencia aplicada es la NVIDIA Open Model License, acompañada de la atribución correspondiente y de la Qwen Community License 1.0 para el componente Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento disperso (48 capas, 512 expertos enrutados por capa, top-10) más drafter MTP y torre de visión; cuantización NVFP4 |
| Parametros totales | no disponible (el empaquetado ocupa 133,1 GB repartidos en tres partes de 32 GB + 32 GB + 16,37 GB; no se publica el recuento de parámetros) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa; no se publica el número de parámetros activos totales) |
| Longitud de contexto | Al menos 250.000 tokens (el autor reporta rendimiento medido desde 8K hasta 250K tokens de contexto) |
| Tipos de cuantizacion | NVFP4 (pesos principales y expertos); drafter MTP cuantizado adicionalmente; tabla PLE en FP8 (recomendada, 52,43 GB), BF16, BF16-P12, NVFP4 o IQ4_NL/GSQ-RCO según la variante de volumen |
| Idiomas soportados | no disponible (las etiquetas de idioma no están declaradas en el repositorio) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`); se incluye además Qwen Community License 1.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix, tres partes) más volumen `.ngram` separado y `conversion.json` |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 48 capas y 512 expertos enrutados por capa, de los que se activan los 10 de mayor puntuación (top-10). El repositorio cuantiza los expertos y los pesos densos en NVFP4, un formato de 4 bits con escalas por bloque que NVIDIA ha optimizado para la arquitectura Blackwell. El empaquetado Infernix incluye además un drafter MTP (multi-token prediction) que propone tokens para que el modelo principal los verifique, y una torre de visión compatible con la inferencia image-text-to-text.

Un componente característico de la familia Qwen3.8-Flash-Next es la tabla PLE de n-gramas: 320.001.536 filas que no se almacenan en el cuerpo del modelo, sino en un volumen separado que Infernix lee en bloques aleatorios de 4 KiB desde un NVMe. Existen cinco volúmenes de la tabla, uno por formato de fila (FP8 recomendado, BF16, BF16-P12, NVFP4 e IQ4_NL/GSQ-RCO), mutuamente intercambiables: cualquiera de ellos funciona con cualquier modelo Qwen3.8-Flash-Next. El volumen recomendado en este repositorio es el FP8 con una única escala (la que publica NVIDIA), de 52.429.058.048 bytes.

El empaquetado es bit-exacto respecto al checkpoint de NVIDIA `nvidia/Qwen3.8-Flash-Next-NVFP4` tanto para el modelo principal como para la torre de visión: cada peso utilizado en los cálculos corresponde al original. La única cuantización adicional se aplica al drafter MTP, que no forma parte del cálculo principal sino que genera propuestas que el modelo completo valida. El modelo puede usar un drafter de 776 MB alternativo (`Qwen3.8-Flash-Next-DFlash2-Infernix`, basado en el DFlash2 drafter de Inco AI) que el autor reporta 8-11 % más rápido que el MTP propio en modo `--draft-tokens auto` y un 26 % más en generación de código cuando la salida se muestrea. El propio autor advierte en la model card que el artefacto y la receta de conversión se generaron con asistencia de IA y que probablemente no están exentos de imprecisiones.

## Capacidades
- Generación de texto y conversación multi-turno con contexto largo (hasta al menos 250K tokens).
- Procesamiento multimodal image-text-to-text gracias a la torre de visión.
- Razonamiento y generación de código con decodificación especulativa (drafter MTP nativo o DFlash2 externo).
- Capacidad de n-gram lookup mediante la tabla PLE, orientada a memorización y continuidad de secuencias largas.
- MoE disperso (top-10 sobre 512 expertos por capa) para reducir el cómputo activo por token.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas soportados no están declarados).
- Etiquetas think o modo de pensamiento: no disponible en la documentación de este empaquetado.

## Casos de uso
- Atención al cliente automatizada con contexto largo: el modelo gestiona conversaciones multi-turno con ventanas de hasta 250K tokens, lo que permite introducir manuales extensos, históricos de tickets y políticas de empresa sin recuperación fragmentada.
- Análisis de documentos técnicos con imágenes: al ser image-text-to-text, sirve para extraer información de capturas, diagramas y páginas de PDF en flujos de auditoría o soporte.
- Generación de código en pipelines de CI/CD: el drafter DFlash2 acelera la decodificación (un 26 % en código muestreado según el autor), ventajoso cuando se generan parches o tests en bucle.
- Investigación sobre arquitecturas MoE en GPUs de consumo: permite estudiar el comportamiento de un MoE top-10 de 512 expertos por capa sobre una única RTX 5090, con estadísticas de fallos de caché y uso de RAM de host.
- Experimentos de cuantización NVFP4 en Blackwell: útil para comparar la calidad NVFP4 bit-exacta frente a variantes cuantizadas adicionalmente (por ejemplo, Dense8, con perplejidad 4,654 frente a 4,666 del empaquetado actual).
- Evaluación de decodificación especulativa: permite comparar el drafter MTP nativo con el DFlash2 externo en distintas cargas y longitudes de contexto.
- Banco de pruebas de memoria heterogénea (VRAM + RAM de host + NVMe): útil para ingenieros que diseñan servidores de inferencia con offloading de expertos y volúmenes de n-gramas en disco.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de rendimiento del propio motor Infernix:

| Metric | Valor |
|---|---|
| Decodificación (este empaquetado) | 108-131 tok/s entre 8K y 250K tokens de contexto sobre una RTX 5090 (32 GB) |
| Decodificación (variante Dense8) | 136-160 tok/s en el mismo rango de contexto |
| Mejora Dense8 frente a este empaquetado | ~22 % más rápida; primer token hasta un 7 % antes a 8K de contexto |
| Perplejidad Dense8 | 4,654 |
| Perplejidad este empaquetado | 4,666 |
| Drafter DFlash2 frente a MTP nativo | 8-11 % más rápido en `--draft-tokens auto`; 26 % en código muestreado |

## Requisitos de hardware
- VRAM: 32 GB en una RTX 5090; el autor reporta que el modelo funciona en ese único dispositivo, con los 24.576 expertos enrutados (63 GiB) en RAM de host fijada, una caché de expertos calientes en VRAM y parte de los fallos por capa calculados en CPU.
- Almacenamiento: es necesario un NVMe para el volumen `.ngram` (52,43 GB en el formato FP8 recomendado; las alternativas BF16 ocupan 109,23 GB, BF16-P12 81,92 GB, NVFP4 29,13 GB).
- Requisito de arquitectura: el empaquetado usa NVFP4, formato optimizado para Blackwell, por lo que una RTX 5090 es el dispositivo objetivo del autor. Otros modelos de GPU no están documentados en la información disponible.
- Pila de software: Infernix (motor C++/CUDA). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la documentación disponible. El propio empaquetado declara `inference: false` en la model card.
- Espacio en disco: el repositorio ocupa 133,1 GB, con tres partes `.infernix` de 32 GB, 32 GB y 16,37 GB que deben mantenerse en el mismo directorio.
- Latencia: el autor reporta tiempos de primer token hasta un 7 % mejores en la variante Dense8 a 8K de contexto; no se publican cifras absolutas del primer token.
- Throughput: como referencia comparativa, 108-131 tok/s con DFlash2 activado en el rango 8K-250K de contexto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantización | Licencia | Rendimiento observado | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (este) | MoE 48 capas, 512 expertos/layer, top-10, MTP, visión | NVFP4 (bit-exacto a NVIDIA) | NVIDIA Open Model License | 108-131 tok/s en RTX 5090; perplejidad 4,666 | `.infernix` + `.ngram` |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | Misma familia y expertos NVFP4; densos y `lm_head` en 8 bits | NVFP4 + 8 bits | NVIDIA Open Model License | 136-160 tok/s, ~22 % más rápido; perplejidad 4,654 | `.infernix` + `.ngram` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (modelo base) | Misma arquitectura MoE y multimodal | NVFP4 | NVIDIA Open Model License | No se publica throughput del checkpoint original en la información disponible | Safetensors, no indicado explícitamente |
| Qwen3.8-Flash-Next-DFlash2-Infernix (solo drafter) | Drafter especulativo de 776 MB | no disponible | no disponible | 8-11 % de mejora de velocidad sobre MTP (26 % en código) | `.infernix` |

## Limitaciones y advertencias
- El artefacto es trabajo de aficionado, generado en parte con asistencia de IA; el propio autor advierte que puede estar incompleto o contener imprecisiones. Su uso en producción exige validación independiente.
- El formato `.infernix` es propietario y exclusivo de Infernix; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La cuantización NVFP4 está orientada a Blackwell, de modo que la portabilidad a otras arquitecturas de GPU no está garantizada.
- Depende de un NVMe con suficiente espacio libre (mínimo 29,13 GB si se elige el volumen NVFP4, 52,43 GB en el FP8 recomendado) y de RAM de host amplia para alojar los 24.576 expertos (63 GiB); sin ambos recursos no es viable.
- Los idiomas soportados y las métricas de calidad por idioma no están documentados.
- La licencia NVIDIA Open Model License es una licencia comercial de modelo abierto con condiciones, no una licencia permisiva estándar; hay que leerla antes de cualquier uso comercial. El componente Qwen queda sujeto a Qwen Community License 1.0.
- Las métricas de rendimiento publicadas (108-131 tok/s) proceden del autor, no de un tercero independiente, y corresponden a la RTX 5090 con el motor y las compilaciones descritas; no hay reproducción externa.
- El drafter MTP está cuantizado adicionalmente y no es bit-exacto; solo el modelo principal y la torre de visión lo son.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; si el modelo base los soportara, este empaquetado no lo declara.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad, sesgos ni tasas de error en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Drafter DFlash2 empaquetado: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Volumen n-grama BF16 y BF16-P12 (variante FP8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Volumen n-grama NVFP4 (FP4-Local): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Volumen n-grama IQ4_NL (GSQ-RCO): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
