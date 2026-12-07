# zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt

## Resumen

Dongfangshuo-Qwen3.8-Flash-Next-Basalt es un paquete de pesos cuantizados en formato `.basalt` v2, publicado por el usuario zlinwzx, construido sobre un modelo base denominado Qwen3.8-Flash-Next. Se trata de una distribución quirúrgica de cuantizaciones mixtas (Q5_K, Q8_0, Q4_K, Q5_1) pensada específicamente para ejecutar un modelo de arquitectura MoE con 48 capas y 24.576 expertos enrutados en una única GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (sm_120, instancia Colab G4). El repositorio ocupa 125,1 GB y el pack principal declara 116,520 GiB.

El interés del artefacto es de ingeniería de despliegue más que de investigación: propone una asignación selectiva de precisión por capas (las 12 capas de atención completa QSA, las capas iniciales y las finales se elevan a Q5_K/Q8_0, mientras el resto permanece en Q4_K/Q5_1) para mantener el 100% de los expertos residentes en VRAM y dejar margen para un pool KV elástico con contexto YaRN de 512K. Incluye además un módulo MTP/dense autodestilado con draft_vocab para decodificación especulativa, un proyector de visión en BF16 y caché precalculada hc8.

No se dispone de información sobre el desarrollador del modelo base, la composición del dataset de entrenamiento ni resultados de evaluación. La model card se centra exclusivamente en el proceso de cuantización y en el arranque en frío sobre Colab G4 mediante un script de bootstrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (12 capas de atención completa QSA y capas de atención lineal); 48 capas; módulo MTP/dense para decodificación especulativa |
| Parametros totales | no disponible (24.576 expertos enrutados declarados) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens con YaRN (según la model card) |
| Tipos de cuantizacion | Mixta por capas: Q5_K / Q8_0 en 24 capas estratégicas (0..7, 12 anclas QSA, capa 30, capas 41..47); Q4_K / Q5_1 en las 24 restantes; proyector de visión en BF16; draft en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | `.basalt` v2 (pack de 116,520 GiB); requiere la librería `basalt` |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de cuantización, no el entrenamiento del modelo base. El modelo consta de 48 capas con una mezcla de atención: 12 capas de atención completa denominadas QSA actúan como anclas globales, mientras el resto emplea atención lineal, un patrón híbrido habitual para reducir el coste de contexto largo. La capa MoE contiene 24.576 expertos enrutados en total, de los cuales el pack mantiene el 100% residentes en VRAM (80,86 GiB dedicados a expertos, ~86,0 GiB de pesos totales en GPU).

El artefacto incorpora un cabezal MTP (multi-token prediction) denso autodestilado junto con un `draft_vocab`, lo que habilita decodificación especulativa con una tasa de aceptación declarada del ~63% y un throughput de un solo stream de ~220-235 tok/s. También incluye un proyector multimodal `mmproj` en BF16 para entrada de visión y una caché `hc8` precalculada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imágenes mediante el proyector de visión BF16 incluido en el pack.
- Decodificación especulativa con cabezal MTP y vocabulario draft, orientada a reducir latencia en inferencia de un solo stream.
- Manejo de contextos muy largos (hasta 512K tokens con YaRN), adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidad MoE con 24.576 expertos, lo que sugiere una cobertura amplia de dominios, aunque no se detalla la especialización.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: el pack está calibrado para una RTX PRO 6000 Blackwell (sm_120) en Colab G4, de modo que un equipo o un investigador individual puede servir un MoE de gran tamaño sin clúster multi-GPU.
- Análisis de documentos muy largos: con 512K tokens de contexto YaRN y el pool KV elástico, se pueden ingerir informes, expedientes o bases de código completas en una sola pasada sin trocear.
- Asistentes conversacionales de contexto extendido: la ventana de 512K permite mantener historiales de conversación largos con recuperación implícita de información previa.
- Prototipado rápido en entornos cloud efímeros: el script `bootstrap_g4.sh` permite un arranque en frío en unos 3,5 minutos en una instancia Colab G4, útil para demos y validaciones puntuales.
- Procesamiento multimodal de documentos escaneados: el proyector `mmproj` en BF16 permite combinar OCR implícito y razonamiento sobre imágenes y texto en el mismo prompt.
- Generación interactiva de baja latencia: la decodificación especulativa con ~63% de aceptación y ~220-235 tok/s en un solo stream es adecuada para interfaces de chat o autocompletado en tiempo real.
- Evaluación comparativa de cuantizaciones: al preservar capas críticas en Q5_K/Q8_0, sirve como banco de pruebas para medir la degradación de calidad de esquemas mixtos frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara métricas de inferencia: ~63% de tasa de aceptación del draft, ~220-235 tok/s de decodificación en un solo stream y ~86,0 GiB de pesos en GPU con ~9,6 GiB libres para el pool KV.

## Requisitos de hardware

- VRAM: 96 GB como objetivo de diseño; ~86,0 GiB ocupados por pesos y ~9,6 GiB restantes para el pool KV elástico.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (sm_120) de 96 GB, en instancia Colab G4.
- GPU consumer: no cabe en tarjetas de 24 GB ni de 48 GB; requiere una GPU profesional de 96 GB o superior.
- Despliegue: librería `basalt` (formato `.basalt` v2) con kernel rápido `DM_PAIRS` para las capas Q5_K/Q8_0; script de arranque `bootstrap_g4.sh` con `huggingface_hub[hf_transfer]`.
- Throughput: ~220-235 tok/s en decodificación de un solo stream según el autor.
- Latencia de arranque en frío: ~3,5 minutos en una instancia Colab G4 limpia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es `other` sin texto de términos en la información disponible; es imprescindible verificar las condiciones del modelo base antes de cualquier uso comercial.
- El pack está calibrado para una GPU concreta (RTX PRO 6000 Blackwell, sm_120); en otras arquitecturas el kernel `DM_PAIRS` puede no estar disponible y el rendimiento caerá.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay validación comunitaria de su funcionamiento ni de su calidad.
- No se documentan los datos de entrenamiento, los idiomas soportados ni las evaluaciones del modelo base, por lo que el riesgo de sesgos y alucinaciones es desconocido.
- La cuantización mixta degrada la precisión de las 24 capas en Q4_K/Q5_1; la calidad frente al modelo original no está medida.
- El contexto de 512K depende de YaRN y de un pool KV elástico; su comportamiento real en prompts largos no está verificado de forma independiente.
- No se especifican los requisitos de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.
- El nombre del repositorio incluye el sufijo NSFW en la model card, lo que sugiere posibles ajustes o datos no aptos para todos los públicos; conviene revisar el contenido antes de desplegarlo en entornos corporativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt
- Script de arranque: `bootstrap_g4.sh` dentro del repositorio (descarga vía `hf_hub_download`)
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
