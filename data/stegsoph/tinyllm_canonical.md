# stegsoph/tinyllm_canonical

## Resumen

Tiny-LLM canonical es un modelo de lenguaje de pequeno tamano desarrollado por Sophie Steger y colaboradores (entre ellos investigadores de Austria y Finlandia) como parte del trabajo academico "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037). Se trata de la variante de referencia del estudio, entrenada sobre OpenWebText con la tokenizacion canonica de GPT-2, que sirve como linea base frente a variantes con tokenizacion estocastica.

El modelo emplea una arquitectura transformer propia ("custom architecture") con 8 capas y un tamano oculto de 512, disenada para experimentacion rapida en entornos academicos. Su contexto es de solo 512 tokens y usa el tokenizador de GPT-2. La relevancia actual es metodologica: proporciona un punto de comparacion reproducible para investigar como la estocasticidad en la tokenizacion afecta a la robustez del modelo, en un momento en el que la tokenizacion fija es un cuello de botella reconocido en LLMs.

Dado su caracter de artefacto de investigacion (5 descargas, 0 likes, 0,4 GB de repositorio), no esta pensado para aplicaciones de produccion, sino para replicar los experimentos del paper y servir como modelo de juguete para estudios de tokenizacion, robustez y analisis de arquitecturas transformer a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 8 capas, hidden size 512, arquitectura personalizada (requiere `trust_remote_code=True`) |
| Parametros totales | no disponible (no se especifica en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en pytorch; el repo ocupa 0,4 GB) |
| Idiomas soportados | no disponibles (entrenamiento en OpenWebText, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (checkpoints de `transformers`, sin GGUF ni safetensors documentados) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 8 capas con hidden size de 512 que utiliza el tokenizador de GPT-2 con vocabulario estandar (tokenizacion canonica). La arquitectura es personalizada: la model card indica que el codigo de atencion causal es interno y que el modelo ignora la mascara de atencion estandar de `transformers` (`attention_mask`), por lo que es necesario eliminarla del diccionario de entradas antes de llamar a `generate()`. No se documentan detalles sobre el mecanismo de atencion (completa, lineal, ventana deslizante) ni sobre normalizacion, activaciones o inicializacion.

El preentrenamiento se realizo sobre OpenWebText, un corpus de texto web de dominio general en ingles, sin que la informacion disponible especifique el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La innovacion tecnica del trabajo no reside en la arquitectura de este checkpoint concreto, sino en el marco experimental del paper: comparar este modelo "canonico" con variantes que introducen estocasticidad en la tokenizacion para medir su impacto en la robustez.

## Capacidades

- Generacion de texto autoregresiva con el tokenizador de GPT-2 y decodificacion por muestreo (`temperature`, `top_k`, `top_p`).
- Modelado de lenguaje de siguiente token a escala reducida, orientado a continuacion de fragmentos cortos (la model card muestra el ejemplo clasico "Once upon a time,").
- Capacidad potencial de estudiar efectos de la tokenizacion en robustez, por diseno del trabajo al que pertenece.
- No se documentan capacidades de razonamiento avanzado, matematicas, codigo, tool calling, function calling, agentes, vision, audio ni modo de reflexion (etiquetas think).
- Capacidades multilingues no documentadas; el entrenamiento sobre OpenWebText sugiere predominio del ingles.

## Casos de uso

- Replicacion academica del paper: cargar este checkpoint como linea base y comparar la perdida o la robustez frente a variantes con tokenizacion estocastica usando el repositorio de codigo del autor.
- Experimentos docentes sobre tokenizacion: emplear el modelo para ensenar como cambios en la segmentacion de tokens (canonica frente a estocastica) afectan a la probabilidad asignada a una misma frase.
- Analisis de sensibilidad a la segmentacion: evaluar la perplejidad de las mismas secuencias con distintas tokenizaciones mediante el codigo de evaluacion del repositorio GitHub.
- Investigacion sobre arquitecturas personalizadas: servir de ejemplo minimo de un modelo "custom_code" con atencion causal interna que no consume `attention_mask`, util para prototipar integraciones en `transformers`.
- Benchmark de linea base en estudios de robustez: utilizar el modelo como control en pruebas de perturbacion de texto (erratas, sinonimia, cambios de formato) gracias a su bajo coste computacional.
- Demostracion de generacion de texto en entornos de laboratorio: con contexto de 512 tokens y 8 capas, puede ejecutarse en CPU o en una GPU de gama baja para pruebas rapidas de muestreo (`temperature`, `top_k`, `top_p`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 8 capas y hidden size 512, el repo ocupa 0,4 GB, lo que sugiere una huella de pesos del orden de cientos de MB, ejecutable en CPU y en GPU de gama baja.
- GPU recomendadas: no especificadas; por tamano, una RTX 3060/4090 o incluso CPU serian suficientes para inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del checkpoint (0,4 GB de repositorio).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo, y llama.cpp requeriria conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. La model card no incluye tablas de comparacion con otras lineas base de tiny LLM (por ejemplo, GPT-2 small o modelos de juguete similares), y los datos de arquitectura disponibles (8 capas, 512 de hidden, contexto 512) no permiten extraer parametros exactos para una comparativa numerica fiable.

## Limitaciones y advertencias

- Modelo de investigacion con 5 descargas y 0 likes: sin senales de uso en produccion ni de mantenimiento mas alla del paper.
- Contexto muy corto (512 tokens): inadecuado para conversaciones largas o documentos extensos.
- Arquitectura personalizada que requiere `trust_remote_code=True`: implica ejecutar codigo remoto del autor, con el riesgo de seguridad correspondiente.
- Ignora el `attention_mask` estandar: es necesario eliminarlo manualmente (`inputs.pop("attention_mask", None)`) o las llamadas pueden fallar o producir resultados incorrectos.
- Licencia no disponible: no puede asumirse uso comercial; debe consultarse el repositorio o el paper antes de cualquier uso fuera de investigacion.
- Idiomas y datos no documentados: entrenamiento sobre OpenWebText (ingles predominante); el rendimiento en castellano o en otros idiomas no esta evaluado.
- Riesgo de alucinacion: alto en proporcion al tamano y a la ausencia de ajuste documentado (no se indica RLHF/DPO); la model card no reporta evaluaciones de fidelidad.
- Sesgos: no documentados; OpenWebText hereda los sesgos del texto web filtrado de Reddit, pero no hay analisis publicado en la informacion disponible.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni pipeline declarado: el despliegue fuera de `transformers` requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stegsoph/tinyllm_canonical
- Paper (arXiv:2604.16037): https://arxiv.org/abs/2604.16037
- Repositorio de codigo (entrenamiento y evaluacion): https://github.com/stegsoph/stochastic-tokenisation-robustness
