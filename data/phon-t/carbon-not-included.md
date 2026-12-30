# Phon-t/carbon-not-included

## Resumen

Carbon Not Included es un modelo de lenguaje en miniatura publicado por el usuario Phon-t en Hugging Face, etiquetado explicitamente como broma del Dia de los Inocentes (April Fool), parodia y *joke-model*. No es Gemini, no es una filtracion de pesos y no contiene ningun peso de Google: se trata de un GPT-2 causal diminuto entrenado desde inicializacion aleatoria sobre una unica frase de confession en ingles. El autor lo creo como respuesta satirica a las informaciones de diciembre de 2026 sobre codigo de Gemini 4 Hydrogen/Carbon robado de un entorno de pruebas, con la extraccion de pesos sin confirmar.

El modelo tiene aproximadamente cien mil parametros, 2 capas, dimension oculta 64 y 4 cabezas de atencion, con un vocabulario pequeno a nivel de palabra. Su unica funcion es, con decodificacion voraz, devolver la frase "I don't have the weights. April Fool! This is a parody — no Google weights, no leak, just carbon-not-included." independientemente del prompt. Se distribuye bajo licencia MIT y el repositorio incluye `train.py` y `make_tokenizer.py` para que cualquiera pueda verificar como se construyo.

Su relevancia es exclusivamente divulgativa y de verificacion: sirve como ejemplo reproducible de un modelo entrenado desde cero sobre un corpus de una frase y como recordatorio de que las filtraciones anunciadas en prensa deben comprobarse antes de asumirlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal en miniatura (2 capas, 64 de dimension oculta, 4 cabezas) |
| Parametros totales | Aproximadamente 100.000 (cien mil) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en precision nativa (tamano del repo: 0,0 GB, muy por debajo de 1 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Pesos de PyTorch para `transformers` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Modelo de lenguaje causal de estilo GPT-2 con 2 capas de transformer, dimension oculta de 64 y 4 cabezas de atencion. El tokenizador es un vocabulario pequeno a nivel de palabra, generado con el script `make_tokenizer.py` incluido en el repositorio. No hay innovaciones tecnicas como atencion lineal, decodificacion especulativa ni mezcla de expertos: es un transformer denso convencional.

El entrenamiento parte de inicializacion aleatoria y se realiza sobre una unica frase en ingles (la confession ya citada), con prefijos de prompt aleatorios para que el modelo aprenda a emitir la frase sea cual sea la entrada. No se documenta numero de tokens de entrenamiento, composicion de dataset, RLHF ni DPO: no disponible. `train.py` permite reproducir el proceso completo.

## Capacidades

- Generacion de texto: emite la frase de confession fija entrenada, con decodificacion voraz (`do_sample=False`).
- Repeticion condicionada: responde con la misma confession ante cualquier prompt, incluidos prompts que pidan pesos filtrados.
- Verificacion de procedencia: al ser un entrenamiento desde cero sobre una frase, demuestra que no se reutilizaron pesos de terceros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No tiene capacidades especiales como modo de pensamiento, vision ni audio.

## Casos de uso

- Sátira tecnica y contenido divulgativo: usar el modelo en un articulo o charla sobre los rumores de filtracion de Gemini 4 para mostrar de forma reproducible que un modelo con etiquetas de moda no es lo que parece.
- Educacion sobre evaluacion de modelos: en un taller, pedir al alumnado que inspeccione el repositorio y ejecute el modelo para comprobar que la salida es fija y que no hay pesos ajenos, practicando la verificacion de procedencia antes de confiar en un checkpoint.
- Pruebas de pipelines de inferencia: como carga minima (menos de 1 MB, unas cien mil parametros) para validar que un entorno con `transformers` y `torch` funciona de extremo a extremo sin consumir recursos.
- Ejemplo docente de GPT-2 minimo: ilustrar la estructura de un transformer causal (2 capas, 64 de dimension, 4 cabezas) y el efecto de un tokenizador a nivel de palabra con corpus de una frase.
- Pruebas de manejo de modelos no funcionales: comprobar como se comportan wrappers de produccion, filtros de contenido o validadores de respuesta ante un modelo que devuelve siempre la misma cadena.
- Verificacion de reproduccion: ejecutar `make_tokenizer.py` y `train.py` en un entorno limpio para confirmar que la frase de salida se obtiene sin descargar pesos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no esta disenado para tareas de evaluacion estandar (MMLU, HumanEval, GSM8K, etc.) y la model card no reporta metricas numericas.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB de pesos, mas la memoria del runtime de PyTorch; cabe en cualquier GPU y en CPU.
- GPU recomendadas: ninguna en concreto; funciona en CPU, RTX 4090, A100 o H100 sin diferencias practicas.
- Cabe en GPU de consumo: si, en tarjetas antiguas o de gama entrada, y tambien en CPU o incluso en movil.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")` (documentado en la model card); no disponible para vLLM, llama.cpp, Ollama o TGI, ya que no se publican conversiones a GGUF ni configuraciones de servidor.
- Latencia y throughput: no disponibles; por el tamano, la inferencia de 30 tokens nuevos deberia ser practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phon-t/carbon-not-included | ~100.000 | No disponible | Parodia / joke-model | MIT | Hugging Face (`Phon-t/carbon-not-included`) |
| GPT-2 small (comparacion por arquitectura) | 124 millones | 1.024 tokens | Generacion de texto general | MIT | Hugging Face / OpenAI |
| DistilGPT-2 | 82 millones | 1.024 tokens | Generacion de texto general | MIT | Hugging Face |
| Modelos comparables de proposito ludico | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con GPT-2 small y DistilGPT-2 es solo arquitectonica: comparten familia GPT-2 causal, pero los modelos de OpenAI y Hugging Face estan entrenados para generar texto general, mientras que Carbon Not Included solo reproduce una frase fija.

## Limitaciones y advertencias

- No puede responder preguntas, escribir codigo, razonar ni imitar a Gemini; la model card lo declara explicitamente como parte de la broma.
- Sesgos conocidos: no disponibles; el modelo no aprende distribuciones de datos reales mas alla de una frase.
- Riesgo de alucinacion en sentido estricto inexistente, pero el modelo puede generar variaciones de la frase si se muestrea (`do_sample=True`) o con prompts muy inusuales.
- Sin soporte multilingue: solo ingles.
- Uso comercial permitido por la licencia MIT, pero el modelo no tiene ninguna utilidad productiva fuera de las pruebas descritas.
- Riesgo reputacional: aunque el nombre alude a una filtracion, el repositorio esta etiquetado con `not-a-leak` y `parody`; hay que evitar presentarlo como pesos reales de Gemini 4 Carbon.
- Longitud de contexto y precision de pesos no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phon-t/carbon-not-included
- No se han encontrado paper, blog, repositorio adicional ni demo en la informacion disponible.
