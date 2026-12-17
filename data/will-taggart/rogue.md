# will-taggart/ROGUE

## Resumen

ROGUE (Resilient Output Generation Using Ensembles) es un prototipo de investigación de un modelo de lenguaje en inglés desarrollado por will-taggart. Su propuesta es separar el modelo en tres servicios: un componente de contexto compartido (tokenizer, embeddings, atención causal con caché KV), cuatro workers independientes de feed-forward (SwiGLU) y un decoder compartido. La predicción se obtiene promediando las distribuciones de probabilidad de los workers disponibles, de modo que la desaparición de un worker no invalida la siguiente predicción siempre que quede al menos una respuesta válida.

El modelo por defecto tiene 98.100.224 parámetros únicos, anchura 512, diez bloques de contexto y cuatro workers de 9.438.720 parámetros cada uno. El informe técnico documenta una campaña de entrenamiento nominal de 21,1B de tokens (FineWeb, Wikipedia y FineWeb-Edu) y resultados en WikiText-2, ARC-Easy, BLiMP y un diagnóstico de atribución (ACI). El autor advierte explícitamente de que la generación factual abierta sigue siendo poco fiable y de que las puntuaciones no demuestran competencia como asistente.

Es relevante ahora como banco de pruebas de inferencia distribuida tolerante a la pérdida de workers, con transporte TLS 1.3 mutuamente autenticado, activación por steering (CAA) por worker y una app nativa de macOS experimental. El repositorio de Hugging Face no distribuye los checkpoints entrenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención compartida y cuatro workers FFN SwiGLU independientes; agregación por mezcla de probabilidades |
| Parámetros totales | 98.100.224 parámetros únicos (anchura 512, 10 bloques de contexto, 4 workers de 9.438.720 parámetros) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | Evaluado con contexto 1.024 / stride 512 y contexto 256 / stride 256; longitud máxima de entrenamiento no disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible; los checkpoints entrenados no se distribuyen en el repositorio (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura separa el modelo en un servicio de contexto compartido (tokenizer GPT-2 fijado, embeddings, atención causal con scaled-dot-product, RMSNorm, posiciones aprendidas, bloques residuales SwiGLU y caché KV), cuatro workers independientes que son FFN SwiGLU sin atención ni estado de sesión, y un decoder compartido con RMSNorm y proyección de vocabulario atada a los embeddings de entrada durante el entrenamiento. La regla de predicción principal es el promedio aritmético de probabilidades en espacio logarítmico estable; se incluyen como controles experimentales el promedio de logits y una votación instant-runoff acotada sobre candidatos. Con una sola respuesta, el resultado equivale a la distribución de ese worker; con cero respuestas, se devuelve no disponible. El transporte entre servicios usa TLS 1.3 con autenticación mutua, listas de identidades de cliente permitidas, comprobaciones de modelo y posición, y ventana de replay. El entrenamiento se inicia en un solo proceso sobre una A100; la inferencia distribuida es un experimento separado.

El informe técnico describe una campaña de entrenamiento nominal de 21,1B de tokens: la campaña original de FineWeb más 11,1B de tokens nominales de continuación conjunta, incluyendo una ejecución final de +10B con 40% Wikipedia, 40% FineWeb-Edu y 20% FineWeb. El autor aclara que son tokens nominales de exposición acumulada, no 21,1B de actualizaciones a cada componente ni 21,1B de tokens únicos. Se han realizado pilotos controlados de atención, agregación, replay y SFT explicativo. El SFT explicativo sobre el modelo completo aprendió una explicación "enseñada" de la fotosíntesis en tres formatos de prompt pero aumentó la perplejidad de texto general entre un 13% y un 16%; el ajuste solo de workers preservó mejor la perplejidad (aumento del 1,7% al 3,9%) pero confundió fotosíntesis con respiración.

## Capacidades

- Generación de texto en inglés a nivel de prototipo de investigación; el autor indica que la generación factual abierta básica sigue siendo poco fiable.
- Modelado de lenguaje causal con atención y caché KV; puntuaciones de perplejidad en WikiText-2 y evaluación en ARC-Easy y BLiMP.
- Inferencia distribuida tolerante a la pérdida de workers: el servicio de contexto reenvía las salidas de los workers al decoder y la predicción sigue definida mientras quede al menos una respuesta válida.
- Activación por steering (CAA): inyección de diferencias de activación emparejadas por worker antes de la normalización del decoder.
- Agregación configurable: promedio de probabilidades (por defecto), promedio de logits y votación instant-runoff acotada.
- Capacidad de ajuste selectivo: SFT sobre el modelo completo o solo sobre los workers.
- No se documentan tool calling, function calling, modo de razonamiento con etiquetas think, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en tolerancia a fallos de inferencia distribuida: desplegar contexto, workers y decoder en procesos o hosts separados y medir cómo cambia la calidad al perder workers, usando la regla de promedio de probabilidades y los controles de logits y votación.
- Experimentos de activation steering: aplicar CAA por worker para estudiar el efecto de intervenciones de activación en la distribución de salida antes de la normalización del decoder.
- Evaluación de arquitecturas desacopladas: comparar una arquitectura con atención compartida y FFN independientes frente a un transformer monolítico de parámetros similares en WikiText-2, ARC-Easy y BLiMP.
- Prototipado de servicios de lenguaje con dependencias críticas compartidas: el contexto y el decoder siguen siendo dependencias críticas, por lo que sirve para estudiar qué componentes deben replicarse y cuáles pueden perderse.
- Docencia e investigación sobre agregación de expertos: el modelo implementa promedio de probabilidades, promedio de logits y votación instant-runoff acotada, lo que permite comparar métodos de agregación con un mismo checkpoint.
- Experimentos de ajuste selectivo: entrenar solo los workers para preservar la perplejidad de texto general (aumento del 1,7% al 3,9% en el piloto) frente al ajuste completo (13%–16%), como caso de estudio de olvido catastrófico.
- Aplicación de escritorio experimental en macOS: la app nativa SwiftUI/AppKit para Apple Silicon (macOS 15+) permite lanzar trabajos Slurm editables y usar SSH del sistema; está etiquetada como software experimental.

## Benchmarks y rendimiento

Resultados del checkpoint preentrenado final sin SFT ni CAA, según la model card:

| Evaluación | Resultado |
|---|---:|
| WikiText-2, perplejidad por byte, contexto 1.024 / stride 512 | 2,1348 |
| WikiText-2, perplejidad por token, mismo ajuste | 30,1555 |
| WikiText-2, perplejidad por byte, contexto 256 / stride 256 | 2,4477 |
| ARC-Easy, puntuación de continuación sin normalizar | 43,10% |
| BLiMP, 67.000 pares | 75,53% |
| ACI, diagnóstico de atribución de 5.000 ítems | 51,81 |

El autor señala que la comparación con leaderboards es una instantánea de informes de la comunidad con tokenizers, ventanas de contexto y ajustes de puntuación distintos, no una clasificación oficial de ROGUE. No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 98,1M de parámetros, el peso en FP32 ocuparía aproximadamente 0,4 GB, pero no se documentan requisitos medidos.
- GPU recomendadas: el entrenamiento se inicia en un solo proceso sobre una A100; no se documentan GPU de inferencia recomendadas.
- GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Despliegue: la inferencia distribuida usa servicios separados (contexto, workers, decoder) comunicados por TLS 1.3; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Cliente de escritorio: app nativa para Apple Silicon, macOS 15 o superior, firmada y notarizada por Apple Developer ID.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. La model card menciona una instantánea de informes de la comunidad con modelos pequeños sin flag, pero no incluye nombres, parámetros ni cifras de esos modelos.

## Limitaciones y advertencias

- La generación factual abierta básica sigue siendo poco fiable según el propio autor.
- Las puntuaciones de WikiText-2, ARC-Easy, BLiMP y ACI no establecen competencia como asistente.
- El SFT explicativo sobre el modelo completo aumentó la perplejidad de texto general entre un 13% y un 16%; el ajuste solo de workers confundió fotosíntesis con respiración. Los conceptos no vistos en entrenamiento siguen siendo débiles.
- El contexto y el decoder compartidos son dependencias críticas: no es un sistema de consenso descentralizado ni ofrece tolerancia a fallos bizantinos.
- Solo inglés; no se documentan otros idiomas.
- Los checkpoints entrenados no se distribuyen en el repositorio de Hugging Face; el repo contiene 0,1 GB de material fuente y documentación.
- La app de macOS está etiquetada como software experimental.
- Licencia MIT: permite uso comercial, pero no hay evidencia de madurez para producción.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/will-taggart/ROGUE
- GitHub: https://github.com/FL2744/ROGUE
- Release ROGUE 0.2: https://github.com/FL2744/ROGUE/releases/tag/v0.2
- App macOS: https://github.com/FL2744/ROGUE/releases/download/v0.2/ROGUE-0.2.0-macOS-arm64.zip
- Paper técnico (PDF): ROGUE.pdf (referenciado en el repositorio)
- Paper técnico (Markdown): ROGUE.md (referenciado en el repositorio)
- Paper técnico (LaTeX): ROGUE.tex (referenciado en el repositorio)
- Fuente del paper (ZIP): ROGUE-Source.zip (referenciado en el repositorio)
- Estado de release y firma: RELEASE_STATUS.md (referenciado en el repositorio)
- Checksums: downloads/SHA256SUMS.txt (referenciado en el repositorio)
- Instrucciones de entrenamiento ARC: training/README.md (referenciado en el repositorio)
- Estado de investigación y limitaciones: training/11-research-status.md (referenciado en el repositorio)
- Resultados guardados: benchmarks/research-20261211/README.md (referenciado en el repositorio)
