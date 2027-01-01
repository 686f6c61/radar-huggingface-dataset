# Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-6bit

## Resumen

GRPO-VI-Qwen2-7B-RAG-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo AITeamVN/GRPO-VI-Qwen2-7B-RAG, una variante de Qwen2 de 7.000 millones de parametros orientada a generacion de texto en vietnamita dentro de pipelines de generacion aumentada por recuperacion (RAG). La conversion la publica el usuario Tiendat88 en Hugging Face como trabajo de la comunidad, sin afiliacion con los autores originales, y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

El paquete ocupa 6,19 GB (el repositorio completo, 6,2 GB), frente a los 15,23 GB del modelo original en precision sin cuantizar. La model card documenta que la cuantizacion introduce una deriva minima respecto al original medido sobre 13.797 tokens de vietnamita del conjunto de prueba FLEURS: la perplejidad pasa de 15,82 a 15,95, la divergencia KL es de 0,0078 y la coincidencia top-1 con el modelo original es del 94,1 %.

Su relevancia practica es acotada pero clara: permite desplegar un modelo de 7B especializado en vietnamita y en tareas RAG en portatiles y equipos de sobremesa con chip Apple (M1 en adelante con memoria unificada suficiente), sin depender de GPU dedicadas ni de infraestructura en la nube. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivada del modelo base, segun la etiqueta qwen2 del repositorio) |
| Parametros totales | No disponible (la model card y el ID indican 7B, pero no se detalla el recuento exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante de 8 bits del mismo autor) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria mlx (mlx-lm) |
| Tamano del repositorio | 6,2 GB (pesos cuantizados: 6,19 GB) |
| Modelo base | AITeamVN/GRPO-VI-Qwen2-7B-RAG |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El modelo comprimido hereda la arquitectura del base AITeamVN/GRPO-VI-Qwen2-7B-RAG, que a su vez parte de Qwen2-7B. La nomenclatura GRPO y RAG del modelo original sugiere entrenamiento con GRPO (Group Relative Policy Optimization, el algoritmo de refuerzo usado en DeepSeek-R1) y una orientacion a tareas de generacion aumentada por recuperacion en vietnamita, pero la model card de esta cuantizacion no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO. Esa informacion remite al repositorio del modelo original.

La innovacion tecnica de esta ficha concreta es la cuantizacion a 6 bits para MLX, el framework de Apple para computo en chips de la serie M. El autor ofrece metricas de fidelidad frente al original calculadas sobre 13.797 tokens de vietnamita (frases del test FLEURS): perplejidad 15,95 (original 15,82; variante 8 bits 15,86), KL 0,0078 y acuerdo top-1 del 94,1 %. La model card advierte explicitamente de que estos numeros miden la deriva de la compresion y no la calidad de las respuestas, y que no se han medido en otros idiomas.

## Capacidades

- Generacion de texto en vietnamita con formato conversacional (chat template aplicable mediante el tokenizer).
- Respuestas dentro de un flujo de RAG: el modelo base esta entrenado especificamente para integrar contexto recuperado en la generacion.
- Conversaciones multi-turno gestionadas por el pipeline conversational del repositorio.
- Razonamiento guiado por el entrenamiento GRPO del modelo base (no se documentan detalles del modo de razonamiento).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente text-generation.
- Multilingue: no; el modelo declara unicamente vietnamita.

## Casos de uso

- Asistente de atencion al cliente en vietnamita sobre una base documental: se recuperan los articulos relevantes de una base vectorial y se pasan al modelo como contexto; su entrenamiento orientado a RAG del base reduce el riesgo de que ignore el contexto aportado.
- Busqueda semantica conversacional en portales administrativos o legales vietnamitas, ejecutada en un Mac local sin enviar documentos sensibles a un servicio externo.
- Prototipado rapido en portatiles Apple Silicon: investigadores que quieren evaluar un modelo vietnamita de 7B pueden cargarlo con `mlx_lm.chat` en minutos sin configurar CUDA ni contenedores.
- Generacion de resumenes y respuestas sobre documentacion interna en empresas vietnamitas con requisitos de soberania de datos: la inferencia local en hardware Apple evita el trafico a la nube.
- Educacion y tutoria en vietnamita sobre material de estudio recuperado: el modelo se puede integrar en un cuaderno local que combina busqueda de apuntes y generacion de explicaciones.
- Evaluacion comparativa de tecnicas de cuantizacion: servir como referencia reproducible (perplejidad y KL sobre FLEURS) para equipos que estudian el impacto de la compresion de 6 bits en lenguas de bajos recursos.
- Bot de ayuda en herramientas de linea de comandos para desarrolladores vietnamitas: inferencia local con baja latencia en un Mac para consultas sobre la documentacion de un repositorio indexada previamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion sobre 13.797 tokens de vietnamita (FLEURS test), que se resumen a continuacion:

