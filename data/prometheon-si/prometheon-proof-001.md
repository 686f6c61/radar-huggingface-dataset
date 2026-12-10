# Prometheon-SI/prometheon-proof-001

## Resumen

Prometheon Proof Model 001 es un modelo de lenguaje decoder-only de 336.128.000 parametros entrenado integramente desde cero (inicializacion aleatoria, tokenizer propio y corpus propio) por Prometheon SI, filial de American Business Capital Group, Inc. No incorpora pesos preentrenados de terceros: es lo que el autor denomina un "proof model", es decir, una demostracion de que la cadena completa de entrenamiento (preparacion de datos, tokenizacion, entrenamiento distribuido y exportacion de pesos) funciona de extremo a extremo.

Arquitectura transformer decoder-only de 24 capas, dimension de modelo 1024, 16 cabezas de atencion y una ventana de contexto de solo 1024 tokens, con embeddings de posicion aprendidos y cabeza de salida atada a los embeddings de tokens. El entrenamiento consumio 1.199.996.928 tokens en 73.242 pasos sobre un corpus propio de unos 65,8 MB, repartido entre una RTX 5070 Ti local y una H100 PCIe en RunPod.

Es relevante no por su rendimiento (la perdida de evaluacion final es de 1,0419 sobre un corpus pequeno y muy especifico) sino como caso documentado de entrenamiento desde cero con trazabilidad completa: hashes SHA-256 de cada fichero, ledger de costes (26,02 USD en RunPod) y verificacion del recuento de parametros por carga inversa. No es un asistente de instrucciones ni un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 24 capas, d_model 1024, 16 cabezas de atencion |
| Parametros totales | 336.128.000 (verificado por recuento en carga) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), fichero `proof-001-weights.safetensors` de 672.284.192 bytes |
| Tokenizer | BPE propio, vocabulario de exactamente 32.000 tokens (`tokenizer.json`) |
| Embeddings | Token + posicion aprendida; cabeza de salida atada a `tok_emb.weight` |
| Precision | bf16 en pesos; entrenamiento con autocast bf16 sobre fp32 |
| Inicializacion | Aleatoria, semilla 1337 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico, sin innovaciones arquitectonicas destacables: 24 bloques, 1024 dimensiones de modelo, 16 cabezas de atencion, embeddings de posicion aprendidos y weight tying entre la cabeza de salida y los embeddings de tokens (lo que explica que `head.weight` no se almacene y que `generate.py` la vuelva a atar al cargar). El tokenizer es un BPE propio con vocabulario de 32.000 entradas.

El entrenamiento cubre 73.242 pasos con 16.384 tokens por paso, es decir, 1.199.996.928 tokens en total, con actualizacion de todos los parametros. Se uso AdamW con learning rate 3e-4, warmup de 100 pasos y decaimiento coseno hasta 3e-5, con autocast bf16. El corpus, denominado `archive-batch-001`, tiene 113.183 filas y 65.758.534 bytes, con una composicion muy peculiar: Dictionary (80.283 entradas), Agents of History (18.949), Knowledge Database (13.040), Encyclopedia (600), referencias AOH v2.00 (235) y Human Profiles (76). La perdida de evaluacion paso de 10,5940 en el paso 0 a 1,0382 en el paso 13.500 y cerro en 1,0419 al final, lo que sugiere que el modelo ya estaba cerca de su limite con este corpus mucho antes de terminar el entrenamiento. La primera fase (pasos 0-13.500) se ejecuto en una Alienware RTX 5070 Ti el 7 de diciembre de 2026; la segunda (13.500-73.242) en una H100 PCIe de RunPod el 8 de diciembre de 2026, con 23.720 segundos medidos a unas 9.070 pasos/hora (aproximadamente 41.300 tokens/segundo). No se documenta RLHF, DPO ni ajuste por instrucciones de ningun tipo.

## Capacidades

- Generacion de texto autoregresiva en ingles, con estilo y vocabulario derivados del corpus `archive-batch-001` (diccionario, enciclopedia, perfiles historicos).
- Continuacion de texto a partir de un prompt, con control de temperatura y numero de tokens via `generate.py`.
- Modelo base sin ajuste de instrucciones: no sigue ordenes complejas ni mantiene rol de asistente.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia en GPU (bf16) o CPU (fp32) mediante script propio con `torch`, `safetensors` y `tokenizers`.

