# stegsoph/tinyllm_stochastok0.1

## Resumen

`stegsoph/tinyllm_stochastok0.1` es un modelo de lenguaje pequeno publicado por la autora Sophie Steger (repositorio `stegsoph`) en el marco del articulo de investigacion "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037). El modelo se emplea como experimento controlado para evaluar si la introduccion de aleatoriedad en el proceso de tokenizacion (tokenizacion StochasTok con tasa de division α = 0.1) mejora la robustez del modelo ante perturbaciones en la entrada.

Arquitectonicamente es un transformer tipo decoder muy compacto, con 8 capas y dimension oculta de 512, entrenado desde cero sobre OpenWebText. Su relevancia actual es metodologica mas que de aplicacion directa: sirve como referencia reproducible para estudiar efectos de la tokenizacion estocastica, el modelo usa una arquitectura personalizada que exige `trust_remote_code=True` para cargarse con `transformers`.

Con solo 0.4 GB de repositorio, una ventana de contexto de 512 tokens y un tokenizador GPT-2, el modelo no esta pensado como asistente generalista sino como banco de pruebas academico. Los datos de parametros totales, licencia e idiomas no estan publicados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion causal, arquitectura personalizada (requiere `trust_remote_code=True`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch/safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText, preponderantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | Pesos PyTorch con `custom_code` (repo de 0.4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la configuracion de un transformer tipo GPT muy reducido: 8 capas de atencion causal, dimension oculta de 512 y contexto maximo de 512 tokens, con el tokenizador de GPT-2. La atencion es causal de forma interna, por lo que el autor advierte en el ejemplo de uso que debe eliminarse la mascara de atencion (`attention_mask`) del diccionario de entrada antes de llamar a `generate`.

El entrenamiento se realizo sobre OpenWebText aplicando tokenizacion StochasTok con tasa de division α = 0.1, es decir, una fraccion de los tokens se divide aleatoriamente durante el preentrenamiento. No se documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de alineacion como RLHF o DPO. El codigo de entrenamiento y evaluacion esta disponible en el repositorio de GitHub enlazado en la model card.

## Capacidades

- Generacion de texto autoregresiva con decodificacion muestral (temperature, top-k, top-p) tal como se muestra en el ejemplo de la model card.
- Modelado de lenguaje en contexto de hasta 512 tokens.
- Experimental: preentrenado con tokenizacion estocastica (StochasTok α = 0.1) para estudiar robustez ante perturbaciones en la segmentacion de tokens.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingues explicitas; el corpus de entrenamiento (OpenWebText) es mayoritariamente en ingles.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre tokenizacion estocastica: reproducir los experimentos del articulo arXiv:2604.16037 y comparar este punto de control (α = 0.1) con la variante de tokenizacion determinista.
- Evaluacion de robustez ante perturbaciones: usar el modelo como sujeto de pruebas para medir el impacto de divisiones o fusiones aleatorias de tokens en la prediccion.
- Generacion de texto muy ligera en entornos con recursos muy reducidos: el modelo cabe en el repo de 0.4 GB y puede ejecutarse en CPU para demos cortas de 512 tokens.
- Validacion de pipelines de `trust_remote_code`: servir como caso de prueba para infraestructuras que cargan modelos con arquitecturas personalizadas en Hugging Face.
- Material docente: ejemplo minimo de un transformer decoder funcional con tokenizador GPT-2 y codigo de entrenamiento abierto.
- Experimentos de ablacion sobre tokenizadores: comparar el efecto de distintos α o de tokenizacion fija frente a variable con el mismo presupuesto de capas y dimension.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metrquedas numericas de MMLU, HumanEval, GSM8K ni de perplejidad; el articulo de referencia podria contenerlas, pero no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: con 8 capas y dimension oculta de 512, el modelo es muy pequeno (repositorio de 0.4 GB); una estimacion razonable es ejecucion en CPU o en cualquier GPU con 2-4 GB de VRAM en precision completa o media, aunque el dato exacto de parametros no esta publicado.
- GPU recomendadas: cualquier GPU consumer reciente sirve; tambien es viable en CPU.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060/4060 o superiores y en entornos CPU.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado dificulta el soporte en motores de inferencia alternativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas / dimension oculta | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stegsoph/tinyllm_stochastok0.1` | 8 / 512 | 512 tokens | no disponible | Hugging Face, código personalizado |
| GPT-2 small (referencia de la misma escala aproximada) | 12 / 768 | 1024 tokens | MIT (familia GPT-2) | Ampliamente disponible y optimizado en multiples motores |
| Otros tiny LLM academicos (p. ej. variantes sobre OpenWebText) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo publicados para el modelo; la comparativa se limita a la escala arquitectonica y a la disponibilidad de licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- El modelo esta pensado como experimento de investigacion; no hay evidencia de calidad de generacion util para tareas reales mas alla de demostraciones.
- Contexto muy limitado (512 tokens): no es apto para conversaciones largas ni documentos extensos.
- Riesgo alto de alucinacion y degeneracion en generacion larga dado su tamano reducido y su entrenamiento sobre un unico corpus web.
- Sesgos heredados de OpenWebText y del tokenizador GPT-2; no hay filtrado o alineacion documentados.
- Requiere `trust_remote_code=True`: ejecutar codigo arbitrario de terceros al cargar el modelo, lo que implica riesgos de seguridad y complica el despliegue en entornos gestionados.
- El ejemplo de uso advierte de eliminar `attention_mask`; pasar la mascara puede romper la generacion por el uso interno de atencion causal.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/tinyllm_stochastok0.1
- Articulo: https://arxiv.org/abs/2604.16037
- Repositorio de codigo: https://github.com/stegsoph/stochastic-tokenisation-robustness
