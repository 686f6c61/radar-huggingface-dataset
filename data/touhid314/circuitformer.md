# touhid314/circuitformer

## Resumen

CircuitFormer es un modelo encoder-decoder basado en transformers, desarrollado por Md Touhidul Islam, Sujan Kumar Saha y Farimah Farahmandi (Universidad de Florida, segun la afiliacion habitual de los autores en el area de EDA), que traduce descripciones en lenguaje natural a netlists SPICE de circuitos analogicos. El modelo parte del encoder de `sentence-transformers/all-mpnet-base-v2` y anade un decoder estilo GPT-2 de 24 capas con cross-attention, sumando un total de 511 millones de parametros. Emplea un tokenizador especifico de circuitos, denominado CKT, con un vocabulario de 512 tokens basado en gramatica, que separa la tokenizacion de circuitos de la de lenguaje natural.

El modelo resuelve un problema concreto del diseno electronico asistido por computador (EDA): la generacion automatica de topologias analogicas a partir de especificaciones textuales, una tarea tradicionalmente manual y dependiente de experiencia. Su relevancia radica en que demuestra que un modelo de lenguaje especializado puede producir netlists sintacticamente validos (100% de correccion sintactica) y funcionalmente exitosos en un 83% de los casos sobre el benchmark CircuitBench-100, lo que lo convierte en una herramienta util para prototipado rapido y exploracion de topologias.

La ficha se basa en la model card publicada en Hugging Face y en los metadatos del Hub; el modelo se distribuye bajo licencia Apache 2.0 y esta asociado al articulo arXiv 2605.05773, presentado en AAAI-27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (`transformers.EncoderDecoderModel`); encoder MPNet (`all-mpnet-base-v2`), decoder estilo GPT-2 con cross-attention |
| Parametros totales | 511.818.324 (aproximadamente 511M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state dict plano en fp32; LM head atada al embedding de tokens) |

## Arquitectura y entrenamiento

CircuitFormer es un transformer encoder-decoder. El encoder es `sentence-transformers/all-mpnet-base-v2`, un modelo basado en MPNet preentrenado para representaciones de frases. El decoder sigue un diseno estilo GPT-2 con 24 capas, dimension oculta de 1020 y 12 cabezas de atencion, e incorpora cross-attention sobre las representaciones del encoder. La salida se tokeniza con CKT, un tokenizador gramatical de circuitos con vocabulario de 512 tokens (definido en `vocab/vocab_ids.json` y `rules.txt`), que permite representar netlists de forma compacta y estructurada.

El entrenamiento se realizo en dos fases. En la fase 1, el decoder se preentreno unicamente con netlists. En la fase 2, el encoder-decoder completo se ajusto con pares descripcion → netlist durante 100 epocas, con tasa de aprendizaje 2e-5 y tamano de lote 8; durante las primeras 25 epocas solo se entrenaron los parametros de cross-attention. Se aplico aumentacion de datos mediante barajado de lineas (line-shuffle augmentation) de forma continua. El checkpoint publicado corresponde al final de la fase 2 (`checkpoint4_512/phase2_last.pt`). El conjunto de datos de entrenamiento es `touhid314/cktformer-dataset`.

## Capacidades

