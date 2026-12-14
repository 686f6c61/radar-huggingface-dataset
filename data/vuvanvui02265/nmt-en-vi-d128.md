# vuvanvui02265/nmt-en-vi-d128

## Resumen

nmt-en-vi-d128 es un modelo de traduccion automatica neuronal (NMT) de dominio publico, desarrollado por el usuario de Hugging Face vuvanvui02265, que traduce entre ingles y vietnamita en ambas direcciones con un unico modelo. Se distribuye en formato ONNX, lo que permite ejecutarlo con onnxruntime sobre CPU sin dependencias de frameworks de deep learning pesados, y esta pensado explicitamente por su autor como una demo de aprendizaje y no como un sistema de traduccion de produccion.

El modelo emplea una arquitectura encoder-decoder de tipo transformer con una dimension de modelo de 128 (segun el sufijo d128 del identificador), lo que lo situa en la categoria de modelos muy pequenos, aptos para dispositivos moviles o entornos con recursos limitados. El tokenizador es un BPE por palabras con prefijo de espacio (estilo SentencePiece) que se distribuye como fichero JSON junto a los pesos, de modo que la inferencia es completamente autocontenida y offline.

Su relevancia es limitada pero concreta: sirve como referencia minima para quien quiera aprender a desplegar un NMT en ONNX, como baseline de traduccion EN-VI de bajo coste y como ejemplo de pipeline encoder-decoder con decodificacion greedy. No compite en calidad con modelos NMT de produccion y el propio autor advierte de que la calidad se degrada en frases largas o complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NMT), dimension de modelo 128 (d128) |
| Parametros totales | no disponible (repo de 0.0 GB; tamano no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso limita la generacion a max_len=40 tokens) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | ingles (en), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | ONNX (nmt-en-vi-d128.onnx) + tokenizador JSON (tok.json) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico para traduccion automatica, con una dimension oculta de 128, segun se deduce del identificador d128. La entrada se codifica con un tokenizador BPE a nivel de palabra con marcador de espacio (U+2581), que genera un vocabulario de subpalabras a partir de las piezas y reglas de merge incluidas en tok.json. El modelo recibe dos entradas en ONNX: la secuencia fuente (src) y la secuencia objetivo parcial (ys), y devuelve logits sobre el vocabulario; la decodificacion es autoregresiva y greedy (argmax) con un token BOS inicial y parada en EOS.

La direccion de traduccion se controla mediante tokens especiales en la secuencia fuente: TO_EN para traducir a ingles y TO_VI para traducir a vietnamita, lo que permite usar un solo modelo para ambas direcciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal. El autor indica que es su primer modelo NMT y que lo entreno con fines de aprendizaje.

## Capacidades

- Traduccion de texto de ingles a vietnamita y de vietnamita a ingles con un unico modelo.
- Traduccion de frases cortas con calidad aceptable segun el propio autor.
- Inferencia completamente offline mediante onnxruntime, sin llamadas a servicios externos.
- Ejecucion en CPU y dispositivos de bajos recursos (telefono, portatil, contenedor pequeno).
- Control de la direccion de traduccion mediante tokens especiales de idioma (TO_EN, TO_VI).
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas estrictamente a los pares en-vi y vi-en.

## Casos de uso

