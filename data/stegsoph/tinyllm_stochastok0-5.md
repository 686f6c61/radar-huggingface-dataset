# stegsoph/tinyllm_stochastok0.5

## Resumen

Tiny-LLM StochasTok (α = 0.5) es un modelo de lenguaje compacto desarrollado por Sophie Steger y colaboradores como parte experimental del articulo "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037). El modelo se preentrena sobre OpenWebText empleando StochasTok, un esquema de tokenizacion estocastica con tasa de division α = 0.5, con el objetivo de estudiar como la aleatoriedad en la tokenizacion afecta a la robustez del modelo ante perturbaciones en la entrada.

Se trata de una arquitectura Transformer de 8 capas con tamano oculto de 512 y una ventana de contexto de 512 tokens, usando el tokenizador GPT-2. Su interes es principalmente de investigacion: sirve como punto de comparacion controlado frente a otros valores de α para analizar robustez, no como modelo de proposito general. El repositorio ocupa aproximadamente 0,4 GB y requiere `trust_remote_code=True` para cargarse por el uso de una arquitectura personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, 8 capas, tamano oculto 512 (arquitectura personalizada) |
| Parametros totales | No disponible en la model card (estimacion no confirmada, inferior a 100 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (preentrenado solo en OpenWebText, en ingles) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (repositorio de 0,4 GB con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo utiliza un Transformer causal personalizado de 8 capas con dimension oculta de 512 y el tokenizador de GPT-2. La atencion causal se gestiona internamente, por lo que la model card indica que hay que eliminar la `attention_mask` generada por el tokenizador antes de la generacion. Al ser una arquitectura propia, la carga exige `trust_remote_code=True` tanto para el modelo como para el tokenizador.

El preentrenamiento se realizo sobre OpenWebText con StochasTok a una tasa de division α = 0.5, un esquema de tokenizacion estocastica cuyo proposito es introducir variabilidad en la segmentacion de tokens durante el entrenamiento. No se documentan en la informacion disponible el numero de tokens procesados, la composicion exacta del dataset ni si hubo fases de ajuste como RLHF o DPO. El detalle metodologico completo esta en el paper arXiv:2604.16037 y en el repositorio de codigo asociado.

## Capacidades

- Generacion de texto autoregresiva sobre contextos cortos (512 tokens).
- Modelado de lenguaje estilo GPT-2 con puntuacion de continuaciones y finalizacion de textos.
- Generacion con muestreo configurable (`temperature`, `top_k`, `top_p`), segun el ejemplo de la model card.
- Capacidad de estudio de robustez ante perturbaciones de tokenizacion, objetivo central del paper.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte multilingue explicito; el entrenamiento se limita a OpenWebText (ingles).

## Casos de uso

- Investigacion en robustez de tokenizacion: comparar este checkpoint (α = 0.5) con el resto de variantes de α del paper para medir el efecto de la estocasticidad en la tokenizacion sobre la robustez frente a entradas alteradas.
- Reproduccion experimental: el repositorio de codigo del paper permite regenerar el entrenamiento y las evaluaciones, por lo que el checkpoint sirve como referencia reproducible en estudios academicos.
- Replicacion de resultados de NLP: validar metricas de modelado de lenguaje (perplejidad o tareas de evaluacion del paper) en un modelo controlado de bajo coste y contexto fijo de 512 tokens.
- Pruebas de pipelines de carga de modelos personalizados: el requisito de `trust_remote_code=True` y el manejo interno de la mascara de atencion lo convierten en un caso de prueba para integraciones de Hugging Face Transformers.
- Aprendizaje y docencia: un modelo de 8 capas y tamano oculto 512 con codigo propio resulta manejable para explicar mecanismos de atencion causal y tokenizacion en clase o de forma autonoma.
- Experimentos como modelo de base: al ser pequeno y de licencia no disponible, puede servir de punto de partida para ajustes finos academicos en tareas de generacion de texto en ingles, siempre que se resuelva antes el estado de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la inferencia en precision de entrenamiento cabe holgadamente en GPU consumer, pero no se confirma el tamano exacto en parametros.
- GPU recomendadas: no disponibles; por tamano de repositorio, cualquier GPU moderna con unos pocos GB de VRAM deberia ser suficiente.
- GPU consumer: probablemente cabe en RTX 3060/4070/4090 y en GPUs con menos de 4 GB, segun el tamano del repositorio (dato estimado, no confirmado).
- Opciones de despliegue: unicamente Hugging Face Transformers con `trust_remote_code=True` segun la model card; no se documentan conversiones a GGUF, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-LLM StochasTok α = 0.5 | No disponible (8 capas, oculto 512) | 512 | No disponible | No disponible | Hugging Face, codigo personalizado, 7 descargas |
| Otras variantes de StochasTok del mismo paper | No disponible | No disponible | No disponible | No disponible | Referenciadas en el paper y codigo |
| GPT-2 small | 124 M | 1024 | Benchmarks publicos de referencia | MIT | Amplia en Hugging Face |
| Alternativas de tamano equivalente | No disponible | No disponible | No disponible | No disponible | No disponibles |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse permiso de uso comercial; conviene contactar al autor antes de cualquier uso fuera de investigacion.
- Contexto muy limitado (512 tokens), insuficiente para tareas de contexto largo, agentes o conversaciones extensas.
- Entrenado exclusivamente sobre OpenWebText en ingles; es previsible un rendimiento pobre en castellano y otros idiomas, aunque la model card no detalla evaluaciones.
- Riesgo alto de alucinacion y generacion incoherente por el tamano reducido del modelo y su proposito experimental.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio con los riesgos de seguridad asociados.
- No se documenta el comportamiento con cuantizacion ni con herramientas de inferencia optimizadas.
- Popularidad practicamente nula (7 descargas, 0 likes) y no hay evidencia publica de validacion en produccion.
- La model card advierte de un manejo interno de la mascara de atencion, por lo que el uso con otros frameworks puede requerir adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/tinyllm_stochastok0.5
- Paper: https://arxiv.org/abs/2604.16037
- Repositorio de codigo: https://github.com/stegsoph/stochastic-tokenisation-robustness
