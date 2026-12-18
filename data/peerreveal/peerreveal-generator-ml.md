# PeerReveal/PeerReveal-Generator-ML

## Resumen

PeerReveal Generator (Machine Learning) es un modelo de generacion de texto especializado en redactar revisiones por pares (peer review) de articulos de conferencias de aprendizaje automatico (ICLR, NeurIPS) que resultan dificiles de detectar como generadas por IA. Lo desarrolla el grupo PeerReveal (Li, Duarte y Li) y esta construido sobre Qwen/Qwen3.5-9B mediante ajuste fino con GRPO (Group Relative Policy Optimization) en un bucle adversarial de 67 iteraciones, en el que un panel de detectores actua como recompensa.

El modelo pertenece a la investigacion presentada en el articulo arXiv:2611.33555, "PeerReveal: Learning to Generalize in AI Peer Review Detection", y su proposito es servir como generador adversarial para entrenar y evaluar detectores de texto generado por IA en el dominio de la revision cientifica. No es un asistente generalista: es un componente de un pipeline de investigacion sobre deteccion de IA.

Se distribuye en formato Hugging Face (safetensors) con licencia Apache 2.0, un tamano de repositorio de 19,3 GB y soporte exclusivo para ingles. Su relevancia actual radica en que aborda un problema emergente en la integridad cientifica: la revision por pares generada automaticamente y la necesidad de detectores robustos frente a generadores entrenados de forma adversarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, ajuste fino con GRPO) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el modelo base es Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato Hugging Face; compatible con cuantizacion via vLLM/SGLang/Transformers, no especificada en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5, y se ajusta mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo con recompensas relativas dentro de un grupo de muestras. La recompensa proviene de un panel de detectores de texto generado por IA: el generador recibe mayor recompensa cuanto mas dificil resulta para los detectores clasificar sus revisiones como sinteticas.

El entrenamiento se realizo en 67 iteraciones de un bucle adversarial en el que el generador y los detectores coevolucionan. Esta configuracion busca que el generador produzca revisiones de alta calidad (estilo ICLR/NeurIPS) que, ademas, eluden la deteccion, generando datos de entrenamiento adversariales para mejorar los detectores. El codigo de entrenamiento, la configuracion y los recursos estan disponibles en el repositorio GitHub del proyecto, en el directorio `adversarial/`.

## Capacidades

- Generacion de revisiones por pares de articulos de aprendizaje automatico para conferencias ICLR y NeurIPS.
- Generacion de texto en ingles con estilo academico de revision cientifica.
- Entrenamiento adversarial orientado a evadir detectores de texto generado por IA.
- Ajuste fino con GRPO sobre un modelo base de 9B parametros (Qwen3.5-9B).
- Carga compatible con Transformers, vLLM y SGLang como un Qwen3.5-9B estandar.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en deteccion de texto generado por IA: el modelo actua como generador adversarial para entrenar y evaluar detectores de revisiones sinteticas, produciendo muestras dificiles que mejoran la robustez de los clasificadores.
- Evaluacion de robustez de detectores: los investigadores pueden generar revisiones con este modelo y medir la tasa de evasion de sus propios detectores, estableciendo cotas superiores de rendimiento.
- Construccion de datasets adversariales: las revisiones generadas sirven como datos de entrenamiento etiquetados para modelos de deteccion en el dominio de revision cientifica.
- Estudio de integridad cientifica: analisis de como los modelos ajustados con RL pueden producir texto academico plausible en dominios especializados.
- Reproduccion de experimentos: el codigo y la configuracion publicados permiten reproducir el bucle adversarial de 67 iteraciones y comparar resultados con el articulo.
- Benchmarking de modelos base: al cargarse como Qwen3.5-9B, permite comparar el efecto del ajuste con GRPO frente al modelo base en tareas de generacion de revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia, el modelo base es Qwen3.5-9B y el repositorio ocupa 19,3 GB en safetensors; la VRAM necesaria dependera de la precision y la cuantizacion empleadas, que no se especifican.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantizacion elegida, no documentada.
- Opciones de despliegue: Transformers, vLLM y SGLang (segun la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeerReveal Generator (ML) | No disponible (base Qwen3.5-9B) | No disponible | Generador adversarial de peer review (GRPO) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B (segun nombre) | No disponible | LLM generalista | No disponible en esta ficha | Hugging Face |
| Alternativas especificas de generacion de peer review | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables directos en la informacion proporcionada; la comparativa se limita al modelo base declarado en la model card.

## Limitaciones y advertencias

- Uso restringido: el autor indica explicitamente que el modelo se publica para investigacion sobre deteccion de revisiones generadas por IA y que no debe usarse para escribir revisiones en procesos reales de peer review.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado sobre revisiones de ICLR y NeurIPS, su estilo y vocabulario estan sesgados hacia el dominio de aprendizaje automatico.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como generador de texto libre, puede producir afirmaciones no fundamentadas sobre articulos.
- Limitaciones de idioma: solo ingles; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun la licencia, pero la model card desaconseja su uso fuera de investigacion en deteccion.
- Caveat para produccion: el modelo esta disenado para evadir detectores, por lo que su despliegue en entornos de revision real plantea riesgos de integridad academica.
- No se documentan la longitud de contexto, la cuantizacion ni los requisitos de hardware, lo que dificulta planificar su despliegue.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/PeerReveal/PeerReveal-Generator-ML
- Articulo (arXiv): https://arxiv.org/abs/2611.33555
- Repositorio GitHub: https://github.com/LeiLiLab/PeerReveal-AI-Text-Detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
