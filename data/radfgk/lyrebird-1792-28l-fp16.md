# radfgk/Lyrebird-1792-28L-FP16

## Resumen

Lyrebird-1792-28L-FP16 es un artefacto de verificación en FP16 sin comprimir producido por Lyrebird, una técnica de "reforging" (reforja) de modelos de lenguaje heterogéneos sin entrenamiento. El autor, Ho-Chun Chang (usuario radfgk), consolida dos modelos preentrenados de familias distintas —Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct— en un espacio ortogonal nuevo de 1792 dimensiones, con una topología de doble pilar y árbol de salas con compuertas ternarias. El resultado es un modelo híbrido de 28 capas principales más 4 capas secundarias, con similitud coseno entre pesos parentales inferior a 0,001.

El interés del artefacto es metodológico más que de producto: demuestra que es posible fusionar modelos con dimensiones ocultas, frecuencias RoPE y tokenizadores distintos en una única arquitectura coherente, ejecutando todo el proceso en una sola GPU de consumo de 16 GB en 208,2 segundos con un pico de 11,81 GB de VRAM. No requiere reentrenamiento ni ajuste fino.

La relevancia actual reside en que abre una vía de reutilización de pesos preentrenados para construir modelos unificados multi-familia sin coste de entrenamiento, aunque su adopción práctica está limitada por la necesidad de un runtime propio (Lyrebird Studio) y por la ausencia de un pipeline estándar de transformers. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble pilar con topología de árbol de salas y compuertas ternarias (heterogeneous model merging / model reforging) |
| Parametros totales | no disponible (el artefacto se describe por dimensiones y capas, no por recuento de parámetros) |
| Parametros activos | no aplica (no es MoE; el pilar secundario es una rama de 4 capas, no un experto enrutado) |
| Longitud de contexto | no disponible explícitamente; se evalúa con secuencias de 32.768 tokens en WikiText-2 y 2.848 tokens en NIAH; el pilar secundario usa ventana deslizante de 1024 |
| Tipos de cuantizacion | FP16 sin comprimir en este repositorio; el motor Shrike soporta formato ternario `.teng_llm` (montaje nativo en actualización) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lyrebird_fp16.safetensors`) más `lyrebird_topology.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de doble pilar. El pilar primario (P0) tiene 28 capas, dimensión oculta 1792, dimensión de cabeza 128 y RoPE con theta 1e6; se deriva de Qwen2.5-1.5B-Instruct como base "De-RLHF", con expansión simétrica de cabezas GQA y compilación cruzada de tokenizadores que añade 4.096 tokens ortogonales exclusivos del modelo invitado. El pilar secundario (P1) tiene 4 capas, dimensión de cabeza 64, RoPE theta 5e5 y ventana deslizante de 1024; se deriva de Llama-3.2-1B-Instruct mediante enrutamiento de doble pilar aislado por frecuencia y co-calibración ligera de ramas. Sobre P1 se monta un árbol de salas con compuertas ternarias.

No hay entrenamiento en el sentido convencional: la técnica es training-free y opera por fusión de pesos en un espacio ortogonal de terceros. El proceso se ejecutó en una GPU de consumo de 16 GB con 208,2 s de tiempo de reloj y 11,81 GB de VRAM pico. Las innovaciones destacables son la compilación cruzada de tokenizadores, la expansión de cabezas GQA, el enrutamiento por frecuencia entre pilares y las compuertas ternarias con umbrales (`theta_gate = 0.02`, `theta_halt = 0.15`) que controlan la activación de las salas invitadas.

## Capacidades

