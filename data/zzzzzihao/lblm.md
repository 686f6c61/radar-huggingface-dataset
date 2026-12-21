# zzzzzihao/LBLM

## Resumen

LBLM (Lorentz Busemann Language Models) es un modelo de lenguaje causal de tipo base, publicado por el usuario zzzzzihao y asociado al proyecto LiuGEO/LBLM, cuyo articulo se presenta para ICLR 2027. Se trata de un checkpoint intermedio (paso 9.600) de un modelo preentrenado de 2.818.575.452 parametros, entrenado sobre 20.132.659.200 tokens, con arquitectura transformer de 32 capas, dimension oculta de 2.048 y 16 cabezas de atencion.

Su rasgo distintivo es la capa de salida: en lugar de un cabezal lineal proyectado al vocabulario, emplea una capa Lorentz-Busemann con logits escalados por radio (`busemann_R`) para puntuar los 32.768 tokens del vocabulario, una innovacion orientada a modelado de lenguaje en espacio hiperbolico. El modelo esta pensado para completado de texto sin plantilla de chat ni ajuste por instrucciones, y su implementacion adapta el codigo de nanochat de Karpathy bajo licencia MIT.

Es relevante como referencia tecnica para investigacion en representaciones hiperbolicas aplicadas a modelos de lenguaje, no como modelo listo para produccion: tiene 78 descargas, ninguna valoracion y solo un checkpoint intermedio publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capa de salida Lorentz-Busemann (`busemann_R`), codigo personalizado (`modeling_lblm.py`) |
| Parametros totales | 2.818.575.452 (incluye value embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens en total (prompt + completion) |
| Tipos de cuantizacion | No disponible (pesos originales en FP32 y BF16; precision de inferencia por defecto FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso MIT upstream de nanochat) |
| Formato de pesos | Safetensors (20 shards, tamano de repo 9,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer de 32 capas con dimension oculta de 2.048 y 16 cabezas de atencion. La atencion combina tres capas de ventana corta seguidas de una capa de contexto completo, un patron de atencion hibrida que reduce el coste computacional en secuencias largas manteniendo acceso global periodico. El vocabulario tiene 32.768 tokens y el tokenizador anade automaticamente un token de inicio de documento (ID 32759), que tambien actua como token de parada y de relleno.

El entrenamiento cubre 20.132.659.200 tokens y el checkpoint publicado corresponde al paso 9.600. La innovacion principal es la capa de salida Lorentz-Busemann, que puntua los tokens del vocabulario mediante logits Busemann escalados por radio (`busemann_R`), en lugar de la proyeccion lineal estandar. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de composicion del dataset. La implementacion deriva de nanochat (MIT) y requiere `trust_remote_code` en Transformers.

## Capacidades

- Generacion y completado de texto autoregresivo en modo causal.
- Modelado de lenguaje base: no dispone de plantilla de chat ni de ajuste por instrucciones.
- Contexto de hasta 2.048 tokens totales entre prompt y completion.
- Vocabulario de 32.768 tokens con tokenizador rapido reconstruido y validado contra 1.007 ejemplos de codificacion.
- Soporte de inferencia en CPU y GPU mediante Transformers (`AutoModelForCausalLM`), con precision FP32 por defecto.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en representaciones hiperbolicas: el modelo sirve como referencia reproducible para evaluar la capa Lorentz-Busemann frente a cabezales lineales en tareas de modelado de lenguaje, usando el checkpoint del paso 9.600 y el codigo del repositorio LiuGEO/LBLM.
- Completado de texto en dominio cientifico o tecnico: con prompts como "The first stars in the universe", el modelo genera continuaciones coherentes de hasta 32 nuevos tokens, util para experimentos de perplexidad y analisis de distribuciones de probabilidad.
- Estudio de tokenizacion y espacios de vocabulario: su vocabulario de 32.768 tokens con token de inicio/parada/relleno unificado (ID 32759) permite analizar el comportamiento de tokenizadores reconstruidos y su impacto en la generacion.
- Baseline en comparativas academicas: al ser un modelo de 2.818 millones de parametros con 20.132 millones de tokens de entrenamiento, puede usarse como punto de comparacion en estudios de escalado o de eficiencia de atencion hibrida (3 capas de ventana corta + 1 de contexto completo).
- Pruebas de integracion de codigo personalizado en Transformers: el checkpoint exige revisar `modeling_lblm.py` y `configuration_lblm.py` y fijar una revision (commit SHA) concreta, lo que lo convierte en un caso practico para validar pipelines de carga segura con `trust_remote_code`.
- Experimentos de generacion determinista: con `do_sample=False` y `max_new_tokens` limitado, es adecuado para reproducir salidas exactas en entornos de evaluacion controlados (Python 3.10, PyTorch 2.9.1, Transformers 4.57.3, Safetensors 0.6.2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 11,3 GB solo para pesos (2.818.575.452 parametros x 4 bytes), mas memoria de activaciones y cache KV; el repositorio ocupa 9,0 GB en disco por los 20 shards en FP32/BF16.
- En BF16, los pesos ocuparian aproximadamente 5,6 GB, aunque la precision de inferencia por defecto documentada es FP32.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 16 GB o mas de VRAM (por ejemplo, RTX 4090 o A100) es el escenario razonable para FP32, pero el autor no publica requisitos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM en FP32; en GPUs de 8-12 GB requeriria cuantizacion, que no esta documentada ni soportada oficialmente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unica via documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con arquitectura personalizada complica su conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LBLM (este modelo) | 2.818.575.452 | 2.048 tokens | Apache 2.0 | Capa de salida Lorentz-Busemann, checkpoint base paso 9.600, requiere `trust_remote_code` |
| Modelos comparables | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la documentacion facilitada; no se inventan cifras de rendimiento ni de terceros.

## Limitaciones y advertencias

- Es un checkpoint base intermedio (paso 9.600) y no un modelo final: no tiene plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse como asistente conversacional.
- Ventana de contexto muy limitada: 2.048 tokens en total entre prompt y completion; los prompts mas largos deben truncarse.
- Requiere `trust_remote_code=True` y codigo personalizado (`modeling_lblm.py`, `configuration_lblm.py`); el autor recomienda revisar el codigo antes de habilitarlo y fijar el mismo commit SHA como `revision` en ambos loaders para reproducibilidad.
- Riesgo de alucinacion: al ser un modelo de completado sin alineacion documentada, puede generar continuaciones plausibles pero incorrectas; no se documentan datos de RLHF o DPO.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue ni sobre sesgos conocidos.
- La metadata del checkpoint no incluia checksum del tokenizador; el tokenizador rapido se reconstruyo desde la cache del proyecto y se valido contra el vocabulario y 1.007 ejemplos de codificacion, lo que introduce un riesgo residual de discrepancias.
- Licencia Apache 2.0 con aviso MIT upstream de nanochat: el uso comercial esta permitido por la licencia, pero deben conservarse los avisos de copyright correspondientes.
- Sin benchmarks publicados ni evaluaciones de seguridad: no hay evidencia de rendimiento en produccion.
- Repositorio con muy baja adopcion (78 descargas, 0 likes) y sin mantenimiento documentado; creado y actualizado el mismo dia (18 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/zzzzzihao/LBLM
- Repositorio del metodo y entrenamiento: https://github.com/LiuGEO/LBLM
- Proyecto nanochat (base de la implementacion): https://github.com/karpathy/nanochat