| Metrica | Original | 8-bit MLX | 6-bit MLX |
|---|---|---|---|
| Tamano | 15,23 GB | 8,09 GB | 6,19 GB |
| Perplejidad (menor es mejor) | 15,82 | 15,86 | 15,95 |
| Divergencia KL (menor es mejor) | – | 0,0019 | 0,0078 |
| Acuerdo top-1 (mayor es mejor) | – | 97,2 % | 94,1 % |

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (chips de la serie M) con mlx-lm; no se distribuyen pesos GGUF, safetensors estandar ni formatos para CUDA.
- Memoria unificada estimada: al menos 8 GB libres para los pesos de 6,19 GB mas los buffers de inferencia y el contexto; 16 GB unificados es la configuracion practica recomendada.
- GPU CUDA: la cuantizacion MLX no es directamente ejecutable en A100, H100 o RTX 4090; para esas GPU habria que usar el modelo base AITeamVN/GRPO-VI-Qwen2-7B-RAG y cuantizarlo con otra herramienta.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat` o la API de Python `load` y `generate`, segun la model card). vLLM, llama.cpp, Ollama y TGI no estan contemplados en la informacion disponible para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO-VI-Qwen2-7B-RAG-mlx-6bit (esta ficha) | 7B (indicado en el nombre) | No disponible | MLX 6 bits, 6,19 GB | Apache 2.0 | Hugging Face, 0 descargas al publicar |
| AITeamVN/GRPO-VI-Qwen2-7B-RAG (original) | 7B (indicado en el nombre) | No disponible | Original sin cuantizar, 15,23 GB | Apache 2.0 | Hugging Face |
| GRPO-VI-Qwen2-7B-RAG-mlx-8bit | 7B (indicado en el nombre) | No disponible | MLX 8 bits, 8,09 GB | Apache 2.0 | Hugging Face |

La diferencia entre las tres variantes se limita al compromiso tamano/fidelidad: la de 6 bits ahorra casi 2 GB frente a la de 8 bits y 9 GB frente al original, a cambio de bajar el acuerdo top-1 del 97,2 % al 94,1 %. Comparativas con modelos de terceros (por ejemplo, otros modelos vietnamitas de 7B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo vietnamita: el modelo declara exclusivamente el codigo de idioma vi; no se garantiza calidad en otros idiomas, incluido el castellano.
- La cuantizacion a 6 bits introduce una deriva medible frente al original (perplejidad 15,95 frente a 15,82; acuerdo top-1 del 94,1 %); no hay evaluaciones de calidad de respuesta ni de tareas especificas.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, longitud de contexto ni restricciones adicionales del modelo base; el autor remite al repositorio de AITeamVN/GRPO-VI-Qwen2-7B-RAG para conocer los detalles de entrenamiento y las limitaciones.
- Es una conversion de la comunidad y no cuenta con el aval de los autores originales, segun la propia model card.
- Dependencia de MLX y de hardware Apple Silicon: no es desplegable en infraestructura con GPU NVIDIA sin reconvertir el modelo base a otro formato.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; debe verificarse la licencia del modelo base, que la model card declara identica.
- Repositorio recien publicado (0 descargas, 0 likes en la fecha indicada): no existe evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-6bit
- Modelo base: https://huggingface.co/AITeamVN/GRPO-VI-Qwen2-7B-RAG
- Variante 8 bits: https://huggingface.co/Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