- Generación de texto en inglés y chino, heredada de los modelos parentales Qwen2.5-1.5B y Llama-3.2-1B.
- Ejecución de tareas estrictas con parada por EOS: 8/8 tareas en la configuración de fusión completa (7/8 en el baseline nativo).
- Recuperación de información en contexto largo: supera la prueba NIAH de 2.848 tokens sin bucles (zero loop) en la configuración M4.
- Fusión causal verificable mediante ablación de knockout integrada en el runtime.
- Modo A/B en vivo para comparar el baseline P0 con la fusión completa.
- Ajuste en vivo de parámetros de compuerta (`gamma_room`, `gamma_sec`, `theta_gate`, `theta_halt`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en fusión de modelos: sirve como artefacto de referencia reproducible para estudiar cómo se comportan pesos de familias distintas al consolidarse en un espacio ortogonal, usando el benchmark de knockout causal incluido en Lyrebird Studio.
- Auditoría de técnicas training-free: permite verificar localmente, con el runtime MIT, que la fusión no degrada la perplejidad respecto al baseline (ΔCE de -0.0006 en M2, +0.0230 en M4), lo que resulta útil para validar metodologías antes de aplicarlas a modelos mayores.
- Prototipado de modelos multi-tokenizador: el mecanismo de compilación cruzada con 4.096 tokens ortogonales añadidos puede estudiarse como plantilla para unificar vocabularios en pipelines de investigación.
- Docencia y divulgación: la interfaz de escritorio con sliders en vivo y modo A/B facilita explicar de forma tangible qué aporta cada pilar y cada compuerta en la generación final.
- Evaluación de recuperación en contexto largo: el artefacto permite reproducir la prueba NIAH de 2.848 tokens y comprobar el comportamiento sin bucles, útil para comparar estrategias de atención y ventana deslizante.
- Experimentación en GPU de consumo: al caber en 16 GB de VRAM con 11,81 GB pico, es viable en estaciones de trabajo modestas para probar hipótesis de fusión sin clúster.
- Base para motores de inferencia ternaria: el repositorio sirve de referencia para el motor Shrike y su formato `.teng_llm`, orientado a despliegues comprimidos.

## Benchmarks y rendimiento

| Configuración | WikiText-2 CE (PPL) | Δ vs. M0 | 8 tareas estrictas (parada EOS) | NIAH 2.848 tokens |
|---|---|---|---|---|
| Baseline nativo (1536d, 28L) | 2,5259 (12,50) | — | 8/8 (7/8) | — |
| M0 Lyrebird solo P0 (1792d, 28L) | 2,5375 (12,65) | 0,0000 | 8/8 (7/8) | — |
| M2 solo salas invitadas (1792d) | 2,5369 (12,64) | -0,0006 (p=0,0164; 36/64 victorias) | — | — |
| M5 fusión media dosis (gamma=0,5) | 2,5390 (12,67) | +0,0015 (p=0,067) | — | — |
| M4 fusión completa (gamma=1,0) | 2,5605 (12,94) | +0,0230 (10,48 % de cambio Top-1) | 8/8 (7/8) | PASS (sin bucles) |

En la ablación complementaria de 24 capas con backbone saltado, reportada en el artículo, el pilar secundario heterogéneo aporta una recuperación causal sustancial de ΔCE = -0,1165. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto FP16 se generó con un pico de 11,81 GB de VRAM; la inferencia en FP16 requiere previsiblemente un entorno similar, en torno a 12 GB o más.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para reproducir el flujo completo; el autor lo ejecutó en una GPU de consumo de 16 GB (modelo no especificado). Para FP16 en producción, A100 o H100 ofrecen margen holgado.
- GPU de consumo: sí cabe en tarjetas de 16 GB; en tarjetas de 8-12 GB no está confirmado y probablemente requiera cuantización adicional no incluida en este repositorio.
- Opciones de despliegue: Lyrebird Studio (runtime PyTorch puro, licencia MIT) es el único runtime verificado; `AutoModelForCausalLM` de transformers no puede cargarlo directamente por la topología personalizada. El motor Shrike (ternario) está en actualización para montar `.teng_llm` de forma nativa.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de fusión (208,2 s), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyrebird-1792-28L-FP16 | no disponible (28L P0 + 4L P1, 1792d) | no disponible (evaluado a 32.768 y 2.848 tokens) | PPL 12,94 en WikiText-2 (M4); 8/8 tareas estrictas | Apache 2.0 | Hugging Face + runtime propio |
| Qwen2.5-1.5B-Instruct (parental P0) | 1.500 M | 32.768 tokens (típico de la familia) | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| Llama-3.2-1B-Instruct (parental P1) | 1.000 M | 128.000 tokens (típico de la familia) | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face, transformers |

La comparación directa con los parentales no es posible con los datos aportados, ya que el repositorio solo reporta métricas internas (WikiText-2, tareas estrictas y NIAH) frente a su propio baseline nativo, no frente a los modelos originales. La diferencia clave frente a ellos es la topología unificada multi-familia y la necesidad de un runtime específico.

## Limitaciones y advertencias

- No es cargable con `AutoModelForCausalLM`: requiere Lyrebird Studio y el archivo `lyrebird_topology.json`; esto rompe la compatibilidad con el ecosistema estándar de transformers, vLLM o TGI.
- La fusión completa (M4) degrada la perplejidad respecto al baseline (ΔCE +0,0230) y provoca un 10,48 % de cambio en Top-1, lo que indica pérdida de fidelidad respecto al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- El motor Shrike ternario no monta aún de forma nativa `.teng_llm` (en actualización), lo que limita las opciones de despliegue comprimido.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5 y Llama-3.2, hereda los sesgos de ambos, pero no se documentan.
- Riesgo de alucinación: no evaluado ni documentado en la model card.
- Aunque la licencia es Apache 2.0, el modelo parental Llama-3.2-1B-Instruct está sujeto a la Llama 3.2 Community License, lo que puede imponer restricciones adicionales al uso comercial del artefacto derivado; conviene revisarlo antes de producción.
- El artefacto está fechado en diciembre de 2026, posterior a la fecha habitual de consulta; verificar la vigencia y el estado del repositorio antes de depender de él.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad general con modelos convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/radfgk/Lyrebird-1792-28L-FP16
- Repositorio del runtime (Lyrebird Studio): https://github.com/Nemo-0133/Lyrebird-Studio
- Informe técnico (preprint Zenodo): https://doi.org/10.5281/zenodo.24965729
- Motor de inferencia comprimido (Shrike Engine): https://ternary-shrike.com
