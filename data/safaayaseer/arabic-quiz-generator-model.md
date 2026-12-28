# SafaaYaseer/Arabic-Quiz-Generator-Model

## Resumen

Arabic Quiz Generator es un modelo de generacion de preguntas de examen a partir de texto en arabe, desarrollado por Safaa Yaseer Saif Qaed dentro del equipo Arabic-Quiz-Team. No es un transformer generativo convencional, sino un sistema de dos modulos en PyTorch: un generador secuencia-a-secuencia basado en GRU con atencion y mecanismo de copia (1.581.633 parametros) y un selector de respuestas basado en CNN (537.915 parametros), todo coordinado por reglas para dar formato a preguntas de opcion multiple, respuesta corta y verdadero/falso.

El modelo resuelve un problema concreto y acotado: dado un parrafo informativo en arabe, generar preguntas de evaluacion con su respuesta, extrayendo siempre evidencia del texto de entrada. Es relevante porque los modelos de generacion de preguntas en arabe son escasos, y esta propuesta prioriza ligereza (puede ejecutarse en navegador sobre CPU segun la model card) y trazabilidad de la respuesta frente a la fluidez libre. Su vocabulario es de 22.004 entradas y el generador lee hasta 44 tokens alrededor de la respuesta y escribe hasta 22 tokens.