- Traduccion de mensajes cortos en aplicaciones moviles offline: el modelo en ONNX cabe en un dispositivo y permite traducir frases de chat EN-VI sin conexion, usando el ejemplo de inferencia de la model card con max_len ajustado al tamano de la frase.
- Prototipado de pipelines de traduccion en entornos sin GPU: sirve para validar el flujo completo (tokenizacion BPE, sesion ONNX, decodificacion greedy) antes de sustituir el modelo por uno de mayor calidad.
- Traduccion de titulares y etiquetas cortas en sistemas de catalogacion: para cadenas de pocas palabras la calidad del modelo es suficiente como primera pasada, con revision humana posterior.
- Generacion de datos sinteticos de bajo coste en pares EN-VI: puede producir pares de frases cortas para aumentar datasets de entrenamiento de otros modelos, siempre con filtrado de calidad.
- Educacion y demos de NMT: util para ensenar arquitecturas encoder-decoder, tokenizacion BPE y despliegue ONNX en cursos o talleres, dado que el codigo de uso es minimo y autocontenido.
- Traduccion de formularios y campos estructurados de longitud corta (nombres de productos, categorias, mensajes de error) en sistemas empotrados o edge, donde el coste de un modelo grande no se justifica.
- Baseline en evaluacion de modelos NMT: sirve como referencia inferior en experimentos de comparacion de calidad de traduccion EN-VI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye BLEU, chrF, MMLU, HumanEval ni ninguna otra metrica cuantitativa. Los unicos ejemplos de salida son cuatro frases de demostracion ("I eat rice." → "Toi an gao.", "Hello." → "Xin chao.", "Xin chao." → "Hello.", "Toi yeu ban." → "I love you."), que no constituyen una evaluacion sistematica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por la dimension d128 y el tamano de repo declarado (0.0 GB), el modelo es del orden de pocos MB y cabe en memoria de CPU sin GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, aunque el caso de uso natural es CPU.
- Opciones de despliegue: onnxruntime (CPU o GPU), con el tokenizador implementado en Python segun el ejemplo de la model card; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este formato y arquitectura.
- Latencia y throughput estimados: no disponibles; con decodificacion greedy token a token y max_len=40, la latencia depende del hardware, pero al ser un modelo de 128 dimensiones se espera del orden de milisegundos por frase corta en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Calidad |
|---|---|---|---|---|---|---|
| nmt-en-vi-d128 | no disponible (d128) | no disponible | en, vi | MIT | ONNX | Demo; frases cortas |
| Helsinki-NLP/opus-mt-en-vi | ~77M (transformer base) | ~512 tokens | en, vi | CC-BY-4.0 | safetensors, PyTorch | Produccion ligera |
| VinAI PhoMT (modelos NMT EN-VI) | variable (base/large) | variable | en, vi | variable segun checkpoint | PyTorch | Alta, entrenado en corpus EN-VI grande |
| NLLB-200 distilled 600M | 600M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors, PyTorch | Alta, multilingue |

La comparativa se basa en conocimiento general de la categoria; no se dispone de datos de benchmarks del modelo evaluado que permitan una comparacion cuantitativa directa. Frente a opus-mt-en-vi y PhoMT, nmt-en-vi-d128 es orders of magnitude mas pequeno y esta pensado para CPU/edge, a costa de una calidad claramente inferior.

## Limitaciones y advertencias

- Modelo de demostracion y aprendizaje segun el autor: la calidad de traduccion es limitada y no apta para produccion sin revision humana.
- Las frases largas o complejas pierden precision de forma notable; el propio ejemplo limita la generacion a 40 tokens.
- Decodificacion greedy sin beam search ni penalizaciones, lo que reduce la calidad frente a sistemas NMT estandar.
- No se documentan sesgos linguisticos, dialectales ni culturales; al ser un modelo pequeno y de dataset desconocido, el riesgo de sesgos y de alucinaciones en terminologia especializada es alto.
- No hay informacion sobre el corpus de entrenamiento, por lo que no se puede evaluar cobertura de dominios (legal, medico, tecnico) ni calidad en registros formales.
- Vocabulario y tokenizador propios: no es compatible con tokenizadores de SentencePiece estandar, lo que complica la integracion con pipelines existentes.
- Licencia MIT permite uso comercial, pero la ausencia de garantias de calidad desaconseja su uso en produccion sin evaluacion previa.
- Solo cubre en-vi y vi-en; no soporta otros idiomas ni traduccion multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vuvanvui02265/nmt-en-vi-d128
- Perfil del autor: https://huggingface.co/vuvanvui02265
- Documentacion de onnxruntime: https://onnxruntime.ai/docs/
- Repositorio de ONNX Runtime en GitHub: https://github.com/microsoft/onnxruntime
- Paper de referencia de transformer (Vaswani et al., 2017): https://arxiv.org/abs/1706.03762
