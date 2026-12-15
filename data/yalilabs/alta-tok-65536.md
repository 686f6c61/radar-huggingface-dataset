# yalilabs/alta-tok-65536

## Resumen

alta-tok-65536 es el tokenizador oficial de ALTA, el modelo de lenguaje "Kinyarwanda-first" desarrollado por Yali Labs. No es un modelo de lenguaje en si, sino el componente de tokenizacion (byte-level BPE con 65.536 tokens) disenado para acompanar a ALTA en todas las etapas de entrenamiento e inferencia: preentrenamiento, SFT, razonamiento, ajuste por preferencias (DPO, ORPO, KTO), aprendizaje por refuerzo (GRPO, PPO), uso de herramientas y agentes, y relleno de codigo (fill-in-the-middle).

Su relevancia radica en dos factores. Primero, esta especializado en kinyarwanda: segmenta las palabras elididas en el apostrofo (por ejemplo, `w'abatwa` se divide en `w'` y `abatwa`), de modo que los sustantivos comparten tokens con su forma aislada, y consigue una compresion de aproximadamente la mitad de tokens respecto a tokenizadores de proposito general. Segundo, esta disenado para ser "chat-ready": incluye una plantilla ChatML con soporte para system prompts, trazas de razonamiento mediante etiquetas think, definiciones y llamadas a herramientas, y mascaras de perdida solo para el turno del asistente.

El tokenizador es lossless (cualquier texto, incluido kinyarwanda, ingles, codigo, JSON, LaTeX o emoji, se codifica sin tokens desconocidos y se decodifica exactamente tras normalizacion Unicode NFC) y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador; no disponible como modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | 32.768 tokens (valor de `model_max_length` del tokenizador; no es una ventana de atencion) |
| Tipos de cuantizacion | No aplica (tokenizador) |
| Idiomas soportados | Kinyarwanda (`rw`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador para la libreria `transformers` (no disponible el detalle exacto de ficheros) |

## Arquitectura y entrenamiento

El componente es un tokenizador byte-level BPE con un vocabulario de 65.536 tokens (2^16), elegido para que las formas de embedding sean amigables con la GPU y para que los IDs de token quepan en `uint16`. Al ser byte-level, garantiza cobertura completa de cualquier flujo de bytes y, por tanto, codificacion sin tokens desconocidos.

La innovacion principal es su conciencia del kinyarwanda: las palabras elididas se dividen en el apostrofo, permitiendo que los sustantivos reutilicen tokens de su forma independiente. Segun la model card, esto reduce el numero de tokens necesarios para texto en kinyarwanda a aproximadamente la mitad frente a tokenizadores generales. El tokenizador incorpora una plantilla de chat ChatML con roles `system`, `user`, `assistant` y `tool`, soporte para trazas de razonamiento con etiquetas think, definiciones y resultados de herramientas, y mascaras de perdida solo para el asistente. No se proporcionan datos sobre el corpus de entrenamiento del tokenizador (numero de tokens, composicion del dataset) ni sobre procesos de RLHF/DPO, ya que no aplican a un tokenizador.

## Capacidades

- Codificacion y decodificacion lossless de texto en kinyarwanda, ingles, codigo, JSON, LaTeX y emoji, con normalizacion Unicode NFC.
- Compresion eficiente de kinyarwanda (aproximadamente la mitad de tokens que tokenizadores generales).
- Plantilla de chat ChatML con roles `system`, `user`, `assistant` y `tool`.
- Soporte de razonamiento mediante trazas con etiquetas think, con opciones `preserve_thinking` y `enable_thinking`.
- Soporte de tool calling y agentes: definiciones de herramientas, llamadas y resultados.
- Mascaras de perdida solo para el turno del asistente, utiles en entrenamiento SFT.
- Mapas de offsets de caracteres por token (`return_offsets_mapping`) para etiquetado de spans y alineacion.
- Compatibilidad con relleno (`<|pad|>`, id 1) y truncacion en lotes.
- Uso en todas las etapas: preentrenamiento, SFT, DPO/ORPO/KTO, GRPO/PPO y relleno de codigo (FIM).
- No es un modelo generativo: no produce texto por si mismo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kinyarwanda: usar el tokenizador como base para preentrenamiento y SFT de ALTA u otros modelos, aprovechando su compresion para reducir coste computacional y longitud de secuencia.
- Ajuste por preferencias y RL: emplear la plantilla ChatML y las mascaras de asistente en pipelines de DPO, ORPO, KTO, GRPO o PPO para entrenar modelos conversacionales.
- Construccion de agentes con herramientas: definir herramientas y resultados en el formato ChatML para entrenar o servir modelos que ejecuten llamadas a funciones en kinyarwanda e ingles.
- Procesamiento de grandes corpus en kinyarwanda: tokenizar datasets masivos con menor numero de tokens, reduciendo memoria y tiempo de entrenamiento.
- Etiquetado y alineacion de spans: usar `offset_mapping` para tareas de NER, resaltado o alineacion entre texto y tokens.
- Relleno de codigo (fill-in-the-middle): preparar datos de entrenamiento para modelos que completen codigo dentro de un contexto.
- Evaluacion de modelos: tokenizar prompts y respuestas de forma reproducible fijando una revision (`revision="v1.0.0"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (es un tokenizador, no un modelo de lenguaje; el coste es de CPU y memoria RAM durante la tokenizacion).
- GPU recomendadas: no disponible; el tokenizador se ejecuta en CPU y no requiere GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: libreria `transformers` (`AutoTokenizer.from_pretrained`), con soporte de `huggingface_hub` para descarga y uso offline (`HF_HUB_OFFLINE=1`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| alta-tok-65536 (Yali Labs) | 65.536 | rw, en | Apache 2.0 | Hugging Face |
| Tokenizadores BPE generales (p. ej. de modelos multilingues) | Variable (no disponible) | Multiples | Variable | No disponible |
| Tokenizadores especificos de kinyarwanda | No disponible | rw | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de otros tokenizadores especificos de kinyarwanda en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento por si mismo.
- La compresion reportada (aproximadamente la mitad de tokens en kinyarwanda) es una afirmacion del autor y no se acompana de benchmarks publicados en la informacion disponible.
- El tokenizador esta orientado a kinyarwanda e ingles; el comportamiento en otros idiomas no esta documentado.
- La decodificacion es exacta tras normalizacion Unicode NFC; textos sin normalizar pueden requerir preprocesado.
- El valor `model_max_length` de 32.768 genera avisos en `transformers` si el texto es mas largo; es un aviso, no un limite de atencion.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de uso del modelo ALTA asociado, no disponibles en la informacion proporcionada.
- No se han publicado datos sobre sesgos, alucinacion ni evaluaciones de robustez del tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/yalilabs/alta-tok-65536
- Creacion de tokens de acceso: https://huggingface.co/settings/tokens
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
