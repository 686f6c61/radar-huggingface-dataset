# Voltline/vimeml-zh-v2

## Resumen

VimeML Chinese v2 es una familia de modelos decoder-only de tipo GPT compacto desarrollada por Voltline para motores de entrada de pinyin en chino simplificado. A diferencia de un LLM conversacional, el modelo resuelve tres tareas dentro de un IME (input method editor): generacion de frases completas a partir de pinyin (completo, iniciales o mixto) condicionada al texto previo al cursor, reranking de los candidatos que produce el motor (librime con rime-ice en el cliente Vime) y prediccion de frases tras el cursor.

La familia incluye tres tamanos con el mismo tokenizer de 12.288 piezas y el mismo formato de prompt: `vimeml-zh-v2-20m` (20.036.736 parametros, empaquetado en Core ML INT8 para iPhone), `vimeml-zh-v2-200m` (193.625.088 parametros, PyTorch para escritorio) y `vimeml-zh-v2-800m` (776.524.928 parametros, PyTorch para escritorio). El contexto es de solo 128 tokens, coherente con su uso como componente de baja latencia dentro de un teclado.

La relevancia actual reside en que demuestra que un modelo diminuto, entrenado especificamente y destilado desde un profesor de 200M, puede sustituir heuristicas de IME en produccion, incluido un despliegue en dispositivo movil con cuantizacion INT8 y cache KV por bloques. La version 2 anade generacion de frases y prediccion, capacidades ausentes en `vimeml-tiny-zh-v1`, que solo hacia reranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, d_model 384, 9 capas, 6 cabezas, SwiGLU 960, RMSNorm, posiciones aprendidas, embeddings atados (variante 20m) |
| Parametros totales | 20.036.736 (20m) / 193.625.088 (200m) / 776.524.928 (800m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (PyTorch) e INT8 block-32 (Core ML en el 20m) |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | GPL-3.0-or-later, con excepcion para App Store (`LICENSE-EXCEPTION`) |
| Formato de pesos | `weights.pt` / `model.pt` (FP32 state_dict), `.mlpackage` Core ML multifuncion, `tokenizer.model` SentencePiece |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con posiciones aprendidas y embeddings atados, sin integracion en `AutoModel` de Transformers ni `trust_remote_code`: la tokenizacion, el diccionario de lecturas pinyin, la busqueda por beam search y el rescoring se ejecutan fuera de la red. El tokenizer es SentencePiece unigram de 12.288 piezas compartido con v1, con ids especiales de tarea (CTX 4, READ 5, OUT 6). El entrenamiento es por etapas encadenadas: pretraining de lenguaje sobre FineWeb2 `cmn_Hani` y LCCC (844.730 actualizaciones) heredado de `vimeml-tiny-zh-v1`; aprendizaje de tareas pinyin (60.000 actualizaciones) con pares generados a partir de texto web y lecturas automaticas, incluyendo pinyin completo, abreviaturas mixtas, solo iniciales y errores de teclado; destilacion a nivel de token desde un profesor de 200M con el mismo tokenizer (30.000 actualizaciones) para recuperar capacidad de modelado de lenguaje; post-entrenamiento coloquial `colloq-c40` (30.000 actualizaciones) con un 40,6 % de ventanas de texto conversacional (FineWeb2, Douban, MMChat, Tieba) filtradas por reglas y por un LLM; y reutilizacion de palabras nuevas `rs-p05` (10.000 actualizaciones) que ensena a preferir un nombre o termino raro ya presente en el contexto frente a un homofono comun.

La innovacion tecnica principal no esta en la arquitectura sino en el empaquetado: el `.mlpackage` de Core ML es multifuncion (`logits`, `scored`, `score`, `prefix`) sobre una unica copia de pesos, con cache KV por lotes y cuantizacion INT8 por bloques de 32, lo que permite beam search y scoring de frases en un iPhone dentro de un teclado.

## Capacidades

- Generacion pinyin-a-frase: acepta pinyin completo, iniciales o mezcla y devuelve la frase completa condicionada al texto previo al cursor.
- Reranking contextual de candidatos de IME (librime con rime-ice en el cliente Vime).
- Prediccion de frase tras el cursor.
- Reutilizacion de palabras nuevas: prefiere un nombre o termino poco frecuente que ya aparecio en el contexto frente a un homofono habitual.
- Modelado de lenguaje suficiente para rescoring de sus propios candidatos, recuperado mediante destilacion.
- Tolerancia a errores de tecleo en la entrada pinyin.
- No es un modelo de instrucciones ni de chat; no soporta tool calling ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Multilingue limitado: solo chino simplificado.

## Casos de uso

- Teclado movil en iOS: el paquete Core ML INT8 del 20m se carga en el cliente Vime y ejecuta beam search y scoring de frases en dispositivo, sin llamadas a servidor, con un contexto de 128 tokens suficiente para la ventana de escritura.
- Escritorio con IME basado en Rime: el 200m o el 800m en PyTorch se integran en el pipeline de librime para rerankear candidatos y predecir la siguiente frase, usando el diccionario `vime_pinyin.dict.yaml` compartido.
- Redaccion rapida en chino: la generacion pinyin-a-frase permite escribir solo iniciales y obtener oraciones completas, util en movil donde el tecleo completo es lento.
- Correccion de homofonos: la etapa `rs-p05` hace que el modelo prefiera un nombre propio o termino tecnico recien introducido frente a un homofono comun, lo que reduce errores en textos con jerga o nombres propios.
- Prediccion de continuacion en chats: el post-entrenamiento coloquial con turnos de Douban, MMChat y Tieba lo hace adecuado para sugerir la siguiente frase en conversaciones informales.
- Investigacion en IME neuronal: el repositorio incluye `source/`, `infer.py` y `verify_release.py`, lo que permite reproducir generacion, reranking y prediccion y auditar el inventario con SHA256.
- Despliegue en dispositivos con recursos limitados: el 20m en INT8 es el punto de entrada para probar IME neuronal en hardware Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `evaluation/summary.json` por modelo con resultados agregados de test, alineacion y latencia, pero sus cifras no se detallan en la model card.

## Requisitos de hardware

- 20m: pensado para iPhone con Core ML; el paquete INT8 block-32 con cache KV por lotes cabe holgadamente en memoria movil. Tambien ejecutable en FP32 en CPU.
- 200m: PyTorch en escritorio; inferencia en CPU viable, GPU no imprescindible.
- 800m: PyTorch en escritorio; recomendable GPU consumer (por ejemplo RTX 4090) para baja latencia, aunque el contexto de 128 tokens mantiene el coste por paso bajo.
- Despliegue: el repositorio no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el codigo propio en `source/` mediante `infer.py --model 20m|200m|800m`, y en iOS con Core ML.
- Latencia y throughput: no disponibles en la informacion proporcionada; los datos agregados estan en los `summary.json` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vimeml-zh-v2-20m | 20,0M | 128 | IME pinyin, reranking, prediccion | GPL-3.0-or-later | Hugging Face, Core ML y PyTorch |
| vimeml-zh-v2-200m | 193,6M | 128 | IME pinyin, reranking, prediccion | GPL-3.0-or-later | Hugging Face, PyTorch |
| vimeml-zh-v2-800m | 776,5M | 128 | IME pinyin, reranking, prediccion | GPL-3.0-or-later | Hugging Face, PyTorch |
| vimeml-tiny-zh-v1 | no disponible | no disponible | Solo reranking y prediccion | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de IME neuronal en la informacion proporcionada.

## Limitaciones y advertencias

- Solo chino simplificado; no soporta otros idiomas ni entrada en alfabeto latino.
- Contexto de 128 tokens: no apto para documentos largos ni conversaciones multi-turno extensas.
- No es un modelo de instrucciones ni de chat; no responde a prompts genericos ni soporta tool calling.
- Riesgo de alucinacion en la generacion de frases: al ser un modelo de lenguaje pequeno puede producir continuaciones plausibles pero incorrectas, especialmente con nombres propios no vistos.
- Sesgos: el entrenamiento usa texto web y conversacional (FineWeb2, Douban, MMChat, Tieba) filtrado por reglas y por LLM; pueden persistir sesgos de ese corpus.
- Licencia GPL-3.0-or-later con excepcion para App Store: el uso comercial fuera de esa excepcion exige cumplir la GPL, lo que puede condicionar la integracion en productos propietarios.
- El checkpoint de entrenamiento no se incluye; el repositorio contiene solo pesos de inferencia en FP32 y los paquetes Core ML.
- La tokenizacion, el diccionario de lecturas, el beam search y el rescoring viven fuera de la red, por lo que una integracion incorrecta del pipeline externo degrada la calidad.
- El modelo 20m depende de Core ML para el despliegue movil optimizado; en otras plataformas hay que usar el state_dict FP32.

## Enlaces

- Hugging Face: https://huggingface.co/Voltline/vimeml-zh-v2
- Modelo predecesor: https://huggingface.co/Voltline/vimeml-tiny-zh-v1
- Diccionario de lecturas pinyin (Rime): `readings/vime_pinyin.dict.yaml` dentro del repositorio
- Codigo fuente y scripts: `source/` e `infer.py` dentro del repositorio
- Verificacion de release: `verify_release.py`, `RELEASE.json`, `SHA256SUMS.txt` dentro del repositorio
- Licencia y excepcion: `LICENSE`, `LICENSE-EXCEPTION`, `NOTICE.md` dentro del repositorio
