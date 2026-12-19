# samuel-nexus/nexus-nmt-en-am

## Resumen

Nexus-NMT EN-AM es un modelo de traduccion automatica neuronal (NMT) especializado en el par de idiomas ingles-amarico, desarrollado por el usuario samuel-nexus y publicado en Hugging Face bajo licencia MIT. Se trata de un transformer encoder-decoder de aproximadamente 105,6 millones de parametros entrenables (de los cuales unos 44 millones corresponden al nucleo transformer), entrenado desde cero en precision FP32 con un maximo de 128 tokens de secuencia.

El modelo aborda la traduccion ingles-amarico, un par de bajos recursos donde los sistemas multilingues genericos suelen rendir de forma irregular. Su relevancia radica en que ofrece un checkpoint completamente entrenado (5 epocas, 543.278 pasos) con datos filtrados de OPUS (2,89 millones de pares limpios de 16,67 millones brutos), lo que lo hace util como base para despliegues ligeros o para fine-tuning posterior en dominios especificos.

Por su tamano reducido y su licencia permisiva, es candidato a ejecutarse en hardware modesto, aunque su ventana de contexto de 128 tokens limita las aplicaciones a frases o parrafos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NMT) |
| Parametros totales | ~105,6 M entrenables (~44 M nucleo transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (entrenado en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) y amarico (am) |
| Licencia | MIT |
| Formato de pesos | PyTorch (custom_code, tag `nexus_nmt`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico para traduccion, con embeddings compartidos de 40.000 tokens y proyeccion de salida compartida. Se entreno en precision FP32 pura durante 5 epocas completas (543.278 pasos) con AdamW (β1=0,9, β2=0,98, ε=1e-9, weight_decay=0,01), un schedule de warmup lineal de 4.000 pasos seguido de decaimiento coseno (pico 1e-4 hasta minimo 1e-5), batch efectivo de 64 (32 x 2 de acumulacion de gradientes) y clipping de gradientes de 1,0.

Los datos de entrenamiento proceden de OPUS: 16,67 millones de lineas brutas que, tras 11 filtros por reglas y limpieza semantica, se redujeron a 2.897.258 pares ingles-amarico. El entrenamiento se llevo a cabo en una GPU T4 de Google Colab (15 GB de VRAM) a lo largo de mas de una semana de tiempo real, con checkpointing cada 1.000 pasos y reanudacion automatica tras mas de 6 desconexiones. La perdida de validacion evoluciono de 3,27 (epoca 1) a 2,96 (epoca 5); se verifico que la epoca 6 no mejoraba la perdida de validacion ni el BLEU sobre 10.000 muestras, por lo que se selecciono el checkpoint de la epoca 5.

## Capacidades

- Traduccion de texto ingles a amarico (y potencialmente en sentido inverso, aunque la model card no lo detalla).
- Traduccion a nivel de frase o parrafo corto, limitada a 128 tokens de entrada/salida.
- Modelo de proposito especifico: no se documentan capacidades de razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a los dos idiomas del par (en, am).

## Casos de uso

- Traduccion de documentacion tecnica breve: el modelo puede traducir parrafos de manuales o guias de hasta 128 tokens, adecuado para fichas de producto o instrucciones cortas en ingles hacia amarico.
- Localizacion de interfaces y microcopy: por su tamano reducido (~105 M de parametros), puede desplegarse en servidores modestos para traducir cadenas de UI y mensajes de error en tiempo real.
- Subtitulado y traduccion de titulares: frases cortas de noticias o subtitulos encajan dentro de la ventana de 128 tokens, permitiendo pipelines de traduccion por segmentos.
- Preprocesado para busqueda cross-lingue: traduccion de consultas en ingles a amarico para indexar o recuperar contenido en un motor de busqueda bilingue.
- Base para fine-tuning en dominios especificos: al estar completamente entrenado y con licencia MIT, puede ajustarse con datos propios (medicos, legales, agricolas) para mejorar terminologia especializada.
- Investigacion en NMT de bajos recursos: sirve como linea base reproducible para comparar tecnicas de filtrado de datos o arquitecturas en el par ingles-amarico.
- Traduccion offline en entornos con recursos limitados: su tamano permite ejecucion en CPU o en GPUs de gama baja para aplicaciones de campo sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y validacion (validacion final ~2,96; entrenamiento final ~3,58) y menciona una verificacion con BLEU sobre 10.000 muestras para descartar la epoca 6, pero sin cifras concretas de BLEU ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~105 M de parametros en FP32, el peso ocupa aproximadamente 0,4 GB; en FP16 rondaria 0,2 GB. Con buffers de activacion y batch pequeno, cabe holgadamente en menos de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una T4 (15 GB) fue la usada en entrenamiento. Tambien funciona en GTX 1660, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: al usar `custom_code` y tags `nexus_nmt`/`pytorch`, la carga requiere `trust_remote_code=True` en Hugging Face Transformers. No se documentan conversiones a GGUF, ONNX ni soporte en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nexus-NMT EN-AM | ~105,6 M | 128 tokens | en, am | MIT | Especializado en un unico par; entrenado desde cero |
| Helsinki-NLP/opus-mt-en-am | No disponible en la informacion | No disponible | en, am | No disponible | Familia Marian NMT de referencia para pares OPUS |
| NLLB-200 (variantes pequenas) | No disponible | No disponible | 200 idiomas | No disponible | Modelo multilingue generico de Meta |

La comparativa detallada con cifras de rendimiento no esta disponible en la informacion proporcionada; los modelos alternativos se citan como referencias de categoria, sin datos verificados en esta ficha.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): no apta para documentos largos sin segmentacion previa.
- Riesgo de alucinacion y de traducciones inexactas en terminologia especializada, dado el filtrado agresivo de datos (de 16,67 M a 2,89 M pares) y la ausencia de datos de evaluacion publicos.
- Sesgos potenciales heredados del corpus OPUS, con posible sobrerrepresentacion de ciertos dominios (textos religiosos, politicos o administrativos habituales en OPUS).
- No se documenta calidad en sentido amarico-ingles; el nombre del modelo sugiere direccionalidad en->am.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Licencia MIT permisiva para uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento documentado.
- El entrenamiento se realizo en Google Colab con reanudaciones multiples; no se documenta reproducibilidad exacta de la semilla ni del pipeline de filtrado.
- Descargas muy bajas (68) y sin likes: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/samuel-nexus/nexus-nmt-en-am
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