- Generacion de netlists SPICE a partir de descripciones en lenguaje natural de circuitos analogicos (por ejemplo, "common-source amplifier with resistive load").
- Tokenizacion especializada de circuitos mediante el tokenizador CKT (vocabulario de 512 tokens basado en gramatica).
- Generacion de topologias de circuitos con correccion sintactica del 100% en CircuitBench-100.
- Generacion de topologias funcionalmente correctas en el 83% de los casos evaluados en CircuitBench-100.
- Capacidad de condicionamiento por prompt textual en ingles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (thinking mode).
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Prototipado rapido de topologias analogicas: un ingeniero describe un amplificador o filtro en ingles y obtiene un netlist SPICE inicial que puede simular y refinar, reduciendo el tiempo de exploracion de topologias frente al diseno manual.
- Generacion de candidatos para optimizacion automatica: el modelo produce multiples topologias validas sintacticamente que alimentan un bucle de simulacion y optimizacion de parametros (sizing) en herramientas EDA.
- Asistencia en educacion de electronica: estudiantes pueden describir un circuito basico y obtener un netlist para simular en SPICE, lo que facilita la comprension de la relacion entre especificacion funcional y topologia.
- Automatizacion de pipelines de diseno: integracion del modelo en flujos de EDA para generar netlists base que despues se procesan con herramientas de verificacion y simulacion, gracias a su 100% de correccion sintactica.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir netlists etiquetados a partir de descripciones para ampliar conjuntos de datos de EDA o entrenar otros modelos.
- Exploracion de diseno en entornos de investigacion: investigadores pueden generar topologias candidatas para estudios comparativos de arquitecturas analogicas antes de realizar el dimensionado de dispositivos.
- Indexacion y recuperacion de circuitos: aunque no es su funcion principal, el encoder MPNet permite representar descripciones y netlists en un espacio comun, util para busqueda semantica de topologias en repositorios.

## Benchmarks y rendimiento

Resultados publicados por el autor en CircuitBench-100:

| Metrica | Resultado |
|---|---|
| Tasa de exito funcional | 83% |
| Correccion sintactica | 100% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se proporcionan comparativas numericas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 2.0 GB (tamano del repo), por lo que se necesita al menos 2-3 GB de VRAM para cargar el modelo, mas el overhead de activaciones y del tokenizador CKT.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para inferencia en fp32; no se requieren GPU de datacenter (A100, H100) para uso basico.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se disponga de al menos 4 GB de VRAM.
- Opciones de despliegue: el autor indica que la inferencia debe realizarse con el codigo del repositorio (`python3 -m src.inference`), ya que el checkpoint es un state dict plano y la decodificacion requiere el tokenizador CKT de `vocab/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. CircuitFormer es un modelo especializado en generacion de netlists SPICE a partir de lenguaje natural, una categoria con pocos modelos publicos comparables; no se han encontrado alternativas documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CircuitFormer | 511M | No disponible | 83% exito funcional, 100% sintactico (CircuitBench-100) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo predice unicamente la topologia del circuito; los valores de dispositivos y nombres de modelo son marcadores de posicion (por ejemplo, `1` y `model`) y deben dimensionarse por separado.
- Un netlist puede ser sintacticamente valido y no cumplir la funcion solicitada en el prompt; se recomienda verificar la salida en un simulador SPICE antes de usarla.
- El modelo solo soporta ingles segun los metadatos; las descripciones en otros idiomas no estan garantizadas.
- La longitud de contexto no esta documentada, lo que limita la planificacion de prompts largos o descripciones extensas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del tokenizador CKT y del codigo del repositorio para la decodificacion, por lo que la integracion en produccion requiere mantener ese codigo.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; al ser un modelo generativo, existe riesgo de producir topologias plausibles pero incorrectas funcionalmente.
- El checkpoint se distribuye como state dict plano en fp32, sin versiones cuantizadas ni integracion directa con frameworks de inferencia estandar, lo que anade friccion al despliegue.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/touhid314/circuitformer
- Dataset de entrenamiento: https://huggingface.co/datasets/touhid314/cktformer-dataset
- Codigo en GitHub: https://github.com/touhid314/CircuitFormer
- Articulo arXiv: https://arxiv.org/abs/2605.05773
- Version arXiv v2: https://arxiv.org/abs/2605.05773v2
- DOI: https://doi.org/10.48550/arXiv.2605.05773
- Modelo base del encoder: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Cita (BibTeX): Islam, Md Touhidul; Saha, Sujan Kumar; Farahmandi, Farimah. 2026. *CircuitFormer: A Circuit Language Model for Analog Topology Design from Natural Language Prompt*. AAAI-27.