Su utilidad practica esta limitada por resultados modestos: Token F1 del 26,20% y ROUGE-L del 25,48% sobre el conjunto de test completo, y una precision top-1 del 19,65% en la seleccion de respuesta. Esta publicado con fines educativos y sin licencia definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador GRU con atencion y mecanismo de copia (Conv1D + GRU + Attention) y selector de respuestas CNN de 3 capas Conv1D |
| Parametros totales | 2.119.548 (1.581.633 generador + 537.915 selector de respuesta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada limitada a 44 tokens alrededor de la respuesta; salida de hasta 22 tokens |
| Tipos de cuantizacion | No disponible (no se publican pesos en formatos cuantizados; los ficheros son PyTorch nativos) |
| Idiomas soportados | Arabe (ar) |
| Licencia | No disponible (pendiente de confirmar permisos de ARQGData; uso educativo) |
| Formato de pesos | PyTorch nativo: `model/base.pt`, `model/adapt.pt`, `model/span.pt` |

## Arquitectura y entrenamiento

El sistema combina tres componentes. El generador de preguntas recibe embeddings de palabra, rol y posicion junto con embeddings de formato, procesa la secuencia con una capa Conv1D y la pasa a un GRU con tamano oculto 64 y atencion; en cada paso de decodificacion una puerta decide entre emitir una de las 768 palabras de salida o copiar un token del texto de entrada. El selector de respuesta emplea tres capas Conv1D que asignan a cada palabra una puntuacion de inicio, interior y fin de respuesta, determinando asi el span que sirve como evidencia. Un modulo de reglas (`quiz_safaa.py`) regula el formato de preguntas y opciones y aplica comprobaciones.

El entrenamiento se hizo sobre 57.211 ejemplos de entrenamiento, 7.123 de validacion y 7.149 de test, mayoritariamente procedentes de ARQGData mas 600 preguntas propias del equipo (480/60/60). El entrenamiento base emplea AdamW con learning rate 0,004, batch 192, weight decay 0,002, recorte de gradiente 1,0, dropout 0,16, semilla 42 y decaimiento del LR factor 0,82 desde la ronda 3, durante 15 epocas sobre una Tesla T4 en Google Colab. El ajuste fino (12 rondas, LR 0,0018, batch 96) uso preguntas del equipo repetidas 5 veces junto con 2.400 preguntas externas por ronda; el selector de respuesta se entreno 4 rondas con LR 0,006 sobre preguntas de respuesta corta. La seleccion de pesos se baso en la menor perdida de validacion (epoca 15 base, epoca 2 ajuste, epoca 3 selector).

## Capacidades

- Generacion de preguntas de opcion multiple a partir de un parrafo en arabe, con cuatro opciones y respuesta correcta.
- Generacion de preguntas de respuesta corta, con extraccion del span correcto mediante el selector CNN.
- Generacion de afirmaciones de verdadero/falso con etiqueta de veracidad.
- Mecanismo de copia de nombres, cifras y terminos poco frecuentes presentes en el texto fuente.
- Restriccion por reglas que garantiza que cada pregunta y evidencia proceda del texto de entrada.
- Control de nivel de dificultad y de formato de salida (`--format all`, niveles como `medium`).
- No dispone de tool calling, modo agentico, vision ni audio; el pipeline etiquetado es `text-generation` pero no es compatible con `AutoModel` de Transformers.

## Casos de uso

- Generacion de cuestionarios de refuerzo para docentes a partir de apuntes en arabe: dado un parrafo sobre un tema (por ejemplo, astronomia o historia), el modelo devuelve preguntas con respuesta y evidencia, utiles como apoyo docente siempre que se revisen manualmente.
- Creacion de bancos de preguntas preliminares en plataformas educativas: los tres formatos (multiple, respuesta corta, verdadero/falso) permiten poblar un borrador de evaluacion antes de la revision humana.
- Practica de comprension lectora en aplicaciones moviles: el peso reducido (2,1 M de parametros) y la ejecucion en navegador sobre CPU permiten desplegar la generacion local en cliente sin servidor.
- Generacion de tarjetas de estudio (flashcards): la extraccion de spans del selector de respuesta permite construir pares pregunta-respuesta anclados en texto.
- Segmentacion docente en corpus arabes: integrado en un flujo que trocea textos largos en parrafos, pode preproducir preguntas auxiliares para clasificar y anotar material educativo.
- Investigacion en NLP arabe: como linea base ligera y reproducible para comparar modelos de generacion de preguntas con mecanismo de copia frente a transformadores generativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Token F1 (test completo, 7.149) | 26,20% |
| ROUGE-L (test completo, 7.149) | 25,48% |
| Token F1 (preguntas del equipo, 60) | 19,74% |
| ROUGE-L (preguntas del equipo, 60) | 18,70% |
| Token F1 antes del ajuste (test completo) | 26,66% |
| ROUGE-L antes del ajuste (test completo) | 25,92% |
| Token F1 antes del ajuste (preguntas del equipo) | 12,02% |
| ROUGE-L antes del ajuste (preguntas del equipo) | 11,16% |
| Top-1 del selector de respuesta (2.707 contextos) | 19,65% |
| Top-5 del selector de respuesta (2.707 contextos) | 39,42% |
| Preguntas con formato valido (muestreo de 60) | 60/60 |

| Comparativa con version CPU | GPU | CPU |
|---|---|---|
| Token F1 test completo | 26,20% | 25,50% |
| Token F1 preguntas del equipo | 19,74% | 20,11% |
| ROUGE-L preguntas del equipo | 18,70% | 17,96% |

No hay resultados publicados sobre benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con modelos externos.

## Requisitos de hardware

- Inferencia muy ligera: 2,1 M de parametros totales; los pesos pueden residir en pocos MB y ejecutarse en CPU sin GPU.
- La model card menciona que la version puede ejecutarse en navegador sobre hardware CPU; la version GPU se entreno en una Tesla T4 de Google Colab.
- GPU recomendadas: cualquiera; no se requiere CUDA para inferencia basica. Para generacion en lote o procesado de corpus, una T4 o superior basta.
- No hay indicaciones de compatibilidad con vLLM, llama.cpp, Ollama ni TGI: los pesos son PyTorch nativos con un script propio (`quiz_safaa.py`), no formatos GGUF ni safetensors estandar de Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso | Licencia |
|---|---|---|---|---|
| Arabic Quiz Generator (este modelo) | 2,12 M | 44 tokens entrada / 22 salida | Generacion de preguntas en arabe | No disponible |
| Transformers generativos arabes (p. ej. modelos tipo mT5, AraGPT2) | Decenas de millones a miles de millones | Miles de tokens | Generacion general en arabe | No disponible |
| Sistemas de generacion de preguntas basados en T5/BART (QGen) | Centenas de millones | 512-1024 tokens | Generacion de preguntas multiidioma | No disponible |

No se dispone de datos de benchmarks publicados para establecer comparativas cuantitativas con estos modelos; los resultados del propio modelo se limitan a Token F1 y ROUGE-L sobre su conjunto de test.

## Limitaciones y advertencias

- Rendimiento bajo en generacion libre: Token F1 del 26,20% y ROUGE-L del 25,48% en test, y top-1 del 19,65% en seleccion de respuesta.
- La calidad de la pregunta depende fuertemente de la riqueza del parrafo; con textos muy cortos el sistema pide un texto mas informativo en lugar de generar preguntas.
- El nivel de dificultad es aproximado y la formulacion libre es debil en ocasion.
- El modelo no es un transformer estandar: no es compatible con pipelines de Transformers (`AutoModel`), lo que limita su uso con ecosistemas como TGI o vLLM sin adaptacion.
- Riesgo de alucinacion reducido por el diseno de copia y las reglas, pero se recomienda revisar las preguntas antes de su uso con estudiantes.
- Posible solapamiento parcial entre parrafos de test y de entrenamiento en aproximadamente un 1% de las muestras.
- Licencia no definida: la model card indica que el uso de ARQGData no esta confirmado y que la publicacion es por fines educativos; es necesario contactar con el equipo antes de reutilizar.
- El soporte linguistico se limita al arabe; no hay capacidad multilingue ni soporte de tool calling, agentes, vision o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/Arabic-Quiz-Generator-Model
- Aplicacion (Space): https://huggingface.co/spaces/Arabic-Quiz-Team/Arabic-Quiz-Generator
- Dataset: https://huggingface.co/datasets/SakinaSaif/Arabic-Quiz-Generator-Dataset
- Perfil del equipo: https://huggingface.co/Arabic-Quiz-Team
