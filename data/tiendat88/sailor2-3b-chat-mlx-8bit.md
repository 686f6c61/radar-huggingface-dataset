# Tiendat88/Sailor2-3B-Chat-mlx-8bit

## Resumen

Sailor2-3B-Chat-mlx-8bit es una cuantizacion a 8 bits en formato MLX del modelo sail/Sailor2-3B-Chat, realizada por el usuario Tiendat88. El modelo base es un modelo conversacional de 3.000 millones de parametros de la familia Qwen2, especializado en lenguas del sudeste asiatico (SEA) y desarrollado por el proyecto Sailor. Esta version permite ejecutar el modelo en chips de Apple (serie M) mediante la libreria mlx-lm, reduciendo el tamano en disco de 7,16 GB a 4,52 GB.

Se trata de una conversion comunitaria, no oficial: el autor del repo no tiene afiliacion con los autores originales del modelo y la compresion se ha verificado unicamente sobre texto en vietnamita. La relevancia de esta ficha radica en que ofrece una via practica de despliegue local del modelo en macOS, manteniendo una fidelidad elevada respecto al original (perplejidad 12,51 frente a 12,50, y 98,1% de coincidencia en el token top-1), con licencia Apache 2.0.

---

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | ~3B (segun nombre del modelo y model card del base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles, chino, indonesio, tailandes, vietnamita, malayo, lao, birmano, javanes, jemer, sundanés, tagalo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

---

## Arquitectura y entrenamiento

El modelo base Sailor2-3B-Chat pertenece a la familia Qwen2, un transformer denso con atencion por ventanas deslizantes y mecanismos de atencion agrupada (GQA) en su configuracion original. Esta ficha corresponde a una cuantizacion post-entrenamiento a 8 bits realizada con las herramientas de MLX, que reduce la precision de los pesos manteniendo la estructura del modelo original.

Los detalles sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos y los procesos de alineacion (SFT, RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor remite a la model card del modelo original (sail/Sailor2-3B-Chat) para estos datos.

La innovacion principal de esta version es la propia cuantizacion MLX a 8 bits: segun las mediciones presentadas sobre 13.797 tokens de texto vietnamita (frases del conjunto de test FLEURS), la perplejidad es practicamente identica a la del original (12,51 frente a 12,50), con una divergencia KL de 0,0011 y una coincidencia del 98,1% en la prediccion top-1. No se han medido estas metricas para otros idiomas distintos del vietnamita.

---

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento y comprension de lenguaje natural en 12 idiomas, con enfasis en lenguas del sudeste asiatico (vietnamita, indonesio, tailandes, malayo, etc.).
- Capacidad multilingue nativa, con especial cobertura de idiomas habitualmente infrarrepresentados en los modelos generalistas.
- Formato de chat con plantilla de conversacion (apply_chat_template en el tokenizador).
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Vision, audio y otras modalidades: no disponible (modelo solo de texto).
- Modo de razonamiento extendido (thinking): no disponible (no documentado).

---

## Casos de uso

- **Asistentes conversacionales en vietnamita y otras lenguas SEA**: el modelo puede gestionar conversaciones multi-turno gracias a su plantilla de chat y a su entrenamiento multilingue, siendo adecuado para aplicaciones que necesiten atencion en la lengua local sin depender de modelos generalistas dominados por el ingles.
- **Desarrollo local en macOS**: al estar en formato MLX 8-bit, puede ejecutarse con mlx-lm en equipos con chip Apple (M1/M2/M3/M4) sin GPU dedicada, lo que permite prototipar y probar aplicaciones conversacionales en portatiles.
- **Atencion al cliente en mercados del sudeste asiatico**: el modelo cubre 12 idiomas de la region, por lo que puede integrarse en chatbots de soporte que atiendan consultas en vietnamita, indonesio, tailandes o tagalo con un unico modelo ligero.
- **Generacion de contenido y resumenes multilingues**: util para redactar resumenes, correos o articulos en distintas lenguas SEA en pipelines de procesamiento documental.
- **Prototipado rapido de aplicaciones conversacionales**: con un peso de 4,5 GB y carga mediante `mlx_lm.chat`, es adecuado para experimentacion escolar o de investigacion sin acceso a infraestructura en la nube.
- **Traduccion y reescritura asistida**: el soporte de 12 idiomas permite tareas de traduccion informal o reescritura de textos entre lenguas SEA e ingles/chino, aunque no sustituye a un sistema de traduccion especializado.
- **Punto de partida para ajuste fino en local**: al ser un modelo de 3B parametros en 8 bits, puede servir como base para experimentos de fine-tuning o adaptacion a dominios concretos en entornos con recursos limitados.

---

## Benchmarks y rendimiento

Solo se han publicado resultados de fidelidad de la cuantizacion frente al modelo original, medidos sobre 13.797 tokens de vietnamita (FLEURS test):

| Modelo | Tamano | Perplejidad ↓ | KL ↓ | Coincidencia top-1 ↑ |
|---|---|---|---|---|
| Original (sail/Sailor2-3B-Chat) | 7,16 GB | 12,50 | – | – |
| 8-bit (este modelo) | 4,52 GB | 12,51 | 0,0011 | 98,1% |
| 6-bit (Tiendat88/Sailor2-3B-Chat-mlx-6bit) | 3,82 GB | 12,54 | 0,0029 | 96,6% |

El autor advierte que estas metricas indican la deriva respecto al original y no la calidad de las respuestas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para el modelo base ni para esta cuantizacion.

---

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa 4,5 GB; en inferencia MLX en Apple Silicon se necesita aproximadamente ese tamano mas un margen para la cache KV y activaciones (estimacion orientativa: 5-6 GB de memoria unificada para contextos moderados).
- **GPU recomendadas**: Apple Silicon (chips M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) mediante mlx-lm. No es compatible de forma nativa con GPUs NVIDIA/AMD, ya que el formato de pesos es MLX.
- **Consumer GPU**: si, cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada. No aplica a GPUs de consumo de otras plataformas por la incompatibilidad del formato.
- **Opciones de despliegue**: mlx-lm (libreria oficial para inferencia MLX, con `mlx_lm.chat` y la API de Python `load`/`generate`). Para otros entornos (llama.cpp, vLLM, Ollama, TGI) habria que convertir el modelo a otro formato, no disponible en el repo.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

---

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/Sailor2-3B-Chat-mlx-8bit (este) | ~3B | No disponible | Perplejidad 12,51 en vietnamita; 98,1% top-1 sobre original | Apache 2.0 | Hugging Face (MLX, macOS) |
| Tiendat88/Sailor2-3B-Chat-mlx-6bit | ~3B | No disponible | Perplejidad 12,54 en vietnamita; 96,6% top-1 sobre original | Apache 2.0 | Hugging Face (MLX, macOS) |
| sail/Sailor2-3B-Chat (original) | ~3B | No disponible | Referencia: perplejidad 12,50 en vietnamita | Apache 2.0 | Hugging Face (safetensors) |
| Qwen2-3B en 8 bits (familia base) | ~3B | No disponible | No disponible | Apache 2.0 / Qwen | Hugging Face |

No hay datos publicados de benchmarks comparativos con modelos de la misma categoria en la informacion disponible. Las diferencias con el original y con la version 6-bit se limitan a las metricas de fidelidad de cuantizacion indicadas arriba.

---

## Limitaciones y advertencias

- **Conversion comunitaria no oficial**: el autor del repo no esta afiliado a los autores originales del modelo; la cuantizacion se ha realizado de forma independiente y no cuenta con validacion oficial.
- **Fidelidad medida solo en vietnamita**: la perplejidad, KL y coincidencia top-1 se han calculado unicamente sobre 13.797 tokens en vietnamita; no hay datos para los demas idiomas soportados, por lo que la deriva en otras lenguas es desconocida.
- **Metricas de cuantizacion no equivalen a calidad**: una perplejidad cercana al original no garantiza respuestas correctas ni ausencia de alucinaciones; el autor lo advierte explicitamente.
- **Alucinaciones y sesgos**: no se dispone de informacion sobre sesgos conocidos ni tasas de alucinacion en la documentacion proporcionada. Como todo modelo conversacional de 3B parametros, es esperable una fiabilidad menor que la de modelos de mayor tamano en tareas de razonamiento complejo.
- **Limitaciones de contexto e idioma**: la longitud de contexto no esta especificada en la informacion disponible; el soporte de los idiomas SEA puede ser desigual entre lenguas, y las metricas de conversion solo cubren vietnamita.
- **Restricciones de licencia**: licencia Apache 2.0, permisiva para uso comercial, siempre que se cumplan las obligaciones de atribucion y distribucion de la licencia. El autor remite a la model card de sail/Sailor2-3B-Chat para condiciones adicionales.
- **Compatibilidad de despliegue**: los pesos estan en formato MLX y solo funcionan en Apple Silicon con mlx-lm; no se pueden cargar directamente en vLLM, llama.cpp, Ollama o TGI sin reconversion.
- **Recuento de parametros sin verificar**: el tamano de ~3B procede del nombre y de la model card del base, no de un recuento verificado; no se debe inferir VRAM a partir de el.
- **Caveat para produccion**: el modelo base es de 3B parametros, por lo que no se recomienda para tareas que requieran razonamiento profundo, exactitud matematica o generacion de codigo robusta sin supervision adicional.

---

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/Sailor2-3B-Chat-mlx-8bit
- Modelo base: https://huggingface.co/sail/Sailor2-3B-Chat
- Version 6-bit del mismo autor: https://huggingface.co/Tiendat88/Sailor2-3B-Chat-mlx-6bit
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Conjunto de evaluacion FLEURS (mencionado en la model card): no disponible en la informacion proporcionada