## Casos de uso

- Reproduccion y auditoria de la cadena de entrenamiento: el paquete incluye `train_proof.py`, `prep.py`, `generate.py`, `run_config.json` y hashes SHA-256 de cada fichero, lo que permite reproducir o verificar el pipeline completo paso a paso como ejercicio docente o de validacion.
- Investigacion sobre entrenamiento desde cero: util como referencia de linea base de 336 M de parametros para comparar curvas de perdida, coste computacional y eleccion de hiperparametros en experimentos propios.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeno con script de carga propio, sirve para validar entornos con `torch` y `safetensors` antes de desplegar modelos mayores.
- Generacion de texto de relleno con sabor enciclopedico: para prototipos de interfaces o demos donde se necesita texto plausible en ingles sin requisitos de exactitud factual.
- Docencia sobre tokenizacion BPE: el `tokenizer.json` propio y el vocabulario de 32.000 entradas permiten estudiar el efecto de un tokenizer entrenado sobre un corpus especifico.
- Verificacion de exportacion de checkpoints: el proceso documentado (descarte del estado AdamW, conversion fp32 a bf16, atado de la cabeza de salida) es un ejemplo practico de reduccion de un checkpoint de 2,82 GB a un safetensors de 0,67 GB sin perdida de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de evaluacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Eval loss en paso 0 | 10,5940 |
| Eval loss en paso 250 | 1,9084 |
| Eval loss en paso 13.500 | 1,0382 |
| Eval loss final (paso 73.242) | 1,0419 |
| Throughput medido en H100 PCIe | ~9.070 pasos/hora (~41.300 tokens/segundo) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bf16 (tamano del fichero de pesos) mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte bf16 (RTX 30xx/40xx/50xx, A100, H100). El autor entreno en RTX 5070 Ti y H100 PCIe.
- Cabe en GPU consumer: si, sin problema, incluso en modelos de gama baja; tambien funciona en CPU en fp32.
- Opciones de despliegue: el paquete solo incluye `generate.py` con `torch`, `safetensors` y `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput de inferencia: no disponibles (solo se documenta throughput de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prometheon Proof Model 001 | 336 M | 1024 | no disponible | Hugging Face (0 descargas) | Entrenado desde cero, solo ingles, sin ajuste de instrucciones |
| GPT-2 small (referencia) | 124 M | 1024 | MIT | Amplia | Entrenado con corpus web masivo; base de comparacion habitual en esta escala |
| GPT-2 medium (referencia) | 355 M | 1024 | MIT | Amplia | Escala de parametros casi identica; contexto identico |
| Pythia-410M (referencia) | 410 M | 2048 | Apache 2.0 | Amplia | Suite de investigacion con checkpoints intermedios y datos publicos |

La comparacion con GPT-2 medium y Pythia-410M es la mas directa por escala, pero conviene subrayar que ambos se entrenaron con ordenes de magnitud mas de tokens (decenas o cientos de miles de millones) frente a los 1.200 millones de Proof Model 001, y sobre corpus web generalistas. No se dispone de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse como asistente conversacional ni para tareas que requieran seguir ordenes.
- Corpus de entrenamiento muy pequeno (65,8 MB, 1.200 millones de tokens) y de dominio estrecho (diccionario, enciclopedia, perfiles historicos): alta probabilidad de texto fluido pero factualmente poco fiable.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Solo ingles; no hay evidencia de capacidad en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion: el modelo no ha sido alineado ni evaluado con benchmarks de veracidad.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion demografica del corpus.
- Licencia no disponible: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; el unico camino de inferencia es el script `generate.py` proporcionado.
- Fechas de creacion y actualizacion en el repositorio (diciembre de 2026) y ausencia total de descargas e interacciones: modelo practicamente sin validacion por parte de la comunidad.
- El autor lo describe explicitamente como "proof model"; no esta pensado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prometheon-SI/prometheon-proof-001
- Informe cuantificado (referenciado en la model card, no enlazado): `Proof-Model-001-Quantified-Report.pdf`, distribuido con el paquete
- Repositorio o paper adicional: no disponible en la informacion proporcionada
