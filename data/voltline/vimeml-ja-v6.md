# Voltline/vimeml-ja-v6

## Resumen

VimeML Japanese v6 es una familia de modelos decoder-only especializados en la conversión de kana a texto para métodos de entrada japoneses (IME). Lo desarrolla Voltline y resuelve un problema muy concreto: dado un texto de contexto (lo que hay a la izquierda del cursor, hasta 64 caracteres) y una lectura en hiragana, generar conversiones completas de texto y, además, reordenar los candidatos que produce el motor de conversión AzooKey en el cliente Vime. No es un modelo de chat ni de instrucciones, sino un componente de infraestructura para entrada de texto en japonés.

La familia v6 incluye dos variantes: `vimeml-ja-v6-20m` (20.036.736 parámetros, orientada a iPhone mediante Core ML INT8) y `vimeml-ja-v6-200m` (193.625.088 parámetros, para escritorio con PyTorch y GPU). Ambas comparten el mismo tokenizer SentencePiece unigram de 12.288 piezas, el mismo formato de prompt y el mismo pipeline de búsqueda y puntuación. La variante pequeña es la que carga el cliente Vime en producción para búsqueda por beam y puntuación de candidatos.

La relevancia de v6 respecto a su predecesor (vimeml-tiny-ja-v4.2, que solo reordenaba candidatos de AzooKey) es que ahora el modelo también genera sus propios candidatos mediante búsqueda restringida, y los fusiona con los del IME antes de puntuar. El modelo es un transformer causal de 9 capas con 384 dimensiones, contexto de 128 tokens y embeddings atados, entrenado en cuatro etapas que incluyen preentrenamiento, post-entrenamiento de lectura, destilación desde el 200m y post-entrenamiento coloquial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), 9 capas, d_model 384, 6 cabezas, SwiGLU 960, RMSNorm, posiciones aprendidas, embeddings atados |
| Parametros totales | 20.036.736 (variante 20m); 193.625.088 (variante 200m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (PyTorch); INT8 block32 (Core ML) |
| Idiomas soportados | Japones (ja) |
| Licencia | GPL-3.0-or-later, con excepcion para App Store (LICENSE-EXCEPTION) |
| Formato de pesos | PyTorch state_dict (`weights.pt`, `model.pt`), Core ML `.mlpackage` (multifunction y stateless), SentencePiece `tokenizer.model` |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 9 capas, 384 dimensiones de modelo, 6 cabezas de atención, FFN SwiGLU de 960 unidades, RMSNorm, posiciones aprendidas y embeddings atados. El contexto máximo es de 128 tokens. El tokenizer es un SentencePiece unigram de 12.288 piezas (`ja-unigram-12288`) con tokens especiales pad 0, unk 1, bos 2, eos 3 y task ids CTX 4, READ 5, OUT 6. El prompt tiene la forma `[BOS, CTX] + contexto + [READ] + lectura + [OUT]`, donde el contexto es el texto a la izquierda del cursor (máximo 64 caracteres) y la lectura es hiragana (el katakana se pliega a hiragana).

El entrenamiento se organiza en cuatro etapas secuenciales, cada una partiendo del checkpoint final de la anterior. La primera es preentrenamiento desde pesos aleatorios durante 1.081.942 actualizaciones sobre el corpus y presupuesto de V4.2: oraciones web japonesas (FineWeb2-Edu Japanese, Tatoeba) y diálogo (RealPersonaChat, Multi-Relational Multi-Party Chat Corpus). La segunda es post-entrenamiento de lectura (60.000 actualizaciones), donde el modelo aprende a escribir texto a partir de su lectura en kana; los pares se generan a partir del mismo texto con lecturas de dos diccionarios (UniDic y Sudachi), conservando solo los casos en que ambos coinciden o difieren de forma conocida, junto con ventanas de language modeling plano. La tercera es destilación a nivel de token (`kd-cont`, 30.000 actualizaciones) desde `vimeml-ja-v6-200m`, que comparte tokenizer, para recuperar capacidad de language modeling debilitada por el entrenamiento de lectura. La cuarta es post-entrenamiento coloquial (`colloq-c40`, 30.000 actualizaciones, mismo profesor), con 208 de cada 512 muestras de entrenamiento de un tipo no especificado en la información disponible.

La innovación técnica principal no está en la arquitectura sino en el pipeline de inferencia: búsqueda por beam restringida (16 hipótesis por posición de lectura) donde cada hipótesis solo puede añadir una pieza de vocabulario cuya lectura, según `readings/kana-index.json`, coincida con el siguiente kana; las hipótesis solo compiten con las que han consumido el mismo número de kana; una hipótesis termina al consumir toda la lectura y se le suma `log P(EOS)`. Se conservan los diez mejores textos distintos. Después se fusionan con los 20 mejores candidatos de AzooKey y se puntúan con `gen_score + 1.6 × lm_score`, donde `gen_score` es la log-probabilidad del texto y EOS tras el prompt, y `lm_score` es la log-probabilidad del texto tras el contexto en modo language model.

## Capacidades

- Generación de texto japonés a partir de una lectura en hiragana, condicionada al contexto previo al cursor (máximo 64 caracteres).
- Reordenación (reranking) de candidatos de conversión de un IME, combinando candidatos propios generados y candidatos externos de AzooKey.
- Búsqueda restringida por beam con 16 hipótesis por posición de lectura y vocabulario limitado por el índice de lecturas kana.
- Puntuación doble de candidatos: `gen_score` (modo generación) y `lm_score` (modo language model), combinadas linealmente.
- Modo language model para puntuar texto tras el contexto sin depender de la lectura.
- Inferencia en dispositivo (iPhone) mediante Core ML INT8 con caché KV por lotes, con funciones `logits`, `scored`, `score` y `prefix` sobre una única copia de pesos.
- Ejecución en escritorio con PyTorch y GPU para la variante 200m.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- No es un modelo de instrucciones ni de chat; no hay integración `AutoModel` de Transformers ni `trust_remote_code`.

## Casos de uso

- Conversión kana-kanji en teclados móviles: el modelo 20m en Core ML INT8 se integra en el cliente Vime para iPhone y, en cada pulsación, reordena los 20 mejores candidatos de AzooKey mediante la puntuación combinada; es adecuado porque cabe en el dispositivo y la latencia por pulsación es baja.
- Búsqueda completa en segundo plano: tras una pausa breve en la escritura, se lanza la búsqueda por beam completa y sus candidatos se fusionan con los del IME; un nuevo keystroke cancela la búsqueda. Adecuado para ofrecer conversiones de mayor calidad sin bloquear la interfaz.
- Reranking de candidatos en escritorio: la variante 200m con PyTorch y GPU puede usarse para puntuar y reordenar listas de candidatos de un IME en un entorno de escritorio, donde la latencia no es tan crítica como en móvil.
- Evaluación y depuración de motores de conversión: el pipeline permite comparar candidatos generados por el modelo con los de AzooKey y analizar qué candidatos sube o baja el reranker, útil para ajustar el coeficiente 1.6 de la combinación de puntuaciones.
- Investigación en post-entrenamiento de modelos pequeños para tareas lingüísticas restringidas: el modelo sirve como caso de estudio de destilación desde un modelo mayor con tokenizer compartido y de post-entrenamiento con datos de lectura derivados de diccionarios morfológicos (UniDic, Sudachi).
- Prototipado de IME para japonés en dispositivos con recursos limitados: la variante 20m (20M parámetros, INT8) es adecuada para experimentar con conversión contextual en hardware de gama baja o en entornos embebidos.
- Puntuación de texto en japonés en modo language model: `lm_score` puede reutilizarse para rankear frases candidatas en tareas de corrección o selección de texto, aunque el modelo no está entrenado como evaluador general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `20m/evaluation/summary.json` y `200m/evaluation/summary.json` con resultados agregados de test, alineación y latencia, pero la model card indica explícitamente que no contienen texto de benchmark. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante 20m en FP32 ocupa aproximadamente 80 MB de pesos (20M parámetros × 4 bytes); en INT8 block32, alrededor de 20 MB más metadatos. La variante 200m en FP32 ocupa aproximadamente 775 MB de pesos (193,6M × 4 bytes).
- GPU recomendadas: la variante 200m está pensada para escritorio con GPU; no se especifican modelos concretos en la información disponible. La variante 20m está pensada para iPhone con Core ML y para ejecución en CPU.
- Cabe en GPU de consumo: la variante 20m cabe holgadamente en cualquier GPU de consumo; la variante 200m también cabe en GPUs de consumo con al menos 2 GB de VRAM en FP32, aunque no se detallan requisitos oficiales.
- Opciones de despliegue: Core ML (`.mlpackage` multifunction y stateless) para iOS 18 en la variante 20m; PyTorch con el código en `source/` para ambas variantes; `infer.py` para generación FP32, fusión de candidatos y reranking. No hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; los `summary.json` de evaluación contienen datos de latencia pero no se detallan en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vimeml-ja-v6-20m | 20,0 M | 128 tokens | Conversion kana + reranking IME | GPL-3.0-or-later (excepcion App Store) | Hugging Face, Core ML, PyTorch |
| vimeml-ja-v6-200m | 193,6 M | 128 tokens | Conversion kana + reranking IME | GPL-3.0-or-later (excepcion App Store) | Hugging Face, PyTorch |
| vimeml-tiny-ja-v4.2 | no disponible | no disponible | Solo reranking de candidatos AzooKey | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría (conversión kana-kanji con reranking de IME) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de chat, instrucciones ni propósito general; su uso fuera de la conversión kana-kanji y el reranking de IME no está soportado.
- Contexto muy limitado: 128 tokens en total, con un máximo de 64 caracteres de contexto a la izquierda del cursor; no maneja documentos largos.
- Solo japonés: el tokenizer y los datos de entrenamiento están orientados a japonés; no hay soporte multilingüe.
- Riesgo de alucinación: como modelo generativo, puede producir conversiones plausibles pero incorrectas; el reranking mitiga pero no elimina este riesgo.
- Dependencia de componentes externos: la tokenización, el índice de lecturas, la búsqueda por beam y la fusión se ejecutan fuera de la red; el pipeline requiere `readings/kana-index.json` y código propio.
- Licencia GPL-3.0-or-later: el uso comercial implica obligaciones de copyleft; existe una excepción específica para App Store (LICENSE-EXCEPTION), pero debe revisarse antes de distribuir en otras tiendas o productos propietarios.
- Sin `trust_remote_code`: no se integra con `AutoModel` de Transformers; la integración requiere el código de `source/`.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenar con datos web y de diálogo, puede heredar sesgos de esas fuentes.
- Los checkpoints de entrenamiento no se incluyen; solo se distribuyen los pesos de inferencia FP32 y los paquetes Core ML.

## Enlaces

- Hugging Face: https://huggingface.co/Voltline/vimeml-ja-v6
- Modelo predecesor: https://huggingface.co/Voltline/vimeml-tiny-ja-v4.2
